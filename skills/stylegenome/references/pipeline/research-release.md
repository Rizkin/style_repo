# Releasing a research report

Use this workflow for original research, synthesis, and every revision or brief derived from them. The author may change the wording. The source owns the substance. The user owns decisions to exclude a distinct position or move it out of the analysis.

## 1. Freeze the original material before drafting

Retain the original files and a faithful UTF-8 text capture of each source. Preserve speaker and original line or page locations in the capture or associated source metadata. For a scanned original, review the transcription before using it. Keep the intake inventory in version control or another immutable location independent of the writer. A revision identifies its previous record by path and SHA-256, and inherits its inventory byte for byte. A user-directed change of research scope starts a newly documented intake.

**Inventory reviewer prompt**

> Read the original captures before reading the draft. Trace each passage to its distinct positions. Identify the actors, action, object, dispute, mechanism, consequence, qualifications, competing accounts and stated time horizon where supplied. Look specifically for a premise hidden by a shared economic consequence. Retain an allegation or scenario when independent support is lacking. Record the support for the underlying event separately from the evidence that the source advanced it. Document each duplicate and mechanical exclusion. Identify omissions in this inventory before reviewing any prose.

An inventory JSON object contains the following fields.

- `profile` records the commissioned `name` and `revision`. Also pin its file or Git revision when the same named version can change.
- `sources` contains an `id`, `path` and `sha256` for each original text capture. Source paths resolve relative to the inventory.
- `passages` gives every passage an `id`, a `source` ID, an exact `quote` and a `disposition`. For each source, the quotes in order must reproduce its entire text after whitespace normalisation. Use `claim` with a list of claim IDs, `duplicate` with a `duplicate_of` passage ID for an exact repetition, or `mechanical` with a reason of `navigation`, `timestamps`, `page furniture` or `formatting`. A second account of the same event retains its distinct evidence and qualifiers.
- `claims` gives each position an `id`, `statement`, `kind` (observation, allegation, interpretation or scenario), and `confidence` (supported, unrated or low). Include `horizon` when the source states one. Add a reader-facing `reason` for low confidence. Preserve the author, actor, mechanism and qualifications in the statement or in more granular entries.
- `sections` lists the intended analytical section headings. `figures` lists their analytical specifications. Declare these at intake while the original evidence is available. Use an empty list when no figures are commissioned.

## 2. Draft and commission the independent review

**Writer prompt**

> Draft from the inventory and original passages. Preserve who acts, what is disputed, the mechanism, and its political or economic consequence. Carry distinct positions through a merge. Keep a doubtful position in the reader's analysis. Put a marker such as “Scenario · low confidence” or “Reported allegation · low confidence” beside it. Attribute it and explain the confidence level in the endnotes. Retain counterevidence with its correct scope and date. Use a numerical probability only when the source supplies a basis.

**Coverage reviewer prompt**

> Start from each original position and find its wording in the final body or figure. Quote the passage and give its page or heading. Compare actors, roles, direction of causation, disagreement, conditions and timing. Next read the report in the opposite direction. Identify the original support for every substantive statement. Check whether similar names hide a role reversal, or a dated observation has been used to dispose of a longer-horizon scenario. Give a verdict and reason for each mapping. Audit each exclusion. An index entry cannot discharge coverage.

**Style reviewer prompt**

> Read every analytical section in the commissioned register. Where the source supplies them, identify the actor, incentive, constraint and consequence in the finished prose. Apply the substance, compression, momentum, humour and naturalness passes to the current edition. Check whether a concrete consequence carries the understatement. Cite a passage and explain each verdict. Return any altered meaning to coverage review.

The reviewer may be a separate person, model, or clearly identified independent pass. Give the reviewer the originals and the final artifact. Preserve the actual prompts used. The record identifies the drafting and review passes separately. A script can verify a quotation and a signed-off finding. Assessing an incentive, a claim's credibility, or a quip still takes a reader.

## 3. Record what the reader actually received

The release record is JSON. The [worked example generator](../../../../tests/fixtures/build_example.py) produces a complete minimal record, its original text, inventory and Markdown report. Its review receipts are synthetic examples.

- `edition` is `initial` or `revision`. `inventory` and, for revisions, `parent` are file references with `path` and `sha256`, relative to the record. `artifact_sha256` is the delivered file's digest. `reviewed_artifact_sha256` records the file that was actually reviewed. Capture the latter during review. Editing a digest cannot replace a repeated review.
- `writer` and `reviewer` identify the passes. `style_profile` reproduces the pinned inventory profile. `prompts` contains the actual writer, coverage and style prompts. `reviews` records inventory, reverse and phone reviews. Each includes its actual `prompt`, `verdict` and specific `note`. The phone review also records `viewport: 360` and the inspected pages or sections in its note.
- `coverage` contains one entry per claim with `claim`, `location`, exact visible `quote`, `verdict` and explanatory `note`. Optional `continued` holds additional location/quote pairs for a split passage. For low confidence include the marker in the cited passage, the exact visible `endnote`, and its `attribution`. The endnote contains the attribution and the claim's confidence reason. `endnotes` gives the heading or first PDF page of the references. Evidence for the main analysis must precede it.
- `reverse` lists exact final passages with `location`, `quote`, supporting `claims`, `verdict` and `note`. The checker looks for body words outside the reviewed spans. For literal page furniture, `nonclaims` may list exact quotations and a reason of heading, pagination, navigation or label. For reviewed figure text, use reason `figure` and the figure ID. The independent reviewer inspects these exclusions for disguised content.
- `style` contains one reviewed passage per analytical section. Record `section`, `location`, `quote`, `verdict`, `note` and five named `passes`, each with the reviewer's finding. For PDFs include `first_page` containing the section heading.
- `scope_decisions` records explicit user instructions. Each decision has an ID, exact `instruction`, a pinned `authority` reference to the saved human direction, and the affected `claims`. An authorised omission records the claim and its `scope_decision` in coverage. The reviewer establishes authorship and scope. The checker verifies the instruction exists in the pinned file. Keep this list empty for routine uncertainty.
- `findings` records `severity`, final `location`, `detail` and `status`. Open findings block publication. Resolved findings retain the repair in `resolution` and require current checks on the corrected file.

Use a unique visible heading for each Markdown location and a one-based page number for PDFs. For Markdown with no heading, the opening location is `(document)`. When a PDF page contains both body and endnotes, use an endnotes object with its numeric `location` and unique visible `heading`. Text before that heading remains eligible body evidence. For scanned or illustrated regions, supply extractable text or a reader-visible equivalent and inspect the actual render.

## 4. Check each graphic twice

**Figure reviewer prompt**

> State the question this graphic answers. Compare each expected label, period, value and unit with the rendered series. For a mechanism or scenario, follow every arrow and check its direction, status and condition. Read the resulting implication. Then inspect the embedded graphic at overview, reading and detail zoom, and at 360 pixels. Record analytical and rendering findings separately. If labels compete for space, split the display and account for all the original information across the resulting pages.

Pin `id`, `question`, `kind`, `source_ids` (claim IDs) and `expected` in the inventory. Select the Blueprint form for the question. Expected rows depend on its kind.

- **series** — `series`, `period`, `value`, `unit`. Specify the value in its displayed unit and retain the source conversion or rounding in the evidence.
- **flow** — `from`, `to`, `status`, `condition`. Use an empty condition for an unconditional edge. Use the displayed names of the endpoints.
- **items** — `label`, `detail` for other explanatory plates.

Record the actual figure's `id`, `artifact_sha256`, `observed`, `reviews` and `plates`. Each observed row contains those same analytical fields, its one-based `page` in the body (Markdown uses heading order), and an actual `quote` from the figure or its adjacent accessible equivalent. A series quote includes the period and number. Its label and unit may occur in an accompanying exact `legend` on that page. Flow quotes identify both endpoints. Inspect direction and uncertainty on the graphic itself.

Each plate has `theme` (light or dark) and pinned `svg` and `pdf` file references. List the plates for all portrait details. Embed the reviewed SVG in Markdown. The gate runs the repo's checker on both assets and records its output. The final observer records a prompt, verdict and note for each of `analysis`, `overview`, `read`, `detail` and `phone_360`. Identify the embedded final location in the notes. The observer confirms that the inspected plate is the one in the assembled PDF. Changing an external Markdown SVG also requires a new figure review.

## 5. Run the release step

From the repository root, use Python 3.11 or later. Markdown inspection uses markdown-it-py and beautifulsoup4. PDF extraction uses pypdf. The plate checker uses Poppler and pypdf, or PyMuPDF. The regression suite exercises both artifact types and uses PyMuPDF to build its PDF fixtures.

```sh
python -m pip install markdown-it-py beautifulsoup4 pypdf PyMuPDF
python tests/fixtures/build_example.py research-example
python skills/stylegenome/scripts/research_release.py research-example/record.json research-example/report.md --audit research-example/release.txt
python -m unittest discover -s tests -p "test_research_release.py" -v
python -m unittest discover -s tests -p "test_research_release.py" -k chart_periods -v
```

Use a new directory for the example. For a production release pass the actual record and deliverable. A zero exit and `PASS` mean the supplied evidence passed. A nonzero exit keeps the edition in draft. A fatal finding covers lost, invented or unproved source meaning. A critical finding covers failed or missing style or visual review. Preserve the plain-text audit, inputs, prompts, assets and outputs together. The audit records the fingerprints, quoted passages, observed findings, figure checker runs and verdict. Deliver the bytes identified by the passing digest.

After an edit, renew the affected content, style or figure checks and reconfirm the other checks against the assembled edition. The repo supplies the gate. The publishing workflow must honour its exit status. The [paired editorial exercise](../../../../tests/fixtures/reader_exercise.json) and [recorded independent reading](../../../../tests/fixtures/reader_review.txt) demonstrate the distinction between recognising a semantic defect and enforcing the reviewer's decision.
