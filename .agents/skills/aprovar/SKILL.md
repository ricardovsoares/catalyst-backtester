---
name: aprovar
description: Consolida um V-xx de Discovery já aceito pelo humano nos documentos,
  roda guardrails e harness e termina pedindo o /fechar. Disparada só pelo humano.
argument-hint: "<V-xx aceito>"
model: claude-sonnet-5-6-medium
subagent: true
triggers: [user]
---
Entrada: `$ARGUMENTS`
Você não vê a conversa: use só essa entrada e os arquivos. Se ela estiver vazia ou
faltar informação, pare e diga o que falta.

1. Antes de qualquer coisa, confira a branch: `git branch --show-current`. Se for a
   principal (`main`), pare e avise.
2. Confirme qual V-xx foi aceito; se não estiver claro, pare e diga o que falta.
3. Leia as linhas desse V-xx no Log de rodadas de `specs/001-backtester/discovery.md`.
4. Na tabela Decisões V-xx do `discovery.md`, marque o V-xx APROVADO e preencha a
   coluna Testes. Depois consolide só o que mudou:
   - Com spec existente: changelog, spec, contrato e manual.
   - Sem spec: só o `discovery.md`; a spec nasce na cristalização.
5. Siga os passos de `.agents/skills/verificar-guardrails/SKILL.md`.
6. Rode `ruff check .` e `python tools/harness.py`.
   Violação ou harness vermelho: pare e relate.
7. Confira `git status` e `git diff`. Não faça commit.
8. Responda em até 10 linhas: V-xx, documentos alterados, harness. Termine pedindo
   ao humano que rode o `/fechar`, que atualiza o Estado atual e prepara o commit.

Não faz:
- Não abre novo V-xx.
- Não cria documento novo.
- Não altera o Estado atual (`abrir` na abertura, `fechar` no fim da sessão).
- Não reescreve o Log de rodadas (append-only).
- Não faz commit nem push; não publica sem confirmação humana.
