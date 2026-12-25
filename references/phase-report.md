# Phase report: problems and fixes (PDF)

At the end of each phase of a multi-part project, write a short PDF of what went wrong or
nearly did, why, how it was handled, what's still open, and the lessons. The user rereads
these to review, so the report is a learning tool, not a status update. `report-example.json`
next to this file is a short example; build it to see the layout.

## Files

- Source: `docs/reports/<topic>-phase-<N>-problems.json` (or `phase-2-3` for a pair of
  phases). Keep it: it's how the PDF is rebuilt after a fix, and how the combined PDF is made.
- PDF: `docs/<topic>-phase-<N>-problems.pdf`.
- Combined: `docs/<topic>-problems-combined.pdf`, rebuilt from every source in phase order:

  ```bash
  python <skill>/scripts/build_report.py docs/reports/a.json docs/reports/b.json docs/<topic>-problems-combined.pdf
  ```

If the project already has reports, match their file names instead.

If some of those reports have no JSON source, leave them as they are. The combined file can
list them in its intro instead of including them.

Build with `python <skill>/scripts/build_report.py <source.json> <out.pdf>` (needs
`reportlab`; uses Segoe UI and Consolas when present). On Windows, keep the output path
short; very long paths fail. Then read the PDF back and look at every page before handing it
over: a stray markup tag or an awkward page break is easy to miss in the JSON.

## Where the facts come from

Only real events, never invented or smoothed over. Gather them from: this phase's session
transcripts (search them for the phase's guide and resource names), the roadmap's dated
notes, `git log` for the phase's branch, the user's graded `notes.md`, and the Missed list.
When the mistake was Claude's (a wrong assumption in a guide, a habit carried over), say so
plainly; those are often the most useful lessons.

Transcripts and logs are full of personal details. If the report will be shared or sits in a
public repo, follow "Before anything is shared" in `SKILL.md`.

## The JSON

```json
{
  "site": "project name or domain",
  "title": "Phase N: problems and fixes",
  "footer_title": "Phase N: <what the phase built>",
  "dates": "2026-10-21 to 25",
  "intro": "One paragraph: what the phase did, and what this report covers. Say where earlier phases' reports are.",
  "summary": [
    {"label": "Where it stands", "text": "What's built, what's next."},
    {"label": "Problems", "text": "**N found: 2 avoided, 1 fixed, 1 still open.** Then name the open ones that are the user's."},
    {"label": "Cost", "text": "**$X billed**, and why. What this phase adds per month."}
  ],
  "problems": [
    {
      "title": "Short, specific headline (`code` allowed)",
      "status": "avoided | decided | accepted | fixed | explained | worked around | open",
      "what": "What happened, with the real numbers and error text.",
      "why": "The cause, down to the mechanism.",
      "fix": "What was done, or what the user still needs to do.",
      "lesson": "One sentence that applies beyond this problem."
    }
  ],
  "sections": [
    {"heading": "Why it's built this way", "rows": [{"label": "Short name", "text": "The design choice and its reason."}]},
    {"heading": "Other findings", "rows": [{"label": "Short name", "text": "Things learned that weren't problems."}]}
  ],
  "lessons": ["Imperative, general, one line each."],
  "lessons_note": "Where the guides and roadmap are.",
  "todo": [{"label": "Short name", "text": "What's left, and which problem it comes from."}],
  "review": [{"q": "Question", "a": "Answer"}],
  "glossary": [{"term": "Term as written in the text (`code` allowed)", "def": "What it means, one or two sentences"}]
}
```

Text fields take `**bold**`, `*italic*` and `` `code` ``. Every key except `title` is
optional; leave out a section rather than filling it.

## What goes in

**Statuses** say how each problem ended, which is half the lesson:

| Status | Use it when |
|---|---|
| `avoided` | Caught before it was built (in a guide, a price check, a review) |
| `decided` | Not a defect: a question that ended in a choice |
| `accepted` | A known limitation kept on purpose, with what it gives up |
| `fixed` | It broke, and it's fixed |
| `explained` | Understood; nothing to fix |
| `worked around` | Not fixed at the source, but there's a reliable way round it |
| `open` | Still to do, and it's the user's step (label: "OPEN: YOUR STEP") |

**Problems** go in the order they came up. Include near-misses: "avoided" problems teach as
much as fixed ones. Skip noise (a typo fixed in seconds) unless it taught something.

**Lessons to keep**: up to about ten, each one traceable to a problem, written as advice the
user could follow next time ("Price the worst case, not normal traffic").

**Test yourself** (the `review` list): five to eight questions on the phase, answers on the
next page. Take them from the lessons and from this phase's rows on the Missed list, and ask
about mechanisms ("why doesn't redeploying the code undo a change made by hand?"), not trivia. Questions
the user later gets wrong go on the Missed list like any other.

**Terms** (the `glossary` list, only when `pdf-glossary` is on): 5 to 15 terms the phase
introduced. Every mention in the report's text links to the term's entry on a Terms page at
the end; titles and headings stay plain. Matching is case-sensitive and whole-token, so write
each term exactly as the text uses it. Most PDF readers can jump to the entry, and some
preview it without leaving the page.

**Still to do** repeats every `open` problem and any other loose end (an uncommitted file, a
cleanup on a date).

## After building

- Link the PDF from the roadmap's phase section and from the next guide's intro.
- Add the open items to the roadmap's **Do next**.
