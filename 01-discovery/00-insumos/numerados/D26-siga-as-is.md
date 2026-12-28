# D26 — siga-as-is.md

D26:L0001 | # AS IS do SIGA — estado atual do sistema
D26:L0002 | **Data de referência:** 28/12/2026
D26:L0003 | **Sistema:** SIGA — Sistema Integrado de Gestão de Inventários, anteriormente Hub de Formas.
D26:L0004 | **Escopo:** capacidades atuais dos canais web e SigaMe, API, domínio, persistência e integrações.
D26:L0005 | **Método:** consolidação da documentação e da inspeção estática dos três repositórios, com verificações pontuais do código local nesta data. Não houve homologação funcional, acesso ao ambiente de produção ou execução de testes nesta análise.
D26:L0006 | ## 1. Resumo executivo
D26:L0007 | O SIGA é um sistema de gestão de estoque e movimentação de formas de alumínio e Peças entre **Hubs, Obras e Fornecedores**. Seu núcleo é o catálogo de Peças, a localização física, o saldo por local, as Reservas, a Separação, os Romaneios, a conferência de recebimento e o Inventário.
D26:L0008 | Possui aplicação web integrada ao Portal 360, operações móveis no SigaMe e uma API própria que centraliza regras de negócio e acesso aos dados. Também oferece análise de planilhas de Peças, composição de paletes, etiquetas QR e funções locais de remodelagem e Ordens de Serviço.
D26:L0009 | **O SIGA atual não é um WMS genérico integrado ao SAP.** Não foi comprovado conector SAP ativo, controle logístico por material/lote/origem fiscal/HU, motor de tarefas WMS ou liberação fiscal de cargas. A presença de campos e rotas com o nome “SAP” não comprova comunicação com esse sistema.
D26:L0010 | Este documento descreve o **AS IS**, sem selecionar solução para o CD, propor implantação do EWM ou transformar requisitos futuros em capacidades existentes. A comparação com o CD permanece na [análise de aderência](./analise-requisitos-cd-siga.md).
D26:L0011 | ## 2. Base de evidência e limites
D26:L0012 | ### 2.1 Referência do código local
D26:L0013 | | Repositório | Branch local consultada | HEAD na data da análise |
D26:L0014 | |---|---|---|
D26:L0015 | | `portal360-hubformas-back` | `main` | `439edd37` |
D26:L0016 | | `portal360-hubformas-front` | `main` | `5ba0d8eb` |
D26:L0017 | | `portal360-sigame-app` | `main` | `8a876df8` |
D26:L0018 | Os identificadores registram a referência local, **não a versão implantada**. Alterações não commitadas eventualmente presentes na árvore de trabalho não são identificadas pelo HEAD.
D26:L0019 | A inspeção desta atualização incluiu funcionalidades recentes de inventário, movimentação entre posições, planilhas de Romaneio e acesso por estoque, além de entidades, rotas, serviços mobile e dependências do frontend.
D26:L0020 | ### 2.2 Como interpretar as afirmações
D26:L0021 | - **Implementação identificada:** há código ou evidência documental técnica da capacidade; isso não garante disponibilidade ponta a ponta em produção.
D26:L0022 | - **Cobertura limitada:** parte do fluxo existe, mas varia por canal, local de estoque ou contrato.
D26:L0023 | - **Não comprovado:** não foi encontrada evidência suficiente nas fontes consultadas. Não significa auditoria exaustiva de todos os ambientes ou sistemas externos.
D26:L0024 | - Status e relacionamentos do modelo não comprovam, isoladamente, todas as ações de interface, permissões ou transições de negócio.
D26:L0025 | ## 3. Domínio e informações controladas
D26:L0026 | | Conceito | Representação atual |
D26:L0027 | |---|---|
D26:L0028 | | Local de Estoque | Hub, Obra ou Fornecedor, identificado pelo tipo e pelo respectivo identificador. |
D26:L0029 | | Localização no Hub | Hierarquia **Hub → Fileira → Posição**; existem bloqueios e capacidade global do Hub. |
D26:L0030 | | Peça | Item do domínio de formas, com nomenclatura, especificação, dimensões, área e classificações. O catálogo de Peças não deve ser interpretado como cadastro de materiais SAP ou serialização universal de cada unidade física. |
D26:L0031 | | Nomenclatura | Códigos e especificações MRV/Fornecedor, regras de cálculo de área e parâmetros associados. |
D26:L0032 | | Alocação | Quantidade de uma Peça em um local; para Hub, pode estar associada à Posição. |
D26:L0033 | | Movimentação | Registro de entrada/saída e motivo, com quantidades anterior, movimentada e atualizada e referências operacionais. |
D26:L0034 | | Reserva | Solicitação e comprometimento de Peças, com origem, destino, finalidade, datas e itens. |
D26:L0035 | | Separação | Preparação de Peças a partir de Reservas para atendimento e envio. |
D26:L0036 | | Romaneio | Documento operacional de transporte/movimentação, itens, paletes e histórico de estados. |
D26:L0037 | | Inventário | Contagem por local, com Peças e, no Hub, Posições; suporta até três contagens e cálculo de acuracidade. |
D26:L0038 | | Análise de Lista | Processamento de planilhas de Peças, atendimento e cálculos relacionados ao domínio de formas. |
D26:L0039 | | Ordem de Serviço | Solicitação local de serviços a Fornecedor, com itens de catálogo que podem ter código SAP. |
D26:L0040 | Cadastros e Peças usam predominantemente GUIDs; Reservas, Separações, Romaneios, Inventários e Ordens de Serviço possuem identificadores inteiros no modelo. Os relacionamentos detalhados estão em [entidades do domínio](../dominio/entidades.md).
D26:L0041 | ## 4. Funcionalidades atuais
D26:L0042 | | Área | Capacidade identificada | Limite do AS IS |
D26:L0043 | |---|---|---|
D26:L0044 | | Cadastros | Hubs, Obras, Fornecedores, Peças, nomenclaturas, especificações, Fileiras e Posições. | Modelo especializado em formas; não há replicação de mestres SAP comprovada. |
D26:L0045 | | Estoque | Consulta de saldo, quantidade reservada/disponível, entrada/alocação e movimentações por local. No Hub, há movimentação em massa de Peças entre Posições, preservando na origem a quantidade comprometida.
D26:L0046 | | Quantidades do modelo usam `double`; não foi comprovado controle WMS por lote, origem fiscal, HU ou conversões logísticas por material SAP. “Em massa” refere-se às Peças selecionadas, não a lote SAP. |
D26:L0047 | | Reserva | Criação, consulta, alteração, cancelamento, validação de itens/Excel e exportações, conforme local e rota. O cálculo de Disponível considera compromissos pendentes e não expõe saldo negativo; adição de Peças e tratamento de excedentes são restritos a Reservas de Obra.
D26:L0048 | | Não equivale à Requisição de Compra do PAM, MRP ou pedido de compra SAP. |
D26:L0049 | | Separação | Preparação e acompanhamento do atendimento de Reservas; regras de consumo de saldo. | Não foi identificado motor de ondas, filas/recursos e tarefas WMS por delivery/lote. |
D26:L0050 | | Saída e paletes | Romaneios, composição de Peças em paletes, destino, previsão e registro de saída, conforme canal/local. | Palete operacional não comprova HU persistente, SSCC ou confirmação fiscal. A cobertura mobile não é uniforme. |
D26:L0051 | | Entrada | Confirmação de recebimento, conferência de Peças, divergência/recusa e entrada no estoque. Para Obras/Fornecedores, há recebimento total e conferência em massa por planilha; a função não se aplica ao Hub. | Não há inbound delivery SAP, GR integrado ou put-away dirigido por tarefa comprovados. |
D26:L0052 | | Inventário | Contagens, divergências, consolidação local e acuracidade. Os tipos incluem Baixa de Sucata, Correção de Dados e Inventário Anual, conforme local. | A classificação e o processamento continuam locais; não foi comprovada aprovação segregada completa ou postagem de ajustes ao SAP. |
D26:L0053 | | Planilhas | Importações e validações de formatos específicos de Peças, Reservas, PackLists e Análise de Lista. Romaneios usam um modelo atualizado para download e upload. | “Importação” significa entrada de arquivo/dados nesses fluxos; não processo de comércio exterior nem validação fiscal de materiais importados. |
D26:L0054 | | Remodelagem e serviços | Parâmetros, cálculos, telas e entidades de serviços, refugo e Ordens de Serviço locais. | Não tratar o ciclo de aprovação/execução externa como comprovado somente pela existência de estados e telas. |
D26:L0055 | | Etiquetas | Emissão de etiquetas QR de Peças e leitura mobile em fluxo específico de conferência. | Não comprova leitura GS1/Code 128, identificação fiscal, impressão HU/SSCC ou integração com coletores industriais. |
D26:L0056 | | Relatórios/consultas | Listagens, filtros, estoque, movimentações e geração assíncrona de extrato de Estoque Geral. | Não há painel WMS de quarentena, reconciliação SAP ou monitor de interfaces SAP comprovado. |
D26:L0057 | | Administração técnica | Módulos de acesso, gestão de quais estoques cada usuário pode acessar, parâmetros e feature flags. | Disponibilidade de cada função depende também de permissões, configuração e versão publicada; o controle não representa autorização SAP. |
D26:L0058 | ## 5. Fluxos operacionais existentes
D26:L0059 | ### 5.1 Reserva → Separação → Romaneio → Recebimento
D26:L0060 | 1. O usuário seleciona locais e Peças e registra uma Reserva.
D26:L0061 | 2. O sistema valida o atendimento conforme saldo e regras do local.
D26:L0062 | 3. A Separação prepara as Peças para envio.
D26:L0063 | 4. O Romaneio registra o transporte e a composição de itens/paletes.
D26:L0064 | 5. O destino confirma o recebimento e confere as Peças.
D26:L0065 | 6. Divergências são registradas; a confirmação de entrada atualiza o estoque de destino conforme o fluxo.
D26:L0066 | Esse é o ciclo do domínio de formas. Não implica emissão de nota fiscal, atualização de delivery SAP ou execução de GR/GI. O momento exato de alteração de saldo depende da operação e do serviço, não apenas do nome do estado.
D26:L0067 | ### 5.2 Análise de Lista
D26:L0068 | O usuário envia planilha em formato reconhecido, o sistema valida Peças e atendimento, calcula métricas/custos relacionados a corte, solda, remodelagem e sucata e permite gerar Reservas conforme o fluxo. Há uso de Blob Storage para arquivos.
D26:L0069 | Não é validador genérico de dados de compra internacional, classificação fiscal, DI ou documentação de importação.
D26:L0070 | ### 5.3 Inventário
D26:L0071 | O Inventário registra o saldo de referência e contagens. O modelo admite primeira, segunda e terceira contagens, identifica consistência e calcula acuracidade. A consolidação ajusta o estoque local conforme os serviços do domínio.
D26:L0072 | Não se considera comprovada uma integração contábil SAP ou uma governança universal de aprovação por pessoa distinta da contagem.
D26:L0073 | ### 5.4 Ordens de Serviço
D26:L0074 | A API consulta um catálogo local de serviços e permite criar/listar Ordens de Serviço. Há entidades relacionadas a remodelagem e refugo. O catálogo `ServicoSap` é lido do banco do SIGA; os códigos SAP presentes nos dados não demonstram chamada externa.
D26:L0075 | Os fluxos e estados detalhados permanecem em [fluxos de negócio](../dominio/fluxos-de-negocio.md) e [estados e transições](../dominio/estados-e-transicoes.md).
D26:L0076 | ## 6. Canais de uso
D26:L0077 | ### 6.1 Web — Portal 360
D26:L0078 | Microfrontend React 18/TypeScript, com Module Federation e styled-components. Possui páginas para cadastros, estoque por posição, Reservas, Separação, Romaneios, recebimento, Inventário, Análise de Lista, remodelagem e serviços. O frontend organiza chamadas em serviços e infraestrutura HTTP.
D26:L0079 | A gestão de acesso aos estoques permite listar, filtrar, exportar, cadastrar/editar e selecionar estoques associados a usuários, integrada à restrição de acesso. O cliente HTTP Web identifica a origem da chamada como `Web`.
D26:L0080 | A existência de uma página não prova que todas as ações estejam habilitadas para todos os usuários ou publicadas no ambiente. O canal web concentra funções administrativas e de gestão que não possuem equivalentes completos no mobile.
D26:L0081 | ### 6.2 Mobile — SigaMe
D26:L0082 | Aplicativo React Native para operações em campo. Foram identificados seleção de local, consulta de estoque/Peças, recebimento/conferência de Romaneios e operações de saída/paletes, com diferenças entre Hub, Obra e Fornecedor.
D26:L0083 | - Opera com chamadas HTTP online à API via APIM.
D26:L0084 | - O cliente HTTP identifica a origem da chamada como `SigaMe`; a API registra a origem de criação/atualização para auditoria. Esse dado não substitui autenticação ou autorização.
D26:L0085 | - A leitura por câmera identificada usa `react-native-vision-camera` configurada para **QR**.
D26:L0086 | - O fluxo trata leituras inválidas/repetidas e permite registrar divergência quando a Peça lida não consta do Romaneio.
D26:L0087 | - Realm é dependência declarada, mas armazenamento/fila de sincronização operacional offline não foram identificados na inspeção consolidada.
D26:L0088 | - Parte das operações de saída/montagem do Hub possui retornos simulados ou funções sem chamada de API em dispatches mobile. Não se deve afirmar paridade com Obras e Fornecedores.
D26:L0089 | **Atualização em relação às fontes antigas:** documentos mobile de agosto apontavam a consulta de Peças da Reserva como pendente. O código local atual de `ReservaModule` já registra `GET /{obras|fornecedores}/{id}/reservas/{idReserva}/pecas`.
D26:L0090 | Portanto, a ausência dessa rota não é mantida como limitação atual; sua publicação, compatibilidade e uso ponta a ponta ainda não foram homologados nesta análise.
D26:L0091 | ## 7. Arquitetura técnica atual
D26:L0092 | | Elemento | Papel atual identificado/documentado |
D26:L0093 | |---|---|
D26:L0094 | | Portal 360 e MFE SIGA | Experiência web e consumo da API. |
D26:L0095 | | SigaMe | Canal móvel online de operação em campo. |
D26:L0096 | | APIM | Gateway corporativo entre canais e API. |
D26:L0097 | | API .NET 9 Minimal API | Endpoints organizados em módulos, serviços de negócio, validação e persistência. |
D26:L0098 | | Azure SQL / EF Core | Banco operacional do SIGA e modelo relacional de formas. |
D26:L0099 | | Blob Storage | Arquivos, planilhas e imagens conforme os fluxos. |
D26:L0100 | | Redis | Cache de dados/consultas conforme configuração. |
D26:L0101 | | DataSync / Google Cloud Pub/Sub | Captura/publicação de eventos de entidades configuradas para o Datalake, com tratamento de pendências e retentativas. |
D26:L0102 | | Microsoft Entra ID / Portal360Auth | Identidade e permissões de acesso dos canais/rotas. |
D26:L0103 | | Telemetria | Infraestrutura/configuração de logs e Application Insights; efetividade e alertas em ambiente não foram verificados. |
D26:L0104 | O fluxo principal é **Web/SigaMe → APIM → API → banco**; arquivos, cache e publicação ao Datalake são dependências específicas. A hospedagem documentada é Azure Web App para o MFE e Kubernetes/AKS para a API, sem inspeção da infraestrutura efetivamente implantada nesta rodada.
D26:L0105 | Não há evidência de Service Bus ou Azure Functions no núcleo descrito. Setup API é produto separado e não deve ser confundido com a API SIGA. Detalhes estão na [visão de containers](../arquitetura/visao-containers.md) e na [visão técnica da API](../integracao/api-siga-cd.md).
D26:L0106 | ## 8. Integrações e fronteiras atuais
D26:L0107 | | Sistema/integração | Situação no AS IS |
D26:L0108 | |---|---|
D26:L0109 | | Portal 360 / APIM / Entra ID | Integração dos canais com identidade, gateway e API própria documentada no código e nas fontes técnicas. |
D26:L0110 | | Blob / Redis | Uso para arquivos e cache; não constituem integração de negócio SAP. |
D26:L0111 | | Datalake | DataSync/Pub/Sub possui implementação de eventos e retentativas. Não comprova entrega efetiva em ambiente, captura de todas as entidades ou atomicidade de outbox. |
D26:L0112 | | SAP / PI-XI | Conector ativo não comprovado. A consulta de serviços SAP identificada acessa tabela local. |
D26:L0113 | | APASSOS | Não foi identificada integração do SIGA com o software SAP de compras, pagamentos, workflow e adiantamentos. Esses processos não pertencem às capacidades comprovadas do SIGA. |
D26:L0114 | | ECOPAM/PAM / MRP | Não foi identificada execução ou integração dos processos de demanda, R.C., LOF e planejamento MRP no SIGA. |
D26:L0115 | | SAP EWM / TM e fiscal | Não há integração transacional ou liberação fiscal de carga comprovada no SIGA atual. |
D26:L0116 | DataSync não deve ser descrito como barramento transacional SAP. Retentativa de publicação não significa, isoladamente, garantia ponta a ponta de entrega única ou reconciliação de saldo.
D26:L0117 | ## 9. Controles atuais e seus limites
D26:L0118 | | Controle encontrado | Comportamento/limite |
D26:L0119 | |---|---|
D26:L0120 | | Disponibilidade de estoque | `PecaAlocacao` calcula disponível a partir da quantidade menos Reservas pendentes aplicáveis. |
D26:L0121 | | Tipo de Inventário | Os fluxos classificam inventários conforme local e finalidade; a classificação não envia ajuste ou movimento ao SAP. |
D26:L0122 | | Movimentação em massa no Hub | Move as Peças selecionadas entre Posições em uma operação descrita como atômica, sem mover na origem o saldo reservado. Não é rastreio de lote SAP. |
D26:L0123 | | Retirada de Peças | A entidade rejeita retirada superior ao disponível e quantidade não positiva no método de alteração. Isso não prova a mesma validação em qualquer caminho de ajuste de saldo. |
D26:L0124 | | Bloqueio durante Inventário | Métodos de alteração da alocação impedem operações quando o status é Inventário. |
D26:L0125 | | Localização do Hub | A alteração de alocação do Hub exige Posição identificada nesse fluxo. |
D26:L0126 | | Histórico de movimentação | Registra quantidades antes/movimento/depois, motivo e referências a documentos operacionais. Não equivale a auditoria universal de todo campo e toda ação. |
D26:L0127 | | Validação e erros | API utiliza Result Pattern, validações e tratamento por módulos; há referências de controle de concorrência e restrições de banco na inspeção consolidada. Não foi demonstrada cobertura completa de operações concorrentes. |
D26:L0128 | | Acesso | Permissões por endpoint e controles por estoque; configuração efetiva por usuário/ambiente não foi auditada. |
D26:L0129 | | Origem da chamada | O cabeçalho `x-client-application` distingue Web e SigaMe para auditoria de criação/atualização; ausência ou valor não reconhecido resulta em origem não identificada, não em concessão de acesso. |
D26:L0130 | | QR | Fluxo mobile trata leitura inválida/repetida e identificação de Peça. Não valida lote/origem fiscal de uma carga. |
D26:L0131 | Esses controles ajudam a reduzir erros no domínio atual, mas **não comprovam as invariantes críticas do CD**, especialmente quantidade por origem, lote autorizado, conteúdo da carga e autorização fiscal.
D26:L0132 | ## 10. Capacidades não comprovadas no SIGA atual
D26:L0133 | Esta lista delimita o AS IS; não constitui backlog aprovado:
D26:L0134 | - Cadastro/logística genérica por material SAP, lote, validade, origem fiscal e conversões de embalagem.
D26:L0135 | - HU/LPN persistente, SSCC e rastreabilidade logística material → lote → HU → delivery.
D26:L0136 | - Zonas, docas, staging e capacidade por endereço no modelo completo de WMS.
D26:L0137 | - Tarefas dirigidas de put-away, picking, packing, ressuprimento e ondas.
D26:L0138 | - Conferência cega, quarentena/qualidade integrada ao SAP e agenda de doca/pátio.
D26:L0139 | - Recebimento de deliveries SAP e confirmação integrada de GR/GI, ajustes e estornos.
D26:L0140 | - Reconciliação SAP × SIGA × físico e monitor de interfaces SAP com recuperação.
D26:L0141 | - Validação fiscal da composição nacional/importada da carga e bloqueio de saída por autorização fiscal.
D26:L0142 | - Offline operacional com fila, sincronização e resolução de conflitos no SigaMe.
D26:L0143 | - Integração de RF industrial/GS1, transporte, frete e POD.
D26:L0144 | Devolução ou cancelamento no domínio de formas não devem ser tratados automaticamente como ciclo de devolução fiscal e estorno pós-contabilização no SAP.
D26:L0145 | ## 11. Fontes e rastreabilidade
D26:L0146 | ### Documentação consolidada
D26:L0147 | - [Análise de aderência SIGA × CD](./analise-requisitos-cd-siga.md) — inspeção estática dos três repositórios e lacunas identificadas.
D26:L0148 | - [Entidades](../dominio/entidades.md), [fluxos de negócio](../dominio/fluxos-de-negocio.md) e [estados e transições](../dominio/estados-e-transicoes.md) — detalhes do domínio atual.
D26:L0149 | - [API SIGA](../integracao/api-siga-cd.md) e [situação SAP](../integracao/sap.md) — contratos e limites de integração.
D26:L0150 | - [SigaMe](../integracao/sigame.md) — referência mobile histórica; a pendência de rota mencionada nesse documento foi reavaliada na seção 6.2.
D26:L0151 | - [Arquitetura de containers](../arquitetura/visao-containers.md) — arquitetura documentada, não verificação de infraestrutura ativa.
D26:L0152 | ### Evidências pontuais no código local
D26:L0153 | Os links abaixo atravessam repositórios irmãos e dependem da organização local do workspace:
D26:L0154 | - [PecaAlocacao.cs](../../../portal360-hubformas-back/src/hubformas-api/Data/Database/Entities/PecaAlocacao.cs) — saldo, Reservas, validações e bloqueios.
D26:L0155 | - [PecaMovimentacao.cs](../../../portal360-hubformas-back/src/hubformas-api/Data/Database/Entities/PecaMovimentacao.cs) — quantidades e referências do histórico operacional.
D26:L0156 | - [Inventario.cs](../../../portal360-hubformas-back/src/hubformas-api/Data/Database/Entities/Inventario.cs) — estrutura de contagens e acuracidade.
D26:L0157 | - [ReservaModule.cs](../../../portal360-hubformas-back/src/hubformas-api/Modules/ReservaModule.cs) — contratos, incluindo consulta de Peças por Reserva de Obra/Fornecedor.
D26:L0158 | - [InventarioModule.cs](../../../portal360-hubformas-back/src/hubformas-api/Modules/InventarioModule.cs) e [AcessoEstoqueModule.cs](../../../portal360-hubformas-back/src/hubformas-api/Modules/AcessoEstoqueModule.cs) — tipos de Inventário e gestão de acesso aos estoques.
D26:L0159 | - [UploadExcelRomaneioService.cs](../../../portal360-hubformas-back/src/hubformas-api/Services/RomaneioSaidaServices/UploadExcelRomaneioService.cs) e [ConferirRomaneioPorPlanilhaService.cs](../../../portal360-hubformas-back/src/hubformas-api/Services/RomaneioEntradaServices/ConferirRomaneioPorPlanilhaService.cs) — validação do modelo de Romaneio e conferência por planilha.
D26:L0160 | - [ListarServicosSapService.cs](../../../portal360-hubformas-back/src/hubformas-api/Services/OrdemServicoServices/ListarServicosSapService.cs) — consulta ao catálogo local.
D26:L0161 | - [package.json do frontend](../../../portal360-hubformas-front/package.json) — dependências atuais do canal web.
D26:L0162 | - [romaneioServices.ts](../../../portal360-sigame-app/src/infrastructure/services/romaneioServices.ts) — dispatch por local e operações Hub sem integração efetiva nesse serviço.
D26:L0163 | - [LeituraQrCodeScreen.tsx](../../../portal360-sigame-app/src/screens/leituraQrCode/LeituraQrCodeScreen.tsx) e [CameraLeitura.tsx](../../../portal360-sigame-app/src/screens/leituraQrCode/components/CameraLeitura.tsx) — confirmação/divergência e leitura QR.
D26:L0164 | **Síntese:** o SIGA atual é uma solução de estoque e logística de formas com canais web/mobile e API própria. Oferece referências concretas de localização, saldo, Reserva, Separação, Romaneio, conferência e Inventário.
D26:L0165 | Integração SAP, WMS genérico e controles fiscais do CD não fazem parte das capacidades comprovadas neste AS IS.
