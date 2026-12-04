# Tell Register v1.0

Issued 2026-12-03. This register expands one paragraph of the Intellectual Rogue 2.3 profile (its section 11) into checkable rules. It does not change the voice, the mechanisms, the intensity scale or the priority hierarchy; the profile stays authoritative, and its section 15 order resolves any conflict.

Each tell is one record. `tells_lint.py` implements the checks marked *linted*; the rest are judgment calls made during drafting and the five-pass review. The linter is advisory: a finding is a departure to consider, not an error, and a deliberate departure kept for good reason is a feature, not a failure.

## Strength tiers

**HARD.** Never appears in finished prose. The pattern itself is the problem, in any register.

**STRONG.** Avoid by default; 70 to 80 percent of opportunities should follow the fix. Exceptions where the sentence reads better for the pattern are allowed and expected.

**LIGHT.** Context decides. Frequency and density are the risk, not any single use.

## Structure tells

**S01 — Reframe construction.** HARD, linted. A sentence negates one framing, then asserts a corrected one: "It isn't X. This is Y", "not just X but Y", "X is dead, Y is the future", and the disguised forms ("while X might seem right, Y is actually", "sure, X works, but Y"). Fix: delete everything before the positive claim. The rejected framing adds no information; it adds rhythm, which is the tell. *Source: Russell 2025; Economist 2026.*

**S02 — Additive opener.** STRONG, linted. "Additionally", "Furthermore", "In addition", "What's more" open a sentence only to announce another point. A period or a plain "And" carries the addition. "Moreover" and "Notably" may open one sentence per block, where they mark a second ingredient or a result that stands apart. Contrast, cause and sequence words ("However", "Thus", "First") are kept: they state a relation the text established. *Source: maintainer observation across four repos, all four catalogues.*

**S03 — Metronome rhythm.** STRONG, linted. Five or more consecutive sentences of near-equal length; a share of sentences past 30 words above 45 percent; any sentence past 80 words reported for a one-thought check. Fix: follow a long sentence with a short one; let a connected thought run long when it is one thought. A draft with no long sentences reads clipped, which is a tell of its own. *Source: Economist 2026; agent-style RULE-12.*

**S04 — Rule of three.** STRONG, linted (counted; density reported). Groups of exactly three, counted triads ("three key strengths"), three adjectives in a row. Fix: use the number of items the content has. Two or four where three is fake. *Source: Russell 2025; Economist 2026.*

**S05 — Dash as punctuation; semicolon pile-up.** STRONG, linted. Em or en dashes as casual punctuation (numeric ranges and paired names excepted): replace with the comma, colon, parenthesis or period that matches the relation, never delete the punctuation and let the sentence run. Semicolons above 8 per 1,000 words: a period separates most pairs of independent clauses. The 2026 reason for the dash rule is the reader, not the detector: audiences now flinch at the dash even though current models use fewer of them than people do. *Source: Economist 2026; ama-zingco v2.*

**S06 — Punctuation scarcity.** LIGHT, linted at document level. Commas, colons and parentheses below about 40 per 1,000 words mark the newer tell: unpunctuated clean stretches. Fix: get real quotes in, break long sentences, let punctuation appear at human density. *Source: Economist 2026.*

**S07 — "And"-chaining.** LIGHT, linted per sentence. Two or more "and"s in one sentence usually chain clauses that want a period. *Source: Economist 2026.*

**S08 — Repeated sentence opener.** STRONG, linted. Two or three adjacent sentences opening with the same word, pronoun subjects worst. Fix: combine, move new information to the subject, or vary the opener. Imperative lists of rules are a legitimate exception; the linter still reports them. *Source: agent-style RULE-C.*

**S09 — Meta-announcement and summary closer.** STRONG, linted. Announcing what the next sentence will do ("In this article, I will", "let's explore", "it is important to note"), roadmap sentences, and a closer that restates the paragraph ("Overall, this shows..."). Fix: say the thing; delete a closer the paragraph survives without. One closing summary in a long section is fine; one per paragraph is the tell. *Source: agent-style RULE-E; shaswatco.*

**S10 — Bullet-ified prose and prose in cells.** STRONG, linted. Bullets for items connected by cause or argument; lists of fragments ("Because...", "Which..."); a table cell holding a sentence (above about 15 words). Fix: prose for connected reasoning; a cell holds a number, label or short phrase. *Source: agent-style RULE-A.*

**S11 — Layout monotony.** LIGHT, linted. Every paragraph the same size; bullet lists where every item is bold header, colon, description. Fix: let content dictate structure. *Source: Russell 2025; shaswatco.*

**S12 — Hypophora.** LIGHT, linted. Posing a question and answering it in the same paragraph. A question that genuinely suspends is fine; a question used as a transition is the tell. *Source: ama-zingco.*

**S14 — Scenic or summary opening.** STRONG, linted. "In today's...", "In an era of...", "On a drab November morning", or an opening that reveals the whole piece. Fix: open with the specific detail or the angle; the reader should need the second paragraph. *Source: Russell 2025.*

**S15 — Participle tail.** HARD, linted. "..., highlighting its importance", "..., underscoring the significance". A participle phrase glues fake depth to a sentence. Fix: the point gets its own sentence with a specific claim, or it goes. *Source: shaswatco.*

**S16 — Copulative avoidance.** STRONG, linted. "Serves as", "stands as", "represents a" where "is" or "has" fits. Fix: just say "is". *Source: shaswatco; Economist 2026 pretentious diction.*

**S17 — Nominalisation.** LIGHT, linted at document level. "Conducted an evaluation of" for "evaluated"; the action buried in a noun with a weak verb carrying the grammar. Instruction and rule prose legitimately runs high; the ceiling is generous for that reason. Fix: find the buried verb and let it work. *Source: Economist 2026.*

**S18 — Long-word share.** LIGHT, linted at document level. Words of eight or more letters above roughly 45 percent of prose (human instruction prose measured 14 to 37 percent). Fix: prefer the short Saxon word when it carries the same meaning. *Source: Economist 2026; Orwell 1946.*

**S20 — Significance inflation.** HARD, linted. "A pivotal moment", "marks a significant step", "ushering in a new era", "setting the stage". Fix: state the fact and let the reader judge significance. *Source: shaswatco; all four catalogues.*

**S21 — False range.** HARD, linted. "From ancient traditions to modern innovations" with no identifiable middle. Fix: name one specific thing. *Source: shaswatco.*

**S23 — Chat leakage and cutoff disclaimers.** HARD, linted. "I hope this helps", "as of my last update", "based on available information". Fix: strip from published writing; answer the uncertainty with what is known. *Source: shaswatco.*

**S24 — Invented experts.** HARD, judgment with linter flag. Fictional named experts with titles ("Dr. Sarah Thompson"). Fix: real, verifiable, correctly titled people, or no name. The linter lists every "Dr. Firstname" for review because it cannot verify existence. *Source: Russell 2025.*

**S25 — Evidence discipline.** HARD, linted. "Prior work shows", "studies suggest" with no named source; `[UNVERIFIED]` markers left in delivered text. Fix: name the work, the measurement or the dataset, or reframe as the author's own observation with its evidence; resolve or cut every marker before delivery. See [claims and numbers](claims-and-numbers-v1.0.md). *Source: agent-style RULE-H; StyleGenome compiler gates.*

**S26 — Relation starvation.** LIGHT, linted at document level. Almost no sentence-initial "However", "Thus", "Instead". The 2026 studies show models underuse them, so the reader must infer whether a sentence contrasts or follows. Fix: put a relation word where the relation holds, and never where it does not. *Source: agent-style RULE-D rationale.*

Codes S13, S19 and S22 are reserved so existing codes never shift; a future tell takes the next free number.

## Vocabulary tells (perishable)

**V1 — Dated word lists.** LIGHT, linted with per-word counts. The lexicon carries two tiers: the 2025 list ("tapestry", "delve", "realm", "pivotal", "seamless") now largely retired by the models but still plain cliché, and the still-current house list. Fix: a listed word is kept when it is genuinely the right word; never two in one paragraph. Judge by density. *Source: Russell 2025; shaswatco.*

**V2 — The 2026 list.** LIGHT, linted. Ordinary-looking polysyllables models now overuse: "significant", "increasingly", "consequences", "implications", "framework", "considerations". The tell is subtler than 2025's: the words are unremarkable alone. Two from the list in one block is the finding. *Source: Economist 2026.*

Both lists expire. The lexicon file sets a review date; when a new detection study appears, replace the lists, keep the codes, and date the change. Between the 2025 and 2026 studies the vocabulary turned over almost completely and the em-dash finding reversed outright; the structural tells held.

## Sentence mechanics (judgment)

**M01 — Stress position.** STRONG. New or important information lands at the end of the sentence; the opening connects to what came before. The Rogue's Engine C does this by instinct: the punchline is the last beat, and nothing glosses it. Check the sentence that carries a finding, verdict or root cause. *Source: Gopen & Swan 1990, via agent-style RULE-11.*

**M02 — Passive by default.** STRONG, linted as a review count. Passive where the agent is known and worth naming. Passive is correct for scientific attribution and true agent-unknown reports; the tell is "the error was raised" where "parse_token raised the error at line 47" was available. *Source: agent-style RULE-02.*

**M03 — Subject-verb gap.** STRONG. More than about eight words between subject and verb overflow the reader's working memory; the qualifier goes after the main clause lands, or into a second sentence. *Source: agent-style RULE-10; Gopen & Swan 1990.*

## Register conflicts

Six habits are banned outright in some catalogues and required in others. This register resolves each by scope, keyed to the profile's section 8 context table.

**Contractions.** On for essays, commentary, outreach and personal writing; off for specifications, runbooks, legal and safety text. The profile's samples use them heavily; a formal surface that drifts into "it's" is the finding, not the contraction itself.

**Concession ("Although X, Y").** Keep where a real alternative is ruled out; the profile's house moves depend on it. S01's disguised reframes ("while X might seem right, Y is actually") are banned regardless: they stage a contrast only to restate.

**Hedging.** Keep a qualifier only when it changes what the evidence supports, and put it inside the claim ([claims and numbers](claims-and-numbers-v1.0.md)). "I think", "probably", "kinda" as honest uncertainty markers are human signals; "may potentially" is S25-adjacent filler.

**Headings.** Sentence case, matching this repository. Title case in headings is an AI tell in general-audience prose; agent-style prefers title case only inside academic and engineering venues that require it.

**Em dashes.** Rare in prose; never the default connector. The profile's own headings have used them; that habit retires under S05.

**Relation words.** Kept at 1 to 6 per 1,000 words where the relation holds; additive-only openers go (S02). Several catalogues ban most connectors; this register keeps them because satire without pivots is monologue without timing.

## Linter thresholds

`tells_lint.py` constants are house heuristics. The document-level ceilings were measured against twelve real documents on 2026-12-03: this repository's README, SKILL files, the Rogue profile, the extraction protocol and the Blueprint Schematic rule set, plus the four analysed external repos. Measured ranges for instruction and rule prose: punctuation 56 to 158 per 1,000 words; nominalisations 25 to 126; long-word share 14 to 37 percent; semicolons 0 to 34 (the high end is this repository's own Blueprint rule set, a genuine finding); three-item lists 3.7 to 26.5. The paper-genre baselines from agent-style (long-sentence share 6 to 45 percent, semicolons 0 to 4, relation openers 1 to 6 per 1,000) apply to prose for publication, not to instruction files, and the linter says so in each finding.

## Review procedure

1. Run `python -I scripts/tells_lint.py <file>`; read the profile line before the findings.
2. Sort findings: HARD codes first, then any finding that changes meaning, then style. A document about writing will fire on its own quoted examples; those findings are expected and skipped.
3. Fix what earns it; keep deliberate departures. The escape hatch is the profile's own: a draft that obeys every default in every sentence reads as machine-made.
4. Re-run once. Two cycles is the budget; the linter is a reader, not an editor of record.
5. The exit status is 0 unless `--fail-on` names codes; use `--fail-on S01,S15,S20,S21,S23` for the HARD set in a delivery gate.
