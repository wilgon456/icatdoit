# Sources and licenses

Upstream guides and licenses are listed in [vendor sources](../vendor/SOURCES.md).

The first-screen, section-planning, copied-block, specificity and copy-tell
guidance adapts Leonxlnx's [Taste Skill](https://github.com/Leonxlnx/taste-skill/tree/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb)
([MIT](../vendor/taste-skill/LICENSE)) and Paul Bakaus's
[Impeccable](https://github.com/pbakaus/impeccable/tree/ba1ff6f68a9f5ac8b0ef3275214765a0ec41a83f)
([Apache-2.0](../vendor/impeccable/LICENSE)). The text was shortened and
rewritten; the [adapted guidance table](../vendor/SOURCES.md#adapted-guidance)
maps each part to its source files.

Review scope and action evidence
draw on Garry Tan's [gstack qa-only 1.0.0](https://github.com/garrytan/gstack/blob/735065bcd832f862d73feb5e9f8bbc9199a572eb/qa-only/SKILL.md.tmpl) ([MIT](https://github.com/garrytan/gstack/blob/735065bcd832f862d73feb5e9f8bbc9199a572eb/LICENSE))
and Lauren Tan's pstack v0.15.51 [verification skill](https://github.com/cursor/plugins/blob/04a5bf5f4f06732e9802b35828ba074a2c94676c/pstack/skills/create-verification-skill/SKILL.md)
([MIT](https://github.com/cursor/plugins/blob/04a5bf5f4f06732e9802b35828ba074a2c94676c/pstack/LICENSE)). The short skill followed by conditional references
draws on Oh My Pi v19.5.1 [semantic compression](https://github.com/can1357/oh-my-pi/blob/79f8e4dc7fa2896ad049674eb65e46fb9105832a/.omp/skills/semantic-compression/SKILL.md)
([MIT](https://github.com/can1357/oh-my-pi/blob/79f8e4dc7fa2896ad049674eb65e46fb9105832a/LICENSE)).

Several `design-check` rules were written after reading the page detector in Yeongyu Kim's
[oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent/tree/68d298948374f2a550dc4138df2317b7c96139ec/packages/shared-skills/skills/frontend/scripts/detect)
(Apache-2.0, itself derived from Impeccable): contrast behind overlapping layers and placeholders, scroll-box
overlap, text past its painted box, uncaught script errors and unrevealed text
with its reporting threshold. The code here is a separate implementation that
compares two captures instead of modelling the layers.
