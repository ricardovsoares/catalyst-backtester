# Catalyst Backtester

Backtester de estratégias de investimento com ações dos EUA sobre dados históricos
diários: mostra, de forma reproduzível, quanto uma estratégia teria rendido e com qual
risco no caminho.

> **Simulação, não recomendação.** Este projeto só simula estratégias sobre dados
> históricos. Não se conecta a corretora, não envia ordens e não é recomendação de
> investimento. Resultado passado não garante resultado futuro.

## Projeto de referência do Catalyst Method

Este repositório é o exemplo público de uso do
[Catalyst Method](https://github.com/ricardovsoares/catalyst-method), metodologia de
desenvolvimento assistido por agentes de IA com governança. Ele foi construído do zero
seguindo o roteiro de iniciantes da metodologia, com o Devin CLI como agente, e
documenta como cada passo foi feito:

| Para ver | Onde |
|---|---|
| Decisões iniciais (problema, dados, riscos, níveis de modelo) | [`docs/c1-decisoes.md`](docs/c1-decisoes.md) |
| Regras inegociáveis do projeto | [`CONSTITUICAO.md`](CONSTITUICAO.md) |
| Regras que o agente lê em toda sessão | [`AGENTS.md`](AGENTS.md) |
| Os pedidos enviados ao agente em cada passo | [`docs/pedidos/`](docs/pedidos/) |
| Um aceite de risco com prazo (vulnerabilidade sem correção) | [`specs/ops/aceite-cve-pillow/spec.md`](specs/ops/aceite-cve-pillow/spec.md) |
| Como a metodologia roda no Devin CLI | [`docs/catalyst/adaptador-devin.md`](docs/catalyst/adaptador-devin.md) |
| A trilha de auditoria (cada mudança por PR, com referência) | Histórico de commits e PRs |

Versão do método em uso: `CATALYST.md` v0.4 (rascunho).

## Situação

- [x] Dia 1 (letramento C2): constituição, AGENTS.md, adaptador, harness com
  segurança e skills padrão
- [ ] Discovery do painel com dados sintéticos
- [ ] Cristalização e Engineering: dados reais, estratégia e métricas

## Como rodar o harness

Requer Python e Git. Com o ambiente virtual ativado:

```bash
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# Linux e macOS:        source .venv/bin/activate
pip install -r requirements-dev.txt
python tools/harness.py
```

O harness roda, em ordem, lint, formatação, varredura de segredos, auditoria de
vulnerabilidades (precisa de internet) e testes, e para no primeiro erro. O arquivo
`requirements-lock.txt` foi gerado no Windows e pode divergir em outros sistemas
(limitação registrada na spec do aceite de risco).

## Licença

- Código: [MIT](LICENSE).
- Metodologia (`CATALYST.md` e `docs/catalyst/`): Catalyst Method © 2026 Ricardo
  Vieira Soares, sob
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt-br).
