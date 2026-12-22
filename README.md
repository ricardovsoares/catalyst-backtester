<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/catalyst-logo-escuro.png">
    <img src="assets/catalyst-logo-claro.png" width="440" alt="Catalyst Method">
  </picture>
</p>

<p align="center">
  <a href="https://doi.org/10.5281/zenodo.25498374"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.25498374.svg" alt="DOI 10.5281/zenodo.25498374"></a>
  <a href="https://creativecommons.org/licenses/by/4.0/deed.pt-br"><img src="https://img.shields.io/badge/licen%C3%A7a-CC%20BY%204.0-lightgrey.svg" alt="Licença CC BY 4.0"></a>
</p>

<p align="center">
  Desenvolvimento de software assistido por agentes de IA, com velocidade e governança.<br>
  Para quem está começando com agentes e para times que querem adotá-los com segurança.
</p>

---

## O problema

Com agentes de IA, o código sai em minutos. Sem método, sai também sem rastreabilidade,
sem testes confiáveis e com custo que ninguém mede. O Catalyst Method organiza esse
trabalho sem tirar a velocidade.

## Como funciona, em 3 passos

1. **Discovery:** você explora rápido com o agente (protótipos, rodadas de ajustes),
   registrando cada decisão e sem tocar em produção.
2. **Cristalização:** quando a ideia fica séria (dados reais, produção, regra de
   negócio), você para e escreve uma spec.
3. **Engineering:** com a spec aprovada, o agente escreve primeiro o teste e depois o
   código. Nada entra sem o harness verde e sem você entender o que aprovou.

Vale para front-end, back-end e API, mobile, infraestrutura em nuvem e dados, com
qualquer agente (Claude Code, Codex, Cursor, GitHub Copilot, Devin, Grok CLI e outros).

## Por onde começar

| Se você... | Leia |
|---|---|
| Nunca trabalhou com agentes de IA | [Guia de letramento](docs/catalyst/letramento.md), começando pela Parte A e pelo projeto de treino (C0) |
| Quer entender a metodologia completa | [CATALYST.md](CATALYST.md) |
| Usa outra linguagem que não Python | [Harness por ecossistema](docs/catalyst/ecossistemas.md) |
| Vai configurar um agente específico | [CATALYST.md, seção 13](CATALYST.md#13-adaptadores-por-agente) e a [tabela de compatibilidade](docs/catalyst/compatibilidade.md) |

## Estrutura deste repositório

```
CATALYST.md                        a metodologia
docs/catalyst/letramento.md        guia para iniciantes
docs/catalyst/compatibilidade.md   quais agentes leem AGENTS.md e skills
docs/catalyst/ecossistemas.md      ferramentas do harness por linguagem
docs/catalyst/adaptador-devin.md   exemplo de adaptador (Devin CLI)
assets/                            logo (claro e escuro) e símbolo
```

## Contribuindo

Sugestões e correções são bem-vindas: abra uma *issue* ou um *pull request*.
Atualizações da tabela de compatibilidade são as contribuições mais úteis, porque as
ferramentas mudam rápido.

## Como citar

Use o botão **"Cite this repository"** do GitHub (gerado a partir do arquivo
`CITATION.cff`) ou:

> Soares, Ricardo Vieira. *Catalyst Method: desenvolvimento assistido por IA com
> governança*. Versão 0.3, 2026. DOI: [10.5281/zenodo.25498374](https://doi.org/10.5281/zenodo.25498374).

## Licença

[Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br).
Você pode copiar, distribuir e adaptar este material para qualquer fim, desde que dê o
crédito ao autor, inclua o link da licença e indique se fez alterações.

© 2026 Ricardo Vieira Soares.
