# Harness por ecossistema - Catalyst Method
> O Catalyst Method vale para qualquer linguagem. O `CATALYST.md` (seções 3.4 e 3.6)
> diz O QUE o harness precisa cobrir; esta tabela dá exemplos de COM QUAL FERRAMENTA,
> em cada ecossistema. Ferramentas mudam rápido: esta tabela fica fora da metodologia,
> com data de verificação. Exemplos, não recomendações exclusivas: confira a
> documentação oficial e as ferramentas aprovadas na sua organização (seção 10.4).
> Verificado em 2026-12-22.

## O que todo harness cobre (CATALYST.md 3.4)
1. Testes (unitários e, conforme o domínio, de contrato, integração ou ponta a ponta)
2. Lint e formatação
3. Versões fixadas, inclusive das dependências transitivas (lock)
4. Auditoria de vulnerabilidades das dependências
5. Varredura de segredos
6. Testes dos artigos verificáveis da constituição

Tudo com um único comando, parando no primeiro erro.

## Ferramentas por ecossistema

| Ecossistema | Testes | Lint e formatação | Versões fixadas (lock) | Vulnerabilidades |
|---|---|---|---|---|
| Python | pytest | ruff | `uv.lock`, ou `.venv` + requirements com `==` e um lock gerado por `pip freeze` | pip-audit |
| Java | JUnit | Checkstyle, Spotless | Versões fixas no Maven; lockfile do Gradle | OWASP Dependency-Check |
| JavaScript / TypeScript | Jest, Vitest | ESLint, Prettier | `package-lock.json`, `pnpm-lock.yaml` | `npm audit` |
| Go | `go test` | `go vet`, `gofmt` | `go.mod` + `go.sum` | govulncheck |
| C# / .NET | xUnit, NUnit | `dotnet format` | `packages.lock.json` | `dotnet list package --vulnerable` |
| Mainframe (COBOL, JCL) | Ferramentas de teste unitário da plataforma (ex.: zUnit) e de integração (ex.: Galasa) | Compilação sem erros nem avisos; validação de JCL | Versões de programas, copybooks e JCL na ferramenta de gestão de mudanças | Processo da plataforma (VERIFICAR com o time responsável) |

**Segredos** independem da linguagem: ferramentas como detect-secrets ou gitleaks,
com uma linha de base versionada.

## Mainframe: a rede de regressão na prática
Onde há pouco teste unitário, a rede de regressão (CATALYST.md 3.4) se apoia em:
- **Compilação limpa** de todo programa alterado, sem novos avisos.
- **Validação do JCL** antes de qualquer submissão.
- **Comparação de saída com linha de base:** o batch roda com uma massa de teste fixa
  e os arquivos e relatórios de saída são comparados com os da última versão
  aprovada; qualquer diferença sem decisão registrada quebra o harness.
- **Ambiente isolado:** o agente nunca submete JCL em ambiente com dados reais
  (constituição, Art. III e IV); quem promove é o processo de mudança da organização.

## Pegadinhas
- A auditoria de vulnerabilidades costuma precisar de rede. Sem rede, ela falha:
  em empresa, rode na esteira de integração contínua (CATALYST.md 10.4).
- Sem lock das transitivas, a auditoria pode resolver versões diferentes das
  instaladas (P6).
- No Windows, ferramentas de varredura podem falhar com acentos: force UTF-8.

---

*Catalyst Method © 2026 Ricardo Vieira Soares. Licenciado sob a [Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br).*
