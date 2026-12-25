# Why the guide is shaped this way

Research behind the skill, checked 2026-11-02. Each finding says what it changed in the guide.

## A guide for learning is a tutorial, not a how-to

Diátaxis splits docs into tutorials (learning by doing), how-to guides (getting a task done
by someone already competent), reference and explanation, and calls mixing tutorials with
how-tos the most common mistake. Its tutorial principles: show where the learner is going,
give a visible result early and often, say what they should see at each step, point out what
to notice, keep explanation short and link out, stick to the concrete, leave out
alternatives, and make it work every time.

**In the skill:** the opening paragraph and diagram (where you're going), Check with real
expected values at every step, one path with alternatives linked rather than walked through,
and checking every command so the guide is reliable. Diátaxis would keep explanation out of
a tutorial entirely; this skill keeps short Learn callouts on purpose, because the user's goal
is the low-level understanding. The level setting controls how much of that there is.

- https://diataxis.fr/tutorials/
- https://diataxis.fr/tutorials-how-to/

## Guidance should fade as the learner gets better (expertise reversal)

Worked examples help novices most and lose value, or even get in the way, as expertise
grows: the guidance becomes redundant and adds load. The usual answer is fading: full worked
steps, then completion problems with parts left blank, then independent problem-solving.
Not every study finds the reversal, and most of the evidence is from well-structured tasks.

**In the skill:** the level setting (full steps at `overview`, goal-only at `under-the-hood`),
and fading within a `working` guide (later steps leave the Value column blank).

- https://en.wikipedia.org/wiki/Expertise_reversal_effect
- https://learningspy.co.uk/psychology/novices-become-experts/

## Check understanding often, with specific questions

The Carpentries put learning objectives with action verbs at the top of every episode, build
the exercises from those objectives, and check understanding every 5 to 15 minutes. "Do you
understand?" doesn't work, because people rarely say no. Faded examples and Parsons problems
(reordering given lines) help novices but don't build higher-level skills on their own.

**In the skill:** "By the end you can" with action verbs, Predict and Explain it back in each
step (specific questions, not "does that make sense?"), and Done when tied back to the
objectives.

- https://carpentries.github.io/lesson-development-training/02-lesson-design.html
- https://carpentries.github.io/lesson-development-training/13-exercises.html

## Predict before running (PRIMM)

PRIMM (Predict, Run, Investigate, Modify, Make), from Sentance and Waite, has learners
predict a program's output before running it, then trace it, change it in small steps, and
finally write their own. Evaluations are promising rather than conclusive.

**In the skill:** the Predict part of every step, and the Predict → Run → Investigate →
Modify → Make option for code topics.

- https://static.teachcomputing.org/pedagogy/QR11-PRIMM.pdf
- https://codehs.com/blog/the-primm-instructional-model-8ece921f9ba7

## Recall last time's material, spaced out

Spaced retrieval practice has a small-to-medium positive effect in STEM and maths courses,
smaller in real classes than in lab studies, and it works only once learners know the
material well enough to retrieve it. Direct evidence for IT skills is thin.

**In the skill:** the Warm-up questions on the previous guide, kept short.

- https://inspire.acu.edu.au/articles/spaced-practice

## Lessons from other learning skills (checked 2026-11-02)

Tutor skills teach in the chat; tutorial-writer skills write beginner docs for anyone. This
skill writes a guide for one learner on their real setup, so it took three ideas from the
tutors, adapted to a written guide:

- **Diagnose before teaching** (learn-x asks probe questions before any teaching, and re-tunes
  as it goes) → the probe before a new topic, and offers to change the help level when grading
  shows it's off.
- **Real feedback, not self-grading** (the Tutor plugin grades when the learner says done;
  learn-x has them run the work and explain the real error, and names wrong answers plainly)
  → "check my answers" against `notes.md`, and the `verify` autograder script.
- **Bring back what was missed** (teach-me and learning-tutor keep progress files and use
  spaced repetition) → the Missed list, which feeds the warm-up.

Left out on purpose: pure Socratic "never answer" (on cloud work a wrong guess can cost
money), many teaching modes (more instructions for little gain), and chat-only tutoring (it
leaves no guide to come back to).

- https://github.com/dimayip/learn-x
- https://github.com/JEFF7712/claude-tutor
- https://skills.sh/meriley/claude-code-skills/tutorial-writer

## Taking the long route on purpose ("the hard way")

Kubernetes the Hard Way skips automation on purpose, so each task needed to bootstrap a
cluster is done and understood by hand, and says it isn't for people who want a working
cluster quickly.

**In the skill:** the `under-the-hood` level, and "by hand, then as code".

- https://github.com/kelseyhightower/kubernetes-the-hard-way
