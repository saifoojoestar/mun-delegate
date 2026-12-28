# Conference documents with optional study overlays

Follow the event's latest sample, rules and permissions first. Inspect a reference page before typesetting. Use the format for the document type. Leave out decorative headers, footers, stripes, cards, oversized titles, running labels, automatic page counters and ruled notes areas. Retain required conference fields. Use black text on white paper. Add the required clickable Sources section after each draft resolution, following [resolution source requirements](resolutions.md#sources-at-the-end). Keep citations and disclosure statements where the event requires them. Keep private research and negotiation notes out of submissions.

## Choose the base document

- For THIMUN-style resolutions use the [THIMUN annotated sample](https://foundation.thimun.org/wp-content/uploads/2024/02/Updated-Sample-Resolution.pdf). Use Times New Roman 12 pt, bold field names, official forum and agenda wording, submitter and alphabetical co-submitters. Use the committee address, italic preambulatory starters, numbered operative clauses with underlined verbs, indented lettered subclauses and lower-case Roman subdivisions. Verify length, clause count, punctuation and document eligibility against current rules.
- For NMUN position papers consult the [event guidance](https://www.nmun.org/conferences/washington-dc/prepare-for-committee/position-papers.html) and current [sample](https://www.nmun.org/assets/documents/nmun-pp-guide.pdf). Use Arial 10 pt, one-inch margins, a centered bold delegation line and bold italic committee line, centered numbered topics, and left-aligned paragraphs. Check the conference's disclosure policy. Use a suitable word processor for this format.
- For private speeches or debate briefs, use plain paragraphs in the event typeface, otherwise Times New Roman 12 pt. Lead with the words to deliver. Use short questions as prompts where needed. For long research packs put evidence and references on separate pages. Never invent a delegation, agreement or source in a real assignment.

## Add guides only after the text is final

Apply Humanizer first. Make two files for annotated drafts. The clean PDF must never contain coaching content, even hidden. In the private copy place short context-specific cues, objections, replies, study prompts or fallbacks beside their paragraphs. Use thin burgundy (#8B2635) marks in four independently switchable layers. Do not move the base text between versions. Reserve the margin in advance or widen the study copy's canvas if a mandated template has no space. Keep guide wording short enough to avoid crossings. Use the clean file for sharing. Hiding the layer does not remove private data.

## Select marks for a decision

- Delivery: use say for a single underline, emphasize for double and pause for a slash. Each needs a short unique phrase. Place pauses only at a natural break with room for a slash.
- Strategy: think for the private consideration, defend for a solid bracket, negotiate for a dashed bracket, fallback for a branching arrow with an acceptable concession.
- Debate: ask for one question a specific delegate can answer, challenge for a curved arrow and a short spoken response to the likely objection.
- Study: remember to ring a short exact phrase, evidence for a superscript key. Begin the evidence note with [1] or another unique number followed by a real source locator or clause cross-reference. Keep full citations in the research record.

Adapted from [anti-slop 4.1.1](https://github.com/miqdadbadjuber/anti-slop/tree/823aa67efe896817bc6699769dd778f0dea04059) ([MIT](upstream/antislop-LICENSE.txt)). Apply its copy and contrast checks. Eliminate vague cues, decorative marks and invented support. A note must change what the delegate says, remembers or negotiates. Use marks sparingly. Test layers independently and together. In viewers without layer controls, use the clean file for unmarked printing.

## Render a practice resolution or speech

Use [the fictional example](../assets/brief.json) as a schema. Replace every example field. Each page contains optional fields and committee address, clauses and private guides. Each clause is a triple of marker, starter and remainder. Use pre for a preamble or text with an empty starter for a plain spoken paragraph. A guide contains the zero-based clause index on that page, a guide type below, a note (empty for marks alone) and an optional exact target phrase. Use short English notes. For other scripts choose a renderer supporting the language. Recheck guide indices after edits.

    uv run --with reportlab --with 'pymupdf>=1.24.4' python scripts/brief.py input.json clean.pdf --guided study.pdf

The renderer creates the base text and guides only. Append the required source section using a document or PDF tool that creates live hyperlinks, and append it to both clean and guided copies. Confirm the destinations in each output. Omit --guided for clean output only. A4 is the default, with --letter available. Requires local Times New Roman regular, bold and italic TTF files. Set MUN_FONT_DIR if necessary. Fonts are not bundled. If unavailable, use the conference template in a compatible editor and disclose any substitution. Respect explicit file format requests.

Render and inspect each page. Check margins, spacing, fonts, underlining, arrow targets and legibility in grayscale. Confirm no guide text in the clean PDF and check that each source hyperlink points to its intended destination. Shorten crowded notes or split between clauses. Prepare print files without sending them to a printer.

Print adaptation of [Leonxlnx Taste](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md), [MIT license](upstream/taste-LICENSE.txt). Apply consistent alignment, plain writing and rendered review. The conference model governs typography. Website hooks are outside this workflow.
