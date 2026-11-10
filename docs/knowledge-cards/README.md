# Knowledge cards

A knowledge card is a short note about **one pitfall**, written from **one source**: what
the source says (with an exact quote), the symptom, the cause, the fix, and the facts a
rule would need to detect it. Cards are the step between reading a source and writing a
rule (`../plan.md`, section 3): source → card → rule → tests.

A card is not a rule yet. It has no thresholds and no certainty factors: those are our
design choices and are decided when the card becomes a rule.

## How to write one

1. Pick a row of your family in `../research/2026-10-24-sources-per-family.md`.
2. **Open the source** given in that row and find the quote. The research file was
   written by an AI tool: a quote only goes into a card after a team member has seen it
   in the original.
3. Copy `_template.md` to `<family>-<short-slug>.md`, for example
   `data-leakage-scaling-before-split.md`. One card per file.
4. Fill in every section in your own words (in English). Only the quote is copied.
5. In *Facts a rule would need*, propose names. Look first at the facts already used in
   `../contracts.md` and reuse them if they fit. Alex merges all proposals into
   `facts.json`.

## A card is done when

- every section is filled in (or says why it is empty);
- the quote was checked in the original source, and the card says who checked it and when;
- the source has a verifiable identifier (DOI, arXiv ID or official URL) and a location
  (section or page);
- it lists at least one fact, with its kind and type;
- *What the source does not say* is answered, even if the answer is "no threshold given";
- you could explain the card to a teammate without reading it.
