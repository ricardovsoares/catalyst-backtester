---
name: aprovar
description: Consolida um V-xx de Discovery já aceito pelo humano nos documentos,
  roda guardrails e harness e commita. Disparada só pelo humano.
argument-hint: "<V-xx>"
model: claude-sonnet-5-6-medium
triggers: [user]
---
1. Confirme qual V-xx foi aceito; se não estiver claro, pergunte e pare.
2. Leia as linhas desse V-xx no Log de rodadas de `specs/001-backtester/discovery.md`.
3. Consolide no changelog, spec, contrato e manual: só o que mudou.
4. Siga os passos de `.agents/skills/verificar-guardrails/SKILL.md`.
5. Rode `ruff check .` e `python tools/harness.py`.
   Violação ou harness vermelho: pare e relate, sem commitar.
6. Confira `git status` e `git diff`; commite só os arquivos do V-xx, citando o V-xx
   e com a linha `Assistido-por: <agente>`.
7. Responda em até 10 linhas: V-xx, documentos alterados, harness, commit.

Não faz:
- Não abre novo V-xx.
- Não reescreve o Log de rodadas (append-only).
- Não faz push nem publica sem confirmação humana.
