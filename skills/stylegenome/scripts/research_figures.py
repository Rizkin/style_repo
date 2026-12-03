"""Compare the intake figure specification with evidence read from the final render."""
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from research_evidence import norm, pinned, required, rows, verdict


QA = Path(__file__).resolve().parents[2] / "blueprint-schematic" / "scripts" / "qa_plate.py"


def signature(kind, row):
    if kind == "series":
        raw = row["value"]
        value = Decimal(str(raw))
        if not value.is_finite():
            raise ValueError("non-finite series value")
        return (required(row, "series"), required(row, "period"), value, required(row, "unit"))
    if kind == "flow":
        return (required(row, "from"), required(row, "to"), required(row, "status"), norm(row["condition"]))
    if kind == "items":
        return (required(row, "label"), required(row, "detail"))
    raise ValueError(f"unknown figure kind {kind}")


def compare_rows(spec, figure, pages):
    kind = spec["kind"]
    expected = [signature(kind, r) for r in rows(spec, "expected")]
    observed = rows(figure, "observed")
    actual = [signature(kind, r) for r in observed]
    baseline = Counter(expected)
    shown = Counter(actual)
    if not baseline or baseline != shown:
        missing = list((baseline - shown).elements())
        extra = list((shown - baseline).elements())
        raise ValueError(f"observations differ from intake: missing {missing}, unexpected {extra}")
    for item, key in zip(observed, actual):
        page = item["page"]
        quote = required(item, "quote")
        if type(page) is not int or not 1 <= page <= len(pages) or quote not in pages[page - 1]:
            raise ValueError(f"missing final-render evidence at page/section {page}")
        if kind == "series":
            legend = norm(item.get("legend", ""))
            if legend and legend not in pages[page - 1]:
                raise ValueError("series legend absent at the cited reader location")
            labels = (quote + " " + legend).casefold()
            if key[0].casefold() not in labels or key[3].casefold() not in labels:
                raise ValueError("missing displayed series label or unit")
            numbers = re.findall(r"(?<![\w.])[+\-−]?(?:\d[\d,]*\.?\d*|\.\d+)(?![\w.])", quote.replace(key[1], ""))
            values = [Decimal(n.replace(",", "").replace("−", "-")) for n in numbers]
            if key[1] not in quote or key[2] not in values:
                raise ValueError(f"missing period or displayed value in {quote}")
        elif kind == "flow":
            if any(v not in quote for v in key[:2]):
                raise ValueError(f"missing arrow endpoint in {quote}")
        elif key[0] not in quote:
            raise ValueError(f"missing figure label in {quote}")


def render_checks(figure, base, evidence, issues):
    fid = figure["id"]
    plates = rows(figure, "plates")
    if not plates:
        issues.append(("CRITICAL", f"{fid}: missing Blueprint SVG/PDF assets"))
    for plate in plates:
        for mode in ("svg", "pdf"):
            path, _ = pinned(base, plate[mode])
            if path.suffix.lower() != "." + mode:
                raise ValueError(f"{fid}: expected {mode} asset")
            with tempfile.TemporaryDirectory() as temp:
                option = required(plate, "theme") if mode == "svg" else temp
                if mode == "svg" and option not in ("light", "dark"):
                    raise ValueError("unknown Blueprint theme")
                proc = subprocess.run([sys.executable, "-E", "-P", str(QA), mode, str(path), option],
                                      capture_output=True, text=True, errors="replace", timeout=180)
                evidence.setdefault("figure_runs", []).append({
                    "figure": fid, "checker": QA.name, "mode": mode, "asset": str(path),
                    "sha256": plate[mode]["sha256"], "exit": proc.returncode,
                    "output": (proc.stdout + proc.stderr).strip()})
                if proc.returncode:
                    issues.append(("CRITICAL", f"{fid}: Blueprint {mode} failed for {path.name}"))
                pinned(base, plate[mode])


def check_figures(spec, figure, pages, digest, base, claims, evidence, issues):
    fid = spec["id"]
    if figure["artifact_sha256"] != digest:
        raise ValueError(f"{fid}: figure review belongs to a different artifact")
    required(spec, "question")
    source_ids = rows(spec, "source_ids")
    if not source_ids or set(source_ids) - claims:
        raise ValueError(f"{fid}: missing or unknown source claim")
    try:
        compare_rows(spec, figure, pages)
    except (ValueError, InvalidOperation) as exc:
        issues.append(("FATAL", f"{fid}: {exc}"))
    for name in ("analysis", "overview", "read", "detail", "phone_360"):
        entry = figure.get("reviews", {}).get(name, {})
        if not entry.get("note") or not entry.get("prompt"):
            issues.append(("CRITICAL", f"{fid}: missing {name} review evidence or prompt"))
        else:
            verdict(entry, f"{fid} {name}", "CRITICAL", issues)
    try:
        render_checks(figure, base, evidence, issues)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        issues.append(("CRITICAL", f"{fid}: incomplete Blueprint checks: {exc}"))
