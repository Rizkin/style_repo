#!/usr/bin/env python3
"""Advisory linter for the StyleGenome tell register.

usage:
  python tells_lint.py [--json] [--fail-on S01,S05] file.md [file.md ...]
  python tells_lint.py --selftest

Standard library only. A finding is a departure to consider, not an error.
Check codes match references/tell-register-v1.0.md. List checks read
references/tell-lexicon-v1.0.json; a missing file disables only those checks.
The thresholds below are house heuristics, not measured human baselines.
"""

import argparse
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
LEXICON = os.path.normpath(os.path.join(HERE, "..", "references", "tell-lexicon-v1.0.json"))

LONG_RUN = 5              # consecutive sentences this even in length read as machine-paced
LONG_TOLERANCE = 0.2      # plus or minus this share of the run's mean
VERY_LONG = 80            # words in one sentence; each such sentence is reported
SHARE_CEILING = 0.45      # share of sentences past 30 words, documents of 40+ sentences
SHARE_MIN_SENTENCES = 40  # sentences below which the share is not judged
PUNCT_FLOOR = 40          # commas, semicolons, colons and parentheses per 1,000 words
SEMICOLON_CEILING = 8     # semicolons per 1,000 words; human papers measured by agent-style run 0 to 4
NOMINAL_CEILING = 150     # nominalised words per 1,000 words; instruction prose runs 25 to 126
LONGWORD_CEILING = 0.45   # share of words with eight or more letters; instruction prose runs 14 to 37 percent
CELL_WORDS = 15           # words above which a table cell is prose
PASSIVE_MIN = 5           # passive constructions before a review finding
MAX_PER_CODE = 25         # findings listed per check and file

FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s")
LIST = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
TABLE = re.compile(r"^\s*\|")
BOLD_COLON = re.compile(r"""^(?:[-*+]|\d+[.)])\s+\*\*[^*]{1,60}:\*\*\s|^(?:[-*+]|\d+[.)])\s+\*\*[^*]{1,60}\*\*:\s""")
SENT_END = re.compile(r'(?<![.!?])[.!?]+["\')\]]*\s+(?=[A-Z0-9"\'(\[])')
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’\-]*")
FIRST_WORD = re.compile(r"""^["'([]{0,3}([A-Za-z][A-Za-z'’-]*)""")
ABBREV = re.compile(r"\b(?:[A-Z]\.){1,4}[A-Z]?|\b[A-Z]\.(?= [A-Z]\.)|e\.g\.|i\.e\.|etc\.|vs\.|cf\.|Fig\.|Figs\.|No\.|Nr\.|Mr\.|Ms\.|Dr\.|Prof\.|Inc\.|Ltd\.|a\.m\.|p\.m\.|ca\.")
PASSIVE = re.compile(r"\b(?:am|is|are|was|were|be|been|being)\s+(?:\w+ly\s+)?(?:\w+ed|built|done|made|shown|known|taken|given|written|sent|seen|found|held|kept|put|run|brought|thought|taught|sold|told|lost|won|paid|led|left|meant|sought|drawn|read|driven|eaten|forgotten|overseen|understood|heard|met|set|cut|built)\b", re.I)
NOMINAL = re.compile(r"\b[A-Za-z]+(?:tion|sion|ment|ness|ance|ence|ity|ship)\b")
BURIED_VERB = re.compile(r"\b(?:conduct(?:ed|s|ing)?|perform(?:ed|s|ing)?|carry(?:ied)? out)\s+(?:an? )?\w+(?:tion|sion|ment|ance|ence)\b", re.I)
LONG_WORD = re.compile(r"[A-Za-z]{8,}")
TRIAD = re.compile(r"\b[A-Za-z][\w'-]*, [A-Za-z][\w'-]*, (?:and )?[A-Za-z][\w'-]*\b")
COUNTED_TRIAD = re.compile(r"\b(?:three|3) (?:key|main|core|critical|important|primary|major|essential|fundamental|central|common|defining) \w+", re.I)
FALSE_RANGE = re.compile(r"\bfrom [A-Za-z][A-Za-z' ]{2,38} to [A-Za-z][A-Za-z' ]{2,38}\b")
MONTH = re.compile(r"january|february|march|april|may|june|july|august|september|october|november|december", re.I)
SCENIC = re.compile(r"^(?:on (?:a|an|one) \w+ (?:morning|afternoon|evening|night)|it was (?:a|an) \w+|in today's|in today’s|in an era|in a world|imagine (?:a|an|that)|picture this|throughout history|since the dawn)", re.I)
UNRESOLVED = re.compile(r"\[(?:UNVERIFIED|CITATION NEEDED|TODO|TBD|FIXME)\]")
CITED = re.compile(r"et al|\(\d{4}\)|\b(?:18|19|20)\d{2}\b|\[\d+\]|\bTable\b|\bFigure\b|\bFig\.", re.I)
DASH = re.compile(r"[—–]")
CONCESSION = re.compile(r"^(?:although|though|while|whereas|even though|despite)\b", re.I)
RELATION = re.compile(r"^(?:however|thus|therefore|instead|yet|still|by contrast|in contrast|first|then)\b", re.I)
CONTRACTION = re.compile(r"\b\w+(?:n't|’t|'re|’re|'ve|’ve|'ll|’ll|'d|’d)\b|\bit's\b|\bit’s\b", re.I)
LY_ADVERB = re.compile(r"\b\w+ly\b")
TITLED = re.compile(r"\bDr\.\s+[A-Z][a-z]+")
ITEM_STARTERS_STRONG = {"because", "which", "and", "rather", "so", "but", "since", "whereas", "leading",
                        "causing", "resulting", "making", "that", "thus", "thereby"}
ITEM_STARTERS_WEAK = re.compile(r"^(?:it|there|this) (?:is|was|are)\b", re.I)

REFRAMERS = [
    ("negated then asserted", r"\b(?:isn|is not|wasn|was not|aren|are not|doesn|does not)\b[^.!?]{1,60}[.!?]\s+(?:this|that|it|the \w+|here)\s+(?:is|was|means|has)\b"),
    ("it isn't X, it is Y", r"\b(?:it|i)(?:'s|’s| is)n(?:'t|’t| not)? [^.!?]{1,40}[.;,]\s*(?:it|i)(?:'s|’s| is)\b"),
    ("not just X but Y", r"\bnot (?:just|merely|simply)\b[^.!?]{0,60}\b(?:but|about)\b"),
    ("not only X but also Y", r"\bnot only\b[^.!?]{1,80}\bbut also\b"),
    ("it is not about X, it is about Y", r"\b(?:it|i)(?:'s|’s| is) not (?:about|a matter of)\b[^.!?]{1,80}\b(?:it|i)(?:'s|’s| is) about\b"),
    ("forget X, this is Y", r"\bforget (?:about )?[^.!?]{1,50}[.!?]\s+(?:this|here|think)\b"),
    ("less X, more Y", r"\b(?:less|fewer) [^,;.!?]{1,30}, (?:more|and) [^,;.!?]{1,30}\b"),
    ("stop X-ing, start Y-ing", r"\bstop \w+ing\b[^.!?]{0,50}[.!?]\s+start \w+ing\b"),
    ("the question isn't X, the question is Y", r"\bthe question (?:isn|is not|wasn)\b[^.!?]{1,80}[.!?]\s+the question (?:is|was)\b"),
    ("you don't need X, you need Y", r"\byou don(?:'t|’t) (?:need|want)\b[^.!?]{0,50}[.!?]\s+you (?:need|want)\b"),
    ("X is dead, Y is the future", r"\b\w+ (?:is|are) dead[.,]?\s+\w+ (?:is|are) (?:the|here|our)\b"),
    ("no X, no Y, just Z", r"\bno [a-z ]{1,20}, no [a-z ]{1,20}, just [a-z ]{1,20}\b"),
    ("X? No. Y", r"\b\w[\w' ]{1,40}\?\s*no\.\s+\w"),
    ("not X. Y.", r"(?<!\w)not [\w'’-]{1,15}\.\s+[A-Z][\w'’-]{1,15}(?:[.,;!?]|\s)"),
    ("while X might seem right, Y is actually", r"\bwhile [^.!?]{1,50} might (?:seem|look|sound|appear)\b[^.!?]{0,40}, [^.!?]{0,40}\b(?:actually|in fact|really)\b"),
    ("sure, X works, but Y", r"\b(?:sure|yes|of course),? [^.!?]{1,50} (?:works?|helps?|makes sense)[.!?]\s+but\b"),
    ("X is overrated, Y is what matters", r"\b\w[\w' ]{0,30} (?:is|are) overrated[.,]?\s+\w+ (?:is|are) what (?:matters|counts)\b"),
    ("X gets all the attention, but Y", r"\b\w[\w' ]{0,30} gets all the attention, but\b"),
]

META = [
    ("announces the piece", r"\bin this (?:section|article|post|essay|paper|piece|chapter|note|part),? (?:we|i) (?:will|'ll|’ll|aim to|intend to|attempt to)\b"),
    ("roadmap", r"\borgani[sz]ed as follows\b|\bthe (?:rest|remainder) of (?:this|the) \w+[^.!?]{0,40}\b(?:is|are) organi[sz]ed\b"),
    ("let us explore", r"\blet(?:'s|’s| us) (?:dive|delve|explore|unpack|take a look|turn to|examine|break down|dig)\b"),
    ("here is an overview", r"\bhere(?:'s|’s| is) (?:a|an|the) (?:comprehensive|quick|brief|closer|deep|high-level|concise) (?:overview|look|summary|rundown|review)\b"),
    ("walk you through", r"\b(?:let me|i'll|i’ll|i will) walk you through\b"),
    ("before we begin", r"\bbefore (?:we|i) (?:dive|delve|get started|begin)\b"),
    ("signposts the next section", r"\b(?:this|the following) (?:section|chapter) (?:will|discusses|explores|examines)\b"),
    ("announces importance", r"\bit(?:'s|’s| is) (?:worth (?:noting|mentioning)|important to note)\b"),
]


def clean(raw):
    """Strip markup from one line and protect abbreviations from sentence splitting."""
    s = re.sub(r"`[^`]*`", " ", raw)
    s = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r" \1 ", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r" \1 ", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"[*_]{1,3}(?=\S)|(?<=\S)[*_]{1,3}", "", s)
    s = re.sub(r"\\([\\`*_{}\[\]()#+\-.!_>~|])", r"\1", s)
    return ABBREV.sub(lambda m: m.group(0).replace(".", "\u2024"), s)


def clip(s, n=90):
    s = " ".join(s.split())
    return s if len(s) <= n else s[:n - 1].rstrip() + "…"


def words(s):
    return WORD.findall(s)


def sentences(text):
    """Split into (sentence, start offset). The first end mark is kept with the sentence."""
    out, start = [], 0
    for m in SENT_END.finditer(text):
        out.append((text[start:m.start() + 1], start))
        start = m.end()
    if text[start:].strip():
        out.append((text[start:], start))
    return out


def forms(word):
    out = {word, word + "s", word + "es", word + "d", word + "ed", word + "ing"}
    if word.endswith("e"):
        out |= {word[:-1] + "ing", word[:-1] + "d"}
    if word.endswith("y"):
        out |= {word[:-1] + "ies", word[:-1] + "ied"}
    return out


def matcher(items, inflect=False):
    """Case-insensitive whole-phrase matcher; single words take common inflections when asked."""
    alts = []
    for item in sorted(set(items), key=len, reverse=True):
        parts = item.split()
        if inflect and len(parts) == 1:
            alts.append("(?:" + "|".join(re.escape(f) for f in sorted(forms(parts[0]))) + ")")
        else:
            alts.append(r"\s+".join(re.escape(p) for p in parts))
    return re.compile(r"(?<![A-Za-z0-9])(?:" + "|".join(alts) + r")(?![A-Za-z0-9])", re.I)


def starts_with(s, phrases):
    low = s.lstrip("\"'([").lower()
    return any(low.startswith(p.lower()) for p in phrases)


def parse(text):
    """Return blocks in order: para, item, heading, table. Code, frontmatter and blank lines are dropped."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    blocks, cur, table, fence, front = [], None, None, False, False

    def shut():
        nonlocal cur, table
        if cur is not None:
            blocks.append(cur)
            cur = None
        if table is not None:
            blocks.append(table)
            table = None

    for i, raw in enumerate(lines, 1):
        s = raw.strip()
        if i == 1 and s == "---" and not blocks and cur is None:
            front = True
            continue
        if front:
            front = s != "---"
            continue
        if FENCE.match(raw):
            fence = not fence
            shut()
            continue
        if fence:
            continue
        if not s:
            shut()
            continue
        if TABLE.match(raw):
            if cur is not None:
                blocks.append(cur)
                cur = None
            if table is None:
                table = {"type": "table", "line": i, "rows": []}
            table["rows"].append((i, s.strip("|").split("|")))
            continue
        if table is not None:
            blocks.append(table)
            table = None
        if HEADING.match(raw):
            shut()
            blocks.append({"type": "heading", "line": i, "text": clean(s.lstrip("# "))})
            continue
        if LIST.match(raw):
            shut()
            blocks.append({"type": "item", "line": i, "raw": s, "parts": [(i, s)], "text": clean(LIST.sub("", s))})
            continue
        if cur is None:
            cur = {"type": "para", "line": i, "parts": [], "offsets": [], "text": ""}
        cur["parts"].append((i, s.lstrip("> ").strip()))
    shut()
    for b in blocks:
        if b["type"] == "para":
            for ln, part in b["parts"]:
                b["offsets"].append((len(b["text"]), ln))
                b["text"] += clean(part) + " "
    return blocks


class Doc:
    """A parsed document with its prose blocks and per-sentence helpers."""

    def __init__(self, text):
        self.blocks = parse(text)
        self.prose = [b for b in self.blocks if b["type"] in ("para", "item")]
        for b in self.prose:
            b["sent"] = sentences(b["text"])
        self.body = " ".join(b["text"] for b in self.prose)
        self.nwords = len(words(self.body))
        self.head = self.prose[0]["line"] if self.prose else 1

    def line(self, b, offset):
        """Line of an offset inside a block."""
        line = b["line"]
        for start, ln in b.get("offsets", []):
            if start <= offset:
                line = ln
        return line


class Report:
    def __init__(self):
        self.findings, self.counts = [], Counter()

    def add(self, code, line, excerpt, detail):
        self.counts[code] += 1
        if self.counts[code] <= MAX_PER_CODE:
            self.findings.append({"code": code, "line": line, "excerpt": clip(excerpt), "detail": detail})

    def finish(self):
        for code, n in sorted(self.counts.items()):
            if n > MAX_PER_CODE:
                self.findings.append({"code": code, "line": 0, "excerpt": "", "detail": "%d more finding(s) not listed" % (n - MAX_PER_CODE)})
        self.findings.sort(key=lambda f: (f["line"], f["code"]))


def check_dashes(rep, doc):
    """S05: dash as punctuation. Ranges and word pairs are allowed."""
    for b in doc.prose:
        n, first = 0, None
        for ln, raw in b["parts"]:
            s = clean(raw)
            for m in DASH.finditer(s):
                before = s[m.start() - 1] if m.start() else ""
                after = s[m.end()] if m.end() < len(s) else ""
                numeric = before.isdigit() and after.isdigit()
                paired = m.group() == "–" and before.isalpha() and after.isalpha()
                if not numeric and not paired:
                    n, first = n + 1, first or ln
        if n:
            rep.add("S05", first, b["text"], "%d dash(es) as punctuation" % n)


def check_patterns(rep, doc, lex):
    """S01 reframers, S15 participle tails, S16 copulative avoidance, S21 false ranges."""
    L = lex.get("lists", {})
    for name, rx in REFRAMERS:
        for b in doc.prose:
            for m in re.finditer(rx, b["text"], re.I):
                rep.add("S01", doc.line(b, m.start()), b["text"][max(0, m.start() - 20):m.end()], "reframe: " + name)
    if L.get("participle_tails"):
        tails = re.compile(r",\s+(?:%s)\s+\w+" % "|".join(L["participle_tails"]), re.I)
        for b in doc.prose:
            for m in tails.finditer(b["text"]):
                rep.add("S15", doc.line(b, m.start()), m.group(0), "participle-phrase tail; give the point its own sentence or cut it")
    for key, label in (("copulative_strong", "copulative avoidance"), ("copulative_review", "copulative avoidance (review)")):
        if not L.get(key):
            continue
        for b in doc.prose:
            for m in matcher(L[key]).finditer(b["text"]):
                rep.add("S16", doc.line(b, m.start()), b["text"][max(0, m.start() - 20):m.end()], label)
    for b in doc.prose:
        for m in FALSE_RANGE.finditer(b["text"]):
            if not MONTH.search(m.group(0)):
                rep.add("S21", doc.line(b, m.start()), m.group(0), "range with no middle; name one specific thing")


def check_sentences(rep, doc, lex, st):
    """Per sentence: S02, S04, S07, S09, S17, S25. Per block: S03, S08, S09, S12. Updates the counters in st."""
    L = lex.get("lists", {})
    additive, limited = L.get("additive_openers", []), L.get("additive_limited", [])
    handwave = matcher(L["unattributed"]) if L.get("unattributed") else None
    closers = [c.lower() for c in L.get("closer_starters", [])]
    for b in doc.prose:
        starts, limited_seen = [], 0
        for s, off in b["sent"]:
            fw = FIRST_WORD.match(s)
            first = fw.group(1).lower() if fw else ""
            starts.append(first)
            line = doc.line(b, off)
            if starts_with(s, additive):
                rep.add("S02", line, s, "additive opener that only announces another point")
            if starts_with(s, limited):
                limited_seen += 1
                if limited_seen > 1:
                    rep.add("S02", line, s, "second or later '%s' in one block" % first)
            for name, rx in META:
                if re.search(rx, s, re.I):
                    rep.add("S09", line, s, "meta-announcement: " + name)
            if len(re.findall(r"\band\b", s, re.I)) >= 2:
                rep.add("S07", line, s, "two or more 'and'; consider a period")
            if handwave:
                for m in handwave.finditer(s):
                    if not CITED.search(s[:m.start()] + s[m.end():]):
                        rep.add("S25", line, s, "handwavy attribution; name the source or mark [UNVERIFIED]")
            for _ in UNRESOLVED.finditer(s):
                rep.add("S25", line, s, "unresolved marker; resolve or cut before delivery")
            for _ in BURIED_VERB.finditer(s):
                rep.add("S17", line, s, "buried verb; let the verb do the work")
            for _ in COUNTED_TRIAD.finditer(s):
                rep.add("S04", line, s, "counted triad; use the number of items the content has")
            st["questions"] += s.rstrip().endswith("?")
            st["relation"] += bool(RELATION.match(s))
            st["concession"] += bool(CONCESSION.match(s))
            st["passives"] += len(PASSIVE.findall(s))
        st["triads"] += len(TRIAD.findall(b["text"]))
        check_rhythm(rep, doc, b, starts, closers)


def check_rhythm(rep, doc, b, starts, closers):
    """S08 repeated openers, S09 paragraph closer, S12 hypophora, S03 sentence length."""
    for i, first in enumerate(starts):
        twin = i + 1 < len(starts) and first == starts[i + 1]
        spare = i + 2 < len(starts) and first == starts[i + 2]
        if len(first) > 1 and (twin or spare):
            rep.add("S08", doc.line(b, b["sent"][i][1]), b["sent"][i][0], "repeated sentence opener: " + first)
    if b["type"] == "para" and len(b["sent"]) >= 2 and starts_with(b["sent"][-1][0], closers):
        rep.add("S09", doc.line(b, b["sent"][-1][1]), b["sent"][-1][0], "paragraph-closing summary; delete it if the paragraph still makes its point")
    if sum(1 for s, _ in b["sent"] if s.rstrip().endswith("?")) >= 2:
        rep.add("S12", b["line"], b["text"], "questions answered inside the same paragraph")
    lens = [len(words(s)) for s, _ in b["sent"]]
    i = 0
    while i + LONG_RUN <= len(lens):
        mean = sum(lens[i:i + LONG_RUN]) / LONG_RUN
        if mean >= 5 and all(abs(x - mean) <= LONG_TOLERANCE * mean for x in lens[i:i + LONG_RUN]):
            rep.add("S03", doc.line(b, b["sent"][i][1]), b["sent"][i][0], "%d consecutive sentences of near-equal length" % LONG_RUN)
            i += LONG_RUN
        else:
            i += 1
    for s, off in b["sent"]:
        if len(words(s)) > VERY_LONG:
            rep.add("S03", doc.line(b, off), s, "sentence past %d words" % VERY_LONG)


def check_items(rep, group):
    """S10: a list whose items are sentence fragments or stubs."""
    firsts = [(FIRST_WORD.match(x["text"]).group(1).lower() if FIRST_WORD.match(x["text"]) else "") for x in group]
    preview = " / ".join(clip(x["text"], 40) for x in group[:3])
    if any(f in ITEM_STARTERS_STRONG for f in firsts) and not all(len(words(x["text"])) <= 3 for x in group):
        rep.add("S10", group[0]["line"], preview, "list whose items are sentence fragments; write it as prose")
    elif all(len(words(x["text"])) <= 8 for x in group) and sum(1 for x in group if ITEM_STARTERS_WEAK.match(x["text"])) >= 2:
        rep.add("S10", group[0]["line"], preview, "list of stubs; write it as a sentence")


def check_layout(rep, doc):
    """S10 lists and table cells, S11 uniform layout, S14 scenic opening."""
    items, bold, run, flagged = [], [], [], False
    for b in doc.blocks:
        if b["type"] == "item":
            items.append(b)
            bold = bold + [b] if BOLD_COLON.match(b["raw"]) else []
            run, flagged = [], False
            continue
        if len(items) >= 3:
            check_items(rep, items)
        if len(bold) >= 3:
            rep.add("S11", bold[0]["line"], bold[0]["raw"], "bold-header-colon-description bullets")
        items, bold = [], []
        if b["type"] == "table":
            for ln, cells in b["rows"]:
                for cell in cells:
                    c = clean(cell)
                    if len(words(c)) > CELL_WORDS or len(sentences(c)) >= 2:
                        rep.add("S10", ln, cell, "table cell holds prose; move it to the text")
            run, flagged = [], False
        elif b["type"] == "para" and len(words(b["text"])) >= 30:
            run.append(b)
            lens = [len(words(p["text"])) for p in run[-4:]]
            if len(run) >= 4 and not flagged and max(lens) / min(lens) <= 1.35:
                rep.add("S11", run[-4]["line"], run[-4]["text"], "four consecutive paragraphs of near-equal size")
                flagged = True
        else:
            run, flagged = [], False
    if len(items) >= 3:
        check_items(rep, items)
    if len(bold) >= 3:
        rep.add("S11", bold[0]["line"], bold[0]["raw"], "bold-header-colon-description bullets")
    first_para = next((b for b in doc.prose if b["type"] == "para"), None)
    if first_para and SCENIC.match(first_para["text"]):
        rep.add("S14", first_para["line"], first_para["text"], "scenic or summary opening; open with the specific detail or angle")


def check_lexicon(rep, doc, lex):
    """List checks: S20, S23, S02 review, V1, V2, S24."""
    L = lex.get("lists", {})
    for code, label, key in (("S20", "significance inflation; state the fact", "inflation_phrases"),
                             ("S23", "chat leakage", "chat_leakage"),
                             ("S23", "cutoff disclaimer", "cutoff_disclaimers"),
                             ("V1", "dead phrase", "cliche_phrases"),
                             ("S02", "dead transition (review)", "dead_transitions")):
        if not L.get(key):
            continue
        for b in doc.prose:
            for m in matcher(L[key]).finditer(b["text"]):
                rep.add(code, doc.line(b, m.start()), b["text"][max(0, m.start() - 20):m.end()], label)
    if L.get("buzzwords"):
        seen = {}
        for b in doc.prose:
            for m in matcher(L["buzzwords"], inflect=True).finditer(b["text"]):
                seen.setdefault(m.group(0).lower(), [0, doc.line(b, m.start())])[0] += 1
        for key, (n, ln) in sorted(seen.items()):
            rep.add("V1", ln, key, "listed word x%d; keep it only if it is the right word" % n)
    if L.get("ordinary_polysyllables_2026"):
        rx = matcher(L["ordinary_polysyllables_2026"], inflect=True)
        for b in doc.prose:
            found = sorted({m.group(0).lower() for m in rx.finditer(b["text"])})
            if len(found) >= 2:
                rep.add("V2", b["line"], ", ".join(found), "two words from the 2026 list in one block")
    titled = sorted(set(TITLED.findall(doc.body)))
    if titled:
        rep.add("S24", doc.head, ", ".join(titled), "titled names; confirm each is real (review)")


def build_profile(doc, st):
    """Quantitative profile. Rates are per 1,000 words of prose."""
    lens = [len(words(s)) for b in doc.prose for s, _ in b["sent"]]
    nsent, per_k = len(lens), (1000.0 / doc.nwords if doc.nwords else 0.0)
    mean = sum(lens) / nsent if nsent else 0.0
    sd = (sum((x - mean) ** 2 for x in lens) / nsent) ** 0.5 if nsent else 0.0
    rate = lambda n: round(n * per_k, 1)  # noqa: E731
    return {
        "words": doc.nwords, "sentences": nsent, "mean_words": round(mean, 1),
        "longest_words": max(lens) if lens else 0,
        "share_over_30": round(sum(1 for x in lens if x > 30) / nsent, 2) if nsent else 0.0,
        "cv": round(sd / mean, 2) if nsent > 1 and mean else 0.0,
        "semicolons_per_1k": rate(doc.body.count(";")),
        "relation_openers_per_1k": rate(st["relation"]),
        "punctuation_per_1k": rate(sum(doc.body.count(c) for c in ",;:") + doc.body.count("(") / 2),
        "long_word_share": round(len(LONG_WORD.findall(doc.body)) / doc.nwords, 2) if doc.nwords else 0.0,
        "nominalisations_per_1k": rate(sum(len(NOMINAL.findall(b["text"])) for b in doc.prose)),
        "ly_adverbs_per_1k": rate(len(LY_ADVERB.findall(doc.body))),
        "passives": st["passives"], "questions": st["questions"],
        "concessions_per_1k": rate(st["concession"]),
        "three_item_lists_per_1k": rate(st["triads"]),
        "contractions_per_1k": rate(len(CONTRACTION.findall(doc.body))),
    }


def check_profile(rep, doc, prof, st):
    """Document-level departures: M02, S03, S06, S17, S18. Rates without a baseline for this genre are profile only."""
    if st["passives"] >= PASSIVE_MIN:
        rep.add("M02", doc.head, "", "%d passive constructions; name the agent where it matters (review)" % st["passives"])
    if prof["sentences"] >= SHARE_MIN_SENTENCES and prof["share_over_30"] > SHARE_CEILING:
        rep.add("S03", doc.head, "", "share of sentences past 30 words is %.0f%%, above %.0f%%" % (
            100 * prof["share_over_30"], 100 * SHARE_CEILING))
    if doc.nwords >= 300:
        if prof["punctuation_per_1k"] < PUNCT_FLOOR:
            rep.add("S06", doc.head, "", "punctuation density %.0f per 1,000 words, below %d" % (prof["punctuation_per_1k"], PUNCT_FLOOR))
        if prof["semicolons_per_1k"] > SEMICOLON_CEILING:
            rep.add("S05", doc.head, "", "%d semicolons per 1,000 words, above %d; a period separates most clauses" % (prof["semicolons_per_1k"], SEMICOLON_CEILING))
        if prof["nominalisations_per_1k"] > NOMINAL_CEILING:
            rep.add("S17", doc.head, "", "%d nominalised words per 1,000, above %d" % (prof["nominalisations_per_1k"], NOMINAL_CEILING))
        if prof["long_word_share"] > LONGWORD_CEILING:
            rep.add("S18", doc.head, "", "%.0f%% of words have eight or more letters, above %.0f%%" % (100 * prof["long_word_share"], 100 * LONGWORD_CEILING))


def lint(text, lex):
    """Lint one document. Returns (Report, profile dict)."""
    rep, st = Report(), Counter()
    doc = Doc(text)
    check_dashes(rep, doc)
    check_patterns(rep, doc, lex)
    check_sentences(rep, doc, lex, st)
    check_layout(rep, doc)
    check_lexicon(rep, doc, lex)
    prof = build_profile(doc, st)
    check_profile(rep, doc, prof, st)
    rep.finish()
    return rep, prof


def selftest():
    """Each sample must raise its check; a miss fails the test."""
    cases = [
        ("S01", "It isn't a bug. This is a feature."),
        ("S02", "Batching raises throughput. Additionally, it lowers latency. Furthermore, it saves memory."),
        ("S03", " ".join("The quick brown fox jumps over the lazy dog again." for _ in range(6))),
        ("S04", "The framework has three key strengths today."),
        ("S05", "The model converges quickly — typically within 5000 steps — on most datasets."),
        ("S07", "We trained the model and cleaned the data and wrote the report."),
        ("S08", "The method uses a loss. The method also applies dropout. The method converges fast."),
        ("S09", "We trained on 50k pairs. Overall, this shows that the method works."),
        ("S10", "- Training a contrastive embedder\n- Because this improves recall\n- And enables retrieval"),
        ("S11", "- **Speed:** it is fast\n- **Accuracy:** it is accurate\n- **Ease:** it is easy"),
        ("S12", "What went wrong? The cache broke. Why did it break? It was full."),
        ("S14", "In today's fast-paced world, data is king."),
        ("S15", "The cache halved latency, highlighting the importance of caching."),
        ("S16", "The ledger serves as the system of record."),
        ("S17", "We conducted an evaluation of the process."),
        ("S20", "This marks a significant step forward for the lab."),
        ("S21", "The exhibitors ranged from ancient traditions to modern innovations."),
        ("S23", "I hope this helps! Let me know if you need anything else."),
        ("S25", "Prior work has shown that retrieval helps. [UNVERIFIED]"),
        ("V1", "This tapestry of insights will unlock new possibilities."),
        ("V2", "The framework has significant implications for governance considerations."),
        ("M02", "The tests were run by the team. The data was cleaned by the intern. The model was tuned by hand. The figures were drawn by a script. The text was checked by an editor. The draft was read by a lawyer."),
    ]
    bad = 0
    for code, sample in cases:
        rep, _ = lint(sample, load_lexicon())
        if rep.counts[code] < 1:
            bad += 1
            print("SELFTEST FAIL: %s not raised by %r" % (code, sample))
    print("SELFTEST: %s (%d cases)" % ("PASS" if not bad else "FAIL", len(cases)))
    return 1 if bad else 0


def load_lexicon():
    try:
        with open(LEXICON, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def main(argv):
    ap = argparse.ArgumentParser(description="Advisory linter for the StyleGenome tell register.")
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--fail-on", default="", help="check codes (comma-separated) that make the exit status 1")
    ap.add_argument("--selftest", action="store_true", help="run the built-in samples and exit")
    args = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    if args.selftest:
        return selftest()
    if not args.paths:
        ap.error("give at least one file, or --selftest")
    lex = load_lexicon()
    fail_codes = {c.strip().upper() for c in args.fail_on.split(",") if c.strip()}
    results, failed = [], False
    for path in args.paths:
        with open(path, encoding="utf-8", errors="replace") as f:
            rep, prof = lint(f.read(), lex)
        results.append({"file": path, "findings": rep.findings, "profile": prof})
        failed = failed or any(c.upper() in fail_codes for c in rep.counts)
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
        return 1 if failed else 0
    for r in results:
        print("FILE:", r["file"])
        for f in r["findings"]:
            print("  %-4s L%-4s %s  (%s)" % (f["code"], f["line"], f["excerpt"] or "-", f["detail"]))
        p = r["profile"]
        print("PROFILE: %d words | %d sentences | mean %.1f w | over 30 w %.0f%% | cv %.2f | longest %d w" % (
            p["words"], p["sentences"], p["mean_words"], 100 * p["share_over_30"], p["cv"], p["longest_words"]))
        print("         semicolons %.1f/1k | relation openers %.1f/1k | punctuation %.0f/1k | long words %.0f%% | nominalisations %.0f/1k | -ly %.1f/1k" % (
            p["semicolons_per_1k"], p["relation_openers_per_1k"], p["punctuation_per_1k"], 100 * p["long_word_share"],
            p["nominalisations_per_1k"], p["ly_adverbs_per_1k"]))
        print("         passives %d | questions %d | concessions %.1f/1k | contractions %.1f/1k | three-item lists %.1f/1k" % (
            p["passives"], p["questions"], p["concessions_per_1k"], p["contractions_per_1k"], p["three_item_lists_per_1k"]))
        print("RESULT: %d departures. Advisory: a finding is a departure to consider, not an error." % len(r["findings"]))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
