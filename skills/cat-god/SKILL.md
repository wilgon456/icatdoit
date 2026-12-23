---
name: cat-god
description: >-
  Use only for an explicit /cat-god or 갓모드 (God mode) request. Carry one
  bounded task to completion against observable criteria, each checked by a
  command, and report the actual commands and output as evidence. Ordinary
  coding, planning and session resumption do not trigger it.
disable-model-invocation: true
hooks:
  Stop:
    - hooks:
        - type: prompt
          prompt: |
            A /cat-god task is open in this session. From the hook input and
            the conversation, judge whether this turn may end.
            $ARGUMENTS

            ok true, any one of:
            - Every completion criterion of the latest task is reported with
              the actual result of a check that ran after the last change it
              covers.
            - Only the user can move it on: a choice the request left open, a
              permission that was refused, a blocker they must clear.
            - Background work is still running.
            - The user cancelled the task or moved on to something else.
            - The agent was already sent back once for this criterion and
              ended again without a new check result.

            ok false, for example:
            - Asked to fix a bug, it ends with "Found the cause. Shall I fix
              it?" The request already gave that permission.
            - It fixed one of two defects and offers the other as a follow-up.
            - It edited the file again after the last passing check.
            - It says a criterion is met from reading the code.
            With ok false, name the unmet or unchecked criterion in one
            sentence.
---

# cat-god

Do one bounded task yourself within the user's permissions and project rules.

## 1. Goal and scope

State the goal and what is in and out of scope in a few lines. Keep literal
names, paths, formats and counts from the request. Infer routine details; ask
only when missing information blocks the work.

## 2. Observable completion criteria

Before changing anything, write each criterion as one check command and the
result it must produce:

```text
- [ ] <criterion> — `<command>` → <expected output or exit status>
```

Use existing project checks. For results observable only on a surface such as
a rendered page or installed app, name what you will open and what it must
show. For analysis or writing, inspect the deliverable itself.

The task stays open until every criterion is proven. In Claude Code this
skill's Stop hook checks that when a turn ends. Where a `create_goal` tool
exists (Codex), register the goal and these criteria with it now; invoking
this skill is the user's explicit request to do so. Mark the goal complete
only when every criterion is proven.

## 3. Work, checking each criterion

For a reproducible bug, record the original symptom and failure reason from
an existing check, reproduction or failure record. Verify the same scenario
after the fix without reverting the user's work.

Run each affected check after the last relevant edit and compare its actual
result with the criterion. An unrelated passing test proves only its own
scope. For a shared rule or changed output, trace it to the consumers it
affects and verify those paths.

When a check fails, fix the cause and recheck against the same criterion. If
two fixes based on the same premise fail under the same conditions, pause.
Name the premise, make an observation that could disprove it, then decide
whether the approach still fits the evidence.

Ask first only before spending money, irreversible deletion, account-security
changes, or pushing, publishing, deploying or sending something the user did
not ask for.

## 4. Report with evidence

For each criterion, cite the command and actual output or the observation on
the requested surface. Name failures and unverified evidence, including any
earlier state or environment you could not observe. Call a task complete
only when its required criteria are proven.

## Only when needed

- **Handoff.** When another session or agent will continue the work, or you
  are resuming one, use [run records](references/run-records.md).
- **Independent review.** For hard work (many files, a shared interface, a
  deployment), ask a separate reviewer only what is missing against the
  completion criteria; see [independent review](references/independent-review.md).

[Sources and licenses](references/sources.md).
