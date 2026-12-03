# Blueprint Schematic — Rule Set v1.0

A single, self-contained style system for schematic infographics ("plates") in the market-plumbing genre: dark-first, monospace, square-cornered, role-coloured system diagrams rendered as vector PDF.

This document governs plate design. Research reports also apply the [source-preservation and release rules](../../stylegenome/references/pipeline/research-release.md) to the assembled artifact. Each plate rule has a tag.

- `[O]` — observed: taken verbatim from the reference corpus behaviour.
- `[D]` — derived: a systematized decision that the corpus implies but does not fix; the default is stated and may be overridden by the brief.
- `[O+D]` — observed pattern, systematized into a rule with explicit defaults.

Rule tags exist so an executor knows which choices are fixed law and which are defaults it may argue with in the Context Sheet.

---

## 0. Operating procedure

Apply this sequence to every request. Do not skip steps; the later steps assume the earlier ones produced written decisions.

1. **Intake.** Fill the twelve-dimension Context Sheet (section 2) from the brief. Default every dimension the brief leaves silent, and record the default used.
2. **Route.** Run the archetype decision flow (section 3). Write down: archetype, canvas, theme, density, plate count, plate sequence.
3. **Plan the map.** Sketch the plate's zone budget (section 4.4) as numbers before drawing anything: header end, map start/end, legend start, footer y.
4. **Build.** Implement on the plate kit (section 20). Every colour a token, every type size a T-step, every line in the line grammar (sections 5–8). The kit raises on overflow; fix the content or the box, never shrink the type.
5. **Gate.** Run the QA gate (section 17): script checks on SVG and PDF, then the three-zoom visual check. Maximum three fix cycles. If it still fails, split the plate and preserve each observation and relationship across its detail pages (section 12.4).
6. **Assemble.** For multi-plate deliverables, follow the assembly rules (section 15).
7. **Deliver.** Name, size and hand off per section 15.5.

## 0.1 The singular scale

One scale governs every plate, every component, every measurement in this document:

- The **long side** of a plate is **6250 design units** (u). Canvas heights and widths are chosen from the named canvases in section 4.2, all of which have a long side of 6250 except banners, strips and report pages, which are scaled derivatives.
- The **PDF page places 256 u per inch**. A 6150×6250 u plate therefore prints at 1729.92 × 1758 points. Type sizes are specified as **cap heights in units**, not font-size points (section 7).
- Every offset, stroke, gap and radius-free corner in this document is in u. Nothing else exists: no mixed unit systems, no per-plate rescaling. To make a plate bigger or smaller, change the PDF's units-per-inch interpretation, never the unit math.

## 1. Non-negotiable laws

These hold in every plate, every theme, every archetype, every density. An executor may not violate them; a brief that demands violation is escalated back, not silently complied with.

1. **Monospace only, one family per plate, uppercase only.** All text is set in a single monospace family, uppercase, bold as the default weight. Lowercase appears only inside numbers, symbols and incidental notation (e.g. `T+1`, `o/n`, `eV`), never in words. `[O]`
2. **Square corners everywhere.** No border-radius on any element: boxes, badges, bands, panels. Circles exist only as footnote markers, the lockup ring, and the `i` badge. `[O]`
3. **No fills except meaning.** Boxes are outlined, not filled. The only fills are: role tints (section 5.4), panel fill equal to the background, and the small solid dots/circles of markers and badges. `[O]`
4. **No icons, no illustrations, no decorative art.** No pictograms, no clip-art, no watermark art in new plates. Arrows, ticks, chevrons, brackets, checks, crosses and the T-account are line drawing, not icons. `[O+D]`
5. **Line grammar is semantic.** Dotted = information/status/observation. Solid = money, documents, obligations, physical settlement. Dashed = limit, threshold, prohibition boundary. A line's colour is its role; a line's style is its content class (section 8). `[O]`
6. **Red is prohibition; green is permission.** Caution red marks exceptions, losses, outflows, cancellations (with strikethrough + X when cancelled). Green marks official/settled/allowed/inflow states. Never use red or green decoratively. `[O]`
7. **Hue is never the sole carrier.** Every colour-coded distinction also differs by text label, line style, position or annotation, so the plate survives greyscale and colour-vision-deficient readers. `[D]`
8. **Type floor.** Body text never falls below T5 (17 u cap); annotation/caption text never below T6 (14 u cap). Nothing renders below 12 u cap. `[D]`
9. **Stroke floor.** No stroke below 4 u; hairline rules may be 3 u. Nothing below 3 u. QA rejects strokes under 2 u outright. `[O+D]`
10. **Everything vector.** No raster images, no SVG filters (they rasterize), no gradients. Patterns and shapes only. Fonts embedded in the PDF. `[O+D]`
11. **One reading path, at most one START marker.** Every map plate declares its reading path (section 11) and carries at most one START HERE box. `[O]`
12. **Header and footer always.** Lockup top-left, title, subtitle, faint rule, top-right note, footer line with disclaimer and copyright at `H − 500`. No third-party brand marks; the lockup is the publisher's own neutral wordmark. `[O+D]`
13. **English only.** All plate text is English, uppercase. `[D]`
14. **Overflow is a build error, not a style change.** When text does not fit, shorten labels without changing meaning, enlarge the box, or split the plate. Never compress tracking below the stated floors, never drop below the type floor, never overlap elements. `[D]`
15. **AA text contrast on both themes.** Text sized for reading (body and larger) meets WCAG AA 4.5:1 against its immediate background; large display type and the dim annotation tones are exempt as large-scale/incidental, but the token tables in section 5 record every ratio so the choice is explicit. `[D]`

## 1.1 Precedence

When rules collide, higher wins:

1. Legibility (laws 8, 15)
2. Reading path (law 11, section 11)
3. Semantic colour (laws 5, 6, 7)
4. Density target (section 12)
5. Aesthetics

Example: a beautiful arrangement that blurs the reading path loses to a plainer one that keeps it.
## 2. Context intake

Before building anything, resolve twelve dimensions. Each lists its lawful values and its default. Record the sheet in the build folder as `context.md` so the plate and its decisions stay together.

### Dimension values and defaults

| # | Dimension | Values | Default |
|---|---|---|---|
| D1 | Framework family | Which of the 13 archetypes (section 3) the content demands; may name up to two for hybrid plates | Routed by the decision flow, not chosen by taste |
| D2 | Canvas / medium | PDF report for web publication (Substack-class), single plate PNG export, slide drop-in, print | PDF report, vector |
| D3 | Theme | `dark` (default), `light`, `twins` (both) | `dark`; `twins` when the brief must serve light-mode surfaces |
| D4 | Audience | Executive, practitioner, general reader | General reader with practitioner vocabulary in the legend |
| D5 | Density | `briefing`, `standard`, `reference` (section 12) | `standard` |
| D6 | Domain | Market plumbing, corporate finance, macro, systems/engineering, other | Inferred from content; affects vocabulary, never geometry |
| D7 | What flows | Money/documents (`solid` grammar), information/status (`dotted`), mixed | Mixed; declare per-connector in the map plan |
| D8 | Embedded chart type | None, bars, stacked band, line, T-account, table, ladder | None; charts are built from kit primitives, never imported |
| D9 | Actors × flows | Count of display actors and connectors | Derived from content; caps at the density ceiling |
| D10 | Reading direction / locale | Right-to-left map, left-to-right, top-down timeline; English locale | Map: right-to-left with START top-right; timeline: top-down |
| D11 | Delivery | Single PDF per plate, one merged report PDF, loose SVG/HTML | Merged report PDF when plate count > 1 |
| D12 | Tone | Neutral documentary (default), persuasive, teaching | Neutral documentary; persuasion lives in structure and verdict panels, not in colour bias |

### 2.1 Context Sheet template

```text
# CONTEXT SHEET — <slug>
D1 archetype:        <A1..A13> (hybrid: <A?> + <?>)   routed via: <one-line reason>
D2 medium:           <PDF report | plate | slide | print>
D3 theme:            <dark | light | twins>
D4 audience:         <executive | practitioner | general>
D5 density:          <briefing | standard | reference>
D6 domain:           <domain>            vocabulary: <3-5 terms the legend must define>
D7 what flows:       <money | information | mixed>   connectors: <n solid, m dotted, k dashed>
D8 charts:           <none | bars | band | line | t-account | table | ladder>
D9 actors x flows:   <n actors, m flows, j containers>
D10 reading path:    <rtl-map | ltr-map | topdown-timeline>   START: <yes | no>
D11 delivery:        <single | report(plates: n) | loose>
D12 tone:            <neutral | persuasive | teaching>
open defaults:       <list of dimensions defaulted and why>
```

### 2.2 Intake rules

- IF the brief names a platform requirement (e.g. light-mode website) → D3 = `twins`, build dark first, invert per section 5.6, QA both. `[D]`
- IF the brief supplies more content than one plate carries at the requested density → split into a plate sequence (section 3.4), never compress the type. `[D]`
- IF the audience is executive AND the content is a system → archetype A1 carries the summary; system detail goes to a following A2 plate. `[D]`
- IF domain vocabulary contains more than six terms a general reader will not know → archetype A10 (legend/glossary plate) joins the sequence. `[O+D]`
## 3. Archetype router

Thirteen archetypes cover the whole space of this genre. The executor routes to one (or a two-archetype hybrid) using the decision flow; it does not need a richer taxonomy, and it must not invent a fourteenth without folding it back into these.

### 3.1 The thirteen archetypes

| ID | Archetype | Answers | Typical canvas |
|---|---|---|---|
| A1 | Executive brief | "What is the one-picture summary?" | CANON, LANDSCAPE-B |
| A2 | Flow map | "Who holds what, and what moves between them?" | CANON, PORTRAIT-B, SQUARE |
| A3 | Process & loop | "What happens, in order, and what repeats?" | CANON, LANDSCAPE-B |
| A4 | Timeline & sequence | "What happens when, at what pace?" | PORTRAIT-A/B, TALL |
| A5 | Funnel & cascade | "Where does volume drop out stage by stage?" | PORTRAIT-B, CANON |
| A6 | Comparison matrix | "How do N options differ on M axes?" | LANDSCAPE-B, WIDE |
| A7 | Ranked ladder | "Who is biggest, in order?" | PORTRAIT-A, TALL |
| A8 | Structure tree | "What contains what; how is it organized?" | PORTRAIT-B, SQUARE |
| A9 | Positioning map | "Where does each actor sit on 1–2 axes?" | SQUARE, LANDSCAPE-B |
| A10 | Anatomy & legend | "What do these terms/symbols/parts mean?" | CANON, PORTRAIT-B |
| A11 | Trend & evidence | "What is the number doing over time; what proves it?" | LANDSCAPE-B, WIDE |
| A12 | Scenario & decision tree | "What happens under condition X; where do paths split?" | CANON, PORTRAIT-B |
| A13 | Proposal & change | "What is the before, the after, and the delta?" | CANON, LANDSCAPE-B |

### 3.2 Decision flow

Evaluate top to bottom; the first match wins. "Has an order" means the content's primary question is sequence or causality.

```text
ROUTE(content C):
  IF C is one headline claim with <=5 supporting figures        -> A1
  ELIF C's question is "before vs after / with vs without"      -> A13
  ELIF C's question is "what happens if / which branch"         -> A12
  ELIF C has a time axis as its spine (periods, T+ steps, dates)-> A4
  ELIF C is a ranking of peers by one measure                   -> A7
  ELIF C is "options x criteria" (>=2 x >=2)                    -> A6
  ELIF C is containment/hierarchy (who owns/contains whom)      -> A8
  ELIF C is position on shared axes (cheap/expensive, big/small)-> A9
  ELIF C is a pipeline with drop-out between stages             -> A5
  ELIF C is definitions, symbols, glossary, anatomy of a system -> A10
  ELIF C is a chart plus its evidence and method                -> A11
  ELIF C is a repeating cycle (steps that return to start)      -> A3 (loop variant)
  ELIF C is an ordered procedure (steps, no return)             -> A3 (walkthrough variant)
  ELSE                                                          -> A2
  IF the routed archetype's map would hold > density ceiling    -> split (3.4), route each half
  IF two archetypes tie (e.g. map + timeline)                   -> hybrid, spine = the one that
                                                                   answers the brief's question;
                                                                   the other becomes a band or row
```

### 3.3 Routing notes

- A2 is the catch-all: a system with actors and connectors and no stronger spine is a flow map. `[O+D]`
- A1 is a *plate*, not a slide: it still obeys every law, with briefing density and a verdict or net-change panel. `[D]`
- A12 scenario plates come in pairs or families: identical skeleton, identical positions, only states change (labels, line styles, check/cross marks, tint choices). Never re-layout between siblings. `[O]`
- A10 carries the legend duty for the sequence when terms need long definitions. `[O]`
- A13's delta must be measured in the plate (net-change labels, mirrored before/after halves), not asserted in prose. `[O+D]`

### 3.4 Plate sequences

- An overview plate opens the sequence; detail, scenario and legend plates follow. `[O]`
- Tall content splits into halves: header + upper map on plate 1, lower map + legend + footnotes on plate 2, both with full furniture. `[O]`
- Series plates carry no visible numbering in the title; sequence is expressed by title phrasing ("THE X SYSTEM", "X, IN DETAIL", "X UNDER STRESS"). `[O]`
- IF the report will be read as a document (D11 = report) → a title/cover plate may open it, and each subsequent plate repeats its lockup and footer so pages stand alone. `[D]`

### 3.5 Framework compression map

Any framework taxonomy the brief brings (SWOT, funnel, journey, pyramid, quadrant, roadmap, org chart, dashboard, decision tree, …) compresses into the thirteen. Route by *the question the framework answers*, not by its name:

| Framework family the brief may name | Routes to |
|---|---|
| KPI panel, stat summary, "state of X" | A1 |
| Flowchart, system map, plumbing diagram, network | A2 |
| Process, walkthrough, cycle, lifecycle, loop | A3 |
| Timeline, roadmap, gantt, journey, T+ ladder of events | A4 |
| Funnel, cascade, attrition, waterfall of volume | A5 |
| Comparison table, pros/cons, SWOT, feature matrix, Venn | A6 |
| Ranking, league table, top-N, pyramid of size | A7 |
| Org chart, taxonomy, composition, ownership tree | A8 |
| Quadrant, positioning, 2-axis scatter (categorical) | A9 |
| Glossary, legend, anatomy, exploded view, reference sheet | A10 |
| Line/bar chart with method notes, evidence plate | A11 |
| Decision tree, scenario pair, state machine, if/then map | A12 |
| Before/after, reform, proposal, migration, with/without | A13 |
## 4. Canvas system

### 4.1 Design units

All geometry is in design units (u). The PDF places **256 u per inch** (1 u ≈ 0.28125 pt ≈ 0.93 px at 96 dpi). A plate's SVG/HTML declares width/height in inches: `w / 256`, `h / 256`. Never mix unit systems.

### 4.2 Named canvases `[O+D]`

Long side fixed at 6250; aspect families around it.

| Name | W × H (u) | Use |
|---|---|---|
| CANON (canonical) | 6150 × 6250 | Default for system maps, walkthroughs, legends; near-square |
| SQUARE | 6250 × 6250 | Positioning maps, structure trees |
| PORTRAIT-A | 4420 × 6250 | Timelines, ladders |
| PORTRAIT-B | 5250 × 6250 | Flow maps with a vertical spine |
| LANDSCAPE-A | 6250 × 4420 | Wide comparisons |
| LANDSCAPE-B | 6250 × 5350 | Charts + evidence, process rows |
| WIDE | 6250 × 3850 | Band-heavy comparisons, trend plates |
| BANNER | 6250 × 3516 | Section headers in reports |
| STRIP | 6250 × 2380 | Single-row explainers, key takeaways |
| TALL | 4170 × 6250 | Narrow timelines, ladders |
| TALL+ | 4170 × 9440 | Never rendered whole: split into two TALL halves at build time |
| BANNER-S | 6000 × 1000 / 6048 × 1152 / 7560 × 1440 | Web banners; the only canvases allowed a grotesque sans display face `[O]` |
| PAGE-L / PAGE-A4 | 6120 × 7920 / 5953 × 8419 (at 256 u/in: 8.5×11 in / A4) | Text report pages between plates |

Selection rules:

- Default to CANON unless the archetype table names another canvas.
- IF D11 = report with mixed plates → page order may mix canvas sizes; each plate prints on its own page at its own size (section 15).
- IF the brief demands a pixel-exact platform size → scale the whole plate by changing u-per-inch at export; internal math is untouched.

### 4.3 Grid

- Outer margins: **150 u** left/right, top furniture starts at y = 135. `[O]`
- Column grid: **12 columns, 60 u gutters** inside the margins. The canonical four-zone layout uses equal columns at x = 150, 1562, 2975, 4387, 6000 (CANON). `[O+D]`
- Snap box edges and connector elbows to the grid or to half-columns; free-floating geometry is an anti-pattern (section 18).

### 4.4 Zone budget `[O]`

Measured on the canonical plate; scale proportionally for other canvases (fractions of H).

| Zone | y range (u) | Content |
|---|---|---|
| Header | 135 – 556 | Lockup (y 135), title (cap top 271), subtitle (441), faint rule (553–556), top-right note (428) + i badge (452) |
| Column headers | 654 – 709 | Zone titles cap 21–22 at 654; 4 u rule at 706–709 with end ticks and left entry chevron; captions below |
| Map | ≈ 820 – 3450 | The plate's working area; start boxes, actors, containers, connectors, bands |
| Legend | ≈ 3690 (0.59 H) – footer | Chart legend title + definition list, flow key, colour key, footnotes, explainer |
| Footer | H − 500 | Left: disclaimer; right: copyright. Cap T5, dim ink |

Rules:

- The map zone may breathe into the legend zone only when the legend is thin; the footer line never moves. `[D]`
- IF the map needs more than ≈ 0.62 H → move detail to a following plate; do not shrink the legend to nothing (a plate with overloaded symbols must keep its legend). `[D]`
- Row 2 bands (exceptions, reference tables, verdicts) sit inside the map zone and are introduced by band headers (section 9.11), not by new column headers. `[O]`

### 4.5 Background `[O]`

- Dark theme: base `bg` with a subtle mottle (±3 levels noise, baked as a pattern of 1 u rectangles at 2–4 neighbouring values, ~6–8% of area perturbed). Optional faint watermark art at ≤ 6% strength is a corpus habit but is **banned in new plates** (law 4); keep only the mottle.
- Light theme: flat `bg`, no mottle.
- The mottle is cosmetic texture, not information; QA contrast checks run against the flat `bg` value.
## 5. Theme tokens and inversion

### 5.1 Token model

Every colour in a plate is a named token; raw hex appears nowhere in plate code except inside the theme table. Tokens come in three families:

- **Ink family** — text and small marks: `ink1` (display/title), `ink2` (secondary title tone), `note`, `body`, `head` (column/band titles), `cap` (captions), `sub` (subtitle), `dfn` (definitions), `mute` (footer/legal), `brand` (lockup).
- **Surface family** — structure with no meaning: `bg`, `panel`, `rule` (working rules), `faint` (dividers), `box` (container outline), `inner` (nested container outline), `info` (note box outline), `badge`, `mark` (neutral connectors/ticks).
- **Role family** — meaning: seven accent roles plus their dark tints (`t_*`), used for outlines, connectors, labels and filled markers in that role (section 6).

### 5.2 Dark theme (default) `[O]`

```python
THEMES["dark"] = dict(
    bg="#151516", panel="#161718", ink1="#FFFFFF", ink2="#C0C3C6", note="#BBBEC2", body="#A2AAB3",
    head="#A2AAB3", cap="#585B60", sub="#7A8086", dfn="#7A8086", mute="#3F4348", mark="#414549",
    brand="#6A6F75", rule="#585B60", faint="#232324", box="#414549", inner="#36393B", info="#242424",
    badge="#868686",
    official="#37A26E", entry="#4ADF97", mint="#6BFFB7", infra="#FFDE59", caution="#FF5757", mech="#CB6CE6",
    primary="#5170FF", aux="#91D4FA",
    t_official="#1B5036", t_entry="#1B5036", t_infra="#594D20", t_caution="#571F1F", t_mech="#502B5B",
    t_primary="#2E3D89", t_aux="#3A5766")
```

Contrast against `bg` (WCAG): ink1 18.2, ink2 10.3, note 9.8, body/head 7.8, sub/dfn 4.6, cap 2.7 (incidental only), mute 1.8 (footer/legal only); roles: mint 14.4, infra 13.8, aux 11.3, entry 10.7, caution 5.9, mech 5.9, official 5.7, primary 4.4. Label text on `panel`: as on bg (panel differs by ~1 level). `[O+D]`

### 5.3 White theme `[O+D]`

The white theme is not a naive invert: it is the corpus's own twin, whose accents swap to AA-compliant variants.

```python
THEMES["light"] = dict(
    bg="#FDFDFD", panel="#FFFFFF", ink1="#000000", ink2="#BBBEC2", note="#585B60", body="#585B60",
    head="#35383B", cap="#A2AAB3", sub="#919598", dfn="#7A8086", mute="#B9BDC1", mark="#CDD4DD",
    brand="#A3AAB4", rule="#CDD4DD", faint="#F1F1F1", box="#CDD4DD", inner="#CDCDCD", info="#CDD4DD",
    badge="#CDD4DD",
    official="#177A4C", entry="#37A26E", mint="#4ADF97", infra="#7A6C00", caution="#D93025", mech="#9B30B9",
    primary="#2F4FD8", aux="#2F6F94",
    t_official="#B2D6C4", t_entry="#B2D6C4", t_infra="#D6CA9F", t_caution="#FEAAAA", t_mech="#E4B5F2",
    t_primary="#A7B7FE", t_aux="#CBE6F7")
```

Contrast against `bg`: ink1 20.6, head 11.6, note/body 6.7, dfn 3.9, sub 3.0, cap 2.3, ink2 1.8 (secondary title tone only, always paired with ink1), mute 1.9 (footer only); roles: primary 6.4, mech 5.9, aux 5.4, official 5.3, infra 5.2, caution 4.7, entry 3.1, mint 1.7 (large type and markers only). `[D]`

### 5.4 Tints `[O]`

Role tints are the dim fills/outlines that carry a role without shouting. Dark tints sit near S≈48%, L≈23% (deep, saturated-dim); light tints near L≈83% (pale). Tint usage: container/label outlines in a role, stacked band fills, T-account amount panels, verdict panel outlines. Bright role text sits on its tint where the pair passes 3:1 (dark: entry 5.5, infra 6.3, aux 4.8, caution 4.2 pass; official 2.9, mech 3.7, primary 2.4 are marker/large-type pairs), and on `panel`/`bg` everywhere else.

### 5.5 Accent set B (alt palette) `[O]`

On explicit request (D12 or brand constraint) only, the role hues may swap to the corpus's alternate set — same roles, same tints policy: `entry/mint #2DFF9E`, `aux #33FFC3`, `caution #FF5F5F`, `infra #FFFF64`, `primary #5475FF`, `mech #E377FF`. Never mix set A and set B in one plate or one report.

### 5.6 Inversion rules (dark → white) `[O]`

| Element | Dark | White twin | Transform |
|---|---|---|---|
| Background / panel | `#151516` / `#161718` | `#FDFDFD` / `#FFFFFF` | Near-white, not pure black→white |
| Display ink | `#FFFFFF` | `#000000` | Straight swap |
| Secondary title tone | `#C0C3C6` | `#BBBEC2` | Same tone, now *lighter* than body (reads dim on white) |
| Body/note | `#A2AAB3` / `#BBBEC2` | `#585B60` | Mid grey; roles collapse toward one body grey |
| Captions/definitions | `#585B60` / `#7A8086` | `#A2AAB3` / `#7A8086` | Invert the darkness ordering |
| Rules / containers | `#585B60` / `#414549` | `#CDD4DD` | Pale grey outline |
| Faint dividers | `#232324` | `#F1F1F1` | Keep the "barely there" gap |
| Role accents | bright hues | AA variants (§5.3) | Same hue family, darkened for 4.5:1 |
| Role tints | deep (L≈23%) | pale (L≈83%) | Same hue, L flip |
| START box | outline `t_entry`, text `entry` | outline `#B2D6C4`, text `#37A26E` | Follows role rules |
| Neutral connector | `#414549` | `#CDD4DD` | Surface family |

Inversion procedure: rebuild from tokens (never filter an SVG). Geometry, text, line styles and layout are byte-identical; only the token table changes. QA both themes when D3 = `twins`.

### 5.7 Accessibility notes `[D]`

- Greyscale test: print the plate greyscale; every distinction must survive via line style, label or position.
- Colour-vision test: red/green pairs always co-carry X/✓ marks or solid/dotted style; blue/purple pairs always co-carry labels.
- The corpus's accessibility clause ("graphics may appear in a different color for accessibility purposes only") is honoured by making set B the declared alternative palette.
## 9. Component library

Every component below exists as a kit method (section 20); dimensions are the tested defaults. Deviate only with cause recorded in the Context Sheet.

### 9.1 Header furniture `[O]`

| Element | Spec |
|---|---|
| Lockup | Ring mark Ø70 at (150, 135) + tracked wordmark at x 260 cap T4 `brand` + 4 u underline at y 204. Neutral name only; no third-party marks |
| Title | T1 cap top y 271, x 150, tracking −4; two-tone allowed (last words `ink2`) |
| Subtitle | cap 23, y 441, `sub`, normal weight, tracking +11 |
| Faint rule | y 553–556, from x 171 to W−150, `faint` |
| Top-right note | Two lines cap T4 `note`, right-anchored block ending at W−330, y 428 |
| i badge | Filled circle r46 at (W−185, 452), `badge` fill, `bg`-coloured "i" cap 48 |

### 9.2 Column header `[O]`

Title cap T4 centred at y 654; rule at y 706–709 across the zone; 10×20 u end ticks in `faint`; left entry chevron in `cap`; caption lines cap T6 `cap` below the rule (+19, pitch 25).

### 9.3 START box `[O]`

147×112 u, 4 u `t_entry` outline, "START HERE" two lines cap 21 pitch 36 in `entry`, at the plate's entry corner (default top-right). Exactly one per plate when D10 declares a START. Connects with `entry`-role elbow into the first actor.

### 9.4 Display actor `[O]`

Name cap T2 centred; up to two caption lines (T5 `body`, then T6 `dfn` normal). No box unless the actor is also a container; big free type is the actor's body.

### 9.5 Container `[O]`

Outline 5 u `box`; nested container 5 u `inner` dotted; role containers use the role's tint as outline. Title T3 in role hue (or `infra` for systems) with an optional footnote circle; sub-caption T6 `dfn` normal. Max nesting: 3 levels.

### 9.6 Flow-step label `[O]`

Borderless centred block: first line cap T5 in role hue (or `body`), following lines `body`, pitch 29. Used for VERB + timing pairs ("ISSUE / DAY 0").

### 9.7 Outlined label `[O]`

Single-line box, 90 u tall default (66 u for colour-key rows), 5 u role-tint outline, panel fill, text cap T4 (T6 in keys) centred in role hue, 30 u side padding. Build-time overflow guard raises.

### 9.8 Info note `[O]`

Bordered note, 4 u `info` outline (role tint when loaded), i badge on the top border, T6 lines pitch 1.75 cap, 30 u padding. Overflow guard raises.

### 9.9 Tag row + bracket `[O]`

`[ TAG ] [ TAG ] WORD` in cap 20: bracket pairs in `mark`, tag words in role hue; a thin stepped bracket (120 u wide, 40–50 u drop) connects it to its parent object above.

### 9.10 Footnote marker `[O]`

Filled circle Ø19 in the role hue, number in `bg`, placed right of the term it annotates; definitions sit in the legend zone, numbered identically, in two mirrored columns when more than three.

### 9.11 Band header `[O]`

Section title (cap T4, role hue or `head`) sitting on a rule that runs from the zone edge to 30 u of the text on both sides. Used to open row-2 sections and numbered walkthrough bands ("[1] CAPTURE").

### 9.12 Time rail `[O]`

Dotted vertical spine with 12 u square ticks per event; labels (T5 `body`) right of the spine; arrowhead at the far end. Numbered bands hang to its right, each a band header + T6 caption at fixed pitch (225 u on CANON).

### 9.13 Table `[O]`

Underlined header row (T6 `head`), faint row rules, T6 cells `body` (role per row optional), 22 u cell padding. Overflow guard per cell.

### 9.14 T-account `[O]`

Container with centre divider (solid, 30 u inset), underlined left/right titles (T4 `head`), rows of tinted amount panels (T6, role hue on its own tint), +/− signs signed correctly (assets positive when they rise).

### 9.15 Bars and stacked bands `[O+D]`

- Stacked band: one horizontal strip, segments proportional to share, each a role tint fill with T5 role-hued label inside ("B2B 50%"). Minimum segment width: 240 u; below that, label outside with a leader line.
- Simple bars: outlined, not filled; value labels at the bar end in role hue.
- No axes decoration: a baseline rule and T6 captions only; no ticks, no gridlines, no chart junk.

### 9.16 Formula / fraction `[O]`

Formula as a diagram: terms in role hues inside the equation, result in `caution`/`mint`; typeset fractions with a real rule (numerator / denominator stacked 80 u apart around a 4 u ink line). Hero numbers cap 90 in role hue.

### 9.17 Verdict panels `[O]`

Mirrored pair (WITHOUT vs WITH, BEFORE vs AFTER): dashed-`caution` outline for the bad state, solid-`official` for the good state; headline cap T4, hero number cap 90, two caption lines T6. Verdict text uses keyword colouring.

### 9.18 Checklist `[O]`

Items led by a 22 u check glyph (3 u stroke) in `official`; text T5 `body`; pitch 44.

### 9.19 Strike / cancel `[O]`

Small X (16 u, 3 u) + T5 label in `caution` + 3 u strikethrough through the label. Used for cancelled instruments, removed parties, prohibited paths.

### 9.20 Legend instruments `[O]`

- Legend title: ringed dot + "CHART LEGEND" cap T4 at the legend zone start.
- Definition term: bold cap 20 with coloured keywords; definition lines T6 `dfn` normal, pitch 25.
- Flow key: sample lines (dotted neutral with arrow; solid role with T-caps; dashed) + T6 captions.
- Colour key: grid of outlined labels (340×66) one per role, cap T6.
- Explainer band: bordered box with a quoted term, a typeset fraction, and mirrored verdict panels — the worked-example furniture.

### 9.21 Footer `[O]`

Left: "DISCLAIMER: … ILLUSTRATIVE ONLY." Right: "(C) YYYY <PUBLISHER>. ALL RIGHTS RESERVED." Both T5 `mute` at y = H − 500.

## 10. Plate furniture order `[O+D]`

Header (9.1) → column headers (9.2) → map (components per archetype) → legend zone (9.20 + 9.10 definitions) → footer (9.21). A plate may omit the legend only when it uses no overloaded symbols and no undefined terms (rare; D4 = practitioner and ≤ 2 roles). Every plate keeps header and footer.

## 11. Reading path `[O]`

| Archetype | Path | START |
|---|---|---|
| Flow map (A2, A12, A13, A1) | START top-right → right-to-left (money walks leftward through the system); rows read top-down | Yes, top-right |
| Left-to-right exceptions | Pipeline metaphors with natural LTR order (funnel A5, process rows A3 landscape) | Optional, top-left |
| Timeline (A4) | Top-down along the rail; bands right of the rail | No box; rail arrow is the entry |
| Ladder (A7) | Top = highest rank; downward = descending | No |
| Table/matrix (A6) | Left-to-right rows, top header | No |
| Tree (A8) | Root top or left; depth outward | No |

Rules:

- The chevron on column-header rules points at the entry side; connectors repeat the direction unambiguously (arrow or T-cap at every end). `[O]`
- Exactly one START per plate; a sequence may mark START on its first plate only. `[O]`
- Reading path is declared in the Context Sheet and stated in the legend flow key. `[D]`

## 12. Density model `[D]`

| Grade | Map elements (actors+labels+notes) | Connectors | Whitespace floor in map | Typical use |
|---|---|---|---|---|
| Briefing | ≤ 8 | ≤ 6 | 40% | A1, STRIP, banners |
| Standard | 9 – 24 | 7 – 18 | 28% | CANON default |
| Reference | 25 – 40 | 19 – 30 | 20% | A10, A6, scenario families |

Rules:

- Above the Reference ceiling → split (3.4). Count before building; the count is per map zone, legend excluded.
- Fill ratio check after build: ink coverage (non-bg pixels) in the map zone should land within ±8 points of the grade target; grossly under-filled Reference plates are re-graded, not padded.
- Overflow policy (law 14): first reflow labels, then split the plate and re-grade density. Carry every period, actor, edge and caveat across the split. Never shrink type below the floors.
## 13. Archetype playbooks

Each playbook: spine, mandatory furniture, role defaults, density, pitfalls. Components per section 9.

### A1 Executive brief `[D]`
Spine: headline claim as title; 3–5 hero figures (T2/cap 90) in role hues; one verdict panel pair. Canvas LANDSCAPE-B or CANON. Density briefing. Pitfall: smuggling a full system map in; route it to A2 and keep the brief.

### A2 Flow map `[O]`
Spine: actors (display type) at column anchors; containers for systems; connectors in role tints (solid = money/doc) with labels for rates/fees; START top-right, right-to-left. Mandatory: flow key in legend, role colour key, footnotes for abbreviations. Density standard. Pitfall: diagonal lines, unlabeled money legs, more than 3 nesting levels.

### A3 Process & loop `[O+D]`
Spine: numbered bands (band headers "[n] VERB") on a time rail (linear) or a dotted return path (loop); each band: step verb T5 + object label + T6 caption. Loop variant closes with a dotted return connector labelled "REPEAT/ROLL". Density standard. Pitfall: hiding the loop closure; unnumbered steps.

### A4 Timeline `[O]`
Spine: vertical dotted rail, square ticks, T5 event labels right, dated bands right of the rail; TALL/PORTRAIT-A. Top-down order; eras separated by faint rules. Pitfall: horizontal rails on tall canvases; mixing event granularity without band separation.

### A5 Funnel `[O+D]`
Spine: stacked stages top-to-bottom (LTR rows on WIDE), each an outlined box with stage name + volume (T4/T2 numbers); drop-out between stages shown as `caution` dotted side-exits with delta labels. Widths may taper visually only as data, never decoratively. Pitfall: inventing intermediate numbers; centring text outside boxes.

### A6 Comparison matrix `[O]`
Spine: table component; header row T6 `head` underlined; one column per criterion, one row per option; role hue per option row; winner cells in `official`/role hue, loser cells struck in `caution`. LANDSCAPE-B/WIDE. Density reference allowed. Pitfall: more than ~6 criteria (split), colour-only winners.

### A7 Ranked ladder `[O+D]`
Spine: ordered rows top-down, each with rank number (T2 `ink1`), name (T4), measure (T2/T4 role hue), and a colour-banded bar whose length encodes the measure; hue by category, not by rank. TALL/PORTRAIT-A. Pitfall: encoding rank in hue; unlabeled bars.

### A8 Structure tree `[O+D]`
Spine: containment boxes (5 u outlines, nested dotted) radiating from the root at top/left; connectors dotted neutral with chevrons; leaf labels T4/T5. SQUARE/PORTRAIT-B. Max depth 3. Pitfall: deep trees (split per branch), mixing ownership lines with flow lines.

### A9 Positioning map `[O+D]`
Spine: two orthogonal faint axes with T6 axis captions and T-caps at the ends; actors as outlined labels (role hues) placed by value; quadrant captions T6 `dfn` in corners. SQUARE. Pitfall: numbered/continuous axes with decorated ticks (allowed: minimal T6 values), more than ~14 labels (cluster or split).

### A10 Anatomy & legend `[O]`
Spine: glossary definition list (legend terms with coloured keywords), symbol/flow key, colour key grid, footnotes in two mirrored columns, one worked explainer band with typeset fraction and verdict pair. CANON/PORTRAIT-B. Density reference. Pitfall: burying it as an afterthought with no zone budget; definitions longer than two lines each.

### A11 Trend & evidence `[O+D]`
Spine: single built-from-primitives chart (bars/band/line) on a baseline rule; value labels at key points (T6); method notes as info box; evidence rows (source figures) as a table below. LANDSCAPE-B/WIDE. Pitfall: gridlines, dual axes, rasterized charts, trend lines not in `ink1`/role hue with labels.

### A12 Scenario & decision tree `[O]`
Spine: branch points as labels on dotted lines ("IF … THEN"); paths as role connectors; failure paths `caution` with strike/cancel; scenario siblings share the identical skeleton and change only states. CANON/PORTRAIT-B. Pitfall: re-layouting siblings; asserting outcomes without the check glyph / X marks.

### A13 Proposal & change `[O]`
Spine: mirrored before/after halves (dashed `caution` boundary between; solid `official` after-state), net-change labels (`−$1.2M` / `+$1.2M`) on each changed account, delta summary as verdict pair. CANON/LANDSCAPE-B. Pitfall: unbalanced halves, missing net-change labels, persuasion by colour alone.

## 14. IF/CASE rulebook

The executor resolves these conditions at build time. Grouped by dimension; "→" binds the action.

### 14.1 Content & flows (D7, D9)

- IF a connector moves money/documents → solid, role tint, arrow at destination; IF it moves information/status → dotted `mark`/`head`, arrow at the informed end; IF it marks a limit/threshold → dashed `caution`, T-caps both ends. `[O]`
- IF both money and status travel between the same pair → two parallel connectors ≥ 40 u apart, one of each class, never one merged line. `[D]`
- IF a flow reverses (return, clawback) → same geometry reversed with arrow at the new destination + T6 label ("REVERSAL", "RETURN FLOW"); never a double-headed arrow. `[D]`
- IF an instrument is cancelled/failed → strike component (X + strikethrough) in `caution` on its label, and its connector terminates in an X, not an arrow. `[O]`
- IF a party is outside the system boundary → place outside the faint outer rule, connect with dotted neutral. `[O+D]`
- IF the map has > 3 nesting levels → flatten: promote level-4 contents to a band below the container. `[D]`

### 14.2 Theme & medium (D2, D3)

- IF medium = PDF for web (Substack-class) → dark default; embed fonts; footer disclaimer mandatory. `[D]`
- IF the platform renders light mode → build twins from tokens; QA both; deliver light twin suffixed `-light`. `[O+D]`
- IF medium = slide drop-in → STRIP/WIDE canvas, briefing/standard density, title cap may stay T1 only if the slide crops ≥ 12% margins; else T2-title variant. `[D]`
- IF medium = print (paper) → mottle off, ink coverage ≤ 30%, Page-L/A4 report pages interleaved for prose. `[D]`

### 14.3 Audience & density (D4, D5)

- IF audience = executive → A1 summary plate first; briefing density; verdict pair mandatory; vocabulary moved to a following A10. `[D]`
- IF audience = practitioner → standard density; legend may shrink to flow key + colour key; footnotes optional. `[D]`
- IF audience = general → definitions for every abbreviation; A10 in sequence; density standard or below. `[D]`
- IF content exceeds reference ceiling → split into sequence; the split point is a complete subsystem boundary, never mid-flow. `[D]`

### 14.4 Domain & vocabulary (D6)

- IF domain = market plumbing → roles default: official = settlement/central bank objects, infra = utilities/rails, primary = the instrument under discussion. `[O+D]`
- IF domain = corporate finance → official = settled/approved states, mech = restructuring vehicles, primary = the security/document. `[D]`
- IF domain = systems/engineering → official = committed states, infra = platform services, caution = error paths. `[D]`
- Vocabulary itself never changes geometry: a payment system and a data pipeline use identical components. `[D]`

### 14.5 Reading path & locale (D10)

- IF the content's native reading is LTR (Western pipeline) AND no map convention is requested → A5/A3 may use LTR with START top-left. `[D]`
- ELSE maps are right-to-left with START top-right (the corpus convention). `[O]`
- IF locale script is not Latin → the plate text stays English (law 13); the brief may add a translated companion plate, same geometry, translated text. `[D]`

### 14.6 Delivery (D11)

- IF delivery = report → overview plate first; each plate standalone with full furniture; mixed page sizes allowed; merge order: cover (optional) → overview → detail → scenario → legend/reference. `[O+D]`
- IF delivery = single plate → one PDF + one SVG + one HTML; QA both themes only if twins. `[D]`
- IF delivery = loose SVG/HTML → attach the pinned font note (the stack) in the handoff; the HTML carries `@page` and background rules. `[D]`

### 14.7 Common combos `[O+D]`

- Overview + walkthrough: A1 then A3 on the same actors, same role assignments.
- Map + scenario pair: A2 then two A12 siblings with identical skeletons.
- Ladder + evidence: A7 then A11 with the source table.
- Change proposal: A13 alone, or A2 (before) → A13 → A2 (after) when the delta needs the full map twice.

### 14.8 Conflict resolution

- IF two rules disagree → precedence order (section 1.1) decides.
- IF the brief disagrees with an `[O]` rule → comply with the brief, record the exception in the Context Sheet, and tag the plate as non-canonical in the handoff note.
- IF the brief disagrees with a law (section 1) → escalate back; do not build.
## 15. Report assembly `[O+D]`

For D11 = report (the Substack-class PDF deliverable):

1. **Plate order**: optional cover/banner (BANNER-S) → overview (A1 or A2) → detail plates → scenario siblings → legend/reference (A10) if not already placed. Overview first is a law of sequence readability, not a suggestion.
2. **Mixed page sizes** are allowed: each plate prints on its own PDF page at its own size (a 6150×6250 u plate page ≈ 24×24.4 in at 256 u/in; readers zoom). If the platform demands uniform pages, re-export every plate scaled to one canvas via u-per-inch, never by re-composing.
3. **Standalone furniture**: every plate repeats lockup, title, footer. Footnote numbering restarts per plate.
4. **Prose interleave** (optional): PAGE-L/A4 text pages between plates, set in the same mono family, T5 body, ink1 headers; text pages obey the same margins and footer rules.
5. **Naming and metadata**: `<slug>-<seq>-<archetype>[-light].{svg,html,pdf}` (e.g. `repo-map-01-flow.pdf`); PDF title metadata = plate title; report file = `<slug>-report.pdf`. No source-identifying strings anywhere in metadata.

## 16. Toolchain `[O+D]`

Verified, zero-cost, everything vector:

- **Render**: headless Chrome (`--headless=new --disable-gpu --no-pdf-header-footer --user-data-dir=<tmp> --print-to-pdf=… file:///…`); Edge fallback needs the legacy flag set (`--headless --disable-gpu --no-first-run`). Output: PDF 1.4 (Skia), exact hex preserved, fonts embedded as CIDFontType2 subsets, custom page sizes honoured, SVG blur filters rasterized at 300 ppi (hence banned), `<pattern>` stays vector.
- **HTML wrapper**: `@page { size: Win Hin; margin: 0 }`, `html,body{margin:0;background:<bg>}`, `*{print-color-adjust:exact}`, SVG sized in **inches**. The kit emits this.
- **QA inspection** uses Poppler (`pdfinfo`, `pdfimages -list`, `pdftotext`, `pdftoppm`) with pypdf, or PyMuPDF for dimensions, fonts, images, text and the three zoom renders.
- **Fonts**: the kit measures cap/advance ratios per family; type is placed by cap height so plates match across families.
- Constraints: run interpreters with `-I` over generated output; keep scripts out of output directories.

## 17. QA gate `[O+D]`

### 17.1 Script checks (the kit ships `qa_plate.py`)

- `python -I qa_plate.py svg plate.svg dark|light` → every fill/stroke is an on-token colour; no stroke < 2 u; exactly one font stack.
- `python -I qa_plate.py pdf plate.pdf out_dir` checks for readable pages, zero raster images, extractable text and embedded fonts. It writes three rasters (36 / 62 / 150 dpi, the last a header crop). Compare page dimensions and reading order with the brief in the visual review.
- Both print `RESULT: PASS|FAIL`; FAIL blocks delivery.

### 17.2 Visual checks (three zoom levels)

1. **Overview (36 dpi)**: reading path obvious in one second; zones breathe; nothing collides; one START.
2. **Read (62 dpi)**: every label legible at arm's length; connector classes distinguishable; roles consistent.
3. **Detail (150 dpi)**: strokes crisp; text on its cap positions; tints and brights correct; no sub-pixel gaps at elbows.

### Phone acceptance check

Apply the phone-readability gate in the skill entry point to every delivered PDF or Markdown report. The three zoom checks above also apply to individual plates. When a full-size overview requires zoom, include portrait detail pages that carry all its information at phone width.

### 17.3 Fix policy

Max three fix cycles. Cycle = find → fix → re-render → re-QA. After three failing cycles: split the plate and repeat its data, relationship and render checks. Keep the report in draft while a required check remains open. PASS in both themes when D3 = `twins`.

## 18. Anti-patterns `[O+D]`

1. Border-radius, gradients, drop shadows, blur filters.
2. Icons, illustrations, watermark art, decorative colour, rainbow accents.
3. Mixed font families; sans outside banners; lowercase words; italic.
4. Solid lines for status; dotted lines for money; colour alone carrying meaning.
5. Double-headed arrows; diagonal connectors; curves in maps; unlabeled role lines.
6. Filled boxes; filled text backgrounds; fills without role meaning.
7. More than one START; no reading path; chevron pointing against the flow.
8. Type below the floors; tracking below floors to fit; overlapping elements; text over connectors without a gap.
9. Rescaling a plate by editing unit math; per-plate style drift inside a report (roles, type steps, furniture).
10. Legend describing symbols the plate does not use; symbols the legend does not describe.
11. Verdict by colour alone (red column vs green column without labels/marks).
12. Raster images anywhere; screenshots pasted as evidence (rebuild as table/bars instead).
13. Asserting a delta without net-change labels; hero numbers without units.
14. Third-party logos or brand marks; source-identifying strings in metadata.
15. Inventing a fourteenth archetype or a second scale instead of routing/extending this one.

## 19. Brief template `[D]`

Paste into the request; every blank may be defaulted by the executor (recorded in the Context Sheet).

```text
BRIEF — <slug>
story in one sentence: ...
audience:              executive | practitioner | general
medium & platform:     ...                theme: dark | light | twins
density:               briefing | standard | reference
archetype hint:        A? (optional; router may override)
actors:                ...
flows (what moves):    ...
terms to define:       ...
evidence/figures:      ...
verdict or delta:      ...
delivery:              single | report (plates: ...)
deadline/notes:        ...
```

## 20. Starter kit `[O+D]`

The executable form of this rule set lives beside this document:

- `scripts/plate_kit.py` — tokens, fonts, `Plate` (all section-9 components with build-time overflow guards), `to_pdf` (Chrome→Edge). Standard library only.
- `scripts/specimen.py` — the worked CANON reference plate ("order-to-cash") in both themes; the visual ground truth for every rule above.
- `scripts/qa_plate.py` — the section-17 script checks.

Usage:

```sh
python -I specimen.py <out_dir>            # builds specimen-{dark,light}.{svg,html,pdf}
python -I qa_plate.py svg  specimen-dark.svg dark
python -I qa_plate.py pdf   specimen-dark.pdf qa-dark
```

A minimal plate:

```python
from plate_kit import Plate, to_pdf
p = Plate(6150, 6250, "dark")               # theme tokens load; font pinned
p.lockup(150, 135, "ACME.RESEARCH")
p.run(150, 271, [("THE SYSTEM ", "ink1"), ("VISUALIZED", "ink2")], 117, track=-4)
lx, rx, cy = p.start(5593, 870)             # exactly one START
p.path([(rx, cy), (6000, cy)], role="entry", tcap="end")
p.label(4900, 1300, 450, 90, "PAYMENT FILE", "official")
p.footer("DISCLAIMER: ILLUSTRATIVE ONLY.", "(C) 2026 ACME. ALL RIGHTS RESERVED.")
html = p.write("my-plate", "The system visualized")
to_pdf(html, "my-plate.pdf")
```

Guards: `label`, `table`, and `info` raise on overflow — treat any raise as a content problem (section 12.4), not a layout problem.
## Appendix A — Canonical measurements `[O]`

Pixel-measured on the canonical dark plate (CANON 6150×6250); the white twin confirmed the inversion table. Values already encoded in the kit defaults; recorded here as ground truth.

| Feature | Measured value |
|---|---|
| Title | cap 117 u; advance ≈ 94.5 u/char; secondary tone `#C0C3C6`; cap top y 271 |
| Subtitle | `#7A8086`, cap ≈ 23 u, wide tracking |
| Faint header rule | y 553–556, `#232324` |
| Lockup | ring Ø ≈ 70 u at (146–224, 135–214); wordmark `#6A6F75` cap ≈ 22 u; 4 u underline |
| Column header | `#A2AAB3` cap 21–22 at y 654; rule `#585B60` 4 u at y 706–709; end ticks 10×20; left chevron |
| Header captions | cap 14, `#585B60`, below the rule |
| Body | `#A2AAB3`, cap ≈ 21, pitch 40 |
| Small text | cap 14, pitch 24.5 |
| Container border | 5 u `#414549`; nested dotted `#36393B` |
| Info/note border | `#242424`–`#303030`, 4 u |
| Role tints (dark) | official `#1B5036`, infra `#594D20`, primary `#2E3D89`, aux `#3A5766`, mech `#502B5B`, caution `#571F1F` |
| White twin | bg `#FDFDFD`, panels `#FFFFFF`, rules/containers `#CDD4DD`, faint `#F1F1F1`, START outline `#B2D6C4` / text `#37A26E`, badge `#CDD4DD` |
| Background texture | dark mottle ±3 levels on ~6–8% of area; light flat |
| Canvas regime | long side capped at 6250 u across the corpus's mature period; covers cream `#ECEBE3` (not part of plates); banners alone use a grotesque sans |

## Appendix B — Contrast register `[D]`

Computed (WCAG 2.x) so the theme choices are explicit. Against dark bg `#151516`: ink1 18.2, ink2 10.3, note 9.8, body/head 7.8, sub/dfn 4.6, cap 2.7, mute 1.8, brand 3.6; official 5.7, entry 10.7, mint 14.4, infra 13.8, caution 5.9, mech 5.9, primary 4.4, aux 11.3. Against white bg `#FDFDFD`: ink1 20.6, head 11.6, note/body 6.7, dfn 3.9, sub 3.0, cap 2.3, ink2 1.8, mute 1.9; official 5.3, entry 3.1, mint 1.7, infra 5.2, caution 4.7, mech 5.9, primary 6.4, aux 5.4. Policy: reading text ≥ 4.5 (AA); display/marker pairs ≥ 3:1; dim tones (cap, mute, ink2-on-light) are incidental/large-only by construction.

## Appendix C — Glossary

| Term | Meaning |
|---|---|
| u (design unit) | The only length unit; 256 u = 1 inch on the PDF page |
| Plate | One infographic: one SVG/HTML pair and its vector PDF |
| CANON | The default 6150×6250 u canvas |
| Zone | Header / column headers / map / legend / footer bands of a plate |
| Role | A semantic colour assignment (official, entry, infra, caution, mech, primary, aux) |
| Tint (`t_*`) | The dim/pale variant of a role used for outlines, connectors and fills |
| Token | A named colour in the theme table; the only legal colour source |
| T-step | One of the six legal type sizes (cap heights 117/62/24/21/17/14 u) |
| Line grammar | The style⇄meaning mapping: solid = money/docs, dotted = info/status, dashed = limits |
| T-cap | Perpendicular end bar marking a boundary/terminus on a connector |
| Chevron | Open V arrowhead marking flow direction |
| START box | The single 147×112 entry marker of a map plate |
| Display actor | A big-type named party (T2) on the map |
| Band header | Title sitting on a rule that opens a section or numbered step |
| Time rail | Dotted vertical spine with square ticks and event labels |
| Tag row | `[ TAG ] [ TAG ] WORD` annotation under a bracket |
| Verdict panel | Mirrored before/after outcome boxes with hero numbers |
| Twins | The dark plate and its white rebuild from the same geometry |
| Context Sheet | The filled twelve-dimension intake record for a plate/report |
| QA gate | The script + three-zoom checks a plate must pass before delivery |

*End of the rule set. The scripts are the executable half of the same system; when this document and a script disagree, the script's behaviour (and this document's issue tracker) wins — fix whichever is wrong.*
