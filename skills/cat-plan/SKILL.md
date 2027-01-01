---
name: cat-plan
description: >-
  Use when the user asks for a plan or roadmap for a project, product or
  change, or wants an idea questioned before committing. Triggers include
  "plan this migration", "grill me on this", "기획서 써줘", "계획 세워줘",
  "기획해줘", "뭐부터 정해야 해". Settles the decisions that are the user's, then
  writes one evidence-based plan with testable criteria. Not for steps inside a
  coding task already under way, to-do lists or personal schedules.
---

# cat-plan

Turn a goal into one Markdown plan a reader can decide on and execute.
A planning-only request covers the plan and read-only evidence gathering.
Leave experiments, implementation, installation and external actions for
separate authorization.

## 1. Frame the work

Frame the goal, acceptance criteria and constraints in up to five lines.
Follow the user's request before project rules and this workflow.

## 2. Establish the current state

Identify the user, action and current gap. Use the actual files, workflow,
tool output or versioned official docs before proposing new checks. Cite
exact locations and applicable dates, versions or configuration. Reconcile
conflicts and leave missing readiness evidence open.

Grade every current-state statement using the research vocabulary:

- **Observed**: measured or read directly in source at an identified revision.
- **Documented**: stated in an official source for the relevant version.
- **Inferred**: follows from named observed or documented facts.
- **Unknown**: not established; name the evidence needed to settle it.

Tie numbers to a stated measurement or source. Label proposed targets as
proposals, with a sourced or measured basis; do not invent budgets or dates.

## 3. Settle the user's decisions

Look up facts yourself. Ask only when the choice is the user's and a wrong
guess would mean rewriting most of the plan. That is rarely more than three
questions and often none. For everything else, take your recommendation, list
it as an assumption the user can change, and write the plan. Leave spending,
irreversible steps and promises to customers as open decisions with a
recommendation, not as assumptions.

Ask in rounds. A round holds the questions that can be answered now; keep one
that depends on another open answer for the next round. Number each question
and give your recommended answer with its reason. Word the question so that
"yes" accepts the recommendation, then wait:

```text
1. <question>
   → Recommended: <answer>. <why>
```

Keep to the scope the user gave. When an answer needs something to look at,
such as a layout, propose the smallest sample instead of asking again.

When the user asks to be questioned or grilled, cover every branch of the
decision, up to five questions a round, and work out each round from the
last answers. Finish by listing what was decided and ask whether it is right
before writing the plan.

## 4. Set criteria, compare options, then phase

Set acceptance criteria before phases. Specify inputs, method, expected
observation, failure condition and what the observation proves. Observe
behavior when the criterion concerns behavior. Match conditions and identify
checks needing time or later access. Compare viable
options, including keeping the current state, and recommend how to close the
gap. For an assumption that could change the choice, give the smallest
check and the decision for each outcome.

Give each phase a deliverable, owner, effort, prerequisites and exit
evidence. Reconcile totals with capacity. When replacing a working process,
name the decision owner, switch and recovery triggers, and how to preserve
work created during transition. Ask "This failed in a month: why?" and pair
credible failures with prevention or recovery. Consider destructive steps,
partial completion, lost access and stale observations where relevant.

## 5. Write one plan

Write in the reader's language. Lead with the recommendation, then give the
goal and non-goals, graded current state, options and reasoning, acceptance
criteria, phases, risks and evidence gaps. List the assumptions taken for the
user and any decisions still open, each with a recommended answer. For a small
plan, leave out the parts with nothing to say.

Put a plan that fits in the reply in the reply itself. For a longer one, use the
project's existing notes folder when authorized to add repository files;
otherwise use the system temporary folder (`$TMPDIR` or `/tmp` on macOS and Linux, `$env:TEMP` on Windows), as in `cat-research`. Honor a requested
output path. Do not add files to a repository unless the user asked for that.
Keep secrets, personal data and private absolute paths out of the document.

## 6. Verify and hand back

Read the finished plan cold and record a concrete walkthrough of its checks.
Make it possible to execute without the conversation. Reopen cited lines,
check the evidence grades, numbers, phase gates, totals and decisions, and
repair gaps. Mark unverified evidence and leave phase execution open.

For a plan in the reply, give the plan first. For a file, return a
phone-readable summary, the artifact path and any exact resume point
(section, unresolved input and next action). For an authorized handoff, pass
the plan's file path and acceptance-criteria section to `cat-mode`; pass the file
path and unknowns to `cat-research`. Do not copy content or auto-start a harness.

[Sources and licenses](references/sources.md).
