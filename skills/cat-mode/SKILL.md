---
name: cat-mode
description: >-
  Say what you want in your own words. Picks the way to work and proves the
  result with check commands. Use only for an explicit /cat-mode, $cat-mode or
  캣모드 (cat mode) request, not ordinary coding, planning or session resumption.
disable-model-invocation: true
hooks:
  Stop:
    - hooks:
        - type: prompt
          prompt: |
            A /cat-mode task is open in this session. From the hook input and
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

# cat-mode

## 1. Pick the way to work

Do one bounded task yourself within the user's permissions and project rules.
Before using any tool, say what you understood and what will be different when
done, in the user's language and plain words, without skill, file or playbook
names. If several meanings fit, take one that loses nothing and name it now and
in the final message. Take the first row that fits each result; never ask which.

| The user wants | Open |
| --- | --- |
| Something small: the request already settles the exact edit or lookup | nothing, do it now |
| Only an answer: how, why, which one, what people say | [cat-research](../cat-research/SKILL.md) |
| Only a plan, or help deciding before work starts | [cat-plan](../cat-plan/SKILL.md) |
| A screen built, restyled or reviewed | [cat-design](../cat-design/SKILL.md) |
| Text for other people to read | [cat-write](../cat-write/SKILL.md) |
| Something broken to work, even if they only report it | [bug fix](playbooks/bug-fix.md) |
| Something that is not possible yet | [new feature](playbooks/feature.md) |
| Cleaner structure, same behavior | [refactoring](playbooks/refactoring.md) |
| The same result, faster | [performance](playbooks/performance.md) |

Deliver only what was asked: an answer or a plan changes no code. If no row or
file fits, use another installed skill or this page. Keep literal names, paths,
formats and counts. Infer the rest; ask only when missing information blocks you.

## 2. Observable completion criteria

Before the first edit, set each criterion as a check command and expected result:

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

In the final report, cite each criterion's command and actual output or the
observation on the requested surface. Name failures and unverified evidence,
including any earlier state or environment you could not observe. Call a task
complete only when its required criteria are proven.

## Only when needed

- **Handoff.** When another session or agent will continue the work, or you
  are resuming one, use [run records](references/run-records.md).
- **Independent review.** For hard work (many files, a shared interface, a
  deployment), ask a separate reviewer only what is missing against the
  completion criteria; see [independent review](references/independent-review.md).

[Sources and licenses](references/sources.md).
