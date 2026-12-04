This repository holds reusable Agent Skills: StyleGenome for prose style, Blueprint Schematic for schematic infographics.

## Phone readability for PDF and Markdown

Every PDF and Markdown deliverable must be readable on a phone in portrait orientation. Before delivery, preview the final file at a viewport width of 360 CSS pixels. Use fit-to-width for PDF and the intended Markdown renderer at its default text size. Read the densest page or section, including chart labels, units, captions, footnotes and source links. The reader must be able to follow the argument and read those details without pinch-zooming, rotating the device or scrolling sideways.

- **PDF:** Use a narrow, single-column page for prose. Size text for its apparent size on the phone, regardless of the PDF's nominal point size. Split wide tables and dense plates across portrait pages, repeat the relevant headings and units, and preserve the reading order. A zoomable overview may accompany phone-readable detail pages in the same PDF.
- **Markdown:** Use short paragraphs, descriptive headings and meaningful link text. Replace wide tables with stacked records or smaller tables. Wrap long code or examples where syntax permits. Give each wide diagram a readable text equivalent beside it.

If the preview fails, reflow or split the content and repeat the check. Phone readability takes precedence over preferred canvas size and density.

# StyleGenome

StyleGenome is an Agent Skill for applying the Intellectual Rogue 2.3 writing profile and turning source material into reusable writing instructions. It can draft, revise, extract an evidence-linked fingerprint, validate fingerprint JSON, or compile prompts from an existing fingerprint.

## Use in Codex

Ask Codex to install the skill with this prompt.

~~~text
Use $skill-installer to install skills/stylegenome from Rizkin/style_repo on GitHub.
~~~

Invoke `$stylegenome` and name the task. The [skill entry point](skills/stylegenome/SKILL.md) selects the relevant files.

~~~text
$stylegenome Draft this note in Intellectual Rogue 2.3. Keep the humour restrained.
$stylegenome Revise this draft for a recruiter. Preserve the facts and the call to action.
$stylegenome Strengthen the claims and numbers in this market commentary.
$stylegenome Give me a reverse outline and a claim-evidence map for this essay.
$stylegenome Lint this draft for AI tells and revise what earns it.
$stylegenome Extract a pilot fingerprint from these three transcripts.
$stylegenome Compile this fingerprint JSON into generation and editor prompts.
$stylegenome Check this fingerprint JSON against the v1.0 schema.
~~~

For another assistant, give it access to the entire [skill directory](skills/stylegenome) and ask it to start at `SKILL.md`. If the assistant accepts only pasted text, supply the entry point and the reference for the route you want.

## Editorial pipeline

Start with the [pipeline](skills/stylegenome/references/pipeline/workflow.md) for writing and revision. It opens only the prompts needed by the brief. Each specialist works from the same brief and the current draft.

- **Short email from supplied notes.** Intake, prose writer, cross-check, and final editor. The notes supply the facts. The draft goes straight back to the writer if review finds a wording or scope issue.
- **Research, synthesis, and briefs derived from them.** Open the [research release guide](skills/stylegenome/references/pipeline/research-release.md) at intake. Preserve the original source inventory through every revision. Check the meaning and confidence of individual positions against the final body, review each analytical section against the commissioned prose profile, and reconcile figures before inspecting the render. Keep the reviewer’s evidence and the plain-text verdict for the exact file.

From the repository root, run the release check with the completed review record and the PDF or Markdown intended for delivery. Replace the three placeholders with actual paths.

~~~sh
python skills/stylegenome/scripts/research_release.py RECORD ARTIFACT --audit PATH
~~~

Run the incident regression cases with `python -m unittest discover -s tests -p "test_research_release.py" -v`. The guide explains which judgments require an independent reading of the source and the finished passage.

Invoke Intellectual Rogue 2.3 when you want its specific voice. Install Blueprint Schematic too when you want that format and its QA.

The final editor asks what a passage costs the reader before requesting a change. For example, revise “Pilot users finished faster” to “On their second attempt, pilot users finished faster” when that is the scope of the evidence. Keep “Check the pump. Check the valve.” in a runbook if the repeated verb makes the sequence easier to scan. [Editorial rubric](skills/stylegenome/references/pipeline/editorial-review.md) · [Source notes](skills/stylegenome/references/pipeline/editorial-sources.md)

## Validate a fingerprint locally

Install Python's JSON Schema validator and run the following from the repository root.

~~~sh
python -m pip install "jsonschema[format]>=4.18,<5"
python skills/stylegenome/scripts/validate_fingerprint.py path/to/fingerprint.json
~~~

The command checks v1.0 schema conformance and exits nonzero for invalid files. Evidence quality, semantic consistency and independent validation require separate review.

## Lint a draft for AI tells

The tell linter is advisory and needs only the standard library. Findings read against the tell register; a finding is a departure to consider, not an error.

~~~sh
python -I skills/stylegenome/scripts/tells_lint.py draft.md
python -I skills/stylegenome/scripts/tells_lint.py --fail-on S01,S15,S20,S21,S23 draft.md   # HARD tells gate delivery
~~~

It prints a quantitative profile (sentence rhythm, punctuation and vocabulary densities) with the findings. Vocabulary lists live in a dated lexicon file and expire on a stated review date; structural rules are durable.

# Blueprint Schematic

Blueprint Schematic is an Agent Skill for building schematic infographics ("plates") and multi-plate vector PDF reports in a dark-first, monospace, single-scale style system. It fills a twelve-dimension Context Sheet from the brief, routes the content to one of thirteen archetypes, builds the plate on a Python kit, prints it to PDF, and gates the result through a QA script.

## Use in Codex

Ask Codex to install the skill with this prompt.

~~~text
Use $skill-installer to install skills/blueprint-schematic from Rizkin/style_repo on GitHub.
~~~

Invoke `$blueprint-schematic` and name the task. The [skill entry point](skills/blueprint-schematic/SKILL.md) selects the relevant files.

~~~text
$blueprint-schematic Build a flow-map plate of this clearing system as a PDF.
$blueprint-schematic Route this brief to an archetype and fill the Context Sheet.
$blueprint-schematic Build this plate as dark and white twins.
$blueprint-schematic QA this plate's SVG and PDF and list what to fix.
~~~

For another assistant, give it access to the entire [skill directory](skills/blueprint-schematic) and ask it to start at `SKILL.md`. If the assistant accepts only pasted text, supply the entry point and the rule set.

## Build a plate locally

The plate renderer uses headless Chrome or Edge. PDF QA uses Poppler with pypdf, or PyMuPDF. The [research release guide](skills/stylegenome/references/pipeline/research-release.md#5-run-the-release-step) lists the dependencies for checking a finished report. Run the plate scripts from any directory, with output written outside the script folder.

~~~sh
python -I specimen.py out/                                  # worked reference plate, both themes
python -I qa_plate.py svg out/specimen-dark.svg dark
python -I qa_plate.py pdf  out/specimen-dark.pdf out/qa-dark
~~~

Both QA modes print `RESULT: PASS` or `RESULT: FAIL` and exit nonzero on failure.

## Repository contents

### StyleGenome

| File | Purpose |
| --- | --- |
| [SKILL.md](skills/stylegenome/SKILL.md) | Task routing and instructions for assistants |
| [Intellectual Rogue 2.3](skills/stylegenome/references/intellectual-rogue-2.3.md) | Writing mechanisms, intensity, and editing guidance |
| [Claims and numbers v1.0](skills/stylegenome/references/claims-and-numbers-v1.0.md) | Calibrated verbs, placed qualifiers, numbers policy, citation verification |
| [Document architecture v1.0](skills/stylegenome/references/document-architecture-v1.0.md) | Paragraph contract, reverse outline, claim-evidence map, adversarial review |
| [Tell register v1.0](skills/stylegenome/references/tell-register-v1.0.md) | The AI-tell catalogue with strength tiers, scope conflicts and thresholds |
| [Tell lexicon v1.0](skills/stylegenome/references/tell-lexicon-v1.0.json) | Dated word lists for the linter; expires by review date |
| [Extraction protocol](skills/stylegenome/references/extraction-v1.0.md) | How to build an evidence-linked fingerprint |
| [Fingerprint schema](skills/stylegenome/references/fingerprint-schema-v1.0.json) | The StyleGenome v1.0 JSON contract |
| [Compiler](skills/stylegenome/references/compiler-v1.0.md) | Templates for compilation, generation, and editorial review |
| [Validator](skills/stylegenome/scripts/validate_fingerprint.py) | v1.0 schema conformance check |
| [Tell linter](skills/stylegenome/scripts/tells_lint.py) | Advisory AI-tell findings and a quantitative prose profile |

### Blueprint Schematic

| File | Purpose |
| --- | --- |
| [SKILL.md](skills/blueprint-schematic/SKILL.md) | Task routing and instructions for assistants |
| [Rule set v1.0](skills/blueprint-schematic/references/blueprint-rules-v1.0.md) | The complete style rule set: laws, intake, archetypes, canvas, themes, components, playbooks, QA |
| [Plate kit](skills/blueprint-schematic/scripts/plate_kit.py) | Theme tokens, type system and all components; writes SVG/HTML and prints vector PDF |
| [Specimen](skills/blueprint-schematic/scripts/specimen.py) | The worked reference plate in both themes |
| [QA script](skills/blueprint-schematic/scripts/qa_plate.py) | Token, stroke, font, raster and page-size checks; three-zoom rasters |
