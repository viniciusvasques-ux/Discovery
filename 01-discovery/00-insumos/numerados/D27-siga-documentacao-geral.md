# D27 — siga-documentacao-geral.md

D27:L0001 | # Documentação Geral do SIGA (antigo Hub de Formas)
D27:L0002 | > Consolidação autocontida da visão de produto, domínio, arquitetura, integrações, operação, evolução e processo de entrega do Portal 360 Hub de Formas.
D27:L0003 | ## Propósito
D27:L0004 | Este documento oferece ao Squad Leader uma visão única do **Hub de Formas**, sem exigir acesso ao Git, aos repositórios de código ou a diagramas externos.
D27:L0005 | Ele consolida a documentação disponível no repositório maestro, resolve repetições e explicita divergências históricas, limitações e informações ainda não confirmadas.
D27:L0006 | ## Público
D27:L0007 | - Squad Leader, Tech Lead e Product Owner;
D27:L0008 | - pessoas responsáveis por arquitetura, desenvolvimento, qualidade, segurança e operação;
D27:L0009 | - stakeholders que precisam compreender o produto, seus limites e seu fluxo de evolução.
D27:L0010 | ## Escopo
D27:L0011 | Estão cobertos o produto e suas personas, o modelo de domínio, as regras e os fluxos de negócio, a arquitetura dos canais web, mobile e backend, integrações, segurança, observabilidade, deploy, CI/CD, decisões arquiteturais, roadmap, débitos técnicos, setup local e o fluxo AIDD/SDD.
D27:L0012 | Não são reproduzidos detalhes de implementação que existem apenas nos repositórios técnicos, como o catálogo completo de rotas, schemas de banco, código-fonte, pipelines integrais e contratos externos não documentados. A **Setup API** é tratada como sistema externo e permanece fora da orquestração deste maestro.
D27:L0013 | **Data de consolidação:** 28/12/2026
D27:L0014 | > **Estado atual:** para o retrato AS IS do sistema — incluindo limites da inspeção, canais, integrações e capacidades não comprovadas — consulte também o [AS IS do SIGA](./centro-distribuicao/as-is-siga.md), consolidado em 28/12/2026.
D27:L0015 | Este documento mantém a visão geral e os detalhes funcionais/arquiteturais existentes, sem substituir essa referência.
D27:L0016 | ## Sumário
D27:L0017 | 1. [Resumo executivo](#1-resumo-executivo)
D27:L0018 | 2. [Visão do produto](#2-visão-do-produto)
D27:L0019 | 3. [Escopo funcional](#3-escopo-funcional)
D27:L0020 | 4. [Personas e jornadas](#4-personas-e-jornadas)
D27:L0021 | 5. [Linguagem do domínio](#5-linguagem-do-domínio)
D27:L0022 | 6. [Modelo de domínio e entidades](#6-modelo-de-domínio-e-entidades)
D27:L0023 | 7. [Regras de negócio](#7-regras-de-negócio)
D27:L0024 | 8. [Estados e transições](#8-estados-e-transições)
D27:L0025 | 9. [Fluxos de negócio](#9-fluxos-de-negócio)
D27:L0026 | 10. [Arquitetura do sistema](#10-arquitetura-do-sistema)
D27:L0027 | 11. [Stack tecnológico](#11-stack-tecnológico)
D27:L0028 | 12. [Componentes internos](#12-componentes-internos)
D27:L0029 | 13. [Contratos e integrações](#13-contratos-e-integrações)
D27:L0030 | 14. [Segurança](#14-segurança)
D27:L0031 | 15. [Observabilidade e resiliência](#15-observabilidade-e-resiliência)
D27:L0032 | 16. [Deploy e CI/CD](#16-deploy-e-cicd)
D27:L0033 | 17. [Decisões arquiteturais](#17-decisões-arquiteturais)
D27:L0034 | 18. [Roadmap e débitos técnicos](#18-roadmap-e-débitos-técnicos)
D27:L0035 | 19. [Setup do ambiente](#19-setup-do-ambiente)
D27:L0036 | 20. [Fluxo AIDD/SDD](#20-fluxo-aiddsdd)
D27:L0037 | 21. [Alertas e limitações](#21-alertas-e-limitações)
D27:L0038 | 22. [Lacunas e pendências](#22-lacunas-e-pendências)
D27:L0039 | 23. [Documentos-fonte consolidados](#23-documentos-fonte-consolidados)
D27:L0040 | ## 1. Resumo executivo
D27:L0041 | O **SIGA (antigo Hub de Formas)** é um módulo do ecossistema Portal 360 da MRV Engenharia, descrito pela documentação do produto como em produção; esta consolidação não verificou a versão implantada.
D27:L0042 | Seu objetivo é gerir o ciclo de vida de **formas de alumínio**, ativos usados para moldar estruturas de concreto, desde o cadastro e a classificação das peças até reservas, separações, transporte, conferência, inventário, remodelagem e auditoria de estoque entre **Hubs**, **Obras** e **Fornecedores**.
D27:L0043 | O sistema possui três canais/componentes técnicos principais:
D27:L0044 | - **SIGA MFE (Hub de Formas MFE)**: aplicação web React carregada pelo shell do Portal 360;
D27:L0045 | - **SigaMe**: aplicativo React Native para operação em campo, com integração HTTP síncrona via APIM; Realm está declarado como dependência, sem fluxo offline comprovado no código atual;
D27:L0046 | - **Hub de Formas API**: .NET 9 Minimal API em AKS, única responsável por regras de negócio, persistência e integrações.
D27:L0047 | Os canais acessam a API pelo Azure API Management (**APIM**). A API persiste dados no Azure SQL, usa Redis para cache, Azure Blob Storage para arquivos e fotos e publica eventos no Google Cloud Pub/Sub para consumo do Datalake.
D27:L0048 | O código atual contém dados e endpoints locais de Ordens de Serviço associados ao SAP, mas não foi identificado um conector ativo SOAP/PI-XI; a integração SAP precisa ser confirmada e especificada. O sistema não utiliza Azure Service Bus nem Azure Functions.
D27:L0049 | As especificações e a documentação são governadas por um repositório maestro.
D27:L0050 | O processo AIDD/SDD parte do discovery, transforma cada feature em um `spec.md`, sincroniza Feature e User Stories com o Azure DevOps e distribui a especificação aos repositórios técnicos, onde cada equipe planeja e implementa seu próprio ownership.
D27:L0051 | ## 2. Visão do produto
D27:L0052 | ### 2.1 Problema atendido
D27:L0053 | O SIGA centraliza o controle de ativos físicos que circulam entre Hubs, canteiros de obras e empresas parceiras. A centralização busca reduzir divergências entre estoque físico e lógico, padronizar nomenclaturas e dar rastreabilidade às movimentações.
D27:L0054 | As operações móveis identificadas dependem de conectividade com a API; operação offline não está comprovada no código atual.
D27:L0055 | ### 2.2 Objetivos
D27:L0056 | - manter uma visão confiável do estoque por Local de Estoque;
D27:L0057 | - rastrear reservas, separações, romaneios, conferências e inventários;
D27:L0058 | - padronizar Peças e nomenclaturas MRV/Fornecedor;
D27:L0059 | - apoiar remodelagem, refugo e Ordens de Serviço; a integração dessas ordens com SAP precisa ser confirmada;
D27:L0060 | - disponibilizar relatórios e arquivos operacionais em Excel;
D27:L0061 | - permitir operação de campo pelo SigaMe;
D27:L0062 | - publicar mudanças relevantes ao Datalake sem afetar o fluxo operacional;
D27:L0063 | - centralizar regras e segurança na API.
D27:L0064 | ### 2.3 Contexto organizacional
D27:L0065 | O MFE integra o Portal 360 como remote de Module Federation. A API e o SigaMe são repositórios técnicos independentes, coordenados pelo repositório maestro de documentação e especificações. A Setup API pertence a outro projeto e outro time; qualquer mudança nela é uma dependência externa.
D27:L0066 | ## 3. Escopo funcional
D27:L0067 | ### 3.1 Capacidades do produto
D27:L0068 | | Capacidade              | Conteúdo essencial                                                                                                                                                  |
D27:L0069 | | ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
D27:L0070 | | Gestão de Hubs          | Cadastro, fileiras, posições, estoque e extrato Excel                                                                                                               |
D27:L0071 | | Obras e Fornecedores    | Cadastro, estoque sob responsabilidade e movimentações                                                                                                              |
D27:L0072 | | Reservas                | Solicitação, bloqueio de saída, atendimento, cancelamento e encerramento; Disponível considera compromissos pendentes; em Obras, reserva de todo o estoque, edição de Pendentes, carga incremental por planilha e tratamento de excedentes |
D27:L0073 | | Análise de Lista        | Validação de Excel, cálculo de custos, classificação e geração de Reservas                                                                                          |
D27:L0074 | | Separação               | Picking físico de peças reservadas e preparação do despacho                                                                                                         |
D27:L0075 | | Romaneios               | Entrada, saída, serviço, transporte, histórico, conferência, recusa e leitura de etiquetas QR em recebimentos de Obra/Fornecedor; modelo Excel atualizado, recebimento total e conferência em massa para Obras/Fornecedores |
D27:L0076 | | Inventário              | Contagem em Hub, Obra ou Fornecedor, até três rodadas, consolidação, acuracidade e tipos locais (Baixa de Sucata, Correção de Dados e Inventário Anual) |
D27:L0077 | | Remodelagem             | Ordem de Serviço, envio/retorno ao Fornecedor, registro de refugo e restrições de corte por dimensão                                                                |
D27:L0078 | | Peças e nomenclaturas   | Dimensões, área, classificação ABC/giro, códigos MRV/Fornecedor, fotos e etiquetas QR únicas                                                                        |
D27:L0079 | | Alocação e movimentação | Fonte do estoque, transferência interna — incluindo movimentação em massa entre posições do Hub, preservando saldo reservado — e auditoria por motivo             |
D27:L0080 | | Estoque Geral           | Extrato consolidado gerado em background e armazenado no Blob Storage                                                                                               |
D27:L0081 | | Gestão de acesso        | Permissões por usuário, gestão de estoques associados e integração com Microsoft Entra ID                                                                            |
D27:L0082 | | Auditoria de origem     | Origem Web/SigaMe registrada nos dados de criação/atualização; metadado de auditoria, não mecanismo de autorização                                                   |
D27:L0083 | | Dados para analytics    | Eventos assíncronos via Google Cloud Pub/Sub para o Datalake                                                                                                        |
D27:L0084 | ### 3.2 Fora do escopo do maestro
D27:L0085 | - implementação e ciclo de vida da Setup API;
D27:L0086 | - refatorações gerais dos repositórios técnicos sem feature especificada;
D27:L0087 | - criação automática de Épico no Azure DevOps;
D27:L0088 | - migração dos repositórios para GitHub;
D27:L0089 | - definição de roadmap futuro ainda não priorizado;
D27:L0090 | - garantias de exactly-once para eventos de analytics.
D27:L0091 | ## 4. Personas e jornadas
D27:L0092 | ### 4.1 Personas
D27:L0093 | | Persona                | Responsabilidades e necessidades                                                                                 |
D27:L0094 | | ---------------------- | ---------------------------------------------------------------------------------------------------------------- |
D27:L0095 | | **Gestor de Hub**      | Opera o centro de distribuição; inventaria, separa, despacha, recebe, confere e consulta estoque e movimentações |
D27:L0096 | | **Engenheiro de Obra** | Solicita formas, acompanha Reservas e Romaneios, confirma recebimento e consulta estoque da Obra                 |
D27:L0097 | | **Gestor de Formas**   | Coordena múltiplos locais, analisa listas, mantém Peças/nomenclaturas e acompanha operação consolidada           |
D27:L0098 | | **Fornecedor**         | Mantém nomenclaturas próprias, acompanha Romaneios e consulta estoque sob custódia                               |
D27:L0099 | | **Operador de Campo**  | Executa conferência e consultas online; edita Romaneios e Paletes pelo SigaMe                                    |
D27:L0100 | | **Administrador**      | Gerencia acessos e cadastros base dentro das permissões disponíveis                                              |
D27:L0101 | ### 4.2 Jornadas principais
D27:L0102 | **Reserva até entrega:** o Engenheiro solicita uma Reserva; o Gestor valida e separa as Peças; a Separação gera o Romaneio de Saída; o transporte fica `EmTransito`; o destino confirma chegada e confere as Peças; o estoque é atualizado e a Reserva é atendida.
D27:L0103 | A devolução percorre um novo fluxo de saída e entrada em sentido inverso.
D27:L0104 | **Inventário:** o Gestor cria o Inventário, conta Peças por local e, no Hub, por posição; pode realizar até três contagens; consolida o resultado; o sistema ajusta o estoque lógico, calcula a acuracidade e libera as alocações.
D27:L0105 | **Análise de Lista:** o Gestor envia uma planilha Excel; a API armazena e valida o arquivo, confere nomenclaturas e especificações, calcula custos e classifica as Peças; após revisão, a análise pode gerar Reservas.
D27:L0106 | **Recebimento com QR Code:** no SigaMe, o Operador lê a etiqueta de uma Peça durante a conferência de Romaneios de Entrada de Obras ou Fornecedores. A leitura é confirmada ou descartada antes de alterar a conferência; ao salvar, a etiqueta e a conferência são registradas juntas pela API.
D27:L0107 | A câmera depende da permissão do dispositivo e a funcionalidade é controlada pela flag `leituraQrCode`.
D27:L0108 | **Operação de campo:** o Operador consulta e registra operações pela API via APIM. Realm está declarado como dependência do app, mas o código atual não comprova schemas, abertura de banco ou fila de sincronização; o recebimento por QR Code também é online, sem fila offline.
D27:L0109 | ## 5. Linguagem do domínio
D27:L0110 | | Termo                       | Definição canônica                                                                                               |
D27:L0111 | | --------------------------- | ---------------------------------------------------------------------------------------------------------------- |
D27:L0112 | | **Forma**                   | Ativo de alumínio usado para moldagem de estruturas de concreto                                                  |
D27:L0113 | | **Peça**                    | Unidade individual de Forma, com nomenclatura, dimensões e área calculada                                        |
D27:L0114 | | **Hub**                     | Centro de armazenamento e distribuição que atende múltiplas Obras                                                |
D27:L0115 | | **Obra**                    | Canteiro que consome Formas e pode manter estoque próprio                                                        |
D27:L0116 | | **Fornecedor**              | Empresa que produz, mantém, remodela ou repara Formas e pode manter estoque sob custódia                         |
D27:L0117 | | **Local de Estoque**        | Abstração que generaliza Hub, Obra e Fornecedor como origem ou destino                                           |
D27:L0118 | | **Fileira**                 | Subdivisão física do Hub                                                                                         |
D27:L0119 | | **Posição**                 | Local específico de armazenamento dentro de uma Fileira, exclusivo de Hub e passível de bloqueio                 |
D27:L0120 | | **Reserva**                 | Solicitação que compromete Peças do estoque de origem                                                            |
D27:L0121 | | **Análise de Lista**        | Validação de Excel com análise de Peças, custos e possibilidade de gerar Reservas                                |
D27:L0122 | | **Separação**               | Preparação física das Peças para envio conforme Reservas                                                         |
D27:L0123 | | **Romaneio**                | Documento de transporte entre Locais de Estoque                                                                  |
D27:L0124 | | **Romaneio de Entrada**     | Recebimento com confirmação de chegada e Conferência                                                             |
D27:L0125 | | **Romaneio de Saída**       | Despacho de Peças a partir de uma Separação                                                                      |
D27:L0126 | | **Romaneio de Serviço**     | Envio e retorno de Peças em uma remodelagem                                                                      |
D27:L0127 | | **Etiqueta QR**             | Identificador único impresso para uma unidade de Peça e lido durante a Conferência de entrada                    |
D27:L0128 | | **Palete**                  | Agrupamento físico numerado de Peças dentro de um Romaneio de Saída                                              |
D27:L0129 | | **Composição de Palete**    | Linha de quantidade e informações operacionais de uma Peça em um Palete                                          |
D27:L0130 | | **Conferência**             | Comparação física entre Peças esperadas e contadas                                                               |
D27:L0131 | | **Inventário**              | Contagem física para reconciliação com o estoque lógico                                                          |
D27:L0132 | | **Contagem**                | Rodada de contagem dentro de um Inventário, limitada a três                                                      |
D27:L0133 | | **Acuracidade**             | Percentual de Peças consistentes apurado na consolidação                                                         |
D27:L0134 | | **Alocação**                | Quantidade de uma Peça em um Local de Estoque                                                                    |
D27:L0135 | | **Movimentação de Peça**    | Registro auditável de entrada ou saída e seu motivo                                                              |
D27:L0136 | | **Remodelagem**             | Transformação de uma Peça por Fornecedor, com possível Refugo                                                    |
D27:L0137 | | **Refugo**                  | Sobra ou descarte gerado na remodelagem, com área calculada                                                      |
D27:L0138 | | **Ordem de Serviço**        | Solicitação local de serviço de remodelagem; integração externa com SAP não confirmada no código atual           |
D27:L0139 | | **Estoque Geral**           | Extrato consolidado produzido de forma assíncrona                                                                |
D27:L0140 | | **Nomenclatura MRV**        | Código interno padronizado de um tipo de Peça                                                                    |
D27:L0141 | | **Nomenclatura Fornecedor** | Código do Fornecedor para o mesmo tipo de Peça                                                                   |
D27:L0142 | | **Especificação de Peça**   | Tipo ou categoria da Peça, associado a nomenclaturas e remodelagem                                               |
D27:L0143 | | **Protocolo Agilis**        | Campo de identificador externo informado em Reservas/Ordens de Serviço; integração com Agilis/SAP não comprovada |
D27:L0144 | | **Responsável do Hub**      | Pessoa associada a Planejamento, Hub, Pré-Montagem ou Campo em um Hub                                            |
D27:L0145 | ## 6. Modelo de domínio e entidades
D27:L0146 | ### 6.1 Princípio central
D27:L0147 | `PecaAlocacao` é a **fonte do estoque**. Ela registra Peça, quantidade, Local de Estoque e, quando o local é Hub, a Posição. Reservas comprometem alocações; Romaneios, Separações, Inventários e remodelagens geram movimentações auditáveis.
D27:L0148 | ### 6.2 Entidades principais
D27:L0149 | | Grupo          | Entidades e características                                                                         |
D27:L0150 | | -------------- | --------------------------------------------------------------------------------------------------- |
D27:L0151 | | Localização    | `Hub`, `Obra`, `Fornecedor`, `Fileira`, `Posicao`; IDs GUID                                         |
D27:L0152 | | Peças          | `Peca`, `PecaEspecificacao`, `NomeMrv`, `NomeFornecedor`, `NomeFornecedorEspecificacao`; IDs GUID   |
D27:L0153 | | Estoque        | `PecaAlocacao`, `PecaMovimentacao`; alocação por local e auditoria de quantidade anterior/atual     |
D27:L0154 | | Reserva        | `Reserva` (INT), `ReservaPeca`, `AnaliseLista` (GUID) e entidades de análise                        |
D27:L0155 | | Logística      | `Separacao` (INT), `SeparacaoPeca`, `Romaneio` (INT), Paletes, composições, Conferência e histórico |
D27:L0156 | | Identificação  | Etiquetas QR únicas e leituras registradas por Romaneio/Palete                                      |
D27:L0157 | | Inventário     | `Inventario` (INT), `InventarioPeca`, `InventarioPosicao`                                           |
D27:L0158 | | Remodelagem    | `OrdemServico` (INT), `ServicoSap`, `OrdemServicoSap`, `RomaneioServico`, `RomaneioServicoRefugo`   |
D27:L0159 | | Parametrização | `ParametroRemodelagem`, `ParametroRemodelagemItem`, `PecaParametro`                                 |
D27:L0160 | | Suporte        | `ResponsavelEstoque`, `ResponsavelHub`, `LogEventos`, `Estado`, `Cidade`, `Endereco`                |
D27:L0161 | ### 6.3 Relacionamentos simplificados
D27:L0162 | ```mermaid
D27:L0163 | erDiagram
D27:L0164 | Hub ||--o{ Fileira : possui
D27:L0165 | Fileira ||--o{ Posicao : possui
D27:L0166 | Peca ||--o{ PecaAlocacao : alocada
D27:L0167 | Hub ||--o{ PecaAlocacao : estoque
D27:L0168 | Obra ||--o{ PecaAlocacao : estoque
D27:L0169 | Fornecedor ||--o{ PecaAlocacao : estoque
D27:L0170 | PecaAlocacao ||--o{ PecaMovimentacao : audita
D27:L0171 | Reserva ||--o{ ReservaPeca : contem
D27:L0172 | PecaAlocacao ||--o{ ReservaPeca : compromete
D27:L0173 | AnaliseLista ||--o{ Reserva : gera
D27:L0174 | Separacao ||--o{ Romaneio : gera
D27:L0175 | Romaneio ||--o{ RomaneioPeca : transporta
D27:L0176 | Inventario ||--o{ InventarioPeca : conta
D27:L0177 | Fornecedor ||--o{ OrdemServico : recebe
D27:L0178 | OrdemServico ||--o{ OrdemServicoSap : detalha
D27:L0179 | RomaneioServico ||--o{ RomaneioServicoRefugo : registra
D27:L0180 | ```
D27:L0181 | ### 6.4 Nomenclaturas e cálculo de área
D27:L0182 | A Peça referencia uma Nomenclatura de Fornecedor mapeada ao padrão MRV e uma Especificação de Peça. A regra associada calcula `ValorArea`; o campo legado `MetroQuadrado` ainda é mantido por compatibilidade.
D27:L0183 | | Regra  | Cálculo documentado                                | Unidade |
D27:L0184 | | ------ | -------------------------------------------------- | ------- |
D27:L0185 | | EQL    | `(L2/100 + A1/100) × L1/100`                       | m²      |
D27:L0186 | | EQL1   | `[(L1/100 + L2/100) × A1/100] + 0,02`              | m²      |
D27:L0187 | | EQL2   | `[(L1/100 + L2/100) × A1/100] + 0,015`             | m²      |
D27:L0188 | | TH/TVD | `(A1/100 + 10,8/100) × L1/100`                     | m²      |
D27:L0189 | | THN    | `[(2 × 5,4/100) + A1/100 + (2 × L2/100)] × L1/100` | m²      |
D27:L0190 | | M      | `L1/100`                                           | m       |
D27:L0191 | | MM     | `L1/100 + A1/100`                                  | m       |
D27:L0192 | | CPE    | `(A1/100 + 2 × L2/100 + A2/100) × L1/100`          | m²      |
D27:L0193 | | PADRÃO | `L1/100 × A1/100`                                  | m²      |
D27:L0194 | | SALDO  | quantidade de Peças alocadas                       | qtd     |
D27:L0195 | | REFUGO | área total já alocada                              | m²      |
D27:L0196 | As dimensões `L1`, `L2`, `A1` e `A2` são expressas em centímetros.
D27:L0197 | ## 7. Regras de negócio
D27:L0198 | ### 7.1 Reservas
D27:L0199 | - **RES-01:** a origem deve ter estoque disponível suficiente.
D27:L0200 | - **RES-02:** uma Reserva em andamento não é excluída; é cancelada.
D27:L0201 | - **RES-03:** o atendimento ocorre após entrega e Conferência no destino.
D27:L0202 | - **RES-04:** origem e destino são Hubs, Obras ou Fornecedores.
D27:L0203 | - **RES-05:** `BloqueadoSaida` impede despacho até liberação.
D27:L0204 | - **RES-06:** a finalidade é definida por `TipoReserva`: lista de projeto, reposição, especial, sucata, refusão, industrialização, revisão de projeto, armazenamento ou outros.
D27:L0205 | - **RES-07:** na criação de Reserva com origem em Obra, o usuário pode preencher a lista com todo o estoque disponível; a operação não grava a Reserva até a confirmação.
D27:L0206 | - **RES-08:** somente Reservas Pendentes de estoque de Obra permitem carga incremental de planilha; quantidades existentes são incrementadas a partir do estado salvo e o usuário precisa salvar separadamente. Peças sem saldo suficiente são apresentadas como não atendidas, sem interromper o upload.
D27:L0207 | - **RES-09:** em Reservas com origem em Obra, a edição de quantidade respeita o saldo disponível acrescido do que a própria Reserva já compromete; a quantidade não pode ficar abaixo do total vinculado a Romaneios ativos (não excluídos nem cancelados). A validação também protege a exclusão da linha.
D27:L0208 | - **RES-10:** a lista de Peças Não Atendidas do upload não é persistida. Quando houver itens, a tela permite baixar um Excel com as quantidades não atendidas.
D27:L0209 | ### 7.2 Separações e Romaneios
D27:L0210 | - **SEP-01:** uma Separação referencia uma ou mais Reservas ativas do mesmo Hub.
D27:L0211 | - **SEP-02:** as Peças devem pertencer ao estoque do Hub de origem.
D27:L0212 | - **SEP-03/ROM-01:** no Hub, somente uma Separação `Separada` pode gerar Romaneio de Saída; em Obra ou Fornecedor, o Romaneio é criado diretamente a partir de uma Reserva.
D27:L0213 | - **SEP-04:** o cancelamento libera as Peças ao estoque disponível.
D27:L0214 | - **ROM-02:** o fluxo principal é rascunho, trânsito, recebimento e Conferência, com caminhos de divergência, recusa ou cancelamento.
D27:L0215 | - **ROM-03:** Conferência sem divergência atualiza o estoque do destino.
D27:L0216 | - **ROM-04:** recusa retorna as Peças ao remetente.
D27:L0217 | - **ROM-05:** Romaneio `EmTransito` não pode ser editado.
D27:L0218 | - **ROM-06:** cada item é marcado `Conforme` ou `Divergente` e pode receber Posição de destino no Hub.
D27:L0219 | - **ROM-07:** movimentações geram `PecaMovimentacao`.
D27:L0220 | - **ROM-08:** em `Rascunho`, destino, Peças e composições podem ser alterados.
D27:L0221 | - **ROM-09:** uma Peça pode possuir múltiplas linhas de composição no mesmo Palete.
D27:L0222 | - **ROM-10:** a exclusão de composição só é permitida em `Rascunho` e, após persistida, deixa de comprometer o saldo da Reserva.
D27:L0223 | ### 7.3 Inventário
D27:L0224 | - **INV-01:** pode ocorrer em Hub, Obra ou Fornecedor.
D27:L0225 | - **INV-02:** suporta até três Contagens.
D27:L0226 | - **INV-03:** consolidação ajusta estoque lógico e calcula Acuracidade.
D27:L0227 | - **INV-04:** Inventário concluído não é reaberto.
D27:L0228 | - **INV-05:** alocações ficam com status `Inventario` durante o processo.
D27:L0229 | ### 7.4 Peças, estoque e Análise de Lista
D27:L0230 | - **PEC-01:** toda Peça tem Nomenclatura MRV e pode possuir múltiplos mapeamentos de Fornecedor.
D27:L0231 | - **PEC-02:** a área segue a regra da nomenclatura.
D27:L0232 | - **PEC-03:** Nomenclatura MRV duplicada não é permitida.
D27:L0233 | - **PEC-04/ANA-01:** importação por Excel passa pela Análise de Lista.
D27:L0234 | - **PEC-05:** para as nomenclaturas FM e #FMV, L1 deve ser menor ou igual a A1; planilhas com medidas invertidas são normalizadas e o cadastro manual inválido é rejeitado. A correção da base reclassificou #FM como #FMV e FMV como FM e normalizou suas medidas.
D27:L0235 | - **EST-01:** atualização de estoque e confirmação de Romaneio são atômicas.
D27:L0236 | - **EST-02:** estoque negativo é bloqueado.
D27:L0237 | - **EST-03:** disponível = total menos o comprometido em Reservas ativas.
D27:L0238 | - **ANA-02/03:** a análise calcula corte, solda, remodelagem, sucata e saldo residual, classificando Peças entre remodelar, manter ou descartar.
D27:L0239 | - **ANA-04:** uma análise validada pode gerar Reservas automaticamente.
D27:L0240 | ### 7.5 Remodelagem e acesso
D27:L0241 | - **REM-01:** remodelagem é solicitada por uma Ordem de Serviço registrada na API; integração externa com SAP não confirmada no código atual.
D27:L0242 | - **REM-02:** exige parametrização compatível e `PermiteRemodelar`.
D27:L0243 | - **REM-03:** envio e retorno usam Romaneio de Serviço.
D27:L0244 | - **REM-04:** o resultado registra Peça original, Peça final e Refugo com áreas calculadas.
D27:L0245 | - **REM-05:** regras de Não Remodelagem podem travar dimensões de corte com `X` (representado por zero no registro). A restrição veta cortes naquela dimensão nas Peças abrangidas pela regra, sem alterar os limites das demais dimensões.
D27:L0246 | - **ACE-01:** autenticação usa Microsoft Entra ID e a autorização é server-side.
D27:L0247 | - **ACE-02:** cada usuário opera apenas os Locais de Estoque permitidos.
D27:L0248 | - **ACE-03:** cancelamento e recusa exigem permissão explícita.
D27:L0249 | ## 8. Estados e transições
D27:L0250 | ### 8.1 Visão consolidada
D27:L0251 | | Entidade            | Estados documentados                                                                     | Transições terminais/alertas                                  |
D27:L0252 | | ------------------- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
D27:L0253 | | Reserva             | `Pendente`, `Atendido`, `Cancelada`                                                      | atendimento após Conferência; cancelamento libera compromisso |
D27:L0254 | | Separação           | `Separacao`, `Separada`, `Finalizada`                                                    | cancelamento durante separação libera Peças                   |
D27:L0255 | | Romaneio            | `Rascunho`, `EmTransito`, `Recebido`, `Conferido`, `Divergente`, `Recusado`, `Cancelado` | em trânsito não é editável; recusa devolve Peças              |
D27:L0256 | | Inventário          | `Pendente`, `Contagem1`, `Contagem2`, `Contagem3`, `Concluido`                           | concluído não reabre                                          |
D27:L0257 | | Ordem de Serviço    | `Solicitado`, `Pendente`, `Aprovacao`, `Concluido`, `Recusado`                           | recusa pode ocorrer antes da conclusão                        |
D27:L0258 | | Romaneio de Serviço | `Pendente`, `Realizado`, `Cancelado`                                                     | realizado registra resultado/refugo                           |
D27:L0259 | | Fornecedor          | `EmAnalise`, `Ativo`, `Inativo`                                                          | transições detalhadas não estão documentadas                  |
D27:L0260 | | Alocação            | `Liberado`, `Inventario`                                                                 | Inventário bloqueia temporariamente a alocação                |
D27:L0261 | ### 8.2 Fluxo principal do Romaneio
D27:L0262 | ```mermaid
D27:L0263 | stateDiagram-v2
D27:L0264 | [*] --> Rascunho
D27:L0265 | Rascunho --> EmTransito: despacho
D27:L0266 | EmTransito --> Recebido: chegada
D27:L0267 | Recebido --> Conferido: sem divergência
D27:L0268 | Recebido --> Divergente: com divergência
D27:L0269 | Divergente --> Conferido: divergência tratada
D27:L0270 | Divergente --> Recusado: recusa
D27:L0271 | Conferido --> [*]
D27:L0272 | Recusado --> [*]
D27:L0273 | ```
D27:L0274 | `Cancelado` existe no enum de Romaneio, mas não foi identificada operação correspondente no módulo de Romaneio comum. Rascunhos podem ser excluídos logicamente; o cancelamento explícito confirmado pertence ao Romaneio de Serviço.
D27:L0275 | ## 9. Fluxos de negócio
D27:L0276 | ### 9.1 Reserva, Separação e Romaneio
D27:L0277 | ```mermaid
D27:L0278 | sequenceDiagram
D27:L0279 | actor Solicitante as Engenheiro/Gestor
D27:L0280 | participant Canal as MFE ou SigaMe
D27:L0281 | participant API as Hub de Formas API
D27:L0282 | actor Operador as Operador no destino
D27:L0283 | Solicitante->>Canal: solicita Reserva
D27:L0284 | Canal->>API: envia Peças, origem e destino
D27:L0285 | API->>API: valida disponibilidade e cria Reserva Pendente
D27:L0286 | Solicitante->>Canal: inicia Separação
D27:L0287 | Canal->>API: registra picking e conclui Separação
D27:L0288 | API->>API: gera Romaneio e registra saída
D27:L0289 | Operador->>API: confirma chegada e confere itens
D27:L0290 | API->>API: atualiza estoque, movimentações e Reserva
D27:L0291 | ```
D27:L0292 | Em Reservas com origem em Obra, o usuário também pode reservar todo o saldo disponível ao criar uma solicitação, editar quantidades de uma Reserva Pendente e carregar planilhas de forma incremental. O processamento não grava alterações até o salvamento explícito.
D27:L0293 | Peças não atendidas por upload podem ser baixadas em Excel; essa lista é temporária e existe apenas na tela.
D27:L0294 | ### 9.2 Inventário
D27:L0295 | 1. cria-se o Inventário para um Local de Estoque;
D27:L0296 | 2. a API bloqueia as alocações envolvidas;
D27:L0297 | 3. são registradas de uma a três Contagens;
D27:L0298 | 4. a consolidação compara físico e lógico;
D27:L0299 | 5. diferenças geram movimentações de ajuste;
D27:L0300 | 6. calcula-se Acuracidade e o Inventário passa a `Concluido`.
D27:L0301 | ### 9.3 Remodelagem
D27:L0302 | 1. o sistema disponibiliza o catálogo local de serviços associados ao SAP;
D27:L0303 | 2. o Gestor cria na API a Ordem de Serviço local para um Fornecedor;
D27:L0304 | 3. um Romaneio de Serviço acompanha o envio das Peças;
D27:L0305 | 4. a conclusão registra a Peça final e o Refugo;
D27:L0306 | 5. áreas e movimentações são atualizadas na API.
D27:L0307 | O fluxo descrito cobre o registro operacional local. A sincronização da Ordem de Serviço ou do catálogo com SAP via PI/XI não foi identificada na implementação revisada; contrato e mecanismo externos permanecem a definir.
D27:L0308 | Na Análise de Lista, as regras de Não Remodelagem também podem travar o corte de dimensões específicas. O Keyuser informa `X`; regras numéricas da mesma configuração determinam quais Peças são abrangidas, e sugestões que cortariam a dimensão travada são descartadas.
D27:L0309 | ### 9.4 Estoque Geral
D27:L0310 | O cliente solicita a geração; a API enfileira a operação em background e retorna status de processamento; o serviço gera `ExtratoGeral.xlsx`, salva no Blob Storage e disponibiliza o resultado para consulta posterior.
D27:L0311 | ### 9.5 Eventos para o Datalake
D27:L0312 | Em `SaveChanges`, o `EntityChangeTracker` identifica alterações configuradas, o `EventDataBuilder` constrói a mensagem e o `PubSubService` publica no tópico. Falhas são persistidas em `LogEventos`; um background service tenta novamente com exponential backoff.
D27:L0313 | ### 9.6 Montagem de Paletes no SigaMe
D27:L0314 | Para Romaneios de Saída de Obras e Fornecedores, o Operador lista os Paletes, abre sua composição e altera destino, quantidades e informações de serviço ou pré-montagem.
D27:L0315 | A API permanece como fonte de verdade e aceita múltiplas Peças e composições por `PUT`; no Hub, o dispatch mobile contém operações de montagem sem integração efetiva equivalente às de Obras e Fornecedores.
D27:L0316 | A tela de inclusão de Peças está implementada no app. A API local consultada registra rotas `GET .../reservas/{idReserva}/pecas` para Obras e Fornecedores, e o serviço mobile possui integrações correspondentes; a existência no código não comprova publicação ou funcionamento ponta a ponta em cada ambiente.
D27:L0317 | O SigaMe usa o saldo da Reserva, somado ao que já está alocado no Palete, para limitar quantidades e alertar sobre excedentes.
D27:L0318 | ### 9.7 Recebimento por QR Code no SigaMe
D27:L0319 | 1. o usuário abre a Conferência de um Romaneio de Entrada de Obra ou Fornecedor e concede acesso à câmera;
D27:L0320 | 2. o app lê a etiqueta, identifica a Peça e mantém a leitura pendente até confirmação ou descarte;
D27:L0321 | 3. ao confirmar, a unidade é associada à linha de conferência elegível na sessão; uma Peça ausente do Palete pode ser incluída pelo fluxo de QR Code;
D27:L0322 | 4. ao salvar, a API persiste conferências e etiquetas no mesmo pedido; etiquetas já salvas no Romaneio são recuperadas quando a lista é carregada novamente;
D27:L0323 | 5. zerar e salvar a quantidade conferida de uma Peça limpa suas conferências e etiquetas naquele Palete. A limpeza de uma conferência ou a devolução do Romaneio ao trânsito também remove as etiquetas conforme as regras existentes.
D27:L0324 | O fluxo é online, não suporta conferência simultânea do mesmo Romaneio por vários operadores e depende da feature flag `leituraQrCode`.
D27:L0325 | ## 10. Arquitetura do sistema
D27:L0326 | ### 10.1 Visão de containers
D27:L0327 | ```mermaid
D27:L0328 | flowchart TB
D27:L0329 | Usuario[Usuário web] --> Shell[Portal 360 Web Shell]
D27:L0330 | Shell --> MFE[Hub de Formas MFE]
D27:L0331 | Operador[Operador de campo] --> Mobile[SigaMe App]
D27:L0332 | MFE -->|HTTPS REST| APIM[Azure API Management]
D27:L0333 | Mobile -->|HTTPS JSON quando online| APIM
D27:L0334 | APIM --> API[Hub de Formas API .NET 9]
D27:L0335 | API --> SQL[(Azure SQL)]
D27:L0336 | API --> Redis[(Redis)]
D27:L0337 | API --> Blob[Azure Blob Storage]
D27:L0338 | API --> PubSub[Google Cloud Pub/Sub]
D27:L0339 | PubSub --> Datalake[Datalake]
D27:L0340 | API -.->|Integração futura a definir| SAP[SAP]
D27:L0341 | API -->|REST| Setup[Setup API]
D27:L0342 | Entra[Microsoft Entra ID] --> Shell
D27:L0343 | Entra --> Mobile
D27:L0344 | ```
D27:L0345 | ### 10.2 Responsabilidades e limites
D27:L0346 | | Container      | Responsabilidade                               | Deploy documentado                                  |
D27:L0347 | | -------------- | ---------------------------------------------- | --------------------------------------------------- |
D27:L0348 | | Portal 360/MFE | Experiência web e chamadas à API               | Azure Web App/App Service                           |
D27:L0349 | | SigaMe         | Operações online em campo                      | Google Play/App Center; pipeline iOS não confirmado |
D27:L0350 | | APIM           | Gateway, roteamento, autenticação e throttling | serviço compartilhado                               |
D27:L0351 | | API            | Regras, dados, arquivos e integrações          | Docker em Kubernetes/AKS                            |
D27:L0352 | | Azure SQL      | Persistência relacional                        | Azure SQL Database                                  |
D27:L0353 | | Redis          | Cache distribuído                              | serviço gerenciado, produto exato não informado     |
D27:L0354 | | Blob Storage   | Excel e fotos                                  | Azure Storage Account                               |
D27:L0355 | | Pub/Sub        | Transporte de eventos ao Datalake              | Google Cloud gerenciado                             |
D27:L0356 | ### 10.3 Padrão arquitetural
D27:L0357 | A API é um **monólito modular** baseado em Minimal API. Os endpoints são agrupados por módulos, delegam regras aos serviços, persistem via EF Core e usam infraestrutura compartilhada para autenticação, cache, concorrência, arquivos, telemetria e integrações.
D27:L0358 | MFE e SigaMe não acessam banco nem implementam a fonte definitiva das regras.
D27:L0359 | ## 11. Stack tecnológico
D27:L0360 | | Área                    | Tecnologias documentadas                                                                                                                                                                                                       |
D27:L0361 | | ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
D27:L0362 | | Backend                 | .NET 9, ASP.NET Core Minimal API, EF Core 9.0.8, xUnit, FluentAssertions, AutoMocker, WebApplicationFactory                                                                                                                    |
D27:L0363 | | Frontend                | Node.js 20+, React 18.3, TypeScript 5.4 strict, styled-components 6, Webpack 5/Module Federation, React Router 6, Axios 1.7, Jest, React Testing Library, Playwright, ESLint e Prettier                                        |
D27:L0364 | | Mobile                  | React Native 0.83, TypeScript 5.8, React Navigation 7, React Native StyleSheet, Realm 20+ declarado, Axios 1, react-native-app-auth 8+, react-native-sensitive-info 6, react-hook-form 7+, Jest e React Native Testing Library |
D27:L0365 | | Dados e infraestrutura  | Azure SQL, Redis, Azure Blob Storage, AKS, Azure App Service, APIM, Key Vault, Application Insights, Google Cloud Pub/Sub                                                                                                      |
D27:L0366 | | Orquestração de entrega | GitHub Spec Kit, preset/extension MRV, Azure DevOps, VS Code/Copilot e MCPs                                                                                                                                                    |
D27:L0367 | ## 12. Componentes internos
D27:L0368 | ### 12.1 API
D27:L0369 | | Módulo                                             | Responsabilidade                                                                      |
D27:L0370 | | -------------------------------------------------- | ------------------------------------------------------------------------------------- |
D27:L0371 | | `HubModule`, `ObraModule`, `FornecedorModule`      | Locais de Estoque, responsáveis, cadastros e consultas                                |
D27:L0372 | | `ReservaModule`                                    | criação, validação, cancelamento e encerramento                                       |
D27:L0373 | | `SeparacaoModule`                                  | picking, conclusão e cancelamento                                                     |
D27:L0374 | | `RomaneioEntradaModule`, `RomaneioSaidaModule`     | recebimento, Conferência, etiquetas QR, despacho, destino, Paletes e histórico        |
D27:L0375 | | `InventarioModule`                                 | Contagens, consolidação e relatórios                                                  |
D27:L0376 | | `PecaModule`, `NomenclaturaModule`                 | Peças, etiquetas QR, especificações, regras, nomenclaturas e fotos                    |
D27:L0377 | | `AlocacaoPecaModule`                               | estoque, movimentação e Estoque Geral                                                 |
D27:L0378 | | `AnaliseListaModule`                               | Excel, custos e geração de Reservas                                                   |
D27:L0379 | | `OrdemServicoModule`, `ParametroModule`            | Ordens de Serviço locais, remodelagem e parametrização; integração SAP não confirmada |
D27:L0380 | | `EnumModule`, `EstadoModule`, `GestaoAcessoModule` | dados de suporte e acesso                                                             |
D27:L0381 | Padrões compartilhados: `BaseModule`, `ResultSchema<T>`, Execution Builder, File Execution Builder, controle de concorrência com HTTP 409, execução em fila por chave, processamento em background, Redis e DataSync.
D27:L0382 | ### 12.2 MFE
D27:L0383 | O MFE organiza páginas por domínio, componentes reutilizáveis, serviços HTTP, infraestrutura Axios/log/storage, design tokens, rotas com loaders, contexts e tipos TypeScript. Ele expõe `mount()` via Module Federation e recebe tokens do shell do Portal 360.
D27:L0384 | ### 12.3 SigaMe
D27:L0385 | O mobile organiza telas de Conferência, leitura de QR Code, Romaneios de Saída, montagem e detalhe de Paletes, estoque, Peças e login; componentes reutilizáveis; infraestrutura de API e autenticação; navegação; contexts; hooks; helpers; enums; tipos; tema e assets.
D27:L0386 | A feature `leituraQrCode` controla a leitura; o acesso à câmera segue as permissões nativas. Telas e estilos `StyleSheet` ficam separados. A edição de Paletes usa Context como estado transitório e persiste de forma síncrona na API.
D27:L0387 | ## 13. Contratos e integrações
D27:L0388 | ### 13.1 Convenções REST
D27:L0389 | - base configurada por ambiente como `${API_BASE_URL}/${API_PATH}/`;
D27:L0390 | - rotas contextualizadas por `/hubs/{id}`, `/obras/{id}` e `/fornecedores/{id}`;
D27:L0391 | - rotas globais para Peças, estados, Ordens de Serviço e Estoque Geral;
D27:L0392 | - GUID para cadastros e Peças; INT sequencial para Reserva, Romaneio, Separação, Inventário e Ordem de Serviço;
D27:L0393 | - paginação via `PaginatedRequest` e `PaginatedResponse<T>`;
D27:L0394 | - arquivos retornados com `Content-Disposition: attachment`;
D27:L0395 | - operações pesadas usam disparo assíncrono e consulta posterior.
D27:L0396 | | Resultado                     | HTTP documentado |
D27:L0397 | | ----------------------------- | ---------------- |
D27:L0398 | | sucesso com dados             | 200              |
D27:L0399 | | sucesso sem conteúdo          | 204              |
D27:L0400 | | validação/regra de negócio    | 400              |
D27:L0401 | | não encontrado                | 404              |
D27:L0402 | | concorrência no mesmo recurso | 409              |
D27:L0403 | ### 13.2 SigaMe
D27:L0404 | O app chama APIM/API por HTTP/JSON, seleciona Local de Estoque, consulta estoque e Peças, confere Romaneios de Entrada e oferece operações de Romaneios de Saída e Paletes com cobertura distinta por tipo de local. Operações administrativas permanecem no web.
D27:L0405 | `react-native-sensitive-info` protege tokens; Realm está declarado, sem uso operacional comprovado em `src/`.
D27:L0406 | Para Obras e Fornecedores, os serviços mobile incluem listagem e edição de composição de Paletes, consulta de Peças da Reserva e salvamento; a API local revisada também registra a rota de consulta de Peças da Reserva. A publicação e o fluxo ponta a ponta precisam ser confirmados no ambiente-alvo.
D27:L0407 | O dispatch mobile do Hub contém operações de montagem sem integração efetiva equivalente; não se presume paridade entre locais.
D27:L0408 | Para o recebimento por QR Code, a API e o app possuem fluxos de leitura/conferência integrados. A leitura permanece online, trata leituras inválidas/repetidas e não cria uma fila local de sincronização.
D27:L0409 | ### 13.3 Datalake
D27:L0410 | A API publica inserções, alterações e exclusões das entidades listadas em `SyncEntities`. O mecanismo é fire-and-forget, aceita consistência eventual e não oferece exactly-once. Falha do Datalake não bloqueia o Hub. Em desenvolvimento, a publicação costuma ficar desabilitada.
D27:L0411 | Configurações esperadas: ativação, projeto GCP, tópico, credencial JSON, lista de entidades e política de retry. Valores reais são segredos ou parâmetros de ambiente e não estão documentados.
D27:L0412 | ### 13.4 SAP via PI/XI
D27:L0413 | O código atual contém as entidades locais `ServicoSap`, `OrdemServico` e `OrdemServicoSap`, além de rotas REST para consultar o catálogo local e criar/listar Ordens de Serviço. Não foi identificado cliente SOAP nem chamada ativa ao SAP/PI-XI.
D27:L0414 | WSDL, autenticação técnica, timeout, SLA, ambientes e política de erro/reprocessamento não estão descritos. Consulte [API do SIGA para integração com o CD](./integracao/api-siga-cd.md).
D27:L0415 | ### 13.5 Azure Blob Storage
D27:L0416 | O container `arquivos` guarda planilhas de Reservas, Inventários, análises, alocações e Estoque Geral. O container `fotos` guarda imagens de nomenclaturas. A connection string vem do Key Vault.
D27:L0417 | Os exemplos documentados indicam foto de até 3 MB e timeout de 300 segundos, mas são valores configuráveis, não garantias de todos os ambientes.
D27:L0418 | ### 13.6 Setup API
D27:L0419 | A API do Hub consome configurações base por REST. A Setup API possui ownership, repositório e ciclo de vida próprios. O contrato, versionamento efetivo, SLA e testes de contrato não estão detalhados nesta consolidação.
D27:L0420 | ## 14. Segurança
D27:L0421 | ### 14.1 Identidade
D27:L0422 | O Microsoft Entra ID fornece OAuth 2.0/OpenID Connect. No web, o shell autentica e repassa `accessToken` e `idToken` ao `mount()` do MFE. No mobile, `react-native-app-auth` realiza login, renovação e obtenção de tokens; dados sensíveis são armazenados com `react-native-sensitive-info`.
D27:L0423 | ### 14.2 Headers e autorização
D27:L0424 | Requisições autenticadas enviam:
D27:L0425 | ```http
D27:L0426 | Authorization: Bearer {accessToken}
D27:L0427 | x-id-token: {idToken}
D27:L0428 | ```
D27:L0429 | APIM e API validam o JWT. A autorização é aplicada server-side por funcionalidade e por Local de Estoque. Ações destrutivas exigem permissão explícita.
D27:L0430 | ### 14.3 Segredos e dados
D27:L0431 | - connection strings e credenciais das integrações configuradas permanecem na API via Key Vault;
D27:L0432 | - MFE e SigaMe não acessam diretamente Azure SQL, Blob Storage, SAP ou Pub/Sub;
D27:L0433 | - os documentos não informam tenant, client IDs, scopes reais, política de rotação, retenção de dados, classificação LGPD ou modelo de ameaças.
D27:L0434 | ## 15. Observabilidade e resiliência
D27:L0435 | ### 15.1 Recursos documentados
D27:L0436 | - Application Insights/Azure Monitor para logs e telemetria da API e do frontend;
D27:L0437 | - centralização dos logs de negócio na API;
D27:L0438 | - histórico de status do Romaneio e `PecaMovimentacao` para auditoria funcional;
D27:L0439 | - `LogEventos` para eventos não publicados;
D27:L0440 | - exponential backoff no retry do Pub/Sub;
D27:L0441 | - Result Pattern para respostas previsíveis;
D27:L0442 | - controle de concorrência por recurso com HTTP 409;
D27:L0443 | - fila por chave para serializar operações específicas;
D27:L0444 | - processamento em background para Estoque Geral;
D27:L0445 | - Redis para reduzir consultas de dados de baixa volatilidade;
D27:L0446 | - escalabilidade horizontal da API em AKS como necessidade decorrente da centralização.
D27:L0447 | ### 15.2 Limites
D27:L0448 | Não estão documentados dashboards, alertas, métricas/SLOs, correlação distribuída, retenção de logs, runbooks, health checks, política de backup/restore, disaster recovery ou procedimentos formais para esgotamento de retries.
D27:L0449 | ## 16. Deploy e CI/CD
D27:L0450 | Desde 10/08/2026, os três repositórios técnicos compartilham um baseline híbrido: **GitHub Actions** governa pull requests, segurança e releases; **Azure DevOps Pipelines** executa builds de entrega e promoção por ambiente.
D27:L0451 | | Repositório | GitHub Actions                                                                                | Azure DevOps                                                                                       |
D27:L0452 | | ----------- | --------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
D27:L0453 | | API         | build/testes/cobertura, CodeQL, Dependency Review, convenções, template, métricas e releases  | build .NET 9, testes, SonarCloud, imagem Docker, migration bundle e artefatos Helm; deploy em AKS  |
D27:L0454 | | MFE         | lint/testes/cobertura, CodeQL, Dependency Review, convenções, template, validação e releases  | build QAS/PRD com Node 20, validação contra `.env` no artefato e `zipDeploy` em Azure Web App      |
D27:L0455 | | SigaMe      | lint, TypeScript, testes/cobertura, build Android local, CodeQL, Dependency Review e releases | build Android assinado, SonarCloud e promoção de APK para QAS/PRD; publicação iOS não identificada |
D27:L0456 | PRs com o label `deploy-qas`, quando integrados à branch da feature, geram tags `vX.Y.Z-qas.N` e GitHub Pre-releases. O merge da PR de Release Please gera a tag estável `vX.Y.Z`.
D27:L0457 | As tags disparam os pipelines Azure; o MFE percorre QAS antes de PRD na release estável, enquanto API e mobile usam pipelines próprios de build e promoção. Hotfixes possuem fluxo específico.
D27:L0458 | Os workflows de GitHub usam permissões mínimas e não devem consumir credenciais de ambiente, arquivos `.env`, keystores ou certificados de distribuição. Dependabot, CodeQL, Dependency Review e rulesets da `main` dependem da habilitação das configurações de segurança no repositório.
D27:L0459 | A validação de formato de tag nos pipelines Azure emite alerta, sem bloquear a execução.
D27:L0460 | Os repositórios usam `main` como branch base. No fluxo SDD, uma branch integradora por feature recebe PRs das branches de User Story. Aprovações manuais, rollback operacional, retenção de artefatos fora do GitHub e detalhes de infraestrutura como código ainda não estão consolidados.
D27:L0461 | ## 17. Decisões arquiteturais
D27:L0462 | As quatro decisões abaixo estão **aceitas**, datadas de abril de 2025.
D27:L0463 | ### ADR-001: arquitetura direta
D27:L0464 | Não usar Service Bus nem Azure Functions. Fluxos operacionais permanecem request-response; Google Cloud Pub/Sub é a única mensageria e serve exclusivamente ao Datalake.
D27:L0465 | **Consequências:** menos custo e complexidade; se surgir alto volume ou desacoplamento temporal obrigatório, a decisão deve ser revista.
D27:L0466 | ### ADR-002: API centraliza negócio
D27:L0467 | Somente a API aplica regras, acessa Azure SQL, manipula Blob Storage e publica eventos. A decisão menciona chamadas ao SAP, mas a implementação ativa não foi confirmada na revisão de 01/12/2026.
D27:L0468 | **Consequências:** consistência, segurança e observabilidade centralizadas; a API é ponto único de entrada e precisa escalar adequadamente.
D27:L0469 | ### ADR-003: Pub/Sub apenas para Datalake
D27:L0470 | Eventos de analytics usam fire-and-forget e retry por `LogEventos`; Pub/Sub não coordena componentes internos.
D27:L0471 | **Consequências:** falhas do Datalake ficam fora do critical path; há consistência eventual, possíveis atrasos e ausência de exactly-once.
D27:L0472 | ### ADR-004: Setup API separada
D27:L0473 | A Setup API é externa ao maestro. Mudanças nela são dependências entre times, não tarefas internas automáticas.
D27:L0474 | **Consequências:** ownership claro, porém com risco de incompatibilidade contratual; versionamento e testes de contrato são mitigações declaradas, mas sua implementação não foi confirmada.
D27:L0475 | O próximo identificador reservado para nova decisão é **ADR-005**.
D27:L0476 | ## 18. Roadmap e débitos técnicos
D27:L0477 | ### 18.1 Estado atual
D27:L0478 | O **Épico 1 - Fundação Operacional** está documentado como concluído e o sistema como em produção. Ele abrange os cadastros, estoque, Reservas, Análise de Lista, Separações, Romaneios, Inventários, remodelagem, SigaMe e Datalake. A integração operacional ao SAP não foi confirmada no código atual.
D27:L0479 | O **Épico 2** e os próximos passos permanecem a definir por features especificadas no fluxo SDD. Não existem datas, responsáveis, metas ou priorização futura confirmados.
D27:L0480 | Entre 30/07 e 11/08/2026, foram integradas à `main` mudanças de responsáveis do Hub, edição de Romaneios, montagem detalhada de Paletes, suporte agregado a múltiplas composições em Obras/Fornecedores e limitação de quantidades pelo saldo da Reserva no SigaMe.
D27:L0481 | Também entraram correções de contagem de Peças, consolidação de Inventário de Hub, planilha de Romaneio, etiquetas, remodelagem e busca para impressão, além do baseline GitHub/Azure dos três projetos. A integração à `main` não comprova promoção para QAS ou produção.
D27:L0482 | Entre 12/08 e 27/11/2026, as branches `main` receberam novos incrementos: reserva de todo o estoque de uma Obra e melhorias de edição de Reservas Pendentes; carga incremental por planilha e download em Excel de Peças Não Atendidas; recebimento por QR Code com geração e registro de etiquetas; travas de corte por dimensão na Não Remodelagem; e correção da base e validação de medidas das nomenclaturas FM e #FMV.
D27:L0483 | Também foram integradas correções para não reduzir uma Reserva abaixo das quantidades já comprometidas em Romaneios ativos. Esses itens representam alterações no código integrado; a promoção de cada funcionalidade para QAS ou produção não foi confirmada.
D27:L0484 | ### 18.2 Débitos conhecidos
D27:L0485 | | ID    | Débito                                                                                               | Prioridade registrada           |
D27:L0486 | | ----- | ---------------------------------------------------------------------------------------------------- | ------------------------------- |
D27:L0487 | | DT-01 | implementar persistência, fila de sincronização e resolução de conflitos offline do SigaMe           | Alta                            |
D27:L0488 | | DT-02 | CI/CD mobile cobre apenas Android; iOS depende de builds locais                                      | Média                           |
D27:L0489 | | DT-03 | README do mobile ainda é genérico                                                                    | Baixa                           |
D27:L0490 | | DT-04 | remover futuramente `MetroQuadrado`, mantido junto de `ValorArea`                                    | Baixa                           |
D27:L0491 | | DT-05 | materiais antigos usavam o nome incorreto “Azure Pub/Sub”; implementação real é Google Cloud Pub/Sub | Baixa/corrigido na documentação |
D27:L0492 | ## 19. Setup do ambiente
D27:L0493 | ### 19.1 Repositórios
D27:L0494 | | Repositório                 | Papel                           |
D27:L0495 | | --------------------------- | ------------------------------- |
D27:L0496 | | `portal360-hubformas-docs`  | maestro de documentação e specs |
D27:L0497 | | `portal360-hubformas-back`  | backend .NET 9                  |
D27:L0498 | | `portal360-hubformas-front` | MFE React 18                    |
D27:L0499 | | `portal360-sigame-app`      | mobile React Native             |
D27:L0500 | O workspace multi-root esperado é `portal360-hubformas.code-workspace`.
D27:L0501 | ### 19.2 Comandos básicos
D27:L0502 | ```powershell
D27:L0503 | # Abrir o workspace
D27:L0504 | code portal360-hubformas.code-workspace
D27:L0505 | # Backend
D27:L0506 | cd ../hubformas-api
D27:L0507 | dotnet restore
D27:L0508 | dotnet build hubformas-api.sln
D27:L0509 | # Frontend
D27:L0510 | cd ../hubformas-front
D27:L0511 | npm install
D27:L0512 | npm run start
D27:L0513 | # Mobile Android
D27:L0514 | cd ../MRVSigaMeApp
D27:L0515 | npm install
D27:L0516 | npm run android
D27:L0517 | ```
D27:L0518 | Pré-requisitos explícitos na stack: .NET 9, Node.js 20+ para o frontend, Node.js 22.21.1 e Java 17 nos builds de release do mobile, toolchain React Native/Android, acesso aos registries/feeds necessários e configurações de ambiente.
D27:L0519 | Versões locais de Android SDK, Docker e Kubernetes CLI, credenciais, variáveis e passos de banco não estão consolidados nos documentos-fonte.
D27:L0520 | ### 19.3 Setup do maestro AIDD/SDD
D27:L0521 | O PRD de setup registra a adoção do preset `mrv-aidd-producao-maestro` e da extension `mrv-aidd-producao`, catálogos MRV, constituições, agents, prompts, hooks e configuração dos targets. O estado documental atual inclui backend, frontend e mobile como targets; a Setup API não é target.
D27:L0522 | > **Nota histórica:** o PRD foi escrito quando o repositório era descrito como vazio e algumas seções citavam somente API e frontend. Essa descrição não representa o estado consolidado de 30/07/2026, no qual a documentação existe e o mobile integra a orquestração.
D27:L0523 | ## 20. Fluxo AIDD/SDD
D27:L0524 | ### 20.1 Conceitos
D27:L0525 | - **AIDD:** desenvolvimento conduzido por IA com validação humana em cada gate;
D27:L0526 | - **SDD:** a especificação é a fonte de verdade funcional;
D27:L0527 | - **Spec Kit:** CLI/comandos usados para gerar specs, planos e tarefas;
D27:L0528 | - **upstream:** discovery anterior à squad;
D27:L0529 | - **downstream:** documentação, especificação, planejamento, implementação e entrega;
D27:L0530 | - **maestro:** repositório que guarda documentação e specs, sem código de produção.
D27:L0531 | ### 20.2 Upstream e handover
D27:L0532 | UX percorre cinco módulos: mergulho no problema, propósito/OKRs, olhar do usuário, priorização do backlog e protótipo/Feature Framing. A entrega esperada no Épico contém quatro artefatos:
D27:L0533 | 1. Contexto Geral;
D27:L0534 | 2. Contexto do Épico;
D27:L0535 | 3. Protótipo HiFi no Figma;
D27:L0536 | 4. Feature Framing priorizado.
D27:L0537 | O PO valida o handover. Ausências não são preenchidas por suposição: a documentação usa o que existir e `/speckit.specify` conduz entrevista para esclarecer lacunas.
D27:L0538 | ### 20.3 Cardinalidade e fontes de verdade
D27:L0539 | ```text
D27:L0540 | 1 Épico → N Features → 1 spec.md por Feature → N User Stories por spec
D27:L0541 | ```
D27:L0542 | - `spec.md` no maestro: fonte funcional, editada somente no maestro;
D27:L0543 | - `contracts/` no client: contrato/DTO autorado pelo frontend e/ou mobile;
D27:L0544 | - `plan.md`, `research.md` e `tasks.md`: artefatos técnicos locais de cada repositório;
D27:L0545 | - código e testes: implementados no repositório do ownership;
D27:L0546 | - Azure DevOps: rastreio compartilhado de Épico, Feature, User Stories e progresso.
D27:L0547 | ### 20.4 Fases downstream
D27:L0548 | | Fase             | Responsável    | Comando/ação                                          | Saída                                           |
D27:L0549 | | ---------------- | -------------- | ----------------------------------------------------- | ----------------------------------------------- |
D27:L0550 | | Documentar       | Tech Lead      | `/speckit.mrv-aidd-producao.documentar-sistema`       | documentação consolidada                        |
D27:L0551 | | Especificar      | PO + Tech Lead | `/speckit.specify`                                    | `spec.md` inicial                               |
D27:L0552 | | Clarificar       | PO + Tech Lead | `/speckit.clarify`                                    | `spec.md` validado                              |
D27:L0553 | | Sincronizar      | PO             | `/speckit.mrv-aidd-producao.sincronizar-us-devops`    | Feature/USs no ADO e cópia do `spec.md`         |
D27:L0554 | | Planejar clients | Tech Lead      | `/speckit.plan` no front/mobile                       | plano, contrato e modelo DTO                    |
D27:L0555 | | Planejar backend | Tech Lead      | copiar contrato conciliado e executar `/speckit.plan` | plano e modelo de persistência                  |
D27:L0556 | | Configurar US    | Dev            | `/speckit.mrv-aidd-producao.configurar-us USn`        | branch da US                                    |
D27:L0557 | | Decompor         | Dev            | `/speckit.tasks USn`                                  | seção da US no `tasks.md` único da feature/repo |
D27:L0558 | | Implementar      | Dev            | `/speckit.implement USn`                              | código e testes                                 |
D27:L0559 | | Finalizar        | Dev            | `/speckit.mrv-aidd-producao.terminar-us USn`          | validação, commit, push e PR                    |
D27:L0560 | ### 20.5 Contrato client-first
D27:L0561 | O `/sincronizar` distribui o `spec.md`, não o contrato. Frontend e mobile geram seus contratos no `/plan`; quando ambos participam, conciliam uma versão. O contrato conciliado é copiado manualmente para a API, cujo plano deve consumi-lo e produzir seu próprio modelo de persistência.
D27:L0562 | Mudanças no contrato começam no client autor e são recopiadas ao backend.
D27:L0563 | ### 20.6 Ownership e propagação
D27:L0564 | | Target            | Ownership | Marcador   |
D27:L0565 | | ----------------- | --------- | ---------- |
D27:L0566 | | `hubformas-api`   | backend   | `[BACK]`   |
D27:L0567 | | `hubformas-front` | frontend  | `[FRONT]`  |
D27:L0568 | | `MRVSigaMeApp`    | mobile    | `[MOBILE]` |
D27:L0569 | Cada repo recebe apenas o trabalho pertinente e preserva User Stories dos demais ownerships. A mesma feature pode ter numerações locais diferentes; o slug identifica a correspondência.
D27:L0570 | ### 20.7 Branches e releases
D27:L0571 | | Item        | Padrão                                 |
D27:L0572 | | ----------- | -------------------------------------- |
D27:L0573 | | base        | `main`                                 |
D27:L0574 | | integradora | `<NNN>-<slug>`                         |
D27:L0575 | | User Story  | `feature/<feature>/usN`                |
D27:L0576 | | commit      | `feature AB#<workItemId>: <descrição>` |
D27:L0577 | | PR da US    | branch da US para integradora          |
D27:L0578 | | PR final    | integradora para `main`                |
D27:L0579 | | release     | tag `vX.Y.Z` em `main`                 |
D27:L0580 | Paralelismo é permitido quando contratos e fundação estão prontos e as USs não disputam os mesmos arquivos. Dependências entre features são decididas por PO/TL; dependências entre USs devem ser declaradas no plano.
D27:L0581 | ### 20.8 Gates humanos
D27:L0582 | 1. handover com artefatos do upstream;
D27:L0583 | 2. documentação consolidada;
D27:L0584 | 3. spec validado por PO e Tech Lead;
D27:L0585 | 4. board sincronizado e specs distribuídos;
D27:L0586 | 5. plano aprovado, incluindo fundação, contratos, riscos e paralelismo;
D27:L0587 | 6. PR revisado e testes aprovados antes da produção.
D27:L0588 | ### 20.9 Ferramentas externas necessárias
D27:L0589 | - Azure DevOps MCP para work items e sincronização;
D27:L0590 | - Figma MCP para protótipos;
D27:L0591 | - Draw.io MCP para diagramas C4;
D27:L0592 | - Microsoft Learn para pesquisa técnica oficial;
D27:L0593 | - Playwright para validação web/E2E;
D27:L0594 | - integração GitHub para branches e PRs, conforme o ambiente de hospedagem.
D27:L0595 | URLs, autenticação e disponibilidade dessas ferramentas devem ser confirmadas no ambiente corporativo.
D27:L0596 | O material de AIDD cita um Épico real, **“Implementar Módulo de Serviços” (AB#984404)**, e quatro Features do board como exemplo; seus detalhes funcionais, regras, OKR e protótipo são declaradamente ilustrativos e não constituem requisitos confirmados.
D27:L0597 | ## 21. Alertas e limitações
D27:L0598 | > [!IMPORTANT]
D27:L0599 | > **Não há Service Bus nem Azure Functions no Hub de Formas.** Materiais que os atribuam ao sistema estão desatualizados ou fazem comparação com outro produto.
D27:L0600 | > [!IMPORTANT]
D27:L0601 | > **O Datalake recebe eventos via Google Cloud Pub/Sub.** A expressão histórica “Azure Pub/Sub” está incorreta.
D27:L0602 | > [!WARNING]
D27:L0603 | > **Offline-first não está comprovado no código atual.** Realm está declarado como dependência, mas schemas, abertura de banco e fila de sincronização não foram identificados em `src/`.
D27:L0604 | > [!WARNING]
D27:L0605 | > **A cobertura mobile de Paletes varia por Local de Estoque.** O código local revisado registra rotas e serviços de consulta de Peças da Reserva para Obras e Fornecedores, mas não houve homologação nos ambientes. O dispatch do Hub contém operações de montagem sem integração efetiva equivalente.
D27:L0606 | > [!NOTE]
D27:L0607 | > **QR Code no SigaMe é uma jornada de recebimento, não de inclusão manual em Paletes de Saída.** A leitura no recebimento de Obras/Fornecedores já possui rotas e tela próprias, é controlada pela flag `leituraQrCode` e exige conectividade com a API.
D27:L0608 | A integração do código não confirma que a flag esteja habilitada em cada ambiente.
D27:L0609 | > [!WARNING]
D27:L0610 | > **Setup API é dependência externa.** Alterações de contrato exigem coordenação entre times; versionamento e testes de contrato foram propostos como mitigação, mas não estão comprovados nos documentos lidos.
D27:L0611 | > [!NOTE]
D27:L0612 | > O PRD de setup é histórico. Afirmações de que o maestro estava vazio, tinha apenas API/frontend ou ainda precisava criar toda a documentação foram superadas pelo estado atual.
D27:L0613 | > [!NOTE]
D27:L0614 | > Valores de configuração mostrados para Blob Storage, Pub/Sub e autenticação são exemplos/placeholders. Não devem ser tratados como valores produtivos.
D27:L0615 | ## 22. Lacunas e pendências
D27:L0616 | | Tema             | Lacuna ou pendência                                                                                             | Tratamento recomendado                                                          |
D27:L0617 | | ---------------- | --------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
D27:L0618 | | Roadmap          | Épico 2, prioridades, datas, responsáveis e resultados esperados não definidos                                  | PO e Squad Leader devem priorizar no fluxo SDD                                  |
D27:L0619 | | Regras           | algumas regras podem existir apenas nos serviços da API                                                         | validar código e testes ao especificar cada feature                             |
D27:L0620 | | Estados          | não há transições completas para Fornecedor, alocação e todos os cancelamentos                                  | confirmar enums e serviços da API                                               |
D27:L0621 | | SigaMe           | persistência e sincronização offline não implementadas no código `src/` atual; a leitura QR também opera online | definir estratégia, schemas, fila e critérios de consistência                   |
D27:L0622 | | Paletes mobile   | cobertura de montagem varia por Local de Estoque; código e publicação/funcionamento em ambiente não são equivalentes | validar ponta a ponta por local e corrigir gaps confirmados, sem presumir paridade |
D27:L0623 | | SAP              | WSDL, autenticação, SLA, timeout, retry, ownership e ambientes ausentes                                         | obter contrato e runbook com o time SAP/PI                                      |
D27:L0624 | | Setup API        | versão, endpoints, SLA e testes de contrato ausentes                                                            | formalizar contrato com o time proprietário                                     |
D27:L0625 | | Entra ID         | tenant, client IDs, scopes, roles e rotação não documentados                                                    | registrar configuração por ambiente sem expor segredos                          |
D27:L0626 | | Segurança        | LGPD, retenção, threat model, pentest e resposta a incidentes não descritos                                     | criar documentação de segurança operacional                                     |
D27:L0627 | | Observabilidade  | faltam SLOs, alertas, dashboards, correlação e runbooks                                                         | definir baseline operacional e donos dos alertas                                |
D27:L0628 | | Infraestrutura   | faltam naming, regiões, ambientes, IaC, backup, DR e capacidade                                                 | consolidar topologia e requisitos não funcionais                                |
D27:L0629 | | CI/CD            | aprovações manuais, rollback operacional e retenção de artefatos não estão consolidados                         | complementar o baseline com runbooks e responsáveis                             |
D27:L0630 | | Mobile iOS       | pipeline não publica iOS                                                                                        | decidir estratégia e responsável                                                |
D27:L0631 | | Área de Peça     | coexistência de `MetroQuadrado` e `ValorArea`                                                                   | planejar migração e remoção do legado                                           |
D27:L0632 | | Documentação     | `epicos-e-roadmap.md` diz que débitos ainda seriam documentados, mas há uma lista posterior de cinco débitos    | considerar a lista de débitos como fonte atual e alinhar o documento de produto |
D27:L0633 | | Riscos de ADR    | alguns ADRs registram “nenhum risco”, embora descrevam riscos futuros de escala, contrato e confiabilidade      | revisar linguagem nas próximas atualizações dos ADRs                            |
D27:L0634 | | AIDD/SDD         | MCPs, preset/extension, hooks e comandos dependem da configuração local/corporativa                             | executar smoke test do fluxo e registrar evidências                             |
D27:L0635 | ## 23. Documentos-fonte consolidados
D27:L0636 | O catálogo abaixo registra os documentos do maestro utilizados na consolidação-base de 11/08/2026.
D27:L0637 | Para esta atualização, também foram conferidas as especificações e implementações integradas nas branches principais dos repositórios técnicos: API (features 006, 007, 013, 014 e 015), MFE (features 006, 007, 013 e 014) e SigaMe (feature 010 de recebimento por QR Code).
D27:L0638 | 1. `README.md`
D27:L0639 | 2. `docs/README.md`
D27:L0640 | 3. `docs/setup.md`
D27:L0641 | 4. `docs/aidd/fluxo-epico-aidd-sdd.md`
D27:L0642 | 5. `docs/produto/visao-geral.md`
D27:L0643 | 6. `docs/produto/personas-e-jornadas.md`
D27:L0644 | 7. `docs/produto/regras-de-negocio.md`
D27:L0645 | 8. `docs/produto/epicos-e-roadmap.md`
D27:L0646 | 9. `docs/dominio/glossario.md`
D27:L0647 | 10. `docs/dominio/entidades.md`
D27:L0648 | 11. `docs/dominio/estados-e-transicoes.md`
D27:L0649 | 12. `docs/dominio/fluxos-de-negocio.md`
D27:L0650 | 13. `docs/arquitetura/README.md`
D27:L0651 | 14. `docs/arquitetura/visao-containers.md`
D27:L0652 | 15. `docs/arquitetura/visao-componentes.md`
D27:L0653 | 16. `docs/arquitetura/stack-tecnologico.md`
D27:L0654 | 17. `docs/arquitetura/decisoes/README.md`
D27:L0655 | 18. `docs/arquitetura/decisoes/ADR-001-arquitetura-direta-sem-service-bus.md`
D27:L0656 | 19. `docs/arquitetura/decisoes/ADR-002-api-centraliza-negocio.md`
D27:L0657 | 20. `docs/arquitetura/decisoes/ADR-003-pubsub-apenas-para-datalake.md`
D27:L0658 | 21. `docs/arquitetura/decisoes/ADR-004-setup-api-separado.md`
D27:L0659 | 22. `docs/integracao/README.md`
D27:L0660 | 23. `docs/integracao/contratos-api.md`
D27:L0661 | 24. `docs/integracao/sigame.md`
D27:L0662 | 25. `docs/integracao/datalake-pubsub.md`
D27:L0663 | 26. `docs/integracao/sap.md`
D27:L0664 | 27. `docs/integracao/entra-id.md`
D27:L0665 | 28. `docs/integracao/blob-storage.md`
D27:L0666 | 29. `docs/evolucao/roadmap.md`
D27:L0667 | 30. `docs/evolucao/debitos-tecnicos.md`
D27:L0668 | 31. `docs/centro-distribuicao/as-is-siga.md` (consolidação AS IS e verificação estática complementar em 28/12/2026)
D27:L0669 | ---
D27:L0670 | **Última atualização:** 28/12/2026
D27:L0671 | **Relacionados:** conteúdo integral consolidado neste documento; não há dependência de links internos para sua compreensão.
