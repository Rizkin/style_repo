# Claims and Numbers v1.0

Issued 2026-12-03. Rules for what a sentence asserts and how it carries evidence: calibrated verbs, placed qualifiers, disciplined numbers and verified citations. Load this reference when the task involves analytical writing, research summaries, market commentary or any document whose authority rests on its claims. It wires into the profile's Pass 1 (substance) and into the compiler's content ledger; it does not change the voice.

Adapted from *The Elements of Agent Style* (yzhao062/agent-style, CC BY 4.0), rules 03, 08 and H, with their lineage in Pinker 2014 ch. 6 and Gopen & Swan 1990, and from the StyleGenome extraction protocol's evidence rules.

## The verb matches the evidence

Pick the verb that matches the evidence exactly, one step at a time.

- "proves" only for a derivation or a closed check.
- "implies" for a theoretical consequence.
- "shows" for a controlled experiment that isolated the cause.
- "suggests" for an observation with a plausible cause.
- "indicates" for a reported regularity.
- "measures" for what an instrument or benchmark produced.

"Best" only after comparison against the strongest alternative. "Only" only after alternatives are ruled out. A verb above the evidence is an overclaim; a verb below it is an underclaim, and both erode trust, in opposite directions.

## Qualifiers live inside the claim

A qualifier is kept when it changes what the evidence supports, and it moves inside the sentence, next to what it bounds: "target-domain gains fall within the reported standard deviation". A qualifier that adds nothing is cut.

Two underclaiming habits are tells in their own right.

**The caveat tail.** "The adapter improves source-domain accuracy, though this may not hold elsewhere." The tail takes the stress position, so the reader leaves with the weakness. Move the bound inside the claim, or move the caveat to a Limitations section and stop repeating it.

**Negative-result framing.** "The audit does not establish causal harm; it only checks the specification." More than half of agent-drafted result sentences state what does not hold. State what the thing does; put what it does not do in Limitations, once.

General limitations of a study design get their own section, not a repeating tax on every result. And a tie, a loss, a within-noise difference or the weakest case is a finding: report it next to the claim it bounds, in the results and in any summary. Never call an inconclusive difference a gain, even with a caveat attached.

## Numbers

**Name the finding, not the table.** A table transcribed into a sentence buries it. State the pattern early with the magnitude a reader needs ("halves latency at batch size 1"), then point to the display for per-item values. If no display holds the figures, add one and point to it.

**Round to the precision the claim needs.** "About a third", "under one point". Do not stack precise figures in consecutive sentences, and do not give one figure in two forms.

**Give a kept figure its meaning.** Faster, cheaper, more accurate, in the same sentence when it fits, and only for the setting that produced it. A gain without its base rate reads as large; the reader cannot check.

**One unit and sign convention** across text, tables and captions. Report differences in points or percent, not raw decimals: "6 points of AUC", not "0.06".

**Abstracts and summaries carry the fewest numbers** of any section: the magnitudes behind the main findings, any tie or loss that bounds them in words or one rounded figure, and no intervals or p-values.

**Plain words for uncertainty.** When uncertainty changes the interpretation, say so beside the estimate ("within noise", "consistent across seeds") rather than citing standard deviations at the reader.

## Citation procedure

1. A factual claim that warrants attribution gets a named source: author and year, benchmark, dataset, or the author's own observation with its evidence stated.
2. Verify every `Author Year` before writing it, in this session, against DBLP, arXiv, the publisher or the cited work's own bibliography.
3. If verification is impossible right now, mark `[UNVERIFIED]` and flag it. Never invent a citation; a fabricated reference is worse than a missing one because the damage survives discovery.
4. Deliver nothing with an unresolved marker. Resolve the marker, reframe the sentence as the author's own observation with its concrete evidence, or cut the claim.
5. Handwavy attributions ("prior work shows", "it is well known", "recent studies suggest") are filler until the work is named.

The three rules compose: vague nouns ("improvements across metrics"), uncalibrated verbs ("proves") and missing sources are one failure seen from three angles, and one sloppy sentence often fires all three.

## Wire-in

**Profile Pass 1 (substance):** add this question to the pass: "does every claim's verb match its evidence, and does every number carry its meaning?"

**Compiler content ledger:** the ledger already records atomic facts, numbers and negation; add a confidence field per entry, sourced or unsourced. An unsourced entry that reaches prose as a factual claim is a compile error.

**Linter:** `tells_lint.py` flags handwavy attributions and unresolved markers under S25.
