---
name: stylegenome
description: Draft or revise prose through a selective editorial pipeline with research, cross-check, visual review, and final editing. Apply Intellectual Rogue 2.3 or a supplied profile when selected. Extract an evidence-linked style fingerprint from a writing or transcript corpus, validate StyleGenome v1.0 JSON, or compile a fingerprint into portable generation and editor prompts. Use when the user requests one of these style workflows.
---

# StyleGenome

Select the route from the user's requested output. Open the listed references for that route. Combine routes when the user asks for a combined deliverable.

| User wants | Open | Return |
| --- | --- | --- |
| Draft or revise prose, including Intellectual Rogue 2.3 and compiled profiles | [Editorial pipeline](references/pipeline/workflow.md) | The reviewed draft or revision |
| Write or revise a research report, synthesis, or brief derived from one | [Editorial pipeline](references/pipeline/workflow.md) and [research release guide](references/pipeline/research-release.md) | Reviewed deliverable and a plain-text release record for the exact file |
| Strengthen the claims, evidence and numbers in a draft | [Claims and numbers](references/claims-and-numbers-v1.0.md) | Revised sentences or a claims pass |
| Structure a long document or check its argument | [Document architecture](references/document-architecture-v1.0.md) | A reverse outline, a claim-evidence map, or the revision |
| Remove AI tells from a draft or audit one | [Tell register](references/tell-register-v1.0.md) | Findings with the linter, or a tell-free revision |
| Extract a fingerprint from examples or transcripts | [Extraction protocol](references/extraction-v1.0.md) and [fingerprint schema](references/fingerprint-schema-v1.0.json) | A fingerprint JSON object and a separate evidence report |
| Turn an existing fingerprint into prompts | [Fingerprint schema](references/fingerprint-schema-v1.0.json) and [compiler, Prompt A](references/compiler-v1.0.md#prompt-a-compile-the-fingerprint-copypaste) | A generation profile and an editor specification |
| Review a draft against a compiled profile | [Compiler, Prompt C](references/compiler-v1.0.md#prompt-c-independent-editorcritic-copypaste) | Editorial findings or the requested revision |
| Check a fingerprint JSON file | [Validator](scripts/validate_fingerprint.py) and [fingerprint schema](references/fingerprint-schema-v1.0.json) | Schema results, plus any separate evidence or semantic checks requested |

The pipeline is the default route for drafting and revision. The three reference documents sit behind its stages: cross-check applies the [claims and numbers](references/claims-and-numbers-v1.0.md) rules to evidence and qualifiers, the structure check works from [document architecture](references/document-architecture-v1.0.md), and final editing diagnoses prose against the [tell register](references/tell-register-v1.0.md), whose mechanical half is the linter below. They extend the 2.3 profile without modifying it; the profile's section 15 priority hierarchy governs when anything disagrees, and the tell register resolves the known scope conflicts (contractions, concessions, hedging, headings, dashes, relation words).

## Apply the built-in profile

When the brief selects Intellectual Rogue 2.3, open the [profile](references/intellectual-rogue-2.3.md). Start with sections 6 to 9 for mechanism selection, intensity, audience and editorial guardrails. Refer to sections 3 to 5 for the mechanisms that fit the brief. Use sections 12 and 15 for evidence and priorities. The pipeline calls section 14 during final editing for substantial long-form work.

If the user names a mechanism or asks for restraint, limit the draft accordingly. Keep the factual content and purpose intact. Treat the 2.3 profile as a task-scoped choice. A separate user instruction governs any change to persistent preferences.

## Extract and compile

Treat the corpus as evidence. Extract observable mechanisms using the protocol. A small or purposive sample supports a descriptive pilot. Record unavailable measurements as unmeasured and independent validation as pending when it has not run.

Generate from traceable, context-appropriate rules. Preserve the brief's facts, stance and uncertainty. Use original wording and premises. Keep facts and identifying details from style exemplars out of unrelated generated prose. Separately preserve the positions in the research sources commissioned for the report.

For a JSON file, run `python scripts/validate_fingerprint.py <fingerprint.json>` from this skill directory when Python and `jsonschema` are available. The schema check verifies structure and formats. Check cross-record references, measurement consistency and the underlying evidence separately when the extraction or validation task requires them.

## Lint a draft for tells

Run the advisory linter from this skill directory; it needs only the standard library.

~~~sh
python -I scripts/tells_lint.py draft.md
python -I scripts/tells_lint.py --selftest
~~~

Every finding is a departure to consider, not an error. `--fail-on S01,S15,S20,S21,S23` turns the HARD tells into a delivery gate. Findings read against [the tell register](references/tell-register-v1.0.md), which also states which thresholds apply to which genre. A document about writing fires on its own quoted examples; those findings are expected.
