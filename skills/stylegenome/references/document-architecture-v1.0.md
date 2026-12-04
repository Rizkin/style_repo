# Document Architecture v1.0

Issued 2026-12-03. Rules for how a document carries an argument at the level above the sentence: paragraph contracts, outlines, claim-evidence alignment and the adversarial review pass. Load this reference for essays, reports, long-form analyses and any document longer than about a page whose job is to persuade or explain. It composes with the profile's section 9 guardrails (momentum, economy, invisible prose); it does not change the voice.

Structure adapted from Research-Paper-Writing-Skills (Master-cai, MIT licence), generalised off its ML-paper setting. One of its source rules is deliberately not imported: "even if the work is actually incremental, do not write it this way" conflicts with the profile's section 12 integrity rules; an incremental contribution is stated as what it is, with its real evidence.

## The paragraph contract

One paragraph, one message, three clauses of the contract.

1. The first sentence states the message. A reader who reads only first sentences recovers the document's argument.
2. Every sentence connects to the previous one by an explicit relation: cause, contrast, consequence, refinement or example. When no relation exists, the paragraph is two paragraphs.
3. The last sentence is not a summary. The paragraph ends where the point lands.

Before writing a technical or argumentative passage, name the intended reader in one line (the profile's guardrails already assume an intelligent reader; this fixes their vocabulary level). If that reader would pause to infer a term, define it or write around it.

## Reverse outline (the test)

After drafting a section, reduce it to its skeleton and read the skeleton alone.

1. Write the thesis or main claim in one sentence.
2. Write each paragraph's message sentence, in order.
3. Under each, note its evidence or move in a few words.
4. Check the mapping: each message sentence advances the claim; each piece of evidence serves its message sentence.
5. Revise or delete any paragraph that does not map. If the outline is hard to write, the draft is the problem, not the outline.

The output is five lines per section. For a document whose argument matters, this pass is mandatory; it is the fastest way to find a paragraph that reads well and does nothing.

## Pre-writing pass (backward, then forward)

Answer backward first: what claim does this document make, what would make it false, what evidence carries it, what does the reader already believe. Then write forward in this order: the concrete problem, the stakes, the claim, the mechanism or evidence in the order the reader needs to trust it, the strongest counterargument and its answer, the limits, the close. Ceremony ("this document is organised as follows") is skipped; the structure shows the map (the tell register's S09).

## Claim-evidence map

Before delivery, list every major claim in the draft with its evidence. Three columns: claim, evidence, status.

- Claim: the sentence as asserted, verbatim.
- Evidence: the pointer that backs it, a number, a citation, a table, an observation.
- Status: one of "supported", "needs evidence", or "needs new work". The third status is the point of the exercise: some gaps are not writing problems, and revising words around a missing experiment is how a draft starts lying. A claim marked "needs new work" either gets the work, is downgraded to a hypothesis stated as one, or is cut.

A claim without a status of "supported" does not survive into the delivered document. In the profile's terms: cynicism is not evidence, and an entertaining conclusion with an unsupported premise is deleted, not sharpened.

## Table and figure hygiene

Tables and figures are part of the argument, with their own contract.

- Caption above the table, stating what the reader should see, not narrating every cell.
- Rules separate groups, not rows: top, header, bottom, and nothing between every line.
- No vertical lines. Highlight the key number with restraint, at most the best value per column.
- Label metric direction in headers ("latency, lower is better"), state units, keep one decimal convention per column.
- One table, one message; a caption that runs past a few lines is a paragraph that wants to be in the text.
- A cell holds a number, a label or a short phrase. A sentence in a cell is a tell (register S10).
- Markdown deliverables also obey the repository's phone-readability rule (README, and the pipeline's [visual checker](pipeline/visual-checker.md)): wide tables are restructured or split before delivery.

## The adversarial pass

Read the finished draft as a hostile reviewer with five questions, and mark each answer "pass", "needs revision" or "needs new work".

1. Substance: does the reader learn something they did not know, and is the claim non-obvious rather than a restatement?
2. Clarity: could the named reader follow it start to finish, and are terms stable throughout?
3. Evidence: is every load-bearing claim backed, and are the strongest contrary readings answered rather than ignored?
4. Completeness: are the obvious objections and the missing comparisons addressed, or explicitly scoped out?
5. Honesty: does the draft state its own limits, and does it resist claiming more than the evidence carried?

Revise until no answer is "needs new work" that the document cannot honestly fix. The profile's rule 8 stands behind this: leave out what the reader would skip, and do not restate an idea in different vocabulary and call it progress.
