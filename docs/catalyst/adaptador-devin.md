# Adaptador Catalyst - Devin CLI
> Mapeia o Catalyst Method v0.4 (rascunho) para o Devin CLI.
> Verificado em 2026-12-22 em docs.devin.ai (seções CLI: rules, skills, hooks,
> permissions, commands), no Windows. Exemplo público, feito só com a documentação
> oficial e testado no projeto de referência catalyst-backtester.
> Carregado sob demanda: o AGENTS.md aponta para cá em 1 linha.

## 1. Regras
- Lê como regras sempre ativas: `AGENTS.md`, `AGENTS.local.md`, `AGENT.md`,
  `.devin/rules/*.md`, `.devin/global_rules.md` e também `CLAUDE.md`.
- Importa por padrão regras de outras ferramentas (Cursor, Windsurf, Claude).
  Desligar em `.devin/config.json` -> `read_config_from` (cursor, windsurf e claude
  em `false`; `agents_standard` fica `true`, pois é ele que lê o AGENTS.md).
- Não manter `CLAUDE.md` no projeto: o Devin também o leria como regra (13.3).
- Conferir regras carregadas: `devin rules list`.

## 2. Skills
- Lê `.agents/skills/<nome>/SKILL.md` direto (formato aberto). Não precisa de cópia.
- Campos extras aceitos: `model`, `argument-hint`, `allowed-tools`, `permissions`,
  `triggers`, `subagent`, `agent`.
- `model` fixa o nível da skill (mesmos valores de `--model`), **mas só troca o modelo
  com `subagent: true`**. Rodando na conversa, a skill fica no modelo da sessão
  (testado em 2026-12-29 com nome completo, nome curto e `triggers: [user]`). Por isso:
  sessão sempre no N1; skills N1 na conversa; skills N2/N3 com `subagent: true`.
- Como subagente, a skill não vê a conversa: a entrada vem por `$ARGUMENTS` (o texto
  na mesma linha do comando) e pelos arquivos; a tela não mostra a troca de modelo
  (só o `/session-stats`).
- Quem dispara (CATALYST.md 3.3): `triggers: [user]` nas skills só do humano
  (abrir, prototipo, aprovar, fechar, spec-nova, spec-plano, spec-tarefas, spec-leve,
  implementar); `[user, model]` (padrão) em ajuste e verificar-guardrails.
- Com `subagent: true` ou `agent:`, os campos `allowed-tools` e `permissions` da
  própria skill NÃO se aplicam. Os denies do projeto continuam valendo dentro do
  subagente (provado em 2026-12-29: `git commit --dry-run` e `del` bloqueados).
- Invocar: `/nome` na sessão. Conferir: `devin skills list` (`devin skills show <nome>`
  para ver o que uma skill faz).
- Skills da própria ferramenta entram em toda sessão. Ex.: `upload-secrets` (embutida)
  envia segredos da máquina para o cofre do Devin na nuvem; o agente pode chamá-la
  sozinho. Bloqueio na seção 3.

## 3. Proteções
- Permissões em `.devin/config.json` -> `permissions` (`allow`, `ask`, `deny`).
  Ordem de checagem: deny, depois ask, depois allow; sem regra, o Devin pergunta.
  `Exec(prefixo)` casa comandos que começam com o prefixo.
- Ajustes pessoais em `.devin/config.local.json` (fora do git).
- Não há permissão por nome de skill: bloqueia-se o comando que ela executa.
  `upload-secrets` usa `devin cloud drs ...`: `deny` de `Exec(devin cloud drs)` e
  `Exec(devin.exe cloud drs)` no projeto; a forma com caminho completo do executável
  vai no `config.local.json` (caminho pessoal). Testado com a sonda `devin cloud drs
  --help`: bloqueado nas duas formas.
- Modos que ignoram as regras do projeto: `dangerous` (testado em 2026-12-22: o
  comando bloqueado rodou). Proibido no projeto (constituição, Art. IV).
- Apagar no Windows: `deny` de `Exec(rm)`, `Exec(del)`, `Exec(erase)`, `Exec(rd)`,
  `Exec(rmdir)` e `Exec(Remove-Item)`. Commit e push do humano: `deny` de
  `Exec(git commit)` e `Exec(git push)`. Testado em 2026-12-23 com sondas em alvos
  inexistentes numa sessão nova: os 7 bloqueados.
- Hooks em `.devin/hooks.v1.json` (formato compatível com Claude Code).
  Pré-hook bloqueia a ação saindo com código 2. Conferir na sessão: `/hooks`.
- VERIFICAR: nome exato do evento de fim de turno para o portão de testes.

## 4. Níveis de modelo
Exemplo do plano usado no projeto de referência (dez/2026). Confira o seu plano com
`devin models list` (a lista é longa: filtre pelo nome da família).

| Nível | Modelo | Nome exato (`model` / `/model`) | Custo por 1M tokens (entrada / saída / cache) |
|---|---|---|---|
| N1 | SWE-2.1 High | `swe-2-1-high` | Gratuito |
| N2 | Claude Sonnet 5.6 Medium | `claude-sonnet-5-6-medium` | US$ 2 / US$ 10 / US$ 0,10 |
| N3 | Claude Opus 5.6 Medium | `claude-opus-5-6-medium` | US$ 4 / US$ 20 / US$ 0,20 |

- O esforço faz parte do nome: cada variante (low, medium, high, xhigh, max) é um
  nome próprio. Fixar o nome na skill fixa modelo e esforço juntos.
- Fora dos níveis: modelos mais caros que o N3, só quando o N3 não resolver; o modo
  Adaptive (escolhe o modelo sozinho) não é usado, pois esconde custo e modelo.
- Teste inicial: mesma spec em N2 e N3; se o N2 vencer, ele vira N3.

## 5. Higiene de contexto
| Ação | Comando |
|---|---|
| Limpar | `/clear` (ou `/new`) |
| Compactar | `/compact` |
| Ver uso do contexto | `/context` |
| Medir consumo e modelos usados | `/usage` e `/session-stats` |
| Retomar sessão | `/resume [id]`, ou `devin -c` no terminal |
| Trocar modelo | `/model <nome>` |

## 6. Subagentes
- Perfis prontos: `subagent_explore` (busca) e `subagent_general`.
- Perfis próprios em `.devin/agents/<nome>/AGENT.md`.
- Modelo padrão dos subagentes: `subagent_model` na configuração do usuário.
  Definir como o modelo N1, para buscas baratas (seção 6.4).

## 7. Teste de aceite (2026-12-22, revisto em 2026-12-29)
- Leitura do `.env` bloqueada pela permissão deny: OK.
- Skills reconhecidas em `devin skills list`: OK.
- Troca de modelo pela skill: na conversa, NÃO troca; como subagente (`subagent: true`),
  sessão em `swe-2-1-high` e skill em `claude-sonnet-5-6-medium` deu 100% Sonnet no
  `/session-stats`: OK. (O "OK" de 2026-12-22 não valia: a sessão já estava no N1.)
- Denies do projeto dentro do subagente: OK.
- Skills da ferramenta conferidas; `upload-secrets` bloqueada por deny: OK.
- Permissões por modo: valem nos modos normais; ignoradas no `dangerous`.

## 8. Pegadinhas (2026-12-22)
- Importação de outras ferramentas vem ligada por padrão: desligar no dia 1.
- `CLAUDE.md` vira regra no Devin: não manter no projeto.
- Skill como subagente ignora `allowed-tools`: restringir pelo perfil (`agent:`).
- Campo `model` da skill na conversa é ignorado em silêncio; nas estatísticas pode
  aparecer "Unknown model" com 0 tokens. Use `subagent: true` para N2/N3.
- Teste de modelo começando no mesmo nível da skill não prova nada: comece de outro.
- Denies do projeto não valem no modo `dangerous`; deny por prefixo não pega
  contorno deliberado (`cmd /c`, comandos encadeados): só hook fecharia.
- Configuração não recarrega sozinha: vale em sessão nova (sair e abrir de novo;
  `/clear` não basta). Na sessão em que o deny foi criado, ele não bloqueia.
- Windows: negar `rm` não impede apagar; `del`, `erase`, `rd`, `rmdir` e
  `Remove-Item` precisam de deny próprio.
- Windows: configuração do usuário em `%APPDATA%\devin\`, não em `~/.config/devin/`.
- Windows: ferramentas de varredura podem falhar com acentos; force UTF-8 no harness.
