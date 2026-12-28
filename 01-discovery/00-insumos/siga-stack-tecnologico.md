# Stack Tecnológico — Hub de Formas

## Backend

| Camada            | Tecnologia                                 | Versão |
| ----------------- | ------------------------------------------ | ------ |
| Runtime           | .NET                                       | 9      |
| Framework         | ASP.NET Core Minimal API                   | 9      |
| ORM               | Entity Framework Core                      | 9.0.8  |
| Banco de dados    | Azure SQL Database                         | -      |
| Cache distribuído | Redis                                      | -      |
| Containerização   | Docker + Kubernetes (AKS)                  | -      |
| Gateway           | Azure API Management (APIM)                | -      |
| Storage           | Azure Blob Storage                         | -      |
| Mensageria        | Google Cloud Pub/Sub (eventos ao Datalake) | -      |
| Identidade        | Microsoft Entra ID                         | -      |
| Observabilidade   | Application Insights                       | -      |
| Testes unitários  | xUnit + FluentAssertions + AutoMocker      | -      |
| Testes integração | WebApplicationFactory                      | -      |

## Frontend

| Camada           | Tecnologia                   | Versão |
| ---------------- | ---------------------------- | ------ |
| Runtime          | Node.js                      | 20+    |
| Framework        | React                        | 18.3   |
| Linguagem        | TypeScript (strict)          | 5.4    |
| Estilização      | styled-components            | 6      |
| Bundler          | Webpack + Module Federation  | 5      |
| Roteamento       | React Router                 | 6      |
| HTTP Client      | Axios                        | 1.7    |
| Testes unitários | Jest + React Testing Library | -      |
| Testes E2E       | Playwright                   | -      |
| Linting          | ESLint + Prettier            | -      |
| Observabilidade  | Azure Application Insights   | -      |

## Mobile

| Camada                       | Tecnologia                          | Versão |
| ---------------------------- | ----------------------------------- | ------ |
| Runtime                      | React Native                        | 0.83   |
| Linguagem                    | TypeScript                          | 5.8    |
| Navegação                    | React Navigation                    | 7      |
| Persistência local declarada | Realm                               | 20+    |
| Storage seguro               | react-native-sensitive-info         | 6      |
| Estilização                  | React Native `StyleSheet`           | 0.83   |
| HTTP Client                  | Axios                               | 1      |
| Auth                         | react-native-app-auth (Entra ID)    | 8+     |
| Formulários                  | react-hook-form                     | 7+     |
| Testes unitários             | Jest + React Native Testing Library | -      |
| Linting                      | ESLint + Prettier                   | -      |
| CI/CD                        | GitHub Actions + Azure DevOps       | -      |

## Infraestrutura

| Serviço              | Plataforma        | Função                                         |
| -------------------- | ----------------- | ---------------------------------------------- |
| Kubernetes           | Azure AKS         | Deploy do backend                              |
| Web App              | Azure App Service | Deploy do frontend                             |
| SQL Database         | Azure SQL         | Banco relacional                               |
| Redis                | Cache distribuído | Listas estáticas e dados de baixa volatilidade |
| Blob Storage         | Azure Storage     | Arquivos (Excel, fotos)                        |
| Google Cloud Pub/Sub | Google Cloud      | Eventos de negócio ao Datalake                 |
| API Management       | Azure APIM        | Gateway + autenticação                         |
| Key Vault            | Azure Key Vault   | Segredos e conexões                            |
| Application Insights | Azure Monitor     | Telemetria e logs                              |
| Entra ID             | Microsoft Entra   | Identidade e autorização                       |

## Engenharia e entrega

| Responsabilidade                 | Plataforma                                                                                  |
| -------------------------------- | ------------------------------------------------------------------------------------------- |
| Validação de pull requests       | GitHub Actions: lint/build, testes, cobertura, CodeQL, Dependency Review e convenções de PR |
| Dependências automatizadas       | Dependabot                                                                                  |
| Versão e release                 | Release Please e tags SemVer no GitHub                                                      |
| Build e deploy por ambiente      | Azure DevOps Pipelines                                                                      |
| Qualidade adicional de artefatos | SonarCloud nos pipelines Azure                                                              |

Tags `vX.Y.Z-qas.N` disparam a entrega de QAS. Tags estáveis `vX.Y.Z`, geradas após a aprovação da release, promovem o fluxo até PRD. Os workflows de GitHub não armazenam credenciais de ambiente nem material de assinatura; esses dados permanecem sob controle do Azure DevOps.

## Diferenças em relação ao Portal de Medições

| Aspecto         | Hub de Formas                                                                               | Portal de Medições   |
| --------------- | ------------------------------------------------------------------------------------------- | -------------------- |
| Backend version | .NET 9                                                                                      | .NET 10              |
| Service Bus     | Não utiliza                                                                                 | Sim (fila + tópico)  |
| Azure Functions | Não utiliza                                                                                 | Sim (gates)          |
| Mensageria      | Google Cloud Pub/Sub para Datalake                                                          | AMQP via Service Bus |
| Mobile          | SigaMe; integração atual síncrona via API, com Realm declarado sem fluxo offline comprovado | N/A                  |

---

**Última atualização:** 2026-08-11
**Relacionados:** [visao-containers.md](./visao-containers.md), [visao-componentes.md](./visao-componentes.md)
| Setup API | Projeto separado | N/A |
