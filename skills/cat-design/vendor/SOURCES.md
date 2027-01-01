# Vendored design skills

These files ship with `/cat-design` so the skill can read them without a second install. They stay out of the agent skill catalog: nested entries are named `GUIDE.md`, never `SKILL.md`.

Copies were taken on 2026-10-05; `web-design-guidelines/command.md` was refreshed on 2026-10-13 and `ui-ux-pro-max/data/ux-guidelines.csv` on 2026-12-23. All were compared line by line with the upstream path at the commit in the "Upstream commit" column (identical unless the last column says otherwise).

| Path | Upstream | Upstream commit | License | Local changes |
| --- | --- | --- | --- | --- |
| `frontend-design/` | https://github.com/anthropics/skills `skills/frontend-design` | `41bbe19d1a1a` (2026-09-03) | Apache-2.0 (`frontend-design/LICENSE.txt`) | none |
| `ui-ux-pro-max/` | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | `477bcb28c981` (2026-10-03) | MIT (`ui-ux-pro-max/LICENSE`) | `GUIDE.md`: the 11 `${CLAUDE_PLUGIN_ROOT}/.claude/skills/ui-ux-pro-max/scripts/search.py` command paths rewritten to `vendor/ui-ux-pro-max/scripts/search.py` (relative to this skill's directory, where the plugin variable is empty); `references/*.md`: `SKILL.md` renamed `GUIDE.md` in two sentences; v4.0.1 removed what `scripts/search.py` does not load: `scripts/tests/`, `scripts/validate_data.py` and the four `data/*.json` catalog and provenance files; `data/ux-guidelines.csv` alone is from `1752d28c14474ef8e2240e8732898e0fe8de7c71` (2026-12-22), with its 141 rules, the count in `GUIDE.md` (three places) and the 19 matching index lines in `references/quick-reference.md` from the same commit |
| `web-design-guidelines/GUIDE.md` | https://github.com/vercel-labs/agent-skills `skills/web-design-guidelines` | `ba46938889d4` (2026-01-16) | MIT (upstream README; that repo ships no LICENSE file) | removed in v4.0.1 |
| `web-design-guidelines/command.md` | https://github.com/vercel-labs/web-interface-guidelines `command.md` | `4ecfb9fb8d1d3b7009674869b3aaee2f904042e1` (2026-10-05) | MIT | pinned snapshot of the rules the guide above fetched at review time, so reviews work offline and do not change silently; refresh by re-fetching and updating this row |
| `hermes/design-md/` | https://github.com/NousResearch/hermes-agent `skills/creative/design-md` | `cae5c819565f` (2026-07-24) | MIT (`hermes/LICENSE`) | v4.0.1 removed `templates/starter.md` |
| `hermes/claude-design/` | https://github.com/NousResearch/hermes-agent `skills/creative/claude-design` | `d4c14011ebbc` (2026-06-30) | MIT (`hermes/LICENSE`) | none |
| `hermes/popular-web-designs/` | https://github.com/NousResearch/hermes-agent `skills/creative/popular-web-designs` | `98db898c0bd4` (2026-05-08) | MIT (`hermes/LICENSE`) | v4.0.1 removed `GUIDE.md`; `templates/` remains |
| `hermes/dogfood/` | https://github.com/NousResearch/hermes-agent `skills/software-development/dogfood` | `1c9433897c7b` (2026-08-08) | MIT (`hermes/LICENSE`) | none |

The upstream texts assume other runtimes: Hermes tools (`write_file`, `skill_view`, `browser_vision`, `generative-widgets`, cloudflared tunnels) and Claude plugin paths. `../SKILL.md` tells the agent to skip those sentences and use its own file and browser tools.

## Adapted guidance

No files from these two projects are bundled except their licenses. The passages below were selected, shortened and rewritten for this skill, with Korean examples added.

- Taste Skill: https://github.com/Leonxlnx/taste-skill at `bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb` (2026-12-17). MIT, Copyright (c) 2026 Leonxlnx (`taste-skill/LICENSE`).
- Impeccable: https://github.com/pbakaus/impeccable at `ba1ff6f68a9f5ac8b0ef3275214765a0ec41a83f` (2026-12-19). Apache-2.0, Copyright 2025 Paul Bakaus (`impeccable/LICENSE`). Its `NOTICE.md` covers platform references, fonts and consent rules that are not used here.

| Passage | Taste Skill source (`skills/`) | Impeccable source (`skill/reference/`) |
| --- | --- | --- |
| `../references/design-digest.md`, "The first screen"; opening question in `../references/review-checklist.md` | `taste-skill/SKILL.md`, `taste-skill/references/writing.md`, `taste-copywriting/SKILL.md` | `new-work.md`, `mode-persuade.md` |
| `../references/creative-workflow.md`, planning the sections of a public page | `taste-skill/references/sections.md` | none |
| Copied-block row in `../references/design-digest.md`; side-by-side heading question in `../references/review-checklist.md` | `taste-skill/references/copy-voice.md`, `taste-skill/references/copy-tells.md` | `layout.md` |
| `../references/copy-tells.md` | `taste-skill/references/copy-tells.md`, `taste-skill/references/copy-voice.md` | none |
| Specificity and competitor-name questions in `../references/review-checklist.md` | `taste-skill/references/copy-voice.md` | `critique.md` |
| `../scripts/measure.js`, short final lines in paragraphs, including Korean (independent implementation) | none | `straggler`, [Impeccable CLI 4.13.22](https://github.com/pbakaus/impeccable/tree/cli-v4.13.22) (engine 0.1.57, Apache-2.0) |

The `ai-repeated-block` check in `../scripts/` is new code. The idea of comparing headings across pages comes from Taste Skill's `taste-skill/scripts/copy-lint.mjs`.

Apart from the adapted passages above, written for this skill, under the repository's MIT license: `../references/design-digest.md` (a condensation of `frontend-design` and `hermes/claude-design`), `../references/review-checklist.md`, `../templates/DESIGN.md`, and everything under `../scripts/` (`design-check.mjs`, `measure.js`, the selftest and its fixtures).
