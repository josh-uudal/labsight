# Guide template

A skeleton to copy. Sections marked *(when relevant)* are left out when they'd be empty or
filler. Replace every bracketed note.

````markdown
# [Phase N / Task N]: [what you'll build, in plain words]

[One paragraph: what you'll build, what it does, and what you'll understand afterwards.]

[If there's a code version: The same thing as code is in [`<file>`](<file>), for later (see the end).]

**Level:** [overview | working | under-the-hood][, under the hood for Steps N-M]. Ask for a
deeper or lighter version of any step if it's not the right fit.

**How this guide works**

- **Your folder:** `[path]`. You write everything there.
- **Answer key:** `[path or "none"]`. Try first, then compare. Hints and answers are folded
  under ▶ so you only open them when stuck.
- **Each step:** predict before you run, check the result, then break something on purpose.
- **Your answers:** write them in `notes.md` under each step's heading, then say "check my
  answers" (or "check Step 3"). Anything you miss comes back in a later warm-up.
- **Time:** roughly [N] hours. Steps are checkpoints, so you can stop after any of them.
- **Easier to read** *(when `html` is on)*: open [`[name].html`]([name].html) in a browser.
  Hover or tap a dotted term, even inside a command, to see what it means.

**What the probe found** *(when one ran)*: [what you already know, and what that changed:
skipped basics, or more help in Steps N-M].

**By the end you can:**
- [action verb: explain / set up / find / fix ...] [something specific]
- [three to five of these]

**Warm-up** *(when there was an earlier guide)*: from the Missed list, then [previous guide]:
1. [question]

<details><summary>▶ Answers</summary>

1. [answer]
</details>

When you're done you'll have:   *(when relevant: several connected pieces)*

```
[ASCII diagram of the finished system, with the key limits written beside each piece]
```

**What's by hand and what isn't:**   *(when relevant: work spans console, code and config)*

| Where | What | Why |
|---|---|---|
| **Console, by hand** | [Steps 1-4] | [why it's safe to make by hand] |
| **Code** | [Step 5] | [who owns the resource, and the drift it would cause otherwise] |

**The rules (decided [date]):**   *(when relevant: product rules the user chose)*
- [Rule, and what it gives up]

---

## Decisions this guide makes

**1. [Decision].** [What we do, why, and what it gives up.]

## What it costs   *(when relevant: anything billed)*

**Normal use: [amount].**

| Piece | Why it's cheap |
|---|---|
| [service] | [free tier / cache / limit] |

**Worst case: [scenario].** [Amount, and what caps it.]

## The contract   *(when relevant: a grader or later step needs exact names)*

| Thing | Name |
|---|---|
| [thing] | `[name]` |

---

## Step 0: Before you start

1. **[Prerequisite].** [How to check it:]

   ```bash
   [read-only check command]
   ```

   **Checked [date]:** [the real result, and what it changes later.]

2. **Start a branch:** `git switch -c [branch]`

## Step 1: [One idea]

**Goal:** [one sentence].

**Do:** [Console path in bold, or commands.]

| Setting | Value | Why |
|---|---|---|
| [setting] | **[value]** | [the reason] |

**Predict:** [question to answer before running the next command]

```bash
[command that shows the result]
```

**Check:** [the real expected output, and what a different one means]

> **Learn:**
> - [the mechanism under the setting]
> - [the term, defined]
> - [the tradeoff]

**Break it:** [change X]. Expect [the exact error]. [How to read it.] Put it back by [Y].

**Explain it back**
1. [question]

<details><summary>▶ Answers</summary>

1. [answer]
</details>

[More steps the same way. Sub-steps are 2a, 2b, ...]

## Step N (faded): [later step in a `working` guide]

**Goal:** [one sentence]. **Constraints:** [what must be true].

| Setting | Value | Why |
|---|---|---|
| [setting] | ? | [the reason, or also ? for the user to fill] |

<details><summary>▶ Answer</summary>

[the filled-in table]
</details>

## Step N (under the hood): [deep step]

**Goal:** [one sentence]. Do it without [the tool / the console wizard / the SDK].

<details><summary>▶ Hint: [the first place people get stuck]</summary>

[hint]
</details>

> **Learn:** [the mechanism], and the proof: `[command that shows the raw request / generated
> file / log line]` shows [what to look for].

## Step N: Failure drills   *(when relevant: larger guides)*

| Drill | Commands | What should happen |
|---|---|---|
| [drill] | `[commands]` | [result] |

## Step N+1: Record it   *(multi-part work)*

- Tick [steps] in `[roadmap]`, and add to **What's running now**: [resource names].
- Add a dated note for anything that went wrong.
- *(last guide of a phase)* Ask for the phase report: `docs/[topic]-phase-[N]-problems.pdf`.

---

## Done when   *(when relevant)*

Run the autograder *(when the checks can be automated)*: `scripts/verify.ps1`. Every line
should say PASS; a FAIL names the step to revisit.

- [ ] [observable check, with the real expected value]
- [ ] [checks that need a person stay here as checkboxes]

## If something goes wrong   *(when relevant: known failure modes)*

| Symptom | Likely cause |
|---|---|
| [exact error or behaviour] | [cause, and the step to recheck] |

## Afterwards: the code version   *(when relevant)*

[`<file>`](<file>) builds the same thing as code. Read it side by side with this guide:
each [construct / function] maps to one step above. Its top note lists what to delete first
and where the two versions differ.

## Glossary   *(when `html` is on)*

| Term | Meaning |
|---|---|
| `[term exactly as written in the guide]` | [What it does, in one or two sentences] |
| [plain-word term] | [meaning] |

## Sources (checked [date])

- Step [N]: [doc title](url): [what it covers, one line]
- [Release notes / pricing page / spec], [what was checked]
````
