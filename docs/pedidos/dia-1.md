# Pedidos do dia 1 - catalyst-backtester
> Pedidos reais enviados ao Devin CLI no dia 1, na ordem do letramento C2.
> Cada um segue as 5 partes de um bom pedido (letramento A9): objetivo, onde,
> critério de pronto, restrições e formato da resposta.
> Níveis (docs/catalyst/adaptador-devin.md): N1 swe-2-1-high, N2 claude-sonnet-5-6-medium,
> N3 claude-opus-5-6-medium.

## C2.3 - Constituição (N3: decisão de desenho)
```
/model claude-opus-5-6-medium
```
```
Objetivo: redigir a constituição do projeto.
Leia CATALYST.md seção 15 (só essa seção) e docs/c1-decisoes.md.
Crie CONSTITUICAO.md na raiz com:
- Cabeçalho: Status RASCUNHO, data de hoje.
- Artigos I a IX da seção 15, adaptados a este projeto.
- Artigos a partir do X para os riscos e regras do C1 (nunca enviar ordens
  reais, look-ahead, contrato de dados e manifesto, termos da fonte, aviso
  de simulação).
- Cada artigo com Regra, Verificação (teste ou checagem objetiva) e Exceção.
Restrições: até ~100 linhas; não crie nem altere nenhum outro arquivo.
Resposta: em até 10 linhas, liste os artigos e as dúvidas que tiver.
```
**Revisão humana:** 3 correções, todas inconsistências entre arquivos que o agente
não tinha como ver (exceção do Art. IV x permissão que nega `rm`; rodapé de commit do
Art. VIII x CATALYST.md 7.6; verificação impossível de automatizar no Art. XII).

## C2.3 - Correção pontual da constituição (N1: mudança mecânica)
```
/model swe-2-1-high
```
```
Em CONSTITUICAO.md, faça só estas mudanças:
1. Art. IV: Exceção passa a ser "nenhuma".
2. Art. VIII: troque Co-Authored-By por "Assistido-por: <agente>".
3. Art. XII, Verificação: troque "desdobramento não ajustado" por
   "salto de preço acima de 40% em um dia gera alerta para revisão humana".
Não altere mais nada. Responda em até 3 linhas.
```
**Depois:** `git diff CONSTITUICAO.md`, status APROVADA pelo humano, primeiro commit.

## C2.4 - AGENTS.md (N2: trabalho guiado por modelo, com regras)
```
/model claude-sonnet-5-6-medium
```
```
Objetivo: criar o AGENTS.md do projeto.
Leia docs/c1-decisoes.md, CONSTITUICAO.md e a seção C3 de
docs/catalyst/letramento.md (só o modelo do AGENTS.md).
Crie AGENTS.md na raiz seguindo esse modelo:
- Projeto em até 5 linhas e o domínio (dados + front-end, Python).
- Inegociáveis: um resumo de 1 linha por artigo da constituição,
  só os que o agente precisa lembrar sempre (segredos, ordens reais,
  look-ahead, snapshot, testes, aviso de simulação).
- Proibido, Como trabalhamos, Comandos (deixe <a definir> onde
  ainda não existe), Economia de contexto, Skills, Estado do trabalho.
- Agente em uso: docs/catalyst/adaptador-devin.md.
Restrições: entre 30 e 60 linhas; não copie textos inteiros de outros
arquivos, aponte para eles; não crie nem altere outros arquivos.
Resposta: em até 5 linhas, o número de linhas e o que ficou de fora.
```
**Revisão humana:** 46 linhas, aprovado. Dois `<a definir>` preenchidos à mão
(edição de duas palavras: não vale um turno do agente, letramento A10).

## C2.5 - Harness mínimo (N2)
```
/model claude-sonnet-5-6-medium
```
```
Objetivo: criar o ambiente Python e o harness mínimo (CATALYST.md 3.4).
Leia AGENTS.md e CONSTITUICAO.md (Art. V, VII e X).
1. Proponha, SEM instalar, as versões exatas (==) para
   requirements.txt (pandas, pyarrow, streamlit) e
   requirements-dev.txt (pytest, ruff). Aguarde meu "ok".
2. Depois do ok: crie a .venv (python -m venv .venv) e instale.
3. Crie tools/harness.py: um único comando que roda, em ordem,
   ruff check, ruff format --check e pytest, e para no primeiro erro.
4. Crie dois testes em tests/:
   - test_fumaca.py: importa pandas, pyarrow e streamlit.
   - test_constituicao.py: falha se requirements*.txt tiver SDK de
     corretora (Art. X; lista inicial: alpaca, ib_insync, ibapi,
     tradier, robin_stocks).
5. Rode o harness e mostre o resultado.
Restrições: não altere AGENTS.md nem CONSTITUICAO.md.
Resposta: em até 10 linhas, o comando do harness e o resultado.
```
**O que observar:** no passo 1 o agente tem que parar e esperar a aprovação das
versões (Art. V).
