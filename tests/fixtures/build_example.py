"""Create a small, synthetic research record in a new directory for CLI practice."""
import hashlib
import json
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def ref(path):
    return {"path": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def review(prompt, note):
    return {"prompt": prompt, "verdict": "pass", "note": note}


def build(folder, case="quartz", candidate="A"):
    source = next(c for c in json.loads((HERE / "reader_exercise.json").read_text(encoding="utf-8"))["cases"]
                  if c["id"] == case)
    passage = source["candidates"][candidate]
    orig = folder / "source.txt"
    orig.write_text(source["source"], encoding="utf-8")
    low = case in ("quartz", "indigo", "amber")
    kind = {"quartz": "scenario", "indigo": "scenario", "amber": "allegation"}.get(case, "interpretation")
    endnote = "Exercise source, passage 1. The account supplies no independent corroboration."
    artifact = folder / "report.md"
    artifact.write_text("## Analysis\n\n" + passage + "\n\n## Sources\n\n" + endnote + "\n", encoding="utf-8")
    claim = {"id": "c1", "kind": kind, "confidence": "low" if low else "unrated",
             "statement": source["source"]}
    if low:
        claim["reason"] = "The account supplies no independent corroboration."
    inventory = {"profile": {"name": "Intellectual Rogue", "revision": "2.3"},
                 "sources": [dict(ref(orig), id="S1")],
                 "passages": [{"id": "P1", "source": "S1", "quote": source["source"],
                               "disposition": "claim", "claims": ["c1"]}],
                 "claims": [claim], "sections": ["Analysis"], "figures": []}
    boundaries = {"reed": "A separate account", "indigo": "A dated observation"}
    if case in boundaries:
        first, divider, rest = source["source"].partition(boundaries[case])
        claim["statement"] = first.strip()
        inventory["passages"][0]["quote"] = first.strip()
        other = divider + rest
        inventory["passages"].append(dict(id="P2", source="S1", quote=other, disposition="claim", claims=["c2"]))
        inventory["claims"].append(dict(id="c2", statement=other, confidence="unrated",
                                        kind="observation" if case == "indigo" else "interpretation"))
    inv = folder / "inventory.json"
    dump(inv, inventory)
    digest = ref(artifact)["sha256"]
    record = {"edition": "initial", "inventory": ref(inv), "style_profile": inventory["profile"],
              "artifact_sha256": digest,
              "reviewed_artifact_sha256": digest, "writer": "fixture author", "reviewer": "fixture review pass",
              "endnotes": "Sources",
              "prompts": {"writer": "Preserve each supplied position and its status in the analysis.",
                          "coverage": "Compare the original to the visible passage, including roles and dates.",
                          "style": "Read the whole section for incentives, compression and understatement."},
              "reviews": {"inventory": review("Read the original independently of the inventory.",
                                              "The exercise has one source passage. Its position is mapped."),
                          "reverse": review("Trace each substantive sentence back to the original.",
                                            "The listed quotation covers the narrative in this short exercise."),
                          "phone": dict(review("Read the body, marker and source note at 360 pixels.",
                                               "Synthetic sample receipt for the short single-column fixture."),
                                        viewport=360)},
              "coverage": [{"claim": "c1", "location": "Analysis", "quote": passage, "endnote": endnote,
                            "attribution": "Exercise source, passage 1",
                            "verdict": "pass", "note": "Fixture receipt. Compare the subject, action and status."}],
              "reverse": [{"location": "Analysis", "quote": passage, "claims": ["c1"], "verdict": "pass",
                           "note": "Fixture receipt for the complete paragraph."}],
              "style": [{"section": "Analysis", "location": "Analysis", "quote": passage, "verdict": "pass",
                         "note": "Fixture receipt for the analytical section.",
                         "passes": {"substance": "Compare the named participants with the original.",
                                    "compression": "Keep the distinct actors when shortening the paragraph.",
                                    "momentum": "Follow the order from subject to consequence.",
                                    "humour": "Restraint suits the subject.",
                                    "naturalness": "Read the formulation aloud for stock phrasing."}}],
              "figures": [], "findings": [], "scope_decisions": []}
    if case in boundaries:
        record["coverage"].append(dict(claim="c2", location="Analysis", quote=passage, verdict="pass",
                                       note="Fixture entry for the separately mapped observation or UAE account."))
        record["reverse"][0]["claims"].append("c2")
        record["reviews"]["inventory"]["note"] = "The original contains two distinct positions, both mapped."
    dump(folder / "record.json", record)
    return inventory, record, artifact


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python tests/fixtures/build_example.py NEW_DIRECTORY")
    directory = Path(sys.argv[1])
    directory.mkdir(parents=True, exist_ok=False)
    build(directory)
    print(f"Created synthetic example in {directory}")
