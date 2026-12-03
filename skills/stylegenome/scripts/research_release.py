"""Check a research release against its inherited source inventory and actual artifact."""
import argparse
import json
import os
import re
import sys
import tempfile
from pathlib import Path

from research_evidence import document, excerpt, index, load_json, norm, pinned, required, rows, sha, verdict
from research_figures import check_figures


PASSES = ("substance", "compression", "momentum", "humour", "naturalness")
KINDS = ("observation", "allegation", "interpretation", "scenario")
HEADER = "Research release audit v1"


def unique_names(values, label):
    names = [norm(v) for v in values]
    if not all(names) or len(set(names)) != len(names):
        raise ValueError(f"empty or repeated {label}")
    return set(names)


def check_inventory(inv, base):
    for field in ("name", "revision"):
        required(inv["profile"], field)
    sources = index(rows(inv, "sources"))
    passages = index(rows(inv, "passages"))
    claims = index(rows(inv, "claims"))
    if not all((sources, passages, claims, unique_names(rows(inv, "sections"), "section"))):
        raise ValueError("empty source, passage, claim or section inventory")
    by_source = {source: [] for source in sources}
    mapped = set()
    for pid, p in passages.items():
        quote = required(p, "quote")
        by_source[p["source"]].append(quote)
        if p["disposition"] == "claim":
            ids = unique_names(rows(p, "claims"), f"claim in {pid}")
            if not ids or ids - claims.keys():
                raise ValueError(f"{pid}: missing or unknown claim")
            mapped.update(ids)
        elif p["disposition"] == "duplicate":
            original = passages[p["duplicate_of"]]
            if original["disposition"] != "claim" or norm(original["quote"]) != quote:
                raise ValueError(f"{pid}: duplicate does not match a mapped original")
        elif p["disposition"] == "mechanical":
            if p.get("reason") not in ("navigation", "timestamps", "page furniture", "formatting"):
                raise ValueError(f"{pid}: invalid mechanical exclusion")
        else:
            raise ValueError(f"{pid}: unknown disposition")
    if mapped != claims.keys():
        raise ValueError(f"claims without source passages: {sorted(claims.keys() - mapped)}")
    for source, ref in sources.items():
        path, data = pinned(base, ref)
        original = norm(data.decode("utf-8-sig"))
        if not original or original != norm(" ".join(by_source[source])):
            raise ValueError(f"{path.name}: inventory does not cover the original text in order")
    for cid, claim in claims.items():
        required(claim, "statement")
        if claim["kind"] not in KINDS or claim["confidence"] not in ("low", "unrated", "supported"):
            raise ValueError(f"{cid}: unknown status or confidence")
        if claim["confidence"] == "low":
            required(claim, "reason")
    return claims


def check_scope(record, claims, base):
    decisions = index(rows(record, "scope_decisions"))
    for did, decision in decisions.items():
        _, data = pinned(base, decision["authority"])
        if required(decision, "instruction") not in norm(data.decode("utf-8-sig")):
            raise ValueError(f"{did}: missing exact human instruction")
        ids = unique_names(rows(decision, "claims"), f"claim in {did}")
        if not ids or ids - claims.keys():
            raise ValueError(f"{did}: unknown or empty scope")
    return decisions


def coverage(record, claims, body, notes, base, issues):
    decisions = check_scope(record, claims, base)
    by_claim = index(rows(record, "coverage"), "claim")
    if by_claim.keys() != claims.keys():
        raise ValueError(f"coverage differs from inventory: {sorted(by_claim.keys() ^ claims.keys())}")
    for cid, claim in claims.items():
        row = by_claim[cid]
        if "scope_decision" in row:
            if cid not in decisions[row["scope_decision"]]["claims"]:
                raise ValueError(f"{cid}: unauthorised omission")
            continue
        quote = excerpt(row, body)
        for additional in row.get("continued", []):
            quote += " " + excerpt(additional, body)
        verdict(row, f"coverage {cid} at {row['location']}", "FATAL", issues)
        if claim["confidence"] == "low":
            marker = claim["kind"] + " · low confidence"
            if marker not in quote.casefold():
                raise ValueError(f"{cid}: missing nearby {marker} marker")
            endnote = required(row, "endnote")
            if required(row, "attribution") not in endnote or required(claim, "reason") not in endnote:
                raise ValueError(f"{cid}: attribution or confidence basis missing from endnotes")
            if not any(endnote in page for page in notes.values()):
                raise ValueError(f"{cid}: attribution and confidence basis absent from endnotes")

    cited = {location: [] for location in body}
    for row in rows(record, "reverse"):
        quote = excerpt(row, body)
        ids = unique_names(rows(row, "claims"), "reverse claim")
        if not ids or ids - claims.keys():
            raise ValueError("reverse check has missing or unknown sources")
        verdict(row, f"reverse at {row['location']}", "FATAL", issues)
        cited[row["location"]].append(quote)
    for row in record.get("nonclaims", []):
        quote = excerpt(row, body)
        if row["reason"] not in ("heading", "pagination", "navigation", "label", "figure"):
            raise ValueError("unrecognised nonclaim in body")
        if row["reason"] == "figure":
            figures = index(rows(record, "figures"))
            position = list(body).index(row["location"]) + 1
            if not any(item["page"] == position for item in figures[row["figure"]]["observed"]):
                raise ValueError("figure exemption has no corresponding displayed observations")
        cited[row["location"]].append(quote)
    for location, page in body.items():
        remainder = page
        # Replace longer excerpts first. Masking offsets also handles overlapping quotes.
        spans = []
        for quote in set(cited[location]):
            spans.extend((m.start(), m.end()) for m in re.finditer(re.escape(quote), page))
        if isinstance(location, str) and page.startswith(location):
            spans.append((0, len(location)))
        if spans:
            chars = list(remainder)
            for start, end in spans:
                chars[start:end] = " " * (end - start)
            remainder = "".join(chars)
        if re.search(r"\w", remainder):
            raise ValueError(f"unreviewed body text at {location!r}: {norm(remainder)[:120]}")


def check_style(record, inv, body, issues):
    if record.get("style_profile") != inv["profile"]:
        issues.append(("CRITICAL", "style review used a different or unrecorded profile revision"))
    entries = index(rows(record, "style"), "section")
    if entries.keys() != set(inv["sections"]):
        issues.append(("CRITICAL", "style review must cover every analytical section"))
    for section, entry in entries.items():
        excerpt(entry, body)
        if isinstance(entry["location"], str) and entry["location"] != section:
            issues.append(("CRITICAL", f"{section}: sample belongs to another section"))
        if isinstance(entry["location"], int):
            first = entry["first_page"]
            if first not in body or section not in body[first] or first > entry["location"]:
                issues.append(("CRITICAL", f"{section}: wrong PDF section or first page"))
            later = [s.get("first_page") for s in entries.values() if isinstance(s.get("first_page"), int)
                     and s["first_page"] > first]
            if later and entry["location"] >= min(later):
                issues.append(("CRITICAL", f"{section}: PDF sample crosses into another section"))
        for name in PASSES:
            required(entry["passes"], name)
        verdict(entry, f"style {section}", "CRITICAL", issues)


def split_endnotes(pages, cutoff):
    if cutoff is None:
        return pages.copy(), {}
    location = cutoff["location"] if isinstance(cutoff, dict) else cutoff
    if isinstance(location, bool) or location not in pages:
        raise ValueError("endnotes location absent from artifact")
    boundary = list(pages).index(location)
    body = dict(list(pages.items())[:boundary])
    notes = dict(list(pages.items())[boundary:])
    if isinstance(cutoff, dict):
        heading = required(cutoff, "heading")
        page = pages[location]
        if page.count(heading) != 1:
            raise ValueError("endnotes boundary must identify one rendered heading")
        before, after = page.split(heading)
        if before.strip():
            body[location] = before.strip()
        notes[location] = heading + after
    return body, notes


def evaluate(record, artifact_path, content, base, evidence, issues):
    digest = sha(content)
    if record["artifact_sha256"] != digest or record["reviewed_artifact_sha256"] != digest:
        raise ValueError("stale approval: delivered file differs from reviewed edition")
    inv_path, inv_data = pinned(base, record["inventory"])
    inv = load_json(inv_data)
    evidence["inventory"] = inv
    if record["edition"] == "revision":
        _, data = pinned(base, record["parent"])
        previous = load_json(data)
        if previous["inventory"]["sha256"] != sha(inv_data):
            raise ValueError("revision did not inherit its parent's original inventory")
    elif record["edition"] != "initial" or "parent" in record:
        raise ValueError("invalid edition or parent")
    claims = check_inventory(inv, inv_path.parent)
    if required(record, "writer") == required(record, "reviewer"):
        raise ValueError("identify the independent review pass separately from drafting")
    for role in ("writer", "coverage", "style"):
        required(record["prompts"], role)
    for stage, level in (("inventory", "FATAL"), ("reverse", "FATAL"), ("phone", "CRITICAL")):
        entry = record["reviews"].get(stage, {})
        if not entry.get("prompt") or not entry.get("note"):
            issues.append((level, f"missing {stage} review or actual prompt"))
        else:
            verdict(entry, stage, level, issues)
        if stage == "phone" and entry.get("viewport") != 360:
            issues.append(("CRITICAL", "phone review missing 360-pixel viewport"))
    images = set()
    pages = document(artifact_path, content, images)
    body, notes = split_endnotes(pages, record.get("endnotes"))
    if not body:
        raise ValueError("no reader-visible analysis")
    coverage(record, claims, body, notes, base, issues)
    try:
        check_style(record, inv, body, issues)
    except (ValueError, TypeError, KeyError) as exc:
        issues.append(("CRITICAL", f"incomplete style evidence: {exc}"))
    specs = index(rows(inv, "figures"))
    observations = index(rows(record, "figures"))
    if specs.keys() != observations.keys():
        raise ValueError("delivered figures differ from the intake figure inventory")
    for fid, spec in specs.items():
        observed = observations[fid]
        if any(k in observed and observed[k] != v for k, v in spec.items()):
            raise ValueError(f"{fid}: changed intake figure specification")
        check_figures(spec, observed, list(body.values()), digest, base, set(claims), evidence, issues)
        if artifact_path.suffix.lower() == ".md":
            for plate in observed.get("plates", []):
                if (base / plate["svg"]["path"]).resolve() not in images:
                    issues.append(("CRITICAL", f"{fid}: reviewed SVG missing from delivered Markdown"))
    for finding in rows(record, "findings"):
        level = finding["severity"]
        if level not in ("FATAL", "CRITICAL"):
            raise ValueError("invalid finding severity")
        required(finding, "detail")
        if finding.get("location") not in pages:
            raise ValueError("finding missing its reader location")
        if finding["status"] == "open":
            issues.append((level, f"{finding['location']}: {finding['detail']}"))
        elif finding["status"] == "resolved":
            required(finding, "resolution")
        else:
            raise ValueError("unknown finding status")


def write_audit(path, text):
    if path.exists():
        with path.open("rb") as existing:
            if existing.readline(len(HEADER) + 1) != (HEADER + "\n").encode():
                raise ValueError(f"refusing to replace an unrelated file: {path}")
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                     dir=path.parent, delete=False) as temp:
        temporary = Path(temp.name)
        try:
            temp.write(text)
        except BaseException:
            temp.close()
            temporary.unlink(missing_ok=True)
            raise
    try:
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("artifact", type=Path)
    parser.add_argument("--audit", type=Path, required=True)
    args = parser.parse_args(argv)
    issues = []
    evidence = {"artifact": str(args.artifact), "record": str(args.record)}
    try:
        data = args.artifact.read_bytes()
        record_data = args.record.read_bytes()
        evidence.update(artifact_sha256=sha(data), record_sha256=sha(record_data))
        record = load_json(record_data)
        evidence["release_record"] = record
        evaluate(record, args.artifact, data, args.record.resolve().parent, evidence, issues)
        if sha(args.artifact.read_bytes()) != sha(data) or sha(args.record.read_bytes()) != sha(record_data):
            raise ValueError("release inputs changed during the check")
    except Exception as exc:
        issues.append(("FATAL", f"{type(exc).__name__}: {exc}"))
    result = "HOLD" if issues else "PASS"
    summary = "\n".join([result] + [f"{level}  {msg}" for level, msg in issues])
    try:
        if args.audit.resolve() in (args.artifact.resolve(), args.record.resolve()):
            raise ValueError("audit destination is a release input")
        write_audit(args.audit, HEADER + "\n" + summary + "\n\n" +
                    json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")
    except (OSError, ValueError) as exc:
        print(f"HOLD — unable to preserve audit: {exc}", file=sys.stderr)
        return 2
    print(summary)
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
