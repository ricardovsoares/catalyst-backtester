---
name: aprovar
description: Consolida um V-xx de Discovery já aceito pelo humano nos documentos,
  roda guardrails e harness e propõe a mensagem de commit. Disparada só pelo humano.
argument-hint: "<V-xx>"
model: claude-sonnet-5-6-medium
triggers: [user]
---
1. Antes de qualquer coisa, confira a branch: `git branch --show-current`. Se for a
   principal (`main`), pare e avise.
2. Confirme qual V-xx foi aceito; se não estiver claro, pergunte e pare.
3. Leia as linhas desse V-xx no Log de rodadas de `specs/001-backtester/discovery.md`.
4. Consolide no changelog, spec, contrato e manual: só o que mudou.
5. Siga os passos de `.agents/skills/verificar-guardrails/SKILL.md`.
6. Rode `ruff check .` e `python tools/harness.py`.
   Violação ou harness vermelho: pare e relate.
7. Confira `git status` e `git diff`. Não faça commit: mostre o resumo do `git status`,
   proponha a mensagem de commit, só com os arquivos do V-xx, com as linhas
   `Ref: <V-xx>` e `Assistido-por: <agente>`, e pare.
8. Responda em até 10 linhas, além do resumo e da mensagem: V-xx, documentos
   alterados, harness.

Não faz:
- Não abre novo V-xx.
- Não reescreve o Log de rodadas (append-only).
- Não faz commit nem push; não publica sem confirmação humana.
