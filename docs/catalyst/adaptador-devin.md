# Adaptador Catalyst - Devin CLI
> Mapeia o Catalyst Method v0.3 para o Devin CLI.
> Verificado em 2026-12-21 em docs.devin.ai (seções CLI: rules, skills, hooks,
> permissions, commands). Carregado sob demanda: o AGENTS.md aponta para cá em 1 linha.
> Teste de aceite (2026-12-21): leitura do `.env` bloqueada pela permissão deny: OK.

## 1. Regras
- Lê como regras sempre ativas: `AGENTS.md`, `AGENTS.local.md`, `AGENT.md`,
  `.devin/rules/*.md`, `.devin/global_rules.md` e também `CLAUDE.md`.
- Importa por padrão regras de outras ferramentas (Cursor, Windsurf, Claude).
  Desligar em `.devin/config.json` -> `read_config_from` (cursor, windsurf e claude
  em `false`; `agents_standard` fica `true`, pois é ele que lê o AGENTS.md).
- Não existir `CLAUDE.md` no projeto: o Devin também o leria como regra (13.3).
- Conferir regras carregadas: `devin rules list`.

## 2. Skills
- Lê `.agents/skills/<nome>/SKILL.md` direto (formato aberto). Não precisa de cópia.
- Campos extras aceitos: `model`, `argument-hint`, `allowed-tools`, `permissions`,
  `triggers`, `subagent`, `agent`.
- `model` fixa o nível da skill (mesmos valores de `--model`).
- `triggers: [user]` impede o agente de chamar a skill sozinho: usar em `aprovar`
  e `fechar` (o humano dispara, seção 3.3).
- Com `subagent: true` ou `agent:`, `allowed-tools` e `permissions` NÃO se aplicam.
- Invocar: `/nome` na sessão. Conferir: `devin skills list`.

## 3. Proteções
- Permissões em `.devin/config.json` -> `permissions` (`allow`, `ask`, `deny`).
  Ordem de checagem: deny, depois ask, depois allow; sem regra, o Devin pergunta.
- Ajustes pessoais em `.devin/config.local.json` (fora do git).
- Hooks em `.devin/hooks.v1.json` (formato compatível com Claude Code).
  Pré-hook bloqueia a ação saindo com código 2. Conferir na sessão: `/hooks`.
- VERIFICAR: nome exato do evento de fim de turno para o portão de testes.

## 4. Níveis de modelo
| Nível | Modelo no plano | Valor em `model` / `/model` | Custo |
|---|---|---|---|
| N1 | SWE-2.1 High | `swe-2-1-high` | Gratuito (contexto 262K) |
| N2 | Claude Sonnet 5.6 Medium | `claude-sonnet-5-6-medium` | US$ 2 entrada / US$ 10 saída por 1M tokens (contexto 1M) |
| N3 | Claude Opus 5.6 Medium | `claude-opus-5-6-medium` | US$ 4 entrada / US$ 20 saída por 1M tokens (contexto 1M) |
- Entrada em cache custa 20x menos (US$ 0,10 e US$ 0,20): sessões curtas e AGENTS.md
  estável aproveitam o cache (P8).
- O esforço faz parte do nome do modelo: cada variante (low, medium, high, xhigh,
  max) é um id próprio. Fixar o id na skill fixa modelo e esforço juntos.
- Fora dos níveis: Claude Fable 5.2 (mais capaz e mais caro), só quando o N3 não
  resolver; Adaptive (escolhe sozinho) não é usado, pois esconde custo e modelo.
- Teste inicial: mesma spec em N2 e N3; se o N2 vencer, ele vira N3.

## 5. Higiene de contexto
| Ação | Comando |
|---|---|
| Limpar | `/clear` (ou `/new`) |
| Compactar | `/compact` |
| Ver uso do contexto | `/context` |
| Medir consumo | `/usage` e `/session-stats` |
| Retomar sessão | `/resume [id]`, ou `devin -c` no terminal |
| Trocar modelo | `/model <nome>` |

## 6. Subagentes
- Perfis prontos: `subagent_explore` (busca) e `subagent_general`.
- Perfis próprios em `.devin/agents/<nome>/AGENT.md`.
- Modelo padrão dos subagentes: `subagent_model` na configuração do usuário.
  Definir como o modelo N1, para buscas baratas (seção 6.4).

## 7. Pegadinhas (2026-12-21)
- Importação de outras ferramentas vem ligada por padrão: desligar no dia 1.
- `CLAUDE.md` vira regra no Devin: não manter no projeto.
- Skill como subagente ignora `allowed-tools`: restringir pelo perfil (`agent:`).
- Valores de `model` dependem do plano: conferir com `devin models list`
  (a lista completa é longa; filtrar pelo nome da família).
- Windows: configuração do usuário em `%APPDATA%\devin\`, não em `~/.config/devin/`.
