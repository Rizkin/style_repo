# Editorial pipeline

Run the stages below in order. A single assistant can perform each role in a separate pass. Load each specialist prompt when its stage activates. For section links, read the named section. Keep one brief and one current draft.

## Intake

**Prompt.** Capture the ask, audience, deliverable, required content, available evidence, and conditions for acceptance. Record the requested style and choose the shortest route that satisfies the brief. A small job can use a one-sentence brief. Resolve ambiguities that materially affect the deliverable.

- **Research** applies when claims need evidence beyond the supplied material. Open the [research prompt](research.md).
- **Prose writing** applies to drafts and revisions. Use [compiler Prompt B](../compiler-v1.0.md#prompt-b-generate-original-content-copypaste) with the brief, the supplied material or research, and the selected style. Scale the content ledger to the draft. Return the draft and any material gaps.
- **Cross-check** applies to every draft. Run [compiler Prompt C](../compiler-v1.0.md#prompt-c-independent-editorcritic-copypaste) as a separate pass against the brief and its evidence. Pass the current draft and point to sources by link, location or claim ID. For substantial or hard-to-follow drafts, also run the [structure check](editorial-review.md#structure).
- **Visual review** applies to visual deliverables and to PDF and Markdown files. Open the [visual checker](visual-checker.md).
- **Final editing** applies to every prose draft after its earlier checks. Open the [final editor](final-editor.md).

## Handoff

Keep the brief and evidence in one place. Refer back to claims, sources and draft sections as needed. Use IDs where they make longer reviews easier. A short email based on supplied notes can use the notes as its content ledger.

Return **pass**, **revise**, or **unverified**. Record what was checked and which draft or render was reviewed. For each finding, give its location, the defect and evidence, the responsible stage, and the required correction. Keep the review trail internal unless requested or needed to explain an unresolved issue.

Treat invented attribution, altered quotations, lost qualifiers, and unsupported material conclusions as blocking findings. A clear reader-facing prose defect merits revision. A phrasing preference alone can pass.

## Revision and delivery

For every requested edit, reopen the original brief and check the correction against it. Then route the change.

- Send evidence gaps or source conflicts to research. Send wording, structure, scope or evidence application to the prose writer. Recheck revised prose against the brief and evidence, then run the final editor again.
- Send layout defects to whoever produces the artifact. Send a change to chart data or the meaning of a caption through the appropriate content stage and cross-check. Render and inspect the affected output again whenever a change can affect readability, wrapping or pagination. Use the final render for visual sign-off.
- Carry a pass forward only when the new revision leaves what the review covered untouched. Use the compiler's two-attempt limit for targeted revisions and Blueprint's fix-cycle limit for its own QA.

Deliver the requested artifact when its required checks pass. For a failed or unavailable check, try an available fallback. If the check remains open, name it clearly and deliver only what the evidence and checks substantiate.
