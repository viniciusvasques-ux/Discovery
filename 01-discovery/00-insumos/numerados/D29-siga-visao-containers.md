# D29 — siga-visao-containers.md

D29:L0001 | # Visão de Containers — Hub de Formas (C4 Level 2)
D29:L0002 | ## Diagrama de Containers
D29:L0003 | ```
D29:L0004 | ┌─────────────────────────────────────────────────────────────────┐
D29:L0005 | │                        Portal 360 Web (Shell)                    │
D29:L0006 | │                        [Web Application]                         │
D29:L0007 | │                                                                  │
D29:L0008 | │  ┌──────────────────────────────────────────────────────────┐   │
D29:L0009 | │  │          Hub de Formas MFE (Remote)                       │   │
D29:L0010 | │  │          [React 18 + Module Federation]                   │   │
D29:L0011 | │          Micro-frontend exposto como remote `hubformas`   │   │
D29:L0012 | │  └──────────────────────────────────────────────────────────┘   │
D29:L0013 | └─────────────────────────────────────────────────────────────────┘
D29:L0014 | │ HTTPS/REST
D29:L0015 | ▼
D29:L0016 | ┌─────────────────────────────────────────────────────────────────┐
D29:L0017 | │                    Azure API Management (APIM)                    │
D29:L0018 | │                    [Gateway compartilhado Portal 360]             │
D29:L0019 | │                    Roteamento, rate limiting, auth                │
D29:L0020 | └─────────────────────────────────────────────────────────────────┘
D29:L0021 | │ HTTPS/REST              ▲ HTTPS/REST
D29:L0022 | ▼                         │
D29:L0023 | ┌─────────────────────────────────────────────────────────────────┐
D29:L0024 | │                    Hub de Formas API                              │
D29:L0025 | │                    [.NET 9 Minimal API]                           │
D29:L0026 | │                    Kubernetes (AKS)                               │
D29:L0027 | │                    Lógica de negócio, módulos, serviços           │
D29:L0028 | └─────────────────────────────────────────────────────────────────┘
D29:L0029 | │                    │                    │
D29:L0030 | ▼                    ▼                    ▼
D29:L0031 | ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────────┐
D29:L0032 | │   Azure SQL      │  │  Blob Storage    │  │ Google Cloud Pub/Sub │
D29:L0033 | │   [Database]     │  │  [Arquivos]      │  │   [Mensageria]       │
D29:L0034 | │   EF Core 9      │  │  Excel, Fotos    │  │   Eventos → Datalake │
D29:L0035 | └──────────────────┘  └──────────────────┘  └──────────────────────┘
D29:L0036 | │
D29:L0037 | ▼
D29:L0038 | ┌──────────────────┐
D29:L0039 | │      Redis       │
D29:L0040 | │  [Cache distr.]  │
D29:L0041 | └──────────────────┘
D29:L0042 | ┌─────────────────────────────────────────────────────────────────┐
D29:L0043 | │                    SigaMe App                                     │
D29:L0044 | │                    [React Native 0.83]                            │
D29:L0045 | │                    Cliente HTTP móvel                             │
D29:L0046 | │                    Conferência, romaneios, estoque em campo       │
D29:L0047 | └─────────────────────────────────────────────────────────────────┘
D29:L0048 | │ HTTPS/REST
D29:L0049 | └──────────────► APIM → API
D29:L0050 | ```
D29:L0051 | ## Containers
D29:L0052 | | Container            | Tecnologia                                | Deploy                   | Responsabilidade                                        |
D29:L0053 | | -------------------- | ----------------------------------------- | ------------------------ | ------------------------------------------------------- |
D29:L0054 | | Web App (MFE)        | React 18 + TypeScript + Module Federation | Azure Web App            | Interface do usuário, consumo de API                    |
D29:L0055 | | SigaMe App           | React Native 0.83                         | Google Play / App Center | Operações online em campo, conferência e Romaneios      |
D29:L0056 | | APIM                 | Azure API Management                      | Gateway compartilhado    | Roteamento, autenticação, throttling                    |
D29:L0057 | | Hub de Formas API    | .NET 9 Minimal API                        | Kubernetes (AKS)         | Toda lógica de negócio, acesso a dados                  |
D29:L0058 | | Azure SQL            | SQL Server + EF Core 9                    | Azure SQL Database       | Persistência relacional                                 |
D29:L0059 | | Blob Storage         | Azure Blob Storage                        | Azure Storage Account    | Arquivos Excel, fotos de peças                          |
D29:L0060 | | Redis                | Cache distribuído                         | Managed Service          | Cache de listas estáticas e dados de baixa volatilidade |
D29:L0061 | | Google Cloud Pub/Sub | Google Cloud Pub/Sub                      | Managed Service          | Publicação de eventos para Datalake                     |
D29:L0062 | | SAP / PI-XI          | A definir                                  | Externo / integração futura | Catálogo e Ordens de Serviço são conceitos locais; conector SAP não confirmado |
D29:L0063 | ## Interações entre Containers
D29:L0064 | | Origem     | Destino              | Protocolo    | Descrição                                     |
D29:L0065 | | ---------- | -------------------- | ------------ | --------------------------------------------- |
D29:L0066 | | MFE        | APIM                 | HTTPS/REST   | Chamadas de API com `x-id-token`              |
D29:L0067 | | SigaMe App | APIM                 | HTTPS/REST   | Operações móveis com `x-id-token`             |
D29:L0068 | | APIM       | API                  | HTTPS/REST   | Roteamento para backend                       |
D29:L0069 | | API        | Azure SQL            | TCP/TDS      | Queries via EF Core                           |
D29:L0070 | | API        | Blob Storage         | HTTPS        | Upload/download de arquivos                   |
D29:L0071 | | API        | Redis                | TCP          | Cache distribuído de listas e dados estáticos |
D29:L0072 | | API        | Google Cloud Pub/Sub | HTTPS (gRPC) | Publicação de eventos para Datalake           |
D29:L0073 | | API        | SAP / PI-XI          | A definir    | Integração pretendida; não há conector ativo confirmado no código revisado    |
D29:L0074 | ## Diagrama
D29:L0075 | O arquivo draw.io completo está em [diagramas/c4-containers.drawio](./diagramas/c4-containers.drawio).
D29:L0076 | > [!NOTE]
D29:L0077 | > O projeto mobile declara Realm como dependência, mas não foram identificados schemas, abertura de banco ou fila de sincronização em `src/`. Por isso, Realm não é representado como container operacional nesta visão. O Draw.io não foi atualizado nesta rodada porque o servidor MCP correspondente não estava disponível.
D29:L0078 | > [!NOTE]
D29:L0079 | > A integração com SAP/PI-XI presente em descrições anteriores não foi confirmada na implementação da API revisada em 01/12/2026. A API possui dados locais de catálogo e Ordem de Serviço; transporte e contrato de integração permanecem a definir. Consulte [api-siga-cd.md](../integracao/api-siga-cd.md).
D29:L0080 | ---
D29:L0081 | **Última atualização:** 2026-12-01
D29:L0082 | **Relacionados:** [visao-componentes.md](./visao-componentes.md), [stack-tecnologico.md](./stack-tecnologico.md), [../integracao/sigame.md](../integracao/sigame.md)
