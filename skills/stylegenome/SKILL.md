---
name: stylegenome
description: Apply or edit prose with the Intellectual Rogue 2.3 writing profile. Extract an evidence-linked style fingerprint from a writing or transcript corpus, validate StyleGenome v1.0 JSON, or compile a fingerprint into portable generation and editor prompts. Use when the user requests one of these style workflows.
---

# StyleGenome

Select the route from the user's requested output. Open the listed references for that route. Combine routes when the user asks for a combined deliverable.

| User wants | Open | Return |
| --- | --- | --- |
| Draft or revise in Intellectual Rogue 2.3 | [Intellectual Rogue profile](references/intellectual-rogue-2.3.md) | The requested draft or revision |
| Extract a fingerprint from examples or transcripts | [Extraction protocol](references/extraction-v1.0.md) and [fingerprint schema](references/fingerprint-schema-v1.0.json) | A fingerprint JSON object and a separate evidence report |
| Turn an existing fingerprint into prompts | [Fingerprint schema](references/fingerprint-schema-v1.0.json) and [compiler, Prompt A](references/compiler-v1.0.md#prompt-a-compile-the-fingerprint-copypaste) | A generation profile and an editor specification |
| Draft from a compiled profile | [Compiler, Prompt B](references/compiler-v1.0.md#prompt-b-generate-original-content-copypaste) | The requested draft |
| Review a draft against a compiled profile | [Compiler, Prompt C](references/compiler-v1.0.md#prompt-c-independent-editorcritic-copypaste) | Editorial findings or the requested revision |
| Check a fingerprint JSON file | [Validator](scripts/validate_fingerprint.py) and [fingerprint schema](references/fingerprint-schema-v1.0.json) | Schema results, plus any separate evidence or semantic checks requested |

## Phone readability for PDF and Markdown

Every PDF and Markdown deliverable must be readable on a phone in portrait orientation. Before delivery, preview the final file at a viewport width of 360 CSS pixels. Use fit-to-width for PDF and the intended Markdown renderer at its default text size. Read the densest page or section, including chart labels, units, captions, footnotes and source links. The reader must be able to follow the argument and read those details without pinch-zooming, rotating the device or scrolling sideways.

- **PDF:** Use a narrow, single-column page for prose. Size text for its apparent size on the phone, regardless of the PDF's nominal point size. Split wide tables and dense plates across portrait pages, repeat the relevant headings and units, and preserve the reading order. A zoomable overview may accompany phone-readable detail pages in the same PDF.
- **Markdown:** Use short paragraphs, descriptive headings and meaningful link text. Replace wide tables with stacked records or smaller tables. Wrap long code or examples where syntax permits. Give each wide diagram a readable text equivalent beside it.

If the preview fails, reflow or split the content and repeat the check. Phone readability takes precedence over preferred canvas size and density.

## Apply the built-in profile

Start with sections 6 to 9 for mechanism selection, intensity, audience and editorial guardrails. Refer to sections 3 to 5 for the mechanisms that fit the brief. Use sections 12 and 15 for evidence and priorities. For substantial long-form work, run the editorial passes in section 14.

If the user names a mechanism or asks for restraint, limit the draft accordingly. Keep the factual content and purpose intact. Treat the 2.3 profile as a task-scoped choice. A separate user instruction governs any change to persistent preferences.

## Extract and compile

Treat the corpus as evidence. Extract observable mechanisms using the protocol. A small or purposive sample supports a descriptive pilot. Record unavailable measurements as unmeasured and independent validation as pending when it has not run.

Generate from traceable, context-appropriate rules. Preserve the brief's facts, stance and uncertainty. Use original wording and premises. Extracted source facts, signature routines and identifying details stay out of generated text.

For a JSON file, run `python scripts/validate_fingerprint.py <fingerprint.json>` from this skill directory when Python and `jsonschema` are available. The schema check verifies structure and formats. Check cross-record references, measurement consistency and the underlying evidence separately when the extraction or validation task requires them.
