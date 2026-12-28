# D28 — siga-stack-tecnologico.md

D28:L0001 | # Stack Tecnológico — Hub de Formas
D28:L0002 | ## Backend
D28:L0003 | | Camada            | Tecnologia                                 | Versão |
D28:L0004 | | ----------------- | ------------------------------------------ | ------ |
D28:L0005 | | Runtime           | .NET                                       | 9      |
D28:L0006 | | Framework         | ASP.NET Core Minimal API                   | 9      |
D28:L0007 | | ORM               | Entity Framework Core                      | 9.0.8  |
D28:L0008 | | Banco de dados    | Azure SQL Database                         | -      |
D28:L0009 | | Cache distribuído | Redis                                      | -      |
D28:L0010 | | Containerização   | Docker + Kubernetes (AKS)                  | -      |
D28:L0011 | | Gateway           | Azure API Management (APIM)                | -      |
D28:L0012 | | Storage           | Azure Blob Storage                         | -      |
D28:L0013 | | Mensageria        | Google Cloud Pub/Sub (eventos ao Datalake) | -      |
D28:L0014 | | Identidade        | Microsoft Entra ID                         | -      |
D28:L0015 | | Observabilidade   | Application Insights                       | -      |
D28:L0016 | | Testes unitários  | xUnit + FluentAssertions + AutoMocker      | -      |
D28:L0017 | | Testes integração | WebApplicationFactory                      | -      |
D28:L0018 | ## Frontend
D28:L0019 | | Camada           | Tecnologia                   | Versão |
D28:L0020 | | ---------------- | ---------------------------- | ------ |
D28:L0021 | | Runtime          | Node.js                      | 20+    |
D28:L0022 | | Framework        | React                        | 18.3   |
D28:L0023 | | Linguagem        | TypeScript (strict)          | 5.4    |
D28:L0024 | | Estilização      | styled-components            | 6      |
D28:L0025 | | Bundler          | Webpack + Module Federation  | 5      |
D28:L0026 | | Roteamento       | React Router                 | 6      |
D28:L0027 | | HTTP Client      | Axios                        | 1.7    |
D28:L0028 | | Testes unitários | Jest + React Testing Library | -      |
D28:L0029 | | Testes E2E       | Playwright                   | -      |
D28:L0030 | | Linting          | ESLint + Prettier            | -      |
D28:L0031 | | Observabilidade  | Azure Application Insights   | -      |
D28:L0032 | ## Mobile
D28:L0033 | | Camada                       | Tecnologia                          | Versão |
D28:L0034 | | ---------------------------- | ----------------------------------- | ------ |
D28:L0035 | | Runtime                      | React Native                        | 0.83   |
D28:L0036 | | Linguagem                    | TypeScript                          | 5.8    |
D28:L0037 | | Navegação                    | React Navigation                    | 7      |
D28:L0038 | | Persistência local declarada | Realm                               | 20+    |
D28:L0039 | | Storage seguro               | react-native-sensitive-info         | 6      |
D28:L0040 | | Estilização                  | React Native `StyleSheet`           | 0.83   |
D28:L0041 | | HTTP Client                  | Axios                               | 1      |
D28:L0042 | | Auth                         | react-native-app-auth (Entra ID)    | 8+     |
D28:L0043 | | Formulários                  | react-hook-form                     | 7+     |
D28:L0044 | | Testes unitários             | Jest + React Native Testing Library | -      |
D28:L0045 | | Linting                      | ESLint + Prettier                   | -      |
D28:L0046 | | CI/CD                        | GitHub Actions + Azure DevOps       | -      |
D28:L0047 | ## Infraestrutura
D28:L0048 | | Serviço              | Plataforma        | Função                                         |
D28:L0049 | | -------------------- | ----------------- | ---------------------------------------------- |
D28:L0050 | | Kubernetes           | Azure AKS         | Deploy do backend                              |
D28:L0051 | | Web App              | Azure App Service | Deploy do frontend                             |
D28:L0052 | | SQL Database         | Azure SQL         | Banco relacional                               |
D28:L0053 | | Redis                | Cache distribuído | Listas estáticas e dados de baixa volatilidade |
D28:L0054 | | Blob Storage         | Azure Storage     | Arquivos (Excel, fotos)                        |
D28:L0055 | | Google Cloud Pub/Sub | Google Cloud      | Eventos de negócio ao Datalake                 |
D28:L0056 | | API Management       | Azure APIM        | Gateway + autenticação                         |
D28:L0057 | | Key Vault            | Azure Key Vault   | Segredos e conexões                            |
D28:L0058 | | Application Insights | Azure Monitor     | Telemetria e logs                              |
D28:L0059 | | Entra ID             | Microsoft Entra   | Identidade e autorização                       |
D28:L0060 | ## Engenharia e entrega
D28:L0061 | | Responsabilidade                 | Plataforma                                                                                  |
D28:L0062 | | -------------------------------- | ------------------------------------------------------------------------------------------- |
D28:L0063 | | Validação de pull requests       | GitHub Actions: lint/build, testes, cobertura, CodeQL, Dependency Review e convenções de PR |
D28:L0064 | | Dependências automatizadas       | Dependabot                                                                                  |
D28:L0065 | | Versão e release                 | Release Please e tags SemVer no GitHub                                                      |
D28:L0066 | | Build e deploy por ambiente      | Azure DevOps Pipelines                                                                      |
D28:L0067 | | Qualidade adicional de artefatos | SonarCloud nos pipelines Azure                                                              |
D28:L0068 | Tags `vX.Y.Z-qas.N` disparam a entrega de QAS. Tags estáveis `vX.Y.Z`, geradas após a aprovação da release, promovem o fluxo até PRD. Os workflows de GitHub não armazenam credenciais de ambiente nem material de assinatura; esses dados permanecem sob controle do Azure DevOps.
D28:L0069 | ## Diferenças em relação ao Portal de Medições
D28:L0070 | | Aspecto         | Hub de Formas                                                                               | Portal de Medições   |
D28:L0071 | | --------------- | ------------------------------------------------------------------------------------------- | -------------------- |
D28:L0072 | | Backend version | .NET 9                                                                                      | .NET 10              |
D28:L0073 | | Service Bus     | Não utiliza                                                                                 | Sim (fila + tópico)  |
D28:L0074 | | Azure Functions | Não utiliza                                                                                 | Sim (gates)          |
D28:L0075 | | Mensageria      | Google Cloud Pub/Sub para Datalake                                                          | AMQP via Service Bus |
D28:L0076 | | Mobile          | SigaMe; integração atual síncrona via API, com Realm declarado sem fluxo offline comprovado | N/A                  |
D28:L0077 | ---
D28:L0078 | **Última atualização:** 2026-08-11
D28:L0079 | **Relacionados:** [visao-containers.md](./visao-containers.md), [visao-componentes.md](./visao-componentes.md)
D28:L0080 | | Setup API | Projeto separado | N/A |
