# Sources and licenses

The method adapts ideas from mattpocock/skills `research` and pstack
`how`/`why` (both MIT).

These parts were rewritten and shortened from:

- [Hermes Agent `grounded-citations`](https://github.com/NousResearch/hermes-agent/blob/17dd6f4319c3f0cb11a77446cddd0488ec4fa62f/skills/research/grounded-citations/SKILL.md),
  [`reddit-reading`](https://github.com/NousResearch/hermes-agent/blob/17dd6f4319c3f0cb11a77446cddd0488ec4fa62f/optional-skills/social-media/reddit-reading/SKILL.md)
  and [`blocked-page-recovery`](https://github.com/NousResearch/hermes-agent/blob/17dd6f4319c3f0cb11a77446cddd0488ec4fa62f/skills/web/blocked-page-recovery/SKILL.md)
  ([MIT](https://github.com/NousResearch/hermes-agent/blob/17dd6f4319c3f0cb11a77446cddd0488ec4fa62f/LICENSE)):
  reading a page before citing it, separate origins, opinion apart from
  measurement, dated archive copies.
- [lazycodex `ulw-research`](https://github.com/code-yeongyu/lazycodex/blob/d8b5ae8bd067b81067e1abd0d42eef03471a3a93/plugins/omo/skills/ulw-research/SKILL.md)
  ([MIT](https://github.com/code-yeongyu/lazycodex/blob/d8b5ae8bd067b81067e1abd0d42eef03471a3a93/LICENSE)):
  searching for counterevidence, and following leads until sources repeat.

Oh My Pi (MIT) code at `6259f67` informed three rules: block pages that
answer HTTP 200
([`wall.rs`](https://github.com/can1357/oh-my-pi/blob/6259f6795b7c0f28665ff973957047270044e850/crates/web/src/wall.rs)),
Discourse topics
([`discourse.rs`](https://github.com/can1357/oh-my-pi/blob/6259f6795b7c0f28665ff973957047270044e850/crates/web/src/sites/discourse.rs))
and Markdown copies of docs
([`reader.rs`](https://github.com/can1357/oh-my-pi/blob/6259f6795b7c0f28665ff973957047270044e850/crates/web/src/reader.rs)).
The routes were tested on 2026-12-23.

The upstream citation scripts, required worker teams and report formats were
left out.
