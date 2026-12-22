# Compatibilidade entre ferramentas — Catalyst Method

> Verificada em 2026-12 (linha do Devin CLI em 2026-12-22). Ferramentas mudam rápido: confirme na documentação oficial ao adotar
> e atualize a data a cada revisão (regra de manutenção da seção 13.2 do CATALYST.md).

| Ferramenta | Lê AGENTS.md | Lê `.agents/skills/` |
|---|---|---|
| Devin CLI | Sim (também lê CLAUDE.md como regra) | Sim; aceita `model` e `triggers` no SKILL.md; também lê `.devin/skills`, `.claude/skills`, `.github/skills` e `.codex/skills` |
| Codex | Sim | Sim |
| GitHub Copilot / VS Code | Sim | Sim |
| Cursor | Sim | Sim |
| Gemini CLI | Com configuração | Sim |
| Claude Code | Sim (v2.1.277+), se não houver CLAUDE.md | Não: usa `.claude/skills/` (cópia ou link) |
| Grok CLI | Sim | Verificar |

---

*Catalyst Method © 2026 Ricardo Vieira Soares. Licenciado sob a [Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br).*
