# D30 — siga-lacunas-ewm.md

D30:L0001 | # SIGA × SAP EWM — capacidades existentes e lacunas funcionais
D30:L0002 | **Data:** 28/12/2026
D30:L0003 | **Pergunta respondida:** o que existe no SIGA e o que falta para ele atingir as funcionalidades existentes no SAP EWM?
D30:L0004 | **Base SIGA:** [AS IS](./as-is-siga.md), com inspeção estática dos repositórios back-end `439edd37`, front-end `5ba0d8eb` e mobile `8a876df8`. Não houve homologação em produção.
D30:L0005 | **Base EWM:** materiais SAP fornecidos e documentação pública oficial. Não foi inspecionado um ambiente EWM nem fixada a edição/release de comparação.
D30:L0006 | ## 1. Correção do recorte
D30:L0007 | Esta análise compara **a capacidade funcional do SIGA atual com a do SAP EWM**. A coluna de lacunas descreve o que seria necessário acrescentar ou ampliar no SIGA para alcançar a capacidade comparada, independentemente de onde uma futura implementação aconteça.
D30:L0008 | Isso é diferente da pergunta “o que falta implementar no novo CD?”, tratada na [análise SIGA × requisitos do CD](./analise-requisitos-cd-siga.md). A comparação não aprova transformar o SIGA em EWM, implantar SAP EWM ou incorporar todo o seu catálogo ao projeto.
D30:L0009 | **A estratégia de CD e SIGA como produtos independentes permanece inalterada.** As lacunas podem orientar o novo CD, mas não constituem backlog aprovado para o SIGA.
D30:L0010 | ## 2. Conclusão executiva
D30:L0011 | O SIGA já possui o núcleo de uma operação de estoque de formas: localização, saldo e disponibilidade, movimentação, Reserva, Separação, Romaneio, conferência, paletes e Inventário. Também possui web, operações móveis online, QR, acesso por estoque e histórico de movimentações.
D30:L0012 | O salto até uma cobertura funcional comparável ao EWM não é apenas acrescentar telas. Faltam principalmente:
D30:L0013 | 1. **Modelo logístico mais completo:** produto/material, lote, unidades e embalagens, tipos de estoque, proprietário/custódia e unidades de manuseio persistentes.
D30:L0014 | 2. **Execução dirigida:** tarefas e ordens de armazém, estratégias de armazenagem e retirada, filas, recursos, ressuprimento e ondas.
D30:L0015 | 3. **Ciclo integrado ao SAP:** deliveries, confirmações, entrada/saída contabilizada, ajustes, estornos e conciliação.
D30:L0016 | 4. **Controle operacional:** qualidade, exceções estruturadas, monitor acionável e execução por coletor com validação de endereço, lote e HU.
D30:L0017 | 5. **Capacidades especializadas:** cross-docking, slotting, pátio, serviços de valor agregado, kitting, gestão de mão de obra e automação, quando justificadas.
D30:L0018 | Ter uma função com nome semelhante não significa equivalência: **Romaneio não é delivery, Palete não comprova HU, Reserva não é ordem de armazém e movimentação registrada não é tarefa dirigida**.
D30:L0019 | ## 3. Critérios de comparação
D30:L0020 | | Situação | Significado |
D30:L0021 | |---|---|
D30:L0022 | | **Existe no recorte atual** | A função está identificada no SIGA para o domínio de formas. Não indica paridade com todos os recursos EWM. |
D30:L0023 | | **Parcial** | Existe uma capacidade relacionada, mas faltam dados, regras, execução ou integração para atingir o recorte EWM comparado. |
D30:L0024 | | **Não comprovado** | A inspeção consolidada não identificou a capacidade. Não é prova de ausência em todo ambiente ou sistema externo. |
D30:L0025 | A matriz é uma comparação por famílias funcionais, não auditoria item a item dos 716 itens citados no anexo de benchmark. Não há base para afirmar um percentual de aderência ou estimar prazo/custo.
D30:L0026 | ## 4. Matriz SIGA atual × capacidade EWM
D30:L0027 | | Família funcional EWM | O que existe no SIGA | Situação | O que falta ao SIGA para atingir a capacidade comparada |
D30:L0028 | |---|---|---|---|
D30:L0029 | | Estrutura de armazém | Hub → Fileira → Posição, bloqueios e capacidade global do Hub. | **Parcial** | Tipos/seções de armazenagem, áreas de atividade, centros de trabalho, staging e docas; capacidade e restrições por endereço. Não é necessário copiar os códigos técnicos SAP para obter função equivalente. |
D30:L0030 | | Produto e dados logísticos | Catálogo de Peças, nomenclaturas, especificações e dimensões. | **Parcial** | Produto logístico genérico, peso/volume, unidades alternativas e conversões, embalagem e parâmetros de armazenagem/retirada por produto. |
D30:L0031 | | Controle de estoque | Saldo, reservado/disponível, alocação por local/Posição e movimentações. | **Parcial** | Estoque por produto, lote, HU, estado/tipo, proprietário e custódia; tratamento preciso de unidades e integração com saldo contábil. |
D30:L0032 | | Lote, validade e seleção | Identificação de Peças e etiquetas; não foi comprovado ciclo logístico de lote. | **Não comprovado** | Lote rastreável da entrada à saída, características, validade e seleção/validação por critérios como FIFO/FEFO, conforme aplicabilidade. |
D30:L0033 | | HU e embalagem | Paletes e composição de itens em Romaneios. | **Parcial** | HU persistente, identificação única, conteúdo por produto/lote, hierarquia de embalagens, fracionamento/reembalagem, estados e rastreabilidade entre documentos. SSCC quando adotado. |
D30:L0034 | | Recebimento | Romaneio de Entrada, confirmação, conferência e divergências; planilha/recebimento total para Obras e Fornecedores. | **Parcial** | Inbound delivery, descarga e etapas de recebimento, identificação de lote/HU, tratamento de falta/sobra, integração da entrada e encaminhamento para armazenagem. |
D30:L0035 | | Armazenagem dirigida (put-away) | Alocação de Peças em Posições. | **Parcial** | Sugestão automática de destino por estratégias, capacidade, mistura e restrições; tarefa de armazenagem e confirmação física de destino. |
D30:L0036 | | Tarefas e ordens de armazém | Movimentações, Separações e documentos operacionais. | **Não comprovado** | Motor de tarefas persistentes e ordens que as agrupem, com estados, origem/destino, usuário/recurso, prioridade, confirmação e tratamento de interrupção. |
D30:L0037 | | Movimentação interna | Movimentação em massa entre Posições, preservando o reservado na origem. | **Parcial** | Movimentação dirigida por tarefa de produto/HU, etapas intermediárias, validação por leitura e coordenação com outras tarefas pendentes. |
D30:L0038 | | Ressuprimento | Movimentação local de Peças; não foi comprovado planejamento de reposição de picking. | **Não comprovado** | Reposição de posições de picking por mínimo/máximo, demanda ou gatilho automático, com tarefas e prevenção de reposição duplicada. |
D30:L0039 | | Separação/picking | Reserva, Separação e validação de disponibilidade. | **Parcial** | Picking vinculado à outbound delivery, retirada por estratégia, produto/lote/HU, confirmação por tarefa, falta/exceção e fracionamento. |
D30:L0040 | | Ondas, filas e recursos | Não foi identificado planejamento WMS desses elementos. | **Não comprovado** | Agrupamento/liberação de demanda por onda, regras de criação de ordens, filas, atribuição a recursos e prioridades operacionais. |
D30:L0041 | | Packing, staging, carga e saída | Romaneio de Saída, paletes, destino e registro operacional de saída. | **Parcial** | Packing de HU, conferência de conteúdo, staging/doca, carga por documento/unidade logística e confirmação integrada de saída de mercadoria. |
D30:L0042 | | Inventário físico | Até três contagens, divergências, acuracidade e consolidação local; tipos de Inventário. | **Parcial** | Procedimentos por produto/lote/HU/endereço, inventário cíclico, tolerâncias/alçadas, controle de tarefas concorrentes e lançamento/conciliação das diferenças com SAP. |
D30:L0043 | | Qualidade e quarentena | Divergências e bloqueios locais de estoque/Posição. | **Parcial** | Inspeção e decisão de uso, segregação de estoque, estados e destinos de qualidade, responsáveis e integração QM quando requerida. |
D30:L0044 | | Coletor/RF e etiquetas | SigaMe online, QR e etiquetas de Peças em fluxos específicos. | **Parcial** | Execução guiada de tarefas, validação de produto/lote/HU/endereço, recurso/fila, retomada segura e formatos/dispositivos de leitura e impressão adequados. RF não significa RFID. |
D30:L0045 | | Monitor e exceções | Consultas, relatórios, histórico e tratamento de erros da aplicação. | **Parcial** | Monitor de estoque, tarefas, HU, documentos e interfaces com ações corretivas; códigos de exceção com reação, alçada e rastreabilidade. |
D30:L0046 | | Integração ERP e conciliação | API dos canais e DataSync/Pub/Sub para o Datalake; conector SAP ativo não comprovado. | **Não comprovado** | Mestres e deliveries, confirmações, GR/GI, alterações, ajustes e estornos; contratos de integração, correlação, proteção contra duplicidade, recuperação e conciliação.
D30:L0047 | Não presumir que DataSync atenda isso. |
D30:L0048 | | Acesso e histórico | Permissões por endpoint, acesso por estoque, histórico de movimentação e origem Web/SigaMe. | **Existe no recorte atual** | Ampliar para autorização por operação WMS, depósito, recurso e alçada, com histórico de tarefas e ações corretivas.
D30:L0049 | Não foi comprovada equivalência à abrangência de autorização/auditoria EWM. |
D30:L0050 | | Devolução e reversão | Fluxos locais de retorno/cancelamento do domínio de formas. | **Parcial** | Retorno logístico por documento original, inspeção/destinação e reversão após contabilização com consistência física e ERP. |
D30:L0051 | | Cross-docking e slotting | Não comprovados; classificação de Peças não demonstra otimização automática de endereço. | **Não comprovado** | Encaminhamento de entrada para saída sem armazenagem e determinação/otimização de posições por características e demanda. |
D30:L0052 | | Pátio, veículos e transporte | Informações operacionais de transporte em Romaneios. | **Parcial** | Gestão de unidades de transporte, chegada/partida, pátio/docas e integração de transporte conforme o cenário escolhido; não equivale a implementar todo o SAP TM. |
D30:L0053 | | Produção, kitting e serviços de valor agregado | Remodelagem e Ordens de Serviço locais. | **Parcial, por analogia** | Abastecimento de produção e processos de montagem/desmontagem de kits e serviços logísticos com componentes, tarefas, consumo e produto resultante. Remodelagem não comprova essas capacidades. |
D30:L0054 | | Mão de obra e automação | Não foi identificada gestão WMS de produtividade/tempos ou integração de automação física. | **Não comprovado** | Planejamento/medição de trabalho e integração com equipamentos, como MFS, quando aplicáveis; são capacidades especializadas, não pré-requisitos universais. |
D30:L0055 | As evidências SIGA e seus limites estão nas seções 3–10 do [AS IS](./as-is-siga.md). O catálogo local EWM oferece detalhamento por família, mas seus IDs não são códigos oficiais SAP.
D30:L0056 | ## 5. Como usar as lacunas sem transformar a comparação em backlog
D30:L0057 | ### 5.1 Evolução estrutural necessária para uma cobertura WMS mais ampla
D30:L0058 | Antes de otimizações, seriam necessários modelo logístico, estoque rastreável, HU, tarefas, estratégias, recebimento/saída integrados, inventário e exceções.
D30:L0059 | Essas capacidades são interdependentes: acrescentar leitura de código de barras sem identidade de lote/HU e validação da tarefa não entrega rastreabilidade equivalente.
D30:L0060 | As funções atuais podem informar a evolução, mas ampliar um sistema especializado em formas exige avaliar compatibilidade das regras existentes, dados, canais e operação. Não se presume que uma simples generalização de Peça ou Hub resolva esse salto.
D30:L0061 | ### 5.2 Capacidades especializadas não são automaticamente obrigatórias
D30:L0062 | Ondas, slotting, cross-docking, pátio, kitting, gestão de mão de obra e automação devem ser selecionados pelo processo e volume. O fato de existirem no EWM não obriga o SIGA ou o CD a implementá-los.
D30:L0063 | O corpus mistura releases e distinções Basic/Advanced. Esta análise não certifica quais funções estão licenciadas no EWM da MRV. Fixar edição, release, processos e critérios de aceite antes de falar em “equivalência ao EWM”.
D30:L0064 | ### 5.3 Controles específicos do CD não devem ser atribuídos ao EWM por suposição
D30:L0065 | A prevenção de erro em dados de importação, segregação nacional/importado e liberação fiscal de carga permanece central ao [princípio de redução de erros](./principio-reducao-de-erros.md). Entretanto:
D30:L0066 | - Importação de Excel no SIGA não é gestão de importação internacional.
D30:L0067 | - Lote/HU e validação de quantidade são bases para controle, não garantia automática de regra fiscal correta.
D30:L0068 | - APASSOS, MRP, compras, Comex e emissão de NF-e não são funcionalidades de armazém que devam ser copiadas para alcançar o benchmark.
D30:L0069 | - Operação offline não foi comprovada como recurso padrão EWM nas fontes; não é marcada como lacuna de paridade. Pode ser requisito próprio do canal operacional.
D30:L0070 | ## 6. Fontes e limites
D30:L0071 | - [AS IS do SIGA](./as-is-siga.md) — baseline de código e documentação; não comprova implantação.
D30:L0072 | - [Anexo de requisitos SAP EWM](<./Material/OneDrive/Importação e CD/Anexo do BC-2026-063 · Requisitos do SAP EWM standard.md>) — catálogo local, com referências por família e ressalvas de release; não constitui backlog aprovado.
D30:L0073 | - [Documentações SAP EWM fornecidas](<./Material/OneDrive/Importação e CD/Documentações SAP EWM/>) — roteiros de entrada, saída, lote, qualidade, inventário, ressuprimento e transporte.
D30:L0074 | - [Inventário e rastreabilidade dos materiais](./analise-reuniao-e-materiais-2026-12-23.md) — identifica fontes, versões e conflitos.
D30:L0075 | - [SAP Learning — Learning about the SAP EWM Solution](https://learning.sap.com/courses/cloud-onboarding-for-sap-ewm-for-sap-s-4hana-cloud-private-edition-extra-stack/learning-about-the-sap-ewm-solution) — fonte oficial consultada em 28/12/2026: recebimento, put-away, estoque/inventário, ressuprimento, saída, ondas, packing, monitor, slotting, kitting e mão de obra, com links para o SAP Help.
D30:L0076 | **Síntese:** o SIGA possui operações de estoque e expedição úteis no domínio de formas; para alcançar cobertura funcional comparável ao EWM, precisaria evoluir sobretudo o modelo logístico, a execução dirigida, a rastreabilidade e a integração ERP.
D30:L0077 | Isso descreve a distância funcional, não uma decisão de transformar o SIGA nem de reproduzir integralmente o EWM.
