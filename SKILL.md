---
name: labsight
description: Writes hands-on learning guides and labs for technical topics (tools, programming languages, cloud, networking, systems) - exact steps with Setting | Value | Why tables, Learn callouts, predict questions, break-it drills and hidden answers - at a chosen level (overview, working, under-the-hood), researched from current docs and the user's real setup. Also grades the user's answers ("check my answers"), ships autograder scripts, keeps a list of missed questions for review, and writes a "problems and fixes" PDF report at the end of each phase of a multi-part project. Optionally builds an HTML copy where hovering a term shows its meaning. Use it whenever the user asks for a technical guide, lab, walkthrough, tutorial, exercise, "teach me how to", "help me learn X", "go deeper on X", the next phase or task of a learning project, or to check their answers to one, even if they don't say "guide". Also for updating an existing guide or learning roadmap.
argument-hint: "[topic] [level=overview|working|under-the-hood] [deep=topics] [html] [ask=off] [probe=off] [check] [report]"
---

# Labsight

The user follows these guides to learn, not just to get something working. Step-by-step
guides usually give the high-level picture (what a tool is for, what the options are) but
not the low-level part (what each setting really does, how the pieces talk, why it breaks).
Every guide gives clear, exact steps, plus small moments where they have to think before
reading on. How deep it goes is set by the level.

Why the guide is shaped this way, with sources, is in `references/research-notes.md`. Read it
when you need to justify a choice or adapt the shape to an unusual topic.

## Settings

**Defaults** (they apply when nothing else says otherwise). The user changes them in
`personal.md`, not here, so updating the skill doesn't touch their choices (see "Personal
file" at the end):

| Setting | Default | Values |
|---|---|---|
| `level` | `working` | `overview`, `working`, `under-the-hood` |
| `probe` | `on` | `on`, `off`: ask a few questions before a new topic |
| `answers` | `notes.md` | the file in the user's folder where they write answers |
| `report` | `ask` | `ask`, `on`, `off`: the PDF report at the end of a phase |
| `ask` | `on` | `on`, `off`: ask about the settings one by one before writing a guide |
| `html` | `off` | `on`, `off`: also build an HTML copy where hovering a term shows its meaning |
| `pdf-glossary` | `off` | `on`, `off`: link terms in the PDF report to a Terms page |

**Arguments** after `/labsight`, in any order. Anything that isn't a setting is the
topic.

| Argument | Does |
|---|---|
| `level=<level>` | The level for this guide |
| `deep=<topics>` | Go under the hood on these parts only, e.g. `deep=IAM,networking` |
| `probe=off` / `probe=on` | Skip or force the probe |
| `check [step]` | Grade the user's answers file, all of it or one step |
| `report` | Write the phase report now |
| `html` / `html=off` | Build, or skip, the HTML copy with hover definitions |
| `pdf-glossary` / `pdf-glossary=off` | Add, or leave out, the linked Terms page in the report |
| `ask=off` | Don't ask about settings; use what's set and the defaults |
| `out=<path>` | Where to write the guide |

Plain words work too: "just an overview", "go deeper on IAM", "skip the questions", "check
my answers". Treat them exactly like the matching argument.

**Which value wins:** an argument or plain words in this request, then the project's roadmap
(its `**Default level:**` and `**Options:**` lines), then the user's answers to the setup
questions, then `personal.md`, then the Defaults above.

### Asking first

Before writing a new guide, ask about each setting that nothing has decided yet, one
question per setting, so the user picks instead of getting the defaults by surprise. Skip this
when `ask` is off, when the user says "just use the defaults", and for `check`, `report`, or
continuing a guide that's already written.

1. **No topic given** (including `/labsight` on its own): ask in one short line what
   they want to learn or which guide to continue, and show the arguments table above as a
   reminder. Don't go looking through the user's projects to guess.
2. **Then the settings**, in this order, skipping any that this request or the roadmap
   already set:
   - **Level:** overview, working or under-the-hood, with a one-line "for" from the level table.
   - **Go deeper on part of it?** (only for overview or working): "No", plus two or three
     parts of this topic that would reward it; the user can type others.
   - **Probe first?** Yes (a few questions to find what they already know) or skip it. Only
     for a new topic.
   - **HTML copy with hover definitions?** No, or yes (see "HTML copy" below).

   Use the question tool when there is one: one question per setting in a single call, which
   shows them one at a time; put the current default first, marked "(Recommended)". Without
   it, ask one question per message.
3. **`pdf-glossary`** is asked later, when a phase report is about to be written, if it isn't
   set.
4. **Remember the answers.** In a multi-part project, write them into the roadmap
   (`**Default level:**`, and `**Options:** html=on, probe=off`, listing only what differs from
   the defaults) and say so in one line, so the next guide doesn't ask again. In a one-off lab,
   put them in the guide's header.

The probe, if it runs, comes after these questions.

## The level setting

One dial for how high- or low-level the guide is. It sets three things at once: how far down
the explanations go, how much of each step is handed over, and how many drills there are.

| | `overview` | `working` | `under-the-hood` |
|---|---|---|---|
| **For** | First contact, or a tool the user only needs to use | Tools the user will run and debug themselves | Tools central to their work, or "I want to really understand X" |
| **Depth** | What it is, when to pick it, the main options | What each setting actually controls, how the pieces connect | One layer below the tool: what it creates on disk, on the wire, in the API; doing by hand what the tool normally does |
| **Guidance** | Full steps throughout | Full steps early, fading later: last steps give the goal and a settings table with the Value column left for the user, answers folded | Goal and constraints per step, the exact steps only in folded hints |
| **Learn callouts** | One or two lines, link out for more | Two to five bullets on the mechanism | Mechanism, plus the evidence: the raw request, file, log line or packet that proves it |
| **Drills** | Predict questions; a break-it drill only on the main step | Predict + break-it on most steps | Every step, plus a trace-it-end-to-end stage and a build-a-toy-version stretch |
| **Explain it back** | When and why to choose it | How and why it works | What happens underneath, and what you'd check first when it breaks |

**Choosing the level:**
- Arguments and plain words set it (see Settings). "The hard way" and "I want to really
  understand" mean `under-the-hood`.
- It can be mixed per topic (`deep=`). Mark the deep steps in the guide (`Step 4 (under the
  hood)`), so the change in style isn't a surprise.
- Otherwise use the project roadmap's default, then `personal.md`, then the Defaults table.
- In a multi-part project with no recorded default, ask once and record the answer in the
  roadmap, so it isn't asked again.
- The level is what the user wants; the probe (see "Adjusting as you go") finds out what they
  already know, and shapes the steps within that level.

Write the level in the guide's header (`**Level:** working`), and say in one line how to ask
for a deeper or lighter version of any step.

## Before writing: local, then online

Both halves matter. The local half says what's true on the user's machine and account; the
online half says what's current. Guides go stale fast, because consoles get redesigned, flags
get renamed, defaults and free tiers change.

**Local:**
1. **Find what already exists** for the project this request is about (see Personal file at
   the end): a roadmap, earlier guides, notes on what went wrong. Match their names,
   numbering and tone, and build on what the user already did instead of re-teaching it. For
   a new topic with no project, skip this.
2. **Check the real state.** Run read-only commands for anything a step depends on: installed
   versions, quotas, regions, what's already deployed, which files exist. Write the result
   into the guide with its date (`**Checked 2026-10-25:** the quota is 10, so skip Step 2e's
   reservation.`).

**Online** (keep it focused: a handful of searches, not a literature review):
3. **The official docs for the versions found locally:** the current console flow and button
   names, CLI flags, defaults, and limits. Note what changed recently: release notes,
   changelogs, deprecation notices, and anything the user's earlier guides now get wrong.
4. **Cost and limits, for anything billed:** the current pricing and free-tier pages, not
   memory. Free tiers change.
5. **How it's taught well elsewhere:** official workshops, well-regarded tutorials, "the hard
   way" style repos. Use them for the order of ideas and the common pitfalls (often the best
   source for the troubleshooting table and the break-it drills), never to copy text.
6. **For `under-the-hood`:** the spec, RFC, design doc or source code that shows how it works
   underneath, so the Learn callouts point at real evidence.

Prefer primary sources (official docs, release notes, specs, the project's own repo) over
blogs; use blogs and forum threads for pitfalls only, and only when more than one source
agrees. When the docs and the local check disagree, trust the local check for "what's true
here", say so in the guide, and link the doc. Paraphrase and link; don't paste.

Every guide ends with a **Sources (checked <date>)** list: the doc behind each step, one line
each, so the user can go to the reference when they need more than the guide gives.

**Then make the decisions.** Where there are several reasonable ways to do something, pick
one, and say what it gives up. Ask the user only for choices that are genuinely theirs (cost
ceilings, names that go public, product rules).

## Where it goes

- `out=` if given.
- In a project: `docs/<topic>-<phase>-guide.md`, or whatever naming the project's earlier
  guides use.
- In a lab folder: `GUIDE.md` at the lab's root, with the answer key or reference files next
  to it if there are any.
- With no project: ask where, once, and suggest a new folder named after the topic.
- The code version of a by-hand guide is a sibling file: `<name>-cdk.md`, `-terraform.md`,
  `-script.md` and so on.

## HTML copy with hover definitions (option)

When `html` is on, the user reads the guide in a browser, where hovering (or tapping) a
marked term shows its meaning, including terms inside code blocks. The Markdown file stays
the source.

- **Add a `## Glossary` section** before Sources: a table of Term | Meaning, one row per word
  a reader might stop at (flags, keywords, config keys, file names with a special meaning,
  jargon, acronyms), usually 10 to 25. Write the term exactly as it appears in the guide, in
  backticks if it's code. Matching is case-sensitive and whole-token, so `--mount` doesn't
  match inside `--mount=type=cache`; list both if both appear. The meaning is one or two
  sentences on what it does, not a restatement of the name.
- **Build it:** `python <skill>/scripts/build_guide_html.py <guide.md>` writes `<guide>.html`
  next to it (needs `markdown-it-py`: `python -m pip install --user markdown-it-py`). Rebuild
  after every edit to the Markdown.
- **Point to it** in the guide's header (`Easier to read: open [GUIDE.html](GUIDE.html) in a
  browser.`).
- **Check it:** open the HTML (the browser pane works) and hover a term in a code block and one
  in a table.

The page also has a Copy button on each code block, and tick boxes for `- [ ]` lists that
remember their state in that browser only.

## The guide's shape

Read `references/guide-template.md` for the full skeleton. In order:

1. **Title and one paragraph** saying what the user will build and what it does for them.
2. **Header:** level, time, the user's folder, where the answer key is.
3. **By the end you can:** three to five things the user will be able to *do*, with action
   verbs ("explain why…", "find… in the logs", "set up… without the guide"). The Explain it
   back questions and the Done when list check these.
4. **Warm-up** *(when there was an earlier guide)*: two or three quick questions, from the
   Missed list first, then the previous guide; answers folded. Recalling last time's
   material, a few days later, is what makes it stick.
5. **What's by hand and what isn't** (table: Where | What | Why) when the work spans a
   console, code and config.
6. **Decisions this guide makes**, each with what it gives up.
7. **Only when relevant:**
   - an ASCII diagram of the finished system, when several pieces connect;
   - **What it costs** for anything billed: normal use, then the worst case and what caps it;
   - **The contract** (names/ports/files that must match) when a grader or later step relies
     on exact names.
8. **Step 0: Before you start**: logins, checks with real commands, branch to start.
9. **Steps** (or Stages), each one built as described below.
10. **Record it**: update the roadmap and note anything that went wrong; at the end of a
    phase, this is also when the phase report gets written (multi-part work only).
11. **Only when relevant:** **Done when** checklist, **If something goes wrong** table
    (Symptom | Likely cause), **Afterwards: the code version** link.
12. **Sources (checked <date>).**

Keep it a guide for learning by doing: one path, end to end, with a visible result at every
step. Alternatives and full option lists belong in the linked docs, not in the steps.

## Anatomy of a step

Each step teaches one idea. Use these parts, in this order, and skip one only when it would
be filler. The level table above says how much of each to give.

**Goal:** one sentence on what this step achieves and why it exists.

**Do:** the exact actions (or, when guidance has faded, the goal and the constraints). Console
paths in bold (`Service → **Section** → **Create**`), commands in fenced blocks tagged with the
right shell. For every screen or config block with more than two choices, use a settings
table:

| Setting | Value | Why |
|---|---|---|
| Capacity mode | **Provisioned** | A fixed ceiling: over it, requests fail instead of costing more |

The Why column is the most important column. "Default" is not a reason. If a row truly needs
no reason (a name), leave Why empty rather than padding it. When guidance fades, leave the
Value cells as `?` and fold the filled-in table under ▶ *Answer*.

**Predict:** before the command that shows the result, one or two questions the user answers
first: "What size do you expect the image to be?", "Which of these three requests will get a
429?". Put the actual result in the Check part, so being wrong is visible.

**Check:** what they should see, with real expected values (sizes, status codes, log lines),
and what it means if they see something else.

**> Learn:** a short callout, after the step, that explains the concept under it: what the
setting actually controls, the term being introduced, the tradeoff. Explain the mechanism,
not the marketing. At `under-the-hood`, show the evidence: the command that reveals the raw
request, the generated file, the log line.

**Break it:** one safe drill: remove a setting, use a wrong value, stop a service, revoke a
permission. Say what to change, what error to expect, how to read it, and how to put it
back. Drills must be reversible, cheap, and must never touch production data or anything
public. A step with nothing worth breaking can skip this; most steps have something.

**Explain it back:** one to three questions an interviewer or reviewer might ask about this
step, answered in a folded section:

```markdown
<details><summary>▶ Answers</summary>

1. ...
</details>
```

Stuck points get folded hints the same way (`▶ Hint: "exec format error" but the file is
there`), so the user only opens them when they need them.

**For code topics,** a step can follow Predict → Run → Investigate → Modify → Make: read the
given code and predict its output, run it, trace or annotate it, change it in small steps,
then write a new piece from scratch.

Larger guides can end with a **Failure drills** stage: a table of Drill | Commands | What
should happen, followed by Explain it back.

## Checking the user's work

Folded answers let the user check themselves, but people grade themselves generously. So
every guide also gives them a way to be checked.

**Answers.** The guide's header tells the user to write their Predict, Explain it back and
faded-step answers in their answers file (`notes.md` by default) in their folder, under the
step's heading, and to say "check my answers" or run `/labsight check`. When they do:
- Read their answers against the guide's folded answers and, where it helps, against the real
  state (run the read-only command that shows whether their prediction held).
- Mark each one **right**, **partly** or **wrong**, and say plainly what's missing or
  mistaken in one or two sentences. Don't soften a wrong answer or praise a right one in
  general terms; say what specifically was right, if anything.
- For anything partly or wrong, give the missing piece, then one follow-up question that
  checks they now have it.
- Add the misses to the Missed list (below).
- If the answers show the level is off (see "Adjusting as you go"), say so.

**Autograder.** When the Done when checks can be run (files exist, ports answer, resources
have the right settings, a command returns the right output), ship a script next to the guide:
`scripts/verify.ps1` on Windows, `scripts/verify.sh` elsewhere. It's read-only, runs every
check, and prints one PASS or FAIL line per check with what it found, then a total. The
Done when list says to run it, and each check names the step to revisit when it fails. Checks
that need a person (did the email arrive, does the page look right) stay as checkboxes.

## The Missed list

Questions the user got wrong are the ones most worth asking again. Keep them in the roadmap
under **Missed (for review)**, or in the answers file for a one-off lab: one row per miss,
with the date, the guide and step, the question, and what was missing.

The next guide's Warm-up draws from it, oldest first, before anything else. A miss comes off
the list once the user answers it right in a later warm-up, on a different day from the
original miss.

## Adjusting as you go

The level says how deep the user wants to go; it doesn't say what they already know. Find
that out before writing, and keep adjusting after.

**Before a new topic** (no earlier guide on it, and `probe` isn't off), ask a short probe: up
to three questions in one go, multiple choice where possible, each with a "none of these /
not sure" option. Pick questions that separate "has used it" from "knows how it works", e.g.
"When a request is rate-limited, what status code does the caller get back?". Skip it if the
topic only repeats what earlier guides covered.

Use the answers per topic, without changing the level the user chose:
- **Mostly right:** skip the basics they showed they know, and fade guidance sooner.
- **Mostly wrong or "not sure":** give the first steps full guidance, even at
  `under-the-hood`, and add one Learn callout on the missing basics before going deeper.
Say in the guide's header what the probe found and what it changed.

**While they work,** grading is the signal. When a step's answers are all right with nothing
missing, offer to write the next steps with less help. When two steps in a row come back
mostly wrong, offer to rewrite the next step with more. Offer; don't change a guide they're
in the middle of without asking.

## By hand, then as code

When the topic can be done both ways (a console vs infrastructure code, manual commands vs a
script, hand-written config vs a generator), write the by-hand guide first. Seeing every
piece created one at a time is what makes the code version readable later.

The code version is a separate file that maps one-to-one to the manual steps (say which step
each construct replaces), and opens with what to delete first and where the two versions
differ. Point out drift: anything made by hand inside a resource that code owns will be
overwritten by the next deploy, so those changes belong in code from the start (and the
by-hand guide says so in its "What's by hand and what isn't" table).

## Roadmap (multi-part work)

For learning projects with several phases, keep one roadmap file. See
`references/roadmap-template.md`. It holds: the goal, budget and **Default level**, **Where I
am** (a tick-list of phases), **Do next** (numbered, concrete, dated), **What's running now**
(a table of real resource names and IDs), **Missed (for review)**, and per-phase details with
dated notes on what went wrong. Each guide's **Record it** step says exactly what to tick and
add there. One-off labs don't get a roadmap.

## Phase report (PDF)

When a phase of a multi-part project is done, write a "problems and fixes" PDF report: a
summary of where it stands, the problems and how they ended, the design reasons, lessons to
keep, what's still to do, and a Test yourself page with answers on the next page. The user
rereads these to review, so they're part of the learning, not a status update. The `report`
setting says whether to offer it (`ask`), write it without asking (`on`), or skip it (`off`);
the `report` argument writes one now.

Read `references/phase-report.md` for what goes in and where facts come from, write the JSON
source next to the project's other docs (`docs/reports/` by default), and build the PDF with
`scripts/build_report.py`. Read the PDF back and check every page before handing it over.

When `pdf-glossary` is on, add a `glossary` list to the JSON (5 to 15 terms from the phase).
Every mention of a term in the report becomes a link to its entry on a Terms page at the end.
Most PDF readers can jump to the entry, and some preview it without leaving the page.

## Writing style

- Plain English, short sentences, second person. Define a term the first time it appears.
- Real values: the region, the account ID, actual names and IDs, measured sizes. No
  `<your-value-here>` when the real value is known.
- Date decisions and checks (`decided 2026-10-25`), so later guides know what still holds.
- Bold the thing to click or the value to pick, not whole sentences.
- Say why a step comes in the order it does when the order matters ("the cost alarm comes
  first because it caps the worst case of everything after it").
- Never put secrets (keys, passwords, tokens) in a guide. Show where they go, not what they
  are.

### Before anything is shared

Real values are for the user's own copy. Before writing a guide, roadmap, report, answers file
or script into a public repo, or when the user says they'll share or publish one, take their
personal details out:

- **What:** account IDs, ARNs and resource IDs, public IP addresses, private host names,
  emails, people's names, user names, and folder paths that contain one. Command output and
  screenshots count too.
- **How:** use placeholders that are clearly made up but still work in the text:
  `123456789012`, `you@example.com`, `203.0.113.10`, `~/labs/<topic>`. Use the same one
  everywhere, then rebuild the HTML and PDF.
- **Not sure if the repo is public?** Check its remote (`gh repo view --json visibility`), or
  ask. Don't guess.
- **Already committed?** Say so: editing the file doesn't take the detail out of the git
  history.
- The user's own `notes.md` is theirs. Point out what's in it; don't edit it without asking.

Then search the files for each real value, and tell the user what was replaced.

## Before handing it over

- The level is in the header, and the steps match it (guidance, depth and drills).
- Every command was run or checked where it safely could be, and its expected output is real.
  The same goes for error messages in the troubleshooting table: trigger them, don't guess.
- Console paths, flags and prices were checked against current docs, and Sources lists them
  with the date.
- Every settings table has a Why for each choice that has a reason.
- Every step has a Predict question or a Break it drill, and answers are folded.
- The "By the end you can" list is covered by the Explain it back questions and Done when.
- The header says where to write answers and how to have them checked, and says what the
  probe found, if one ran.
- Checks that can be automated are in `scripts/verify.ps1` (or `.sh`), and it runs clean
  against the parts that already exist.
- The Warm-up used the Missed list, if there is one.
- The roadmap is updated if there is one.
- If it's going in a public repo or being shared, the personal details are out (see "Before
  anything is shared").
- If `html` is on: the Glossary covers the terms a newcomer would stop at, the HTML is
  rebuilt from the final Markdown, and a hover works in a code block.

Then tell the user where the guide is, its level, and which step to start on.

## Personal file

`personal.md` holds what belongs to this user only. Look next to this file first, then at
`~/.claude/labsight/personal.md`, and use the first one that exists; without either, use the
Defaults and carry on. The user edits it, or asks you to ("always build the HTML copy"). If
there isn't one yet, create it at `~/.claude/labsight/personal.md`, because plugin updates
replace this folder. It can have:

- **Their defaults,** on one line, listing only what differs from the Defaults table:
  `**Options:** level=under-the-hood, html=on`
- **Their learning projects,** in a table of Project | Folder | What's there. Use an entry only
  when the request names the project, runs inside its folder, or asks for "the next phase/task"
  of it; otherwise don't read these folders or mention them.
