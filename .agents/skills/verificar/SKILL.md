---
name: verificar
description: Roda o harness e revisa o diff contra a constituição e a spec, para o
  humano decidir. Use em Engineering antes do commit.
model: swe-2-1-high
---
1. Rode `ruff check .` e `python tools/harness.py`; guarde só o resumo.
2. Liste as mudanças: `git status` e `git diff HEAD`, incluindo arquivos novos.
3. Siga os passos de `.agents/skills/verificar-guardrails/SKILL.md`.
4. Compare o diff com a spec e as tasks: algo faltando, algo fora do escopo,
   regra sem teste, teste apagado, pulado ou afrouxado.
5. Responda em até 10 linhas: harness (verde/vermelho), violações com
   arquivo:linha, desvios da spec e pontos que o humano deve olhar.
   Harness vermelho ou violação: entrega bloqueada.

Não faz:
- Não aprova a própria saída: a aprovação é humana.
- Não corrige nem commita: só relata.
