# Visão de Containers — Hub de Formas (C4 Level 2)

## Diagrama de Containers

```
┌─────────────────────────────────────────────────────────────────┐
│                        Portal 360 Web (Shell)                    │
│                        [Web Application]                         │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │          Hub de Formas MFE (Remote)                       │   │
│  │          [React 18 + Module Federation]                   │   │
  │          Micro-frontend exposto como remote `hubformas`   │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              │ HTTPS/REST
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Azure API Management (APIM)                    │
│                    [Gateway compartilhado Portal 360]             │
│                    Roteamento, rate limiting, auth                │
└─────────────────────────────────────────────────────────────────┘
                  │ HTTPS/REST              ▲ HTTPS/REST
                  ▼                         │
┌─────────────────────────────────────────────────────────────────┐
│                    Hub de Formas API                              │
│                    [.NET 9 Minimal API]                           │
│                    Kubernetes (AKS)                               │
│                    Lógica de negócio, módulos, serviços           │
└─────────────────────────────────────────────────────────────────┘
              │                    │                    │
              ▼                    ▼                    ▼
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────────┐
│   Azure SQL      │  │  Blob Storage    │  │ Google Cloud Pub/Sub │
│   [Database]     │  │  [Arquivos]      │  │   [Mensageria]       │
│   EF Core 9      │  │  Excel, Fotos    │  │   Eventos → Datalake │
└──────────────────┘  └──────────────────┘  └──────────────────────┘
        │
        ▼
┌──────────────────┐
│      Redis       │
│  [Cache distr.]  │
└──────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                    SigaMe App                                     │
│                    [React Native 0.83]                            │
│                    Cliente HTTP móvel                             │
│                    Conferência, romaneios, estoque em campo       │
└─────────────────────────────────────────────────────────────────┘
                                      │ HTTPS/REST
                                      └──────────────► APIM → API
```

## Containers

| Container            | Tecnologia                                | Deploy                   | Responsabilidade                                        |
| -------------------- | ----------------------------------------- | ------------------------ | ------------------------------------------------------- |
| Web App (MFE)        | React 18 + TypeScript + Module Federation | Azure Web App            | Interface do usuário, consumo de API                    |
| SigaMe App           | React Native 0.83                         | Google Play / App Center | Operações online em campo, conferência e Romaneios      |
| APIM                 | Azure API Management                      | Gateway compartilhado    | Roteamento, autenticação, throttling                    |
| Hub de Formas API    | .NET 9 Minimal API                        | Kubernetes (AKS)         | Toda lógica de negócio, acesso a dados                  |
| Azure SQL            | SQL Server + EF Core 9                    | Azure SQL Database       | Persistência relacional                                 |
| Blob Storage         | Azure Blob Storage                        | Azure Storage Account    | Arquivos Excel, fotos de peças                          |
| Redis                | Cache distribuído                         | Managed Service          | Cache de listas estáticas e dados de baixa volatilidade |
| Google Cloud Pub/Sub | Google Cloud Pub/Sub                      | Managed Service          | Publicação de eventos para Datalake                     |
| SAP / PI-XI          | A definir                                  | Externo / integração futura | Catálogo e Ordens de Serviço são conceitos locais; conector SAP não confirmado |

## Interações entre Containers

| Origem     | Destino              | Protocolo    | Descrição                                     |
| ---------- | -------------------- | ------------ | --------------------------------------------- |
| MFE        | APIM                 | HTTPS/REST   | Chamadas de API com `x-id-token`              |
| SigaMe App | APIM                 | HTTPS/REST   | Operações móveis com `x-id-token`             |
| APIM       | API                  | HTTPS/REST   | Roteamento para backend                       |
| API        | Azure SQL            | TCP/TDS      | Queries via EF Core                           |
| API        | Blob Storage         | HTTPS        | Upload/download de arquivos                   |
| API        | Redis                | TCP          | Cache distribuído de listas e dados estáticos |
| API        | Google Cloud Pub/Sub | HTTPS (gRPC) | Publicação de eventos para Datalake           |
| API        | SAP / PI-XI          | A definir    | Integração pretendida; não há conector ativo confirmado no código revisado    |

## Diagrama

O arquivo draw.io completo está em [diagramas/c4-containers.drawio](./diagramas/c4-containers.drawio).

> [!NOTE]
> O projeto mobile declara Realm como dependência, mas não foram identificados schemas, abertura de banco ou fila de sincronização em `src/`. Por isso, Realm não é representado como container operacional nesta visão. O Draw.io não foi atualizado nesta rodada porque o servidor MCP correspondente não estava disponível.

> [!NOTE]
> A integração com SAP/PI-XI presente em descrições anteriores não foi confirmada na implementação da API revisada em 01/12/2026. A API possui dados locais de catálogo e Ordem de Serviço; transporte e contrato de integração permanecem a definir. Consulte [api-siga-cd.md](../integracao/api-siga-cd.md).

---

**Última atualização:** 2026-12-01
**Relacionados:** [visao-componentes.md](./visao-componentes.md), [stack-tecnologico.md](./stack-tecnologico.md), [../integracao/sigame.md](../integracao/sigame.md)
