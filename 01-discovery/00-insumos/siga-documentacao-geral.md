# Documentação Geral do SIGA (antigo Hub de Formas)

> Consolidação autocontida da visão de produto, domínio, arquitetura, integrações, operação, evolução e processo de entrega do Portal 360 Hub de Formas.

## Propósito

Este documento oferece ao Squad Leader uma visão única do **Hub de Formas**, sem exigir acesso ao Git, aos repositórios de código ou a diagramas externos. Ele consolida a documentação disponível no repositório maestro, resolve repetições e explicita divergências históricas, limitações e informações ainda não confirmadas.

## Público

- Squad Leader, Tech Lead e Product Owner;
- pessoas responsáveis por arquitetura, desenvolvimento, qualidade, segurança e operação;
- stakeholders que precisam compreender o produto, seus limites e seu fluxo de evolução.

## Escopo

Estão cobertos o produto e suas personas, o modelo de domínio, as regras e os fluxos de negócio, a arquitetura dos canais web, mobile e backend, integrações, segurança, observabilidade, deploy, CI/CD, decisões arquiteturais, roadmap, débitos técnicos, setup local e o fluxo AIDD/SDD.

Não são reproduzidos detalhes de implementação que existem apenas nos repositórios técnicos, como o catálogo completo de rotas, schemas de banco, código-fonte, pipelines integrais e contratos externos não documentados. A **Setup API** é tratada como sistema externo e permanece fora da orquestração deste maestro.

**Data de consolidação:** 28/12/2026

> **Estado atual:** para o retrato AS IS do sistema — incluindo limites da inspeção, canais, integrações e capacidades não comprovadas — consulte também o [AS IS do SIGA](./centro-distribuicao/as-is-siga.md), consolidado em 28/12/2026. Este documento mantém a visão geral e os detalhes funcionais/arquiteturais existentes, sem substituir essa referência.

## Sumário

1. [Resumo executivo](#1-resumo-executivo)
2. [Visão do produto](#2-visão-do-produto)
3. [Escopo funcional](#3-escopo-funcional)
4. [Personas e jornadas](#4-personas-e-jornadas)
5. [Linguagem do domínio](#5-linguagem-do-domínio)
6. [Modelo de domínio e entidades](#6-modelo-de-domínio-e-entidades)
7. [Regras de negócio](#7-regras-de-negócio)
8. [Estados e transições](#8-estados-e-transições)
9. [Fluxos de negócio](#9-fluxos-de-negócio)
10. [Arquitetura do sistema](#10-arquitetura-do-sistema)
11. [Stack tecnológico](#11-stack-tecnológico)
12. [Componentes internos](#12-componentes-internos)
13. [Contratos e integrações](#13-contratos-e-integrações)
14. [Segurança](#14-segurança)
15. [Observabilidade e resiliência](#15-observabilidade-e-resiliência)
16. [Deploy e CI/CD](#16-deploy-e-cicd)
17. [Decisões arquiteturais](#17-decisões-arquiteturais)
18. [Roadmap e débitos técnicos](#18-roadmap-e-débitos-técnicos)
19. [Setup do ambiente](#19-setup-do-ambiente)
20. [Fluxo AIDD/SDD](#20-fluxo-aiddsdd)
21. [Alertas e limitações](#21-alertas-e-limitações)
22. [Lacunas e pendências](#22-lacunas-e-pendências)
23. [Documentos-fonte consolidados](#23-documentos-fonte-consolidados)

## 1. Resumo executivo

O **SIGA (antigo Hub de Formas)** é um módulo do ecossistema Portal 360 da MRV Engenharia, descrito pela documentação do produto como em produção; esta consolidação não verificou a versão implantada. Seu objetivo é gerir o ciclo de vida de **formas de alumínio**, ativos usados para moldar estruturas de concreto, desde o cadastro e a classificação das peças até reservas, separações, transporte, conferência, inventário, remodelagem e auditoria de estoque entre **Hubs**, **Obras** e **Fornecedores**.

O sistema possui três canais/componentes técnicos principais:

- **SIGA MFE (Hub de Formas MFE)**: aplicação web React carregada pelo shell do Portal 360;
- **SigaMe**: aplicativo React Native para operação em campo, com integração HTTP síncrona via APIM; Realm está declarado como dependência, sem fluxo offline comprovado no código atual;
- **Hub de Formas API**: .NET 9 Minimal API em AKS, única responsável por regras de negócio, persistência e integrações.

Os canais acessam a API pelo Azure API Management (**APIM**). A API persiste dados no Azure SQL, usa Redis para cache, Azure Blob Storage para arquivos e fotos e publica eventos no Google Cloud Pub/Sub para consumo do Datalake. O código atual contém dados e endpoints locais de Ordens de Serviço associados ao SAP, mas não foi identificado um conector ativo SOAP/PI-XI; a integração SAP precisa ser confirmada e especificada. O sistema não utiliza Azure Service Bus nem Azure Functions.

As especificações e a documentação são governadas por um repositório maestro. O processo AIDD/SDD parte do discovery, transforma cada feature em um `spec.md`, sincroniza Feature e User Stories com o Azure DevOps e distribui a especificação aos repositórios técnicos, onde cada equipe planeja e implementa seu próprio ownership.

## 2. Visão do produto

### 2.1 Problema atendido

O SIGA centraliza o controle de ativos físicos que circulam entre Hubs, canteiros de obras e empresas parceiras. A centralização busca reduzir divergências entre estoque físico e lógico, padronizar nomenclaturas e dar rastreabilidade às movimentações. As operações móveis identificadas dependem de conectividade com a API; operação offline não está comprovada no código atual.

### 2.2 Objetivos

- manter uma visão confiável do estoque por Local de Estoque;
- rastrear reservas, separações, romaneios, conferências e inventários;
- padronizar Peças e nomenclaturas MRV/Fornecedor;
- apoiar remodelagem, refugo e Ordens de Serviço; a integração dessas ordens com SAP precisa ser confirmada;
- disponibilizar relatórios e arquivos operacionais em Excel;
- permitir operação de campo pelo SigaMe;
- publicar mudanças relevantes ao Datalake sem afetar o fluxo operacional;
- centralizar regras e segurança na API.

### 2.3 Contexto organizacional

O MFE integra o Portal 360 como remote de Module Federation. A API e o SigaMe são repositórios técnicos independentes, coordenados pelo repositório maestro de documentação e especificações. A Setup API pertence a outro projeto e outro time; qualquer mudança nela é uma dependência externa.

## 3. Escopo funcional

### 3.1 Capacidades do produto

| Capacidade              | Conteúdo essencial                                                                                                                                                  |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Gestão de Hubs          | Cadastro, fileiras, posições, estoque e extrato Excel                                                                                                               |
| Obras e Fornecedores    | Cadastro, estoque sob responsabilidade e movimentações                                                                                                              |
| Reservas                | Solicitação, bloqueio de saída, atendimento, cancelamento e encerramento; Disponível considera compromissos pendentes; em Obras, reserva de todo o estoque, edição de Pendentes, carga incremental por planilha e tratamento de excedentes |
| Análise de Lista        | Validação de Excel, cálculo de custos, classificação e geração de Reservas                                                                                          |
| Separação               | Picking físico de peças reservadas e preparação do despacho                                                                                                         |
| Romaneios               | Entrada, saída, serviço, transporte, histórico, conferência, recusa e leitura de etiquetas QR em recebimentos de Obra/Fornecedor; modelo Excel atualizado, recebimento total e conferência em massa para Obras/Fornecedores |
| Inventário              | Contagem em Hub, Obra ou Fornecedor, até três rodadas, consolidação, acuracidade e tipos locais (Baixa de Sucata, Correção de Dados e Inventário Anual) |
| Remodelagem             | Ordem de Serviço, envio/retorno ao Fornecedor, registro de refugo e restrições de corte por dimensão                                                                |
| Peças e nomenclaturas   | Dimensões, área, classificação ABC/giro, códigos MRV/Fornecedor, fotos e etiquetas QR únicas                                                                        |
| Alocação e movimentação | Fonte do estoque, transferência interna — incluindo movimentação em massa entre posições do Hub, preservando saldo reservado — e auditoria por motivo             |
| Estoque Geral           | Extrato consolidado gerado em background e armazenado no Blob Storage                                                                                               |
| Gestão de acesso        | Permissões por usuário, gestão de estoques associados e integração com Microsoft Entra ID                                                                            |
| Auditoria de origem     | Origem Web/SigaMe registrada nos dados de criação/atualização; metadado de auditoria, não mecanismo de autorização                                                   |
| Dados para analytics    | Eventos assíncronos via Google Cloud Pub/Sub para o Datalake                                                                                                        |

### 3.2 Fora do escopo do maestro

- implementação e ciclo de vida da Setup API;
- refatorações gerais dos repositórios técnicos sem feature especificada;
- criação automática de Épico no Azure DevOps;
- migração dos repositórios para GitHub;
- definição de roadmap futuro ainda não priorizado;
- garantias de exactly-once para eventos de analytics.

## 4. Personas e jornadas

### 4.1 Personas

| Persona                | Responsabilidades e necessidades                                                                                 |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------- |
| **Gestor de Hub**      | Opera o centro de distribuição; inventaria, separa, despacha, recebe, confere e consulta estoque e movimentações |
| **Engenheiro de Obra** | Solicita formas, acompanha Reservas e Romaneios, confirma recebimento e consulta estoque da Obra                 |
| **Gestor de Formas**   | Coordena múltiplos locais, analisa listas, mantém Peças/nomenclaturas e acompanha operação consolidada           |
| **Fornecedor**         | Mantém nomenclaturas próprias, acompanha Romaneios e consulta estoque sob custódia                               |
| **Operador de Campo**  | Executa conferência e consultas online; edita Romaneios e Paletes pelo SigaMe                                    |
| **Administrador**      | Gerencia acessos e cadastros base dentro das permissões disponíveis                                              |

### 4.2 Jornadas principais

**Reserva até entrega:** o Engenheiro solicita uma Reserva; o Gestor valida e separa as Peças; a Separação gera o Romaneio de Saída; o transporte fica `EmTransito`; o destino confirma chegada e confere as Peças; o estoque é atualizado e a Reserva é atendida. A devolução percorre um novo fluxo de saída e entrada em sentido inverso.

**Inventário:** o Gestor cria o Inventário, conta Peças por local e, no Hub, por posição; pode realizar até três contagens; consolida o resultado; o sistema ajusta o estoque lógico, calcula a acuracidade e libera as alocações.

**Análise de Lista:** o Gestor envia uma planilha Excel; a API armazena e valida o arquivo, confere nomenclaturas e especificações, calcula custos e classifica as Peças; após revisão, a análise pode gerar Reservas.

**Recebimento com QR Code:** no SigaMe, o Operador lê a etiqueta de uma Peça durante a conferência de Romaneios de Entrada de Obras ou Fornecedores. A leitura é confirmada ou descartada antes de alterar a conferência; ao salvar, a etiqueta e a conferência são registradas juntas pela API. A câmera depende da permissão do dispositivo e a funcionalidade é controlada pela flag `leituraQrCode`.

**Operação de campo:** o Operador consulta e registra operações pela API via APIM. Realm está declarado como dependência do app, mas o código atual não comprova schemas, abertura de banco ou fila de sincronização; o recebimento por QR Code também é online, sem fila offline.

## 5. Linguagem do domínio

| Termo                       | Definição canônica                                                                                               |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| **Forma**                   | Ativo de alumínio usado para moldagem de estruturas de concreto                                                  |
| **Peça**                    | Unidade individual de Forma, com nomenclatura, dimensões e área calculada                                        |
| **Hub**                     | Centro de armazenamento e distribuição que atende múltiplas Obras                                                |
| **Obra**                    | Canteiro que consome Formas e pode manter estoque próprio                                                        |
| **Fornecedor**              | Empresa que produz, mantém, remodela ou repara Formas e pode manter estoque sob custódia                         |
| **Local de Estoque**        | Abstração que generaliza Hub, Obra e Fornecedor como origem ou destino                                           |
| **Fileira**                 | Subdivisão física do Hub                                                                                         |
| **Posição**                 | Local específico de armazenamento dentro de uma Fileira, exclusivo de Hub e passível de bloqueio                 |
| **Reserva**                 | Solicitação que compromete Peças do estoque de origem                                                            |
| **Análise de Lista**        | Validação de Excel com análise de Peças, custos e possibilidade de gerar Reservas                                |
| **Separação**               | Preparação física das Peças para envio conforme Reservas                                                         |
| **Romaneio**                | Documento de transporte entre Locais de Estoque                                                                  |
| **Romaneio de Entrada**     | Recebimento com confirmação de chegada e Conferência                                                             |
| **Romaneio de Saída**       | Despacho de Peças a partir de uma Separação                                                                      |
| **Romaneio de Serviço**     | Envio e retorno de Peças em uma remodelagem                                                                      |
| **Etiqueta QR**             | Identificador único impresso para uma unidade de Peça e lido durante a Conferência de entrada                    |
| **Palete**                  | Agrupamento físico numerado de Peças dentro de um Romaneio de Saída                                              |
| **Composição de Palete**    | Linha de quantidade e informações operacionais de uma Peça em um Palete                                          |
| **Conferência**             | Comparação física entre Peças esperadas e contadas                                                               |
| **Inventário**              | Contagem física para reconciliação com o estoque lógico                                                          |
| **Contagem**                | Rodada de contagem dentro de um Inventário, limitada a três                                                      |
| **Acuracidade**             | Percentual de Peças consistentes apurado na consolidação                                                         |
| **Alocação**                | Quantidade de uma Peça em um Local de Estoque                                                                    |
| **Movimentação de Peça**    | Registro auditável de entrada ou saída e seu motivo                                                              |
| **Remodelagem**             | Transformação de uma Peça por Fornecedor, com possível Refugo                                                    |
| **Refugo**                  | Sobra ou descarte gerado na remodelagem, com área calculada                                                      |
| **Ordem de Serviço**        | Solicitação local de serviço de remodelagem; integração externa com SAP não confirmada no código atual           |
| **Estoque Geral**           | Extrato consolidado produzido de forma assíncrona                                                                |
| **Nomenclatura MRV**        | Código interno padronizado de um tipo de Peça                                                                    |
| **Nomenclatura Fornecedor** | Código do Fornecedor para o mesmo tipo de Peça                                                                   |
| **Especificação de Peça**   | Tipo ou categoria da Peça, associado a nomenclaturas e remodelagem                                               |
| **Protocolo Agilis**        | Campo de identificador externo informado em Reservas/Ordens de Serviço; integração com Agilis/SAP não comprovada |
| **Responsável do Hub**      | Pessoa associada a Planejamento, Hub, Pré-Montagem ou Campo em um Hub                                            |

## 6. Modelo de domínio e entidades

### 6.1 Princípio central

`PecaAlocacao` é a **fonte do estoque**. Ela registra Peça, quantidade, Local de Estoque e, quando o local é Hub, a Posição. Reservas comprometem alocações; Romaneios, Separações, Inventários e remodelagens geram movimentações auditáveis.

### 6.2 Entidades principais

| Grupo          | Entidades e características                                                                         |
| -------------- | --------------------------------------------------------------------------------------------------- |
| Localização    | `Hub`, `Obra`, `Fornecedor`, `Fileira`, `Posicao`; IDs GUID                                         |
| Peças          | `Peca`, `PecaEspecificacao`, `NomeMrv`, `NomeFornecedor`, `NomeFornecedorEspecificacao`; IDs GUID   |
| Estoque        | `PecaAlocacao`, `PecaMovimentacao`; alocação por local e auditoria de quantidade anterior/atual     |
| Reserva        | `Reserva` (INT), `ReservaPeca`, `AnaliseLista` (GUID) e entidades de análise                        |
| Logística      | `Separacao` (INT), `SeparacaoPeca`, `Romaneio` (INT), Paletes, composições, Conferência e histórico |
| Identificação  | Etiquetas QR únicas e leituras registradas por Romaneio/Palete                                      |
| Inventário     | `Inventario` (INT), `InventarioPeca`, `InventarioPosicao`                                           |
| Remodelagem    | `OrdemServico` (INT), `ServicoSap`, `OrdemServicoSap`, `RomaneioServico`, `RomaneioServicoRefugo`   |
| Parametrização | `ParametroRemodelagem`, `ParametroRemodelagemItem`, `PecaParametro`                                 |
| Suporte        | `ResponsavelEstoque`, `ResponsavelHub`, `LogEventos`, `Estado`, `Cidade`, `Endereco`                |

### 6.3 Relacionamentos simplificados

```mermaid
erDiagram
    Hub ||--o{ Fileira : possui
    Fileira ||--o{ Posicao : possui
    Peca ||--o{ PecaAlocacao : alocada
    Hub ||--o{ PecaAlocacao : estoque
    Obra ||--o{ PecaAlocacao : estoque
    Fornecedor ||--o{ PecaAlocacao : estoque
    PecaAlocacao ||--o{ PecaMovimentacao : audita
    Reserva ||--o{ ReservaPeca : contem
    PecaAlocacao ||--o{ ReservaPeca : compromete
    AnaliseLista ||--o{ Reserva : gera
    Separacao ||--o{ Romaneio : gera
    Romaneio ||--o{ RomaneioPeca : transporta
    Inventario ||--o{ InventarioPeca : conta
    Fornecedor ||--o{ OrdemServico : recebe
    OrdemServico ||--o{ OrdemServicoSap : detalha
    RomaneioServico ||--o{ RomaneioServicoRefugo : registra
```

### 6.4 Nomenclaturas e cálculo de área

A Peça referencia uma Nomenclatura de Fornecedor mapeada ao padrão MRV e uma Especificação de Peça. A regra associada calcula `ValorArea`; o campo legado `MetroQuadrado` ainda é mantido por compatibilidade.

| Regra  | Cálculo documentado                                | Unidade |
| ------ | -------------------------------------------------- | ------- |
| EQL    | `(L2/100 + A1/100) × L1/100`                       | m²      |
| EQL1   | `[(L1/100 + L2/100) × A1/100] + 0,02`              | m²      |
| EQL2   | `[(L1/100 + L2/100) × A1/100] + 0,015`             | m²      |
| TH/TVD | `(A1/100 + 10,8/100) × L1/100`                     | m²      |
| THN    | `[(2 × 5,4/100) + A1/100 + (2 × L2/100)] × L1/100` | m²      |
| M      | `L1/100`                                           | m       |
| MM     | `L1/100 + A1/100`                                  | m       |
| CPE    | `(A1/100 + 2 × L2/100 + A2/100) × L1/100`          | m²      |
| PADRÃO | `L1/100 × A1/100`                                  | m²      |
| SALDO  | quantidade de Peças alocadas                       | qtd     |
| REFUGO | área total já alocada                              | m²      |

As dimensões `L1`, `L2`, `A1` e `A2` são expressas em centímetros.

## 7. Regras de negócio

### 7.1 Reservas

- **RES-01:** a origem deve ter estoque disponível suficiente.
- **RES-02:** uma Reserva em andamento não é excluída; é cancelada.
- **RES-03:** o atendimento ocorre após entrega e Conferência no destino.
- **RES-04:** origem e destino são Hubs, Obras ou Fornecedores.
- **RES-05:** `BloqueadoSaida` impede despacho até liberação.
- **RES-06:** a finalidade é definida por `TipoReserva`: lista de projeto, reposição, especial, sucata, refusão, industrialização, revisão de projeto, armazenamento ou outros.
- **RES-07:** na criação de Reserva com origem em Obra, o usuário pode preencher a lista com todo o estoque disponível; a operação não grava a Reserva até a confirmação.
- **RES-08:** somente Reservas Pendentes de estoque de Obra permitem carga incremental de planilha; quantidades existentes são incrementadas a partir do estado salvo e o usuário precisa salvar separadamente. Peças sem saldo suficiente são apresentadas como não atendidas, sem interromper o upload.
- **RES-09:** em Reservas com origem em Obra, a edição de quantidade respeita o saldo disponível acrescido do que a própria Reserva já compromete; a quantidade não pode ficar abaixo do total vinculado a Romaneios ativos (não excluídos nem cancelados). A validação também protege a exclusão da linha.
- **RES-10:** a lista de Peças Não Atendidas do upload não é persistida. Quando houver itens, a tela permite baixar um Excel com as quantidades não atendidas.

### 7.2 Separações e Romaneios

- **SEP-01:** uma Separação referencia uma ou mais Reservas ativas do mesmo Hub.
- **SEP-02:** as Peças devem pertencer ao estoque do Hub de origem.
- **SEP-03/ROM-01:** no Hub, somente uma Separação `Separada` pode gerar Romaneio de Saída; em Obra ou Fornecedor, o Romaneio é criado diretamente a partir de uma Reserva.
- **SEP-04:** o cancelamento libera as Peças ao estoque disponível.
- **ROM-02:** o fluxo principal é rascunho, trânsito, recebimento e Conferência, com caminhos de divergência, recusa ou cancelamento.
- **ROM-03:** Conferência sem divergência atualiza o estoque do destino.
- **ROM-04:** recusa retorna as Peças ao remetente.
- **ROM-05:** Romaneio `EmTransito` não pode ser editado.
- **ROM-06:** cada item é marcado `Conforme` ou `Divergente` e pode receber Posição de destino no Hub.
- **ROM-07:** movimentações geram `PecaMovimentacao`.
- **ROM-08:** em `Rascunho`, destino, Peças e composições podem ser alterados.
- **ROM-09:** uma Peça pode possuir múltiplas linhas de composição no mesmo Palete.
- **ROM-10:** a exclusão de composição só é permitida em `Rascunho` e, após persistida, deixa de comprometer o saldo da Reserva.

### 7.3 Inventário

- **INV-01:** pode ocorrer em Hub, Obra ou Fornecedor.
- **INV-02:** suporta até três Contagens.
- **INV-03:** consolidação ajusta estoque lógico e calcula Acuracidade.
- **INV-04:** Inventário concluído não é reaberto.
- **INV-05:** alocações ficam com status `Inventario` durante o processo.

### 7.4 Peças, estoque e Análise de Lista

- **PEC-01:** toda Peça tem Nomenclatura MRV e pode possuir múltiplos mapeamentos de Fornecedor.
- **PEC-02:** a área segue a regra da nomenclatura.
- **PEC-03:** Nomenclatura MRV duplicada não é permitida.
- **PEC-04/ANA-01:** importação por Excel passa pela Análise de Lista.
- **PEC-05:** para as nomenclaturas FM e #FMV, L1 deve ser menor ou igual a A1; planilhas com medidas invertidas são normalizadas e o cadastro manual inválido é rejeitado. A correção da base reclassificou #FM como #FMV e FMV como FM e normalizou suas medidas.
- **EST-01:** atualização de estoque e confirmação de Romaneio são atômicas.
- **EST-02:** estoque negativo é bloqueado.
- **EST-03:** disponível = total menos o comprometido em Reservas ativas.
- **ANA-02/03:** a análise calcula corte, solda, remodelagem, sucata e saldo residual, classificando Peças entre remodelar, manter ou descartar.
- **ANA-04:** uma análise validada pode gerar Reservas automaticamente.

### 7.5 Remodelagem e acesso

- **REM-01:** remodelagem é solicitada por uma Ordem de Serviço registrada na API; integração externa com SAP não confirmada no código atual.
- **REM-02:** exige parametrização compatível e `PermiteRemodelar`.
- **REM-03:** envio e retorno usam Romaneio de Serviço.
- **REM-04:** o resultado registra Peça original, Peça final e Refugo com áreas calculadas.
- **REM-05:** regras de Não Remodelagem podem travar dimensões de corte com `X` (representado por zero no registro). A restrição veta cortes naquela dimensão nas Peças abrangidas pela regra, sem alterar os limites das demais dimensões.
- **ACE-01:** autenticação usa Microsoft Entra ID e a autorização é server-side.
- **ACE-02:** cada usuário opera apenas os Locais de Estoque permitidos.
- **ACE-03:** cancelamento e recusa exigem permissão explícita.

## 8. Estados e transições

### 8.1 Visão consolidada

| Entidade            | Estados documentados                                                                     | Transições terminais/alertas                                  |
| ------------------- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| Reserva             | `Pendente`, `Atendido`, `Cancelada`                                                      | atendimento após Conferência; cancelamento libera compromisso |
| Separação           | `Separacao`, `Separada`, `Finalizada`                                                    | cancelamento durante separação libera Peças                   |
| Romaneio            | `Rascunho`, `EmTransito`, `Recebido`, `Conferido`, `Divergente`, `Recusado`, `Cancelado` | em trânsito não é editável; recusa devolve Peças              |
| Inventário          | `Pendente`, `Contagem1`, `Contagem2`, `Contagem3`, `Concluido`                           | concluído não reabre                                          |
| Ordem de Serviço    | `Solicitado`, `Pendente`, `Aprovacao`, `Concluido`, `Recusado`                           | recusa pode ocorrer antes da conclusão                        |
| Romaneio de Serviço | `Pendente`, `Realizado`, `Cancelado`                                                     | realizado registra resultado/refugo                           |
| Fornecedor          | `EmAnalise`, `Ativo`, `Inativo`                                                          | transições detalhadas não estão documentadas                  |
| Alocação            | `Liberado`, `Inventario`                                                                 | Inventário bloqueia temporariamente a alocação                |

### 8.2 Fluxo principal do Romaneio

```mermaid
stateDiagram-v2
    [*] --> Rascunho
    Rascunho --> EmTransito: despacho
    EmTransito --> Recebido: chegada
    Recebido --> Conferido: sem divergência
    Recebido --> Divergente: com divergência
    Divergente --> Conferido: divergência tratada
    Divergente --> Recusado: recusa
    Conferido --> [*]
    Recusado --> [*]
```

`Cancelado` existe no enum de Romaneio, mas não foi identificada operação correspondente no módulo de Romaneio comum. Rascunhos podem ser excluídos logicamente; o cancelamento explícito confirmado pertence ao Romaneio de Serviço.

## 9. Fluxos de negócio

### 9.1 Reserva, Separação e Romaneio

```mermaid
sequenceDiagram
    actor Solicitante as Engenheiro/Gestor
    participant Canal as MFE ou SigaMe
    participant API as Hub de Formas API
    actor Operador as Operador no destino
    Solicitante->>Canal: solicita Reserva
    Canal->>API: envia Peças, origem e destino
    API->>API: valida disponibilidade e cria Reserva Pendente
    Solicitante->>Canal: inicia Separação
    Canal->>API: registra picking e conclui Separação
    API->>API: gera Romaneio e registra saída
    Operador->>API: confirma chegada e confere itens
    API->>API: atualiza estoque, movimentações e Reserva
```

Em Reservas com origem em Obra, o usuário também pode reservar todo o saldo disponível ao criar uma solicitação, editar quantidades de uma Reserva Pendente e carregar planilhas de forma incremental. O processamento não grava alterações até o salvamento explícito. Peças não atendidas por upload podem ser baixadas em Excel; essa lista é temporária e existe apenas na tela.

### 9.2 Inventário

1. cria-se o Inventário para um Local de Estoque;
2. a API bloqueia as alocações envolvidas;
3. são registradas de uma a três Contagens;
4. a consolidação compara físico e lógico;
5. diferenças geram movimentações de ajuste;
6. calcula-se Acuracidade e o Inventário passa a `Concluido`.

### 9.3 Remodelagem

1. o sistema disponibiliza o catálogo local de serviços associados ao SAP;
2. o Gestor cria na API a Ordem de Serviço local para um Fornecedor;
3. um Romaneio de Serviço acompanha o envio das Peças;
4. a conclusão registra a Peça final e o Refugo;
5. áreas e movimentações são atualizadas na API.

O fluxo descrito cobre o registro operacional local. A sincronização da Ordem de Serviço ou do catálogo com SAP via PI/XI não foi identificada na implementação revisada; contrato e mecanismo externos permanecem a definir.

Na Análise de Lista, as regras de Não Remodelagem também podem travar o corte de dimensões específicas. O Keyuser informa `X`; regras numéricas da mesma configuração determinam quais Peças são abrangidas, e sugestões que cortariam a dimensão travada são descartadas.

### 9.4 Estoque Geral

O cliente solicita a geração; a API enfileira a operação em background e retorna status de processamento; o serviço gera `ExtratoGeral.xlsx`, salva no Blob Storage e disponibiliza o resultado para consulta posterior.

### 9.5 Eventos para o Datalake

Em `SaveChanges`, o `EntityChangeTracker` identifica alterações configuradas, o `EventDataBuilder` constrói a mensagem e o `PubSubService` publica no tópico. Falhas são persistidas em `LogEventos`; um background service tenta novamente com exponential backoff.

### 9.6 Montagem de Paletes no SigaMe

Para Romaneios de Saída de Obras e Fornecedores, o Operador lista os Paletes, abre sua composição e altera destino, quantidades e informações de serviço ou pré-montagem. A API permanece como fonte de verdade e aceita múltiplas Peças e composições por `PUT`; no Hub, o dispatch mobile contém operações de montagem sem integração efetiva equivalente às de Obras e Fornecedores.

A tela de inclusão de Peças está implementada no app. A API local consultada registra rotas `GET .../reservas/{idReserva}/pecas` para Obras e Fornecedores, e o serviço mobile possui integrações correspondentes; a existência no código não comprova publicação ou funcionamento ponta a ponta em cada ambiente. O SigaMe usa o saldo da Reserva, somado ao que já está alocado no Palete, para limitar quantidades e alertar sobre excedentes.

### 9.7 Recebimento por QR Code no SigaMe

1. o usuário abre a Conferência de um Romaneio de Entrada de Obra ou Fornecedor e concede acesso à câmera;
2. o app lê a etiqueta, identifica a Peça e mantém a leitura pendente até confirmação ou descarte;
3. ao confirmar, a unidade é associada à linha de conferência elegível na sessão; uma Peça ausente do Palete pode ser incluída pelo fluxo de QR Code;
4. ao salvar, a API persiste conferências e etiquetas no mesmo pedido; etiquetas já salvas no Romaneio são recuperadas quando a lista é carregada novamente;
5. zerar e salvar a quantidade conferida de uma Peça limpa suas conferências e etiquetas naquele Palete. A limpeza de uma conferência ou a devolução do Romaneio ao trânsito também remove as etiquetas conforme as regras existentes.

O fluxo é online, não suporta conferência simultânea do mesmo Romaneio por vários operadores e depende da feature flag `leituraQrCode`.

## 10. Arquitetura do sistema

### 10.1 Visão de containers

```mermaid
flowchart TB
    Usuario[Usuário web] --> Shell[Portal 360 Web Shell]
    Shell --> MFE[Hub de Formas MFE]
    Operador[Operador de campo] --> Mobile[SigaMe App]
    MFE -->|HTTPS REST| APIM[Azure API Management]
    Mobile -->|HTTPS JSON quando online| APIM
    APIM --> API[Hub de Formas API .NET 9]
    API --> SQL[(Azure SQL)]
    API --> Redis[(Redis)]
    API --> Blob[Azure Blob Storage]
    API --> PubSub[Google Cloud Pub/Sub]
    PubSub --> Datalake[Datalake]
    API -.->|Integração futura a definir| SAP[SAP]
    API -->|REST| Setup[Setup API]
    Entra[Microsoft Entra ID] --> Shell
    Entra --> Mobile
```

### 10.2 Responsabilidades e limites

| Container      | Responsabilidade                               | Deploy documentado                                  |
| -------------- | ---------------------------------------------- | --------------------------------------------------- |
| Portal 360/MFE | Experiência web e chamadas à API               | Azure Web App/App Service                           |
| SigaMe         | Operações online em campo                      | Google Play/App Center; pipeline iOS não confirmado |
| APIM           | Gateway, roteamento, autenticação e throttling | serviço compartilhado                               |
| API            | Regras, dados, arquivos e integrações          | Docker em Kubernetes/AKS                            |
| Azure SQL      | Persistência relacional                        | Azure SQL Database                                  |
| Redis          | Cache distribuído                              | serviço gerenciado, produto exato não informado     |
| Blob Storage   | Excel e fotos                                  | Azure Storage Account                               |
| Pub/Sub        | Transporte de eventos ao Datalake              | Google Cloud gerenciado                             |

### 10.3 Padrão arquitetural

A API é um **monólito modular** baseado em Minimal API. Os endpoints são agrupados por módulos, delegam regras aos serviços, persistem via EF Core e usam infraestrutura compartilhada para autenticação, cache, concorrência, arquivos, telemetria e integrações. MFE e SigaMe não acessam banco nem implementam a fonte definitiva das regras.

## 11. Stack tecnológico

| Área                    | Tecnologias documentadas                                                                                                                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Backend                 | .NET 9, ASP.NET Core Minimal API, EF Core 9.0.8, xUnit, FluentAssertions, AutoMocker, WebApplicationFactory                                                                                                                    |
| Frontend                | Node.js 20+, React 18.3, TypeScript 5.4 strict, styled-components 6, Webpack 5/Module Federation, React Router 6, Axios 1.7, Jest, React Testing Library, Playwright, ESLint e Prettier                                        |
| Mobile                  | React Native 0.83, TypeScript 5.8, React Navigation 7, React Native StyleSheet, Realm 20+ declarado, Axios 1, react-native-app-auth 8+, react-native-sensitive-info 6, react-hook-form 7+, Jest e React Native Testing Library |
| Dados e infraestrutura  | Azure SQL, Redis, Azure Blob Storage, AKS, Azure App Service, APIM, Key Vault, Application Insights, Google Cloud Pub/Sub                                                                                                      |
| Orquestração de entrega | GitHub Spec Kit, preset/extension MRV, Azure DevOps, VS Code/Copilot e MCPs                                                                                                                                                    |

## 12. Componentes internos

### 12.1 API

| Módulo                                             | Responsabilidade                                                                      |
| -------------------------------------------------- | ------------------------------------------------------------------------------------- |
| `HubModule`, `ObraModule`, `FornecedorModule`      | Locais de Estoque, responsáveis, cadastros e consultas                                |
| `ReservaModule`                                    | criação, validação, cancelamento e encerramento                                       |
| `SeparacaoModule`                                  | picking, conclusão e cancelamento                                                     |
| `RomaneioEntradaModule`, `RomaneioSaidaModule`     | recebimento, Conferência, etiquetas QR, despacho, destino, Paletes e histórico        |
| `InventarioModule`                                 | Contagens, consolidação e relatórios                                                  |
| `PecaModule`, `NomenclaturaModule`                 | Peças, etiquetas QR, especificações, regras, nomenclaturas e fotos                    |
| `AlocacaoPecaModule`                               | estoque, movimentação e Estoque Geral                                                 |
| `AnaliseListaModule`                               | Excel, custos e geração de Reservas                                                   |
| `OrdemServicoModule`, `ParametroModule`            | Ordens de Serviço locais, remodelagem e parametrização; integração SAP não confirmada |
| `EnumModule`, `EstadoModule`, `GestaoAcessoModule` | dados de suporte e acesso                                                             |

Padrões compartilhados: `BaseModule`, `ResultSchema<T>`, Execution Builder, File Execution Builder, controle de concorrência com HTTP 409, execução em fila por chave, processamento em background, Redis e DataSync.

### 12.2 MFE

O MFE organiza páginas por domínio, componentes reutilizáveis, serviços HTTP, infraestrutura Axios/log/storage, design tokens, rotas com loaders, contexts e tipos TypeScript. Ele expõe `mount()` via Module Federation e recebe tokens do shell do Portal 360.

### 12.3 SigaMe

O mobile organiza telas de Conferência, leitura de QR Code, Romaneios de Saída, montagem e detalhe de Paletes, estoque, Peças e login; componentes reutilizáveis; infraestrutura de API e autenticação; navegação; contexts; hooks; helpers; enums; tipos; tema e assets. A feature `leituraQrCode` controla a leitura; o acesso à câmera segue as permissões nativas. Telas e estilos `StyleSheet` ficam separados. A edição de Paletes usa Context como estado transitório e persiste de forma síncrona na API.

## 13. Contratos e integrações

### 13.1 Convenções REST

- base configurada por ambiente como `${API_BASE_URL}/${API_PATH}/`;
- rotas contextualizadas por `/hubs/{id}`, `/obras/{id}` e `/fornecedores/{id}`;
- rotas globais para Peças, estados, Ordens de Serviço e Estoque Geral;
- GUID para cadastros e Peças; INT sequencial para Reserva, Romaneio, Separação, Inventário e Ordem de Serviço;
- paginação via `PaginatedRequest` e `PaginatedResponse<T>`;
- arquivos retornados com `Content-Disposition: attachment`;
- operações pesadas usam disparo assíncrono e consulta posterior.

| Resultado                     | HTTP documentado |
| ----------------------------- | ---------------- |
| sucesso com dados             | 200              |
| sucesso sem conteúdo          | 204              |
| validação/regra de negócio    | 400              |
| não encontrado                | 404              |
| concorrência no mesmo recurso | 409              |

### 13.2 SigaMe

O app chama APIM/API por HTTP/JSON, seleciona Local de Estoque, consulta estoque e Peças, confere Romaneios de Entrada e oferece operações de Romaneios de Saída e Paletes com cobertura distinta por tipo de local. Operações administrativas permanecem no web. `react-native-sensitive-info` protege tokens; Realm está declarado, sem uso operacional comprovado em `src/`.

Para Obras e Fornecedores, os serviços mobile incluem listagem e edição de composição de Paletes, consulta de Peças da Reserva e salvamento; a API local revisada também registra a rota de consulta de Peças da Reserva. A publicação e o fluxo ponta a ponta precisam ser confirmados no ambiente-alvo. O dispatch mobile do Hub contém operações de montagem sem integração efetiva equivalente; não se presume paridade entre locais.

Para o recebimento por QR Code, a API e o app possuem fluxos de leitura/conferência integrados. A leitura permanece online, trata leituras inválidas/repetidas e não cria uma fila local de sincronização.

### 13.3 Datalake

A API publica inserções, alterações e exclusões das entidades listadas em `SyncEntities`. O mecanismo é fire-and-forget, aceita consistência eventual e não oferece exactly-once. Falha do Datalake não bloqueia o Hub. Em desenvolvimento, a publicação costuma ficar desabilitada.

Configurações esperadas: ativação, projeto GCP, tópico, credencial JSON, lista de entidades e política de retry. Valores reais são segredos ou parâmetros de ambiente e não estão documentados.

### 13.4 SAP via PI/XI

O código atual contém as entidades locais `ServicoSap`, `OrdemServico` e `OrdemServicoSap`, além de rotas REST para consultar o catálogo local e criar/listar Ordens de Serviço. Não foi identificado cliente SOAP nem chamada ativa ao SAP/PI-XI. WSDL, autenticação técnica, timeout, SLA, ambientes e política de erro/reprocessamento não estão descritos. Consulte [API do SIGA para integração com o CD](./integracao/api-siga-cd.md).

### 13.5 Azure Blob Storage

O container `arquivos` guarda planilhas de Reservas, Inventários, análises, alocações e Estoque Geral. O container `fotos` guarda imagens de nomenclaturas. A connection string vem do Key Vault. Os exemplos documentados indicam foto de até 3 MB e timeout de 300 segundos, mas são valores configuráveis, não garantias de todos os ambientes.

### 13.6 Setup API

A API do Hub consome configurações base por REST. A Setup API possui ownership, repositório e ciclo de vida próprios. O contrato, versionamento efetivo, SLA e testes de contrato não estão detalhados nesta consolidação.

## 14. Segurança

### 14.1 Identidade

O Microsoft Entra ID fornece OAuth 2.0/OpenID Connect. No web, o shell autentica e repassa `accessToken` e `idToken` ao `mount()` do MFE. No mobile, `react-native-app-auth` realiza login, renovação e obtenção de tokens; dados sensíveis são armazenados com `react-native-sensitive-info`.

### 14.2 Headers e autorização

Requisições autenticadas enviam:

```http
Authorization: Bearer {accessToken}
x-id-token: {idToken}
```

APIM e API validam o JWT. A autorização é aplicada server-side por funcionalidade e por Local de Estoque. Ações destrutivas exigem permissão explícita.

### 14.3 Segredos e dados

- connection strings e credenciais das integrações configuradas permanecem na API via Key Vault;
- MFE e SigaMe não acessam diretamente Azure SQL, Blob Storage, SAP ou Pub/Sub;
- os documentos não informam tenant, client IDs, scopes reais, política de rotação, retenção de dados, classificação LGPD ou modelo de ameaças.

## 15. Observabilidade e resiliência

### 15.1 Recursos documentados

- Application Insights/Azure Monitor para logs e telemetria da API e do frontend;
- centralização dos logs de negócio na API;
- histórico de status do Romaneio e `PecaMovimentacao` para auditoria funcional;
- `LogEventos` para eventos não publicados;
- exponential backoff no retry do Pub/Sub;
- Result Pattern para respostas previsíveis;
- controle de concorrência por recurso com HTTP 409;
- fila por chave para serializar operações específicas;
- processamento em background para Estoque Geral;
- Redis para reduzir consultas de dados de baixa volatilidade;
- escalabilidade horizontal da API em AKS como necessidade decorrente da centralização.

### 15.2 Limites

Não estão documentados dashboards, alertas, métricas/SLOs, correlação distribuída, retenção de logs, runbooks, health checks, política de backup/restore, disaster recovery ou procedimentos formais para esgotamento de retries.

## 16. Deploy e CI/CD

Desde 10/08/2026, os três repositórios técnicos compartilham um baseline híbrido: **GitHub Actions** governa pull requests, segurança e releases; **Azure DevOps Pipelines** executa builds de entrega e promoção por ambiente.

| Repositório | GitHub Actions                                                                                | Azure DevOps                                                                                       |
| ----------- | --------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| API         | build/testes/cobertura, CodeQL, Dependency Review, convenções, template, métricas e releases  | build .NET 9, testes, SonarCloud, imagem Docker, migration bundle e artefatos Helm; deploy em AKS  |
| MFE         | lint/testes/cobertura, CodeQL, Dependency Review, convenções, template, validação e releases  | build QAS/PRD com Node 20, validação contra `.env` no artefato e `zipDeploy` em Azure Web App      |
| SigaMe      | lint, TypeScript, testes/cobertura, build Android local, CodeQL, Dependency Review e releases | build Android assinado, SonarCloud e promoção de APK para QAS/PRD; publicação iOS não identificada |

PRs com o label `deploy-qas`, quando integrados à branch da feature, geram tags `vX.Y.Z-qas.N` e GitHub Pre-releases. O merge da PR de Release Please gera a tag estável `vX.Y.Z`. As tags disparam os pipelines Azure; o MFE percorre QAS antes de PRD na release estável, enquanto API e mobile usam pipelines próprios de build e promoção. Hotfixes possuem fluxo específico.

Os workflows de GitHub usam permissões mínimas e não devem consumir credenciais de ambiente, arquivos `.env`, keystores ou certificados de distribuição. Dependabot, CodeQL, Dependency Review e rulesets da `main` dependem da habilitação das configurações de segurança no repositório. A validação de formato de tag nos pipelines Azure emite alerta, sem bloquear a execução.

Os repositórios usam `main` como branch base. No fluxo SDD, uma branch integradora por feature recebe PRs das branches de User Story. Aprovações manuais, rollback operacional, retenção de artefatos fora do GitHub e detalhes de infraestrutura como código ainda não estão consolidados.

## 17. Decisões arquiteturais

As quatro decisões abaixo estão **aceitas**, datadas de abril de 2025.

### ADR-001: arquitetura direta

Não usar Service Bus nem Azure Functions. Fluxos operacionais permanecem request-response; Google Cloud Pub/Sub é a única mensageria e serve exclusivamente ao Datalake.

**Consequências:** menos custo e complexidade; se surgir alto volume ou desacoplamento temporal obrigatório, a decisão deve ser revista.

### ADR-002: API centraliza negócio

Somente a API aplica regras, acessa Azure SQL, manipula Blob Storage e publica eventos. A decisão menciona chamadas ao SAP, mas a implementação ativa não foi confirmada na revisão de 01/12/2026.

**Consequências:** consistência, segurança e observabilidade centralizadas; a API é ponto único de entrada e precisa escalar adequadamente.

### ADR-003: Pub/Sub apenas para Datalake

Eventos de analytics usam fire-and-forget e retry por `LogEventos`; Pub/Sub não coordena componentes internos.

**Consequências:** falhas do Datalake ficam fora do critical path; há consistência eventual, possíveis atrasos e ausência de exactly-once.

### ADR-004: Setup API separada

A Setup API é externa ao maestro. Mudanças nela são dependências entre times, não tarefas internas automáticas.

**Consequências:** ownership claro, porém com risco de incompatibilidade contratual; versionamento e testes de contrato são mitigações declaradas, mas sua implementação não foi confirmada.

O próximo identificador reservado para nova decisão é **ADR-005**.

## 18. Roadmap e débitos técnicos

### 18.1 Estado atual

O **Épico 1 - Fundação Operacional** está documentado como concluído e o sistema como em produção. Ele abrange os cadastros, estoque, Reservas, Análise de Lista, Separações, Romaneios, Inventários, remodelagem, SigaMe e Datalake. A integração operacional ao SAP não foi confirmada no código atual.

O **Épico 2** e os próximos passos permanecem a definir por features especificadas no fluxo SDD. Não existem datas, responsáveis, metas ou priorização futura confirmados.

Entre 30/07 e 11/08/2026, foram integradas à `main` mudanças de responsáveis do Hub, edição de Romaneios, montagem detalhada de Paletes, suporte agregado a múltiplas composições em Obras/Fornecedores e limitação de quantidades pelo saldo da Reserva no SigaMe. Também entraram correções de contagem de Peças, consolidação de Inventário de Hub, planilha de Romaneio, etiquetas, remodelagem e busca para impressão, além do baseline GitHub/Azure dos três projetos. A integração à `main` não comprova promoção para QAS ou produção.

Entre 12/08 e 27/11/2026, as branches `main` receberam novos incrementos: reserva de todo o estoque de uma Obra e melhorias de edição de Reservas Pendentes; carga incremental por planilha e download em Excel de Peças Não Atendidas; recebimento por QR Code com geração e registro de etiquetas; travas de corte por dimensão na Não Remodelagem; e correção da base e validação de medidas das nomenclaturas FM e #FMV. Também foram integradas correções para não reduzir uma Reserva abaixo das quantidades já comprometidas em Romaneios ativos. Esses itens representam alterações no código integrado; a promoção de cada funcionalidade para QAS ou produção não foi confirmada.

### 18.2 Débitos conhecidos

| ID    | Débito                                                                                               | Prioridade registrada           |
| ----- | ---------------------------------------------------------------------------------------------------- | ------------------------------- |
| DT-01 | implementar persistência, fila de sincronização e resolução de conflitos offline do SigaMe           | Alta                            |
| DT-02 | CI/CD mobile cobre apenas Android; iOS depende de builds locais                                      | Média                           |
| DT-03 | README do mobile ainda é genérico                                                                    | Baixa                           |
| DT-04 | remover futuramente `MetroQuadrado`, mantido junto de `ValorArea`                                    | Baixa                           |
| DT-05 | materiais antigos usavam o nome incorreto “Azure Pub/Sub”; implementação real é Google Cloud Pub/Sub | Baixa/corrigido na documentação |

## 19. Setup do ambiente

### 19.1 Repositórios

| Repositório                 | Papel                           |
| --------------------------- | ------------------------------- |
| `portal360-hubformas-docs`  | maestro de documentação e specs |
| `portal360-hubformas-back`  | backend .NET 9                  |
| `portal360-hubformas-front` | MFE React 18                    |
| `portal360-sigame-app`      | mobile React Native             |

O workspace multi-root esperado é `portal360-hubformas.code-workspace`.

### 19.2 Comandos básicos

```powershell
# Abrir o workspace
code portal360-hubformas.code-workspace

# Backend
cd ../hubformas-api
dotnet restore
dotnet build hubformas-api.sln

# Frontend
cd ../hubformas-front
npm install
npm run start

# Mobile Android
cd ../MRVSigaMeApp
npm install
npm run android
```

Pré-requisitos explícitos na stack: .NET 9, Node.js 20+ para o frontend, Node.js 22.21.1 e Java 17 nos builds de release do mobile, toolchain React Native/Android, acesso aos registries/feeds necessários e configurações de ambiente. Versões locais de Android SDK, Docker e Kubernetes CLI, credenciais, variáveis e passos de banco não estão consolidados nos documentos-fonte.

### 19.3 Setup do maestro AIDD/SDD

O PRD de setup registra a adoção do preset `mrv-aidd-producao-maestro` e da extension `mrv-aidd-producao`, catálogos MRV, constituições, agents, prompts, hooks e configuração dos targets. O estado documental atual inclui backend, frontend e mobile como targets; a Setup API não é target.

> **Nota histórica:** o PRD foi escrito quando o repositório era descrito como vazio e algumas seções citavam somente API e frontend. Essa descrição não representa o estado consolidado de 30/07/2026, no qual a documentação existe e o mobile integra a orquestração.

## 20. Fluxo AIDD/SDD

### 20.1 Conceitos

- **AIDD:** desenvolvimento conduzido por IA com validação humana em cada gate;
- **SDD:** a especificação é a fonte de verdade funcional;
- **Spec Kit:** CLI/comandos usados para gerar specs, planos e tarefas;
- **upstream:** discovery anterior à squad;
- **downstream:** documentação, especificação, planejamento, implementação e entrega;
- **maestro:** repositório que guarda documentação e specs, sem código de produção.

### 20.2 Upstream e handover

UX percorre cinco módulos: mergulho no problema, propósito/OKRs, olhar do usuário, priorização do backlog e protótipo/Feature Framing. A entrega esperada no Épico contém quatro artefatos:

1. Contexto Geral;
2. Contexto do Épico;
3. Protótipo HiFi no Figma;
4. Feature Framing priorizado.

O PO valida o handover. Ausências não são preenchidas por suposição: a documentação usa o que existir e `/speckit.specify` conduz entrevista para esclarecer lacunas.

### 20.3 Cardinalidade e fontes de verdade

```text
1 Épico → N Features → 1 spec.md por Feature → N User Stories por spec
```

- `spec.md` no maestro: fonte funcional, editada somente no maestro;
- `contracts/` no client: contrato/DTO autorado pelo frontend e/ou mobile;
- `plan.md`, `research.md` e `tasks.md`: artefatos técnicos locais de cada repositório;
- código e testes: implementados no repositório do ownership;
- Azure DevOps: rastreio compartilhado de Épico, Feature, User Stories e progresso.

### 20.4 Fases downstream

| Fase             | Responsável    | Comando/ação                                          | Saída                                           |
| ---------------- | -------------- | ----------------------------------------------------- | ----------------------------------------------- |
| Documentar       | Tech Lead      | `/speckit.mrv-aidd-producao.documentar-sistema`       | documentação consolidada                        |
| Especificar      | PO + Tech Lead | `/speckit.specify`                                    | `spec.md` inicial                               |
| Clarificar       | PO + Tech Lead | `/speckit.clarify`                                    | `spec.md` validado                              |
| Sincronizar      | PO             | `/speckit.mrv-aidd-producao.sincronizar-us-devops`    | Feature/USs no ADO e cópia do `spec.md`         |
| Planejar clients | Tech Lead      | `/speckit.plan` no front/mobile                       | plano, contrato e modelo DTO                    |
| Planejar backend | Tech Lead      | copiar contrato conciliado e executar `/speckit.plan` | plano e modelo de persistência                  |
| Configurar US    | Dev            | `/speckit.mrv-aidd-producao.configurar-us USn`        | branch da US                                    |
| Decompor         | Dev            | `/speckit.tasks USn`                                  | seção da US no `tasks.md` único da feature/repo |
| Implementar      | Dev            | `/speckit.implement USn`                              | código e testes                                 |
| Finalizar        | Dev            | `/speckit.mrv-aidd-producao.terminar-us USn`          | validação, commit, push e PR                    |

### 20.5 Contrato client-first

O `/sincronizar` distribui o `spec.md`, não o contrato. Frontend e mobile geram seus contratos no `/plan`; quando ambos participam, conciliam uma versão. O contrato conciliado é copiado manualmente para a API, cujo plano deve consumi-lo e produzir seu próprio modelo de persistência. Mudanças no contrato começam no client autor e são recopiadas ao backend.

### 20.6 Ownership e propagação

| Target            | Ownership | Marcador   |
| ----------------- | --------- | ---------- |
| `hubformas-api`   | backend   | `[BACK]`   |
| `hubformas-front` | frontend  | `[FRONT]`  |
| `MRVSigaMeApp`    | mobile    | `[MOBILE]` |

Cada repo recebe apenas o trabalho pertinente e preserva User Stories dos demais ownerships. A mesma feature pode ter numerações locais diferentes; o slug identifica a correspondência.

### 20.7 Branches e releases

| Item        | Padrão                                 |
| ----------- | -------------------------------------- |
| base        | `main`                                 |
| integradora | `<NNN>-<slug>`                         |
| User Story  | `feature/<feature>/usN`                |
| commit      | `feature AB#<workItemId>: <descrição>` |
| PR da US    | branch da US para integradora          |
| PR final    | integradora para `main`                |
| release     | tag `vX.Y.Z` em `main`                 |

Paralelismo é permitido quando contratos e fundação estão prontos e as USs não disputam os mesmos arquivos. Dependências entre features são decididas por PO/TL; dependências entre USs devem ser declaradas no plano.

### 20.8 Gates humanos

1. handover com artefatos do upstream;
2. documentação consolidada;
3. spec validado por PO e Tech Lead;
4. board sincronizado e specs distribuídos;
5. plano aprovado, incluindo fundação, contratos, riscos e paralelismo;
6. PR revisado e testes aprovados antes da produção.

### 20.9 Ferramentas externas necessárias

- Azure DevOps MCP para work items e sincronização;
- Figma MCP para protótipos;
- Draw.io MCP para diagramas C4;
- Microsoft Learn para pesquisa técnica oficial;
- Playwright para validação web/E2E;
- integração GitHub para branches e PRs, conforme o ambiente de hospedagem.

URLs, autenticação e disponibilidade dessas ferramentas devem ser confirmadas no ambiente corporativo. O material de AIDD cita um Épico real, **“Implementar Módulo de Serviços” (AB#984404)**, e quatro Features do board como exemplo; seus detalhes funcionais, regras, OKR e protótipo são declaradamente ilustrativos e não constituem requisitos confirmados.

## 21. Alertas e limitações

> [!IMPORTANT]
> **Não há Service Bus nem Azure Functions no Hub de Formas.** Materiais que os atribuam ao sistema estão desatualizados ou fazem comparação com outro produto.

> [!IMPORTANT]
> **O Datalake recebe eventos via Google Cloud Pub/Sub.** A expressão histórica “Azure Pub/Sub” está incorreta.

> [!WARNING]
> **Offline-first não está comprovado no código atual.** Realm está declarado como dependência, mas schemas, abertura de banco e fila de sincronização não foram identificados em `src/`.

> [!WARNING]
> **A cobertura mobile de Paletes varia por Local de Estoque.** O código local revisado registra rotas e serviços de consulta de Peças da Reserva para Obras e Fornecedores, mas não houve homologação nos ambientes. O dispatch do Hub contém operações de montagem sem integração efetiva equivalente.

> [!NOTE]
> **QR Code no SigaMe é uma jornada de recebimento, não de inclusão manual em Paletes de Saída.** A leitura no recebimento de Obras/Fornecedores já possui rotas e tela próprias, é controlada pela flag `leituraQrCode` e exige conectividade com a API. A integração do código não confirma que a flag esteja habilitada em cada ambiente.

> [!WARNING]
> **Setup API é dependência externa.** Alterações de contrato exigem coordenação entre times; versionamento e testes de contrato foram propostos como mitigação, mas não estão comprovados nos documentos lidos.

> [!NOTE]
> O PRD de setup é histórico. Afirmações de que o maestro estava vazio, tinha apenas API/frontend ou ainda precisava criar toda a documentação foram superadas pelo estado atual.

> [!NOTE]
> Valores de configuração mostrados para Blob Storage, Pub/Sub e autenticação são exemplos/placeholders. Não devem ser tratados como valores produtivos.

## 22. Lacunas e pendências

| Tema             | Lacuna ou pendência                                                                                             | Tratamento recomendado                                                          |
| ---------------- | --------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| Roadmap          | Épico 2, prioridades, datas, responsáveis e resultados esperados não definidos                                  | PO e Squad Leader devem priorizar no fluxo SDD                                  |
| Regras           | algumas regras podem existir apenas nos serviços da API                                                         | validar código e testes ao especificar cada feature                             |
| Estados          | não há transições completas para Fornecedor, alocação e todos os cancelamentos                                  | confirmar enums e serviços da API                                               |
| SigaMe           | persistência e sincronização offline não implementadas no código `src/` atual; a leitura QR também opera online | definir estratégia, schemas, fila e critérios de consistência                   |
| Paletes mobile   | cobertura de montagem varia por Local de Estoque; código e publicação/funcionamento em ambiente não são equivalentes | validar ponta a ponta por local e corrigir gaps confirmados, sem presumir paridade |
| SAP              | WSDL, autenticação, SLA, timeout, retry, ownership e ambientes ausentes                                         | obter contrato e runbook com o time SAP/PI                                      |
| Setup API        | versão, endpoints, SLA e testes de contrato ausentes                                                            | formalizar contrato com o time proprietário                                     |
| Entra ID         | tenant, client IDs, scopes, roles e rotação não documentados                                                    | registrar configuração por ambiente sem expor segredos                          |
| Segurança        | LGPD, retenção, threat model, pentest e resposta a incidentes não descritos                                     | criar documentação de segurança operacional                                     |
| Observabilidade  | faltam SLOs, alertas, dashboards, correlação e runbooks                                                         | definir baseline operacional e donos dos alertas                                |
| Infraestrutura   | faltam naming, regiões, ambientes, IaC, backup, DR e capacidade                                                 | consolidar topologia e requisitos não funcionais                                |
| CI/CD            | aprovações manuais, rollback operacional e retenção de artefatos não estão consolidados                         | complementar o baseline com runbooks e responsáveis                             |
| Mobile iOS       | pipeline não publica iOS                                                                                        | decidir estratégia e responsável                                                |
| Área de Peça     | coexistência de `MetroQuadrado` e `ValorArea`                                                                   | planejar migração e remoção do legado                                           |
| Documentação     | `epicos-e-roadmap.md` diz que débitos ainda seriam documentados, mas há uma lista posterior de cinco débitos    | considerar a lista de débitos como fonte atual e alinhar o documento de produto |
| Riscos de ADR    | alguns ADRs registram “nenhum risco”, embora descrevam riscos futuros de escala, contrato e confiabilidade      | revisar linguagem nas próximas atualizações dos ADRs                            |
| AIDD/SDD         | MCPs, preset/extension, hooks e comandos dependem da configuração local/corporativa                             | executar smoke test do fluxo e registrar evidências                             |

## 23. Documentos-fonte consolidados

O catálogo abaixo registra os documentos do maestro utilizados na consolidação-base de 11/08/2026. Para esta atualização, também foram conferidas as especificações e implementações integradas nas branches principais dos repositórios técnicos: API (features 006, 007, 013, 014 e 015), MFE (features 006, 007, 013 e 014) e SigaMe (feature 010 de recebimento por QR Code).

1. `README.md`
2. `docs/README.md`
3. `docs/setup.md`
4. `docs/aidd/fluxo-epico-aidd-sdd.md`
5. `docs/produto/visao-geral.md`
6. `docs/produto/personas-e-jornadas.md`
7. `docs/produto/regras-de-negocio.md`
8. `docs/produto/epicos-e-roadmap.md`
9. `docs/dominio/glossario.md`
10. `docs/dominio/entidades.md`
11. `docs/dominio/estados-e-transicoes.md`
12. `docs/dominio/fluxos-de-negocio.md`
13. `docs/arquitetura/README.md`
14. `docs/arquitetura/visao-containers.md`
15. `docs/arquitetura/visao-componentes.md`
16. `docs/arquitetura/stack-tecnologico.md`
17. `docs/arquitetura/decisoes/README.md`
18. `docs/arquitetura/decisoes/ADR-001-arquitetura-direta-sem-service-bus.md`
19. `docs/arquitetura/decisoes/ADR-002-api-centraliza-negocio.md`
20. `docs/arquitetura/decisoes/ADR-003-pubsub-apenas-para-datalake.md`
21. `docs/arquitetura/decisoes/ADR-004-setup-api-separado.md`
22. `docs/integracao/README.md`
23. `docs/integracao/contratos-api.md`
24. `docs/integracao/sigame.md`
25. `docs/integracao/datalake-pubsub.md`
26. `docs/integracao/sap.md`
27. `docs/integracao/entra-id.md`
28. `docs/integracao/blob-storage.md`
29. `docs/evolucao/roadmap.md`
30. `docs/evolucao/debitos-tecnicos.md`
31. `docs/centro-distribuicao/as-is-siga.md` (consolidação AS IS e verificação estática complementar em 28/12/2026)

---

**Última atualização:** 28/12/2026
**Relacionados:** conteúdo integral consolidado neste documento; não há dependência de links internos para sua compreensão.