"""Executable release gates and a separate, recorded editorial exercise."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "stylegenome" / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(ROOT / "tests" / "fixtures"))
from build_example import build, dump, ref, review
from research_figures import compare_rows


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)
        self.load()

    def load(self, case="quartz", candidate="A"):
        self.inv, self.record, self.art = build(self.dir, case, candidate)

    def pin_inventory(self):
        path = self.dir / "inventory.json"
        dump(path, self.inv)
        self.record["inventory"] = ref(path)

    def gate(self, passes=True, diagnostic=None):
        path = self.dir / "record.json"
        dump(path, self.record)
        audit = self.dir / "release.txt"
        proc = subprocess.run([sys.executable, str(SCRIPTS / "research_release.py"), str(path),
                               str(self.art), "--audit", str(audit)], text=True, encoding="utf-8",
                              errors="replace", capture_output=True,
                              env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        result = audit.read_text(encoding="utf-8")
        self.assertEqual(proc.returncode, 0 if passes else 1, proc.stdout + proc.stderr + result[:900])
        self.assertEqual(result.splitlines()[1], "PASS" if passes else "HOLD")
        if diagnostic:
            self.assertIn(diagnostic, result.split("\n\n", 1)[0])
        return result

    def repin_art(self):
        digest = ref(self.art)["sha256"]
        self.record.update(artifact_sha256=digest, reviewed_artifact_sha256=digest)

    def test_uncertain_succession(self):
        self.gate()
        self.load("quartz", "B")
        self.gate(False, "low confidence")
        self.load()
        self.record["coverage"][0]["endnote"] = "Fabricated corroboration"
        self.gate(False, "endnotes")
        self.load()
        self.record["coverage"] = []
        self.gate(False, "coverage differs")

    def test_gulf_distinctions(self):
        self.load("reed", "B")
        self.gate()
        self.record["coverage"].pop()
        self.gate(False, "c2")
        self.load("reed", "A")
        self.record["coverage"][0].update(verdict="fail", note="Missing patronage, residency and access to capital.")
        self.gate(False, "Missing patronage")

    def test_jordan_horizon(self):
        self.load("indigo", "C")
        self.gate()
        for candidate, reason in (("A", "dated observation does not resolve the horizon"),
                                  ("B", "roles reversed despite both names surviving")):
            with self.subTest(candidate=candidate):
                self.load("indigo", candidate)
                self.record["coverage"][0].update(verdict="fail", note=reason)
                self.gate(False, reason)

    def test_incentive_survives_compression(self):
        self.load("saffron", "A")
        self.gate()
        self.load("saffron", "B")
        self.record["style"][0].update(verdict="fail", note="Lost the contractor's incentive.")
        self.gate(False, "CRITICAL  style")
        self.record["style"][0]["verdict"] = "pass"
        del self.record["style"][0]["passes"]["humour"]
        self.gate(False, "CRITICAL")

    def test_revision_from_summary(self):
        self.load("indigo", "C")
        prior = self.dir / "earlier.json"
        dump(prior, self.record)
        self.record.update(edition="revision", parent=ref(prior))
        self.gate()
        self.inv["claims"][0]["statement"] = "General political risk"
        self.pin_inventory()
        self.gate(False, "inherit")
        self.load()
        (self.dir / "source.txt").write_text("An earlier chapter.", encoding="utf-8")
        self.gate(False, "fingerprint mismatch")

    def test_unmapped_passage_and_duplicate(self):
        original = self.inv["passages"][0]["quote"]
        self.inv["sources"][0].update(self.write_source(original + " " + original))
        self.pin_inventory()
        self.gate(False, "does not cover")
        self.inv["passages"].append(dict(id="P2", source="S1", quote=original,
                                         disposition="duplicate", duplicate_of="P1"))
        self.pin_inventory()
        self.gate()

    def write_source(self, value):
        p = self.dir / "source.txt"
        p.write_text(value, encoding="utf-8")
        return ref(p)

    def test_reverse_checks_final_body(self):
        raw = self.art.read_text(encoding="utf-8").replace("## Sources", "Invented public guarantee.\n\n## Sources")
        self.art.write_text(raw, encoding="utf-8")
        self.repin_art()
        self.gate(False, "unreviewed body text")
        self.load()
        self.record["coverage"][0].update(location="Sources", quote=self.record["coverage"][0]["endnote"])
        self.gate(False, "absent at reader location")

    def test_hidden_markdown_is_not_reader_evidence(self):
        quote = self.record["coverage"][0]["quote"]
        self.art.write_text(self.art.read_text(encoding="utf-8").replace(quote, "<!-- " + quote + " -->"),
                            encoding="utf-8")
        self.repin_art()
        self.gate(False, "absent at reader location")

    def test_stale_approval(self):
        self.gate()
        self.art.write_bytes(self.art.read_bytes() + b"\n")
        self.gate(False, "stale approval")
        self.record["artifact_sha256"] = ref(self.art)["sha256"]
        self.gate(False, "stale approval")
        self.repin_art()
        self.gate()

    def test_release_record(self):
        self.record["findings"] = [{"status": "open", "severity": "FATAL", "detail": "Missing political bargain."}]
        self.gate(False, "location")
        item = self.record["findings"][0]
        item["location"] = "Analysis"
        self.gate(False, "Missing political bargain")
        item.update(status="resolved", resolution="Restored the quoted passage and rechecked the final render.")
        audit = self.gate()
        self.assertIn(self.record["prompts"]["writer"], audit)
        self.assertIn(self.record["coverage"][0]["endnote"], audit)
        self.assertIn(self.record["inventory"]["sha256"], audit)

    def test_scope_requires_human_instruction(self):
        self.record["coverage"] = [{"claim": "c1", "scope_decision": "user-1"}]
        self.gate(False, "user-1")
        path = self.dir / "direction.txt"
        path.write_text("For this edition only, omit the succession scenario.", encoding="utf-8")
        self.record["scope_decisions"] = [{"id": "user-1", "claims": ["c1"], "authority": ref(path),
                                          "instruction": path.read_text(encoding="utf-8")}]
        self.gate()
        self.record["scope_decisions"][0]["instruction"] = "Remove everything else."
        self.gate(False, "human instruction")

    def test_skipped_phone_and_stale_section(self):
        self.record["reviews"]["phone"]["viewport"] = 900
        self.gate(False, "360-pixel")
        self.load()
        self.inv["sections"].append("Another chapter")
        self.pin_inventory()
        self.gate(False, "every analytical section")

    def test_wrong_style_profile(self):
        self.record["style_profile"] = {"name": "Generic executive", "revision": "1"}
        self.gate(False, "profile revision")

    def test_shared_page_endnotes(self):
        from research_release import split_endnotes
        pages = {1: "Analysis. Prince Ahmad could succeed him. Sources Exercise note."}
        body, notes = split_endnotes(pages, {"location": 1, "heading": "Sources"})
        self.assertEqual(body, {1: "Analysis. Prince Ahmad could succeed him."})
        self.assertEqual(notes, {1: "Sources Exercise note."})

    def test_chart_periods(self):
        periods = ["Q4 2025", "Q1 2026", "Q2 2026", "Q3 2026"]
        pairs = [("Oil", "mb/d", (21.6, 15.0, 5.1, 9.1)), ("LNG", "bcf/d", (10.5, 7.4, .8, 1.4))]
        expected, observed, pages = [], [], []
        for name, unit, values in pairs:
            for period, value in zip(periods, values):
                e = dict(series=name, period=period, unit=unit, value=value)
                q = f"{name} {period} {value} {unit}"
                expected.append(e)
                pages.append(q)
                observed.append(dict(e, page=len(pages), quote=q))
        spec = dict(kind="series", expected=expected)
        compare_rows(spec, {"observed": observed}, pages)
        for dropped in (1, 5):
            with self.assertRaisesRegex(ValueError, "differ from intake"):
                compare_rows(spec, {"observed": observed[:dropped] + observed[dropped + 1:]}, pages)
        altered = [p.replace("7.4", "6.4") for p in pages]
        with self.assertRaisesRegex(ValueError, "final-render evidence"):
            compare_rows(spec, {"observed": observed}, altered)

    def test_conditional_flow(self):
        e = {"from": "Alleged freight obstruction", "to": "Possible delivery delays",
             "status": "allegation", "condition": "If obstruction occurs"}
        q = "If obstruction occurs: Alleged freight obstruction → Possible delivery delays."
        o = dict(e, page=1, quote=q)
        spec = {"kind": "flow", "expected": [e]}
        compare_rows(spec, {"observed": [o]}, [q])
        for changed in ({"from": e["to"], "to": e["from"]}, {"status": "observed"}, {"condition": ""}):
            with self.assertRaisesRegex(ValueError, "differ from intake"):
                compare_rows(spec, {"observed": [dict(o, **changed)]}, [q])

    def test_pdf_actual_pages(self):
        import pymupdf
        self.load("saffron", "A")
        passage = self.record["coverage"][0]["quote"]
        self.art = self.dir / "report.pdf"
        with pymupdf.open() as pdf:
            p = pdf.new_page(width=400, height=600)
            p.insert_textbox((20, 20, 375, 540), "Analysis\n" + passage, fontsize=12)
            pdf.new_page().insert_text((40, 60), "Sources")
            pdf.save(self.art)
        self.repin_art()
        self.record["endnotes"] = 2
        for name in ("coverage", "reverse", "style"):
            self.record[name][0]["location"] = 1
        self.record["style"][0]["first_page"] = 1
        self.record["nonclaims"] = [{"location": 1, "quote": "Analysis", "reason": "heading"}]
        self.gate()
        self.record["coverage"][0]["location"] = 2
        self.gate(False, "absent at reader location")

    def test_plate_and_release_cli(self):
        from xml.sax.saxutils import escape
        import pymupdf
        self.load("saffron", "A")
        title = "Oil through the strait in the first quarter"
        point = "Oil Q1 2026 15 mb/d"
        svg, pdf = self.dir / "chart.svg", self.dir / "chart.pdf"
        svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="100">'
                       f'<text x="10" y="20" font-family="monospace" fill="#FFFFFF">{escape(title)}</text>'
                       f'<text x="10" y="60" font-family="monospace">{point}</text></svg>', encoding="utf-8")
        with pymupdf.open() as doc:
            p = doc.new_page(width=400, height=100)
            p.insert_font(fontname="ReviewMono", fontbuffer=pymupdf.Font("cour").buffer)
            p.insert_text((10, 20), title + "\n" + point, fontname="ReviewMono", fontsize=10)
            doc.save(pdf)
        self.art.write_text(self.art.read_text(encoding="utf-8").replace(
            "## Sources", f"![Oil chart](chart.svg)\n\n{point}\n\n## Sources"), encoding="utf-8")
        self.repin_art()
        e = dict(series="Oil", value=15, unit="mb/d", period="Q1 2026")
        source_point = "The example records 15 mb/d of oil in Q1 2026."
        self.inv["sources"][0].update(self.write_source(self.inv["passages"][0]["quote"] + " " + source_point))
        self.inv["passages"].append(dict(id="P2", source="S1", quote=source_point,
                                         disposition="claim", claims=["c2"]))
        self.inv["claims"].append(dict(id="c2", statement=source_point, kind="observation", confidence="supported"))
        self.record["coverage"].append(dict(claim="c2", location="Analysis", quote=point,
                                            verdict="pass", note="Volume, period, unit and series survive."))
        self.inv["figures"] = [dict(id="f1", kind="series", source_ids=["c2"], question=title, expected=[e])]
        self.pin_inventory()
        self.record["figures"] = [dict(id="f1", artifact_sha256=self.record["artifact_sha256"],
            observed=[dict(e, page=1, quote=point)], plates=[dict(theme="dark", svg=ref(svg), pdf=ref(pdf))],
            reviews={k: review("Inspect the embedded figure at the designated size.", "Synthetic review evidence.")
                     for k in ("analysis", "overview", "read", "detail", "phone_360")})]
        self.record["nonclaims"] = [dict(location="Analysis", quote=point, reason="figure", figure="f1")]
        audit = self.gate()
        self.assertIn("RESULT: PASS", audit)
        with svg.open("a", encoding="utf-8") as handle:
            handle.write(" ")
        self.gate(False, "fingerprint mismatch")


if __name__ == "__main__":
    unittest.main()
