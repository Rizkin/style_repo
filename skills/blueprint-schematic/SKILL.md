---
name: blueprint-schematic
description: Build schematic infographics (plates) and multi-plate PDF reports in the Blueprint Schematic style - dark-first, monospace, single 6250-unit scale, role-coloured market/system diagrams. Route an intake brief to one of 13 archetypes, build SVG/HTML, print vector PDF, and pass the QA gate. Use when the user asks for a plate, infographic, flow map, explainer diagram, or PDF report in this style.
---

# Blueprint Schematic

One rule set governs every plate. One scale governs every measurement: the long side of a plate is 6250 design units and the PDF page places 256 units per inch. All rules live in the single reference below; the scripts are the executable form of the same rules.

Select the route from the user's requested output. Open the listed references for that route.

| User wants | Open | Return |
| --- | --- | --- |
| Produce a plate or a multi-plate PDF report | [Rule set](references/blueprint-rules-v1.0.md) sections 0 to 3 and 13, plus [plate kit](scripts/plate_kit.py) | SVG + HTML + vector PDF per plate, QA PASS |
| Decide the archetype, layout or density for a brief | [Rule set](references/blueprint-rules-v1.0.md) sections 2, 3, 12 and 14 | A filled Context Sheet and the routed archetype |
| Restyle an existing graphic into this system | [Rule set](references/blueprint-rules-v1.0.md) sections 4 to 11 | A rebuilt plate that passes the QA gate |
| Verify or debug a built plate | [Rule set](references/blueprint-rules-v1.0.md) sections 16 and 17, plus [QA script](scripts/qa_plate.py) | QA verdict, fix list, re-render |
| See the system applied end to end | [Specimen](scripts/specimen.py) | The worked reference plate in both themes |

## Phone readability for PDF and Markdown

Every PDF and Markdown deliverable must be readable on a phone in portrait orientation. Before delivery, preview the final file at a viewport width of 360 CSS pixels. Use fit-to-width for PDF and the intended Markdown renderer at its default text size. Read the densest page or section, including chart labels, units, captions, footnotes and source links. The reader must be able to follow the argument and read those details without pinch-zooming, rotating the device or scrolling sideways.

- **PDF:** Use a narrow, single-column page for prose. Size text for its apparent size on the phone, regardless of the PDF's nominal point size. Split wide tables and dense plates across portrait pages, repeat the relevant headings and units, and preserve the reading order. A zoomable overview may accompany phone-readable detail pages in the same PDF.
- **Markdown:** Use short paragraphs, descriptive headings and meaningful link text. Replace wide tables with stacked records or smaller tables. Wrap long code or examples where syntax permits. Give each wide diagram a readable text equivalent beside it.

If the preview fails, reflow or split the content and repeat the check. Phone readability takes precedence over preferred canvas size and density.

## Operating procedure

1. **Intake.** Fill the twelve-dimension Context Sheet (rule set section 2) from the brief; default anything the brief leaves silent.
2. **Route.** Run the archetype decision flow (section 3) and pick the canvas, theme and density. Dark is the default theme; invert with the inversion rules only on request or medium requirement.
3. **Build.** Write a build script on `plate_kit.py` (section 20 documents the API). Keep every colour a theme token, every type size a T-step, every line in the line grammar. The build-time guards raise on text overflow; fix content, never shrink type.
4. **Gate.** Run `qa_plate.py` on the SVG and the PDF, then the three-zoom visual check (section 17). Maximum three fix cycles; if it still fails, enlarge or split the plate and carry every series, actor, condition and relationship into the portrait details. For research reports, record the analytical and rendering checks in the [research release record](../stylegenome/references/pipeline/research-release.md).
5. **Assemble.** For reports, follow the assembly rules (section 15): overview plate first, detail and scenario plates after, twins only when asked.

## Non-negotiables

Monospace uppercase type only, one font per plate. Square corners, no fills except role tints and panels. No icons, no illustrations, no decorative colour. Dotted lines carry information and status; solid lines carry money, documents and obligations. Red is prohibition, loss and cancellation; green is allowed, settled and inflow. Hue is never the only carrier of meaning. No SVG filters, no raster images, everything vector. Every plate carries a header, a reading path with at most one START marker, a legend when any symbol or hue is overloaded, and a footer.

Rendering uses headless Chrome or Edge. PDF QA uses Poppler and pypdf, or PyMuPDF. Run the standalone checker with `python -I` in a prepared environment. The research release runner uses `-E -P` so the checker can also load user-installed dependencies while ignoring Python environment variables and the working directory.
