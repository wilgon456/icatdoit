# Sources and licenses

Choosing one playbook per kind of work, and the order inside the four files in
`playbooks/`, come from the poteto-mode skill of pstack 0.15.51 at commit
`aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb`:
[SKILL.md](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/poteto-mode/SKILL.md),
[bug fix](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/poteto-mode/playbooks/bug-fix.md),
[feature](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/poteto-mode/playbooks/feature.md),
[refactoring](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/poteto-mode/playbooks/refactoring.md),
[perf issue](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/poteto-mode/playbooks/perf-issue.md).
[MIT License](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/LICENSE),
Copyright (c) 2026 Lauren Tan. The steps are shortened and rewritten for Claude
Code and Codex; no sentences were copied. Cursor-only tools, calls to other
pstack skills, model assignments and pull request steps are left out.

The verification guidance draws on Hermes Agent (Nous Research) v1.0.2 and
OmO (Yeongyu Kim) v5.1.106.
[Hermes test-driven development 1.1.0, adapted from obra/superpowers](https://github.com/NousResearch/hermes-agent/blob/750c82d8c6ea29fe0d431cd71d4baef86692eb64/skills/software-development/test-driven-development/SKILL.md),
[Hermes MIT license](https://github.com/NousResearch/hermes-agent/blob/750c82d8c6ea29fe0d431cd71d4baef86692eb64/LICENSE),
[OmO Codex ulw-loop](https://github.com/code-yeongyu/oh-my-openagent/blob/2ea7f380172dc794f239bc93a38e722e75f3a995/packages/omo-codex/plugin/components/ulw-loop/skills/ulw-loop/SKILL.md),
[ulw-loop component MIT license](https://github.com/code-yeongyu/oh-my-openagent/blob/2ea7f380172dc794f239bc93a38e722e75f3a995/packages/omo-codex/plugin/components/ulw-loop/LICENSE).
The failed-premise and consumer checks draw on Lauren Tan's pstack v0.15.51
([premise](https://github.com/cursor/plugins/blob/04a5bf5f4f06732e9802b35828ba074a2c94676c/pstack/skills/principle-attack-the-premise/SKILL.md),
[blast radius](https://github.com/cursor/plugins/blob/04a5bf5f4f06732e9802b35828ba074a2c94676c/pstack/skills/blast-radius/SKILL.md), [MIT](https://github.com/cursor/plugins/blob/04a5bf5f4f06732e9802b35828ba074a2c94676c/pstack/LICENSE))
and Oh My Pi v19.5.1 ([reviewer](https://github.com/can1357/oh-my-pi/blob/79f8e4dc7fa2896ad049674eb65e46fb9105832a/packages/coding-agent/src/prompts/agents/reviewer.md),
[MIT](https://github.com/can1357/oh-my-pi/blob/79f8e4dc7fa2896ad049674eb65e46fb9105832a/LICENSE)).

Holding the task open until its criteria are proven follows OmO v5.1.183's
[ultrawork directive](https://github.com/code-yeongyu/oh-my-openagent/blob/f9ef7ae8e8e861cbaf14d7b123d7b822e3bbfeca/packages/omo-codex/plugin/components/ulw-loop/directive.md) and
[stop-resume hook](https://github.com/code-yeongyu/oh-my-openagent/blob/f9ef7ae8e8e861cbaf14d7b123d7b822e3bbfeca/packages/omo-codex/plugin/components/ulw-loop/src/stop-resume-hook.ts)
([MIT](https://github.com/code-yeongyu/oh-my-openagent/blob/f9ef7ae8e8e861cbaf14d7b123d7b822e3bbfeca/packages/omo-codex/plugin/components/ulw-loop/LICENSE)). No text or code was copied. The Claude Code version is a
[skill Stop hook](https://code.claude.com/docs/en/hooks#hooks-in-skills-and-agents).
Its rules for asking permission again, one retry without progress and examples
over prose follow Oh My Pi's
[stop judge](https://github.com/can1357/oh-my-pi/blob/6259f6795b7c0f28665ff973957047270044e850/packages/coding-agent/src/prompts/judge/unexpected-stop.json)
and [turn recovery](https://github.com/can1357/oh-my-pi/blob/6259f6795b7c0f28665ff973957047270044e850/packages/coding-agent/src/session/turn-recovery.ts)
([MIT](https://github.com/can1357/oh-my-pi/blob/6259f6795b7c0f28665ff973957047270044e850/LICENSE)).
