# Análise dos requisitos do Centro de Distribuição atendidos pelo SIGA

**Análise inicial:** 11/12/2026  
**Atualização documental:** 28/12/2026, com inspeção do código dos repositórios SIGA back-end, front-end e mobile, além da reunião de 23/12 e materiais OneDrive. Referências locais: back-end `main`/`439edd37`, front-end `main`/`5ba0d8eb`, mobile `main`/`8a876df8`.  
**Escopo:** comparar o que está implementado no SIGA (Sistema Integrado de Gestão de Inventários, antigo Hub de Formas) com os requisitos do CD. A análise é estática de código e documentação; não homologou ambientes, operação em produção nem contratos SAP.

> **Direcionamento atual:** CD e SIGA serão propostos como produtos independentes (opção 3). A aderência abaixo identifica referências para implementar no CD, não módulos a estender dentro do SIGA nem funcionalidades já disponíveis no novo produto. Consulte as [evidências e fontes](./analise-reuniao-e-materiais-2026-12-23.md).

## 1. Conclusão executiva

O SIGA atual atende parte das operações de estoque físico de formas: mantém Hubs, fileiras e posições, aloca peças, controla Reservas, Separações, Romaneios e Inventários. Essas capacidades são úteis para a operação do CD, mas não caracterizam, por si só, o WMS integrado ao SAP descrito nos materiais.

**Nenhuma funcionalidade de negócio do SIGA foi considerada pronta para satisfazer o CD sem adaptação; nenhuma interface SAP da matriz está implementada no SIGA.** Há capacidades análogas em localização, estoque físico, recebimento, separação, inventário, análise de planilhas, etiquetas QR e operação mobile. Elas servem como referência para o produto independente, mas o modelo atual é especializado em formas/Peças e não substitui o domínio WMS, os controles fiscais ou a integração com SAP.

Os documentos descrevem principalmente um **estado-alvo**. A reunião de 23/12 direciona a separação de produtos e o uso do SIGA como referência; não comprova implementação CD ou contrato SAP homologado. Há decisões abertas e referências a validar no release SAP. Um relato documental sobre QAS não equivale a ambiente verificado nesta análise.

### 1.1 Resposta direta: o que falta implementar no CD?

O significado das categorias nesta seção é sobre o **novo produto CD**, não sobre o estado do SIGA:

| Categoria no CD | Resultado |
|---|---|
| **Atende sem adaptação** | Nenhuma capacidade de negócio foi comprovada como pronta para uso no CD. Como os produtos são independentes, telas, API, banco e regras do SIGA não atendem o CD por compartilhamento ou herança. |
| **Existe no SIGA e precisa ser adaptado/reimplementado** | Conceitos e fluxos de localização, saldo físico, movimentação em massa entre posições do Hub, conferência de entrada (inclusive por planilha para Obras/Fornecedores), separação/expedição, tipos locais de inventário, validação/importação de planilhas, QR mobile e gestão de acesso por estoque. São padrões de referência; cada um precisa do modelo, estados e integrações próprios do CD. |
| **Não existe no SIGA como capacidade WMS comprovada e deve ser criado no CD** | Domínio de material SAP, lote/origem fiscal e unidades logísticas HU/LPN/SSCC; tarefas de armazém; integração transacional SAP; controles de carga e liberação fiscal; reconciliação, monitoramento e recuperação; funções avançadas e excepcionais listadas abaixo. |

#### Existe no SIGA, mas exige adaptação no CD

| Capacidade encontrada no SIGA | Evidência no código atual | O que precisa existir no CD |
|---|---|---|
| Localização física | API `Modules/HubModule.cs`; entidades `Data/Database/Entities/Hub.cs`, `Fileira.cs` e `Posicao.cs`; páginas `src/pages/listarPosicoes/` e `src/pages/listarPecasPosicoes/`. Há Hub → Fileira → Posição, capacidade global do Hub, bloqueios e movimentação em massa de Peças entre posições, preservando na origem o saldo reservado; não há modelo comprovado de zonas, docas, staging ou capacidade individual por endereço. | Endereçamento WMS por centro/depósito, zonas, bins, áreas de recebimento/picking/staging/doca, capacidade e regras de put-away. |
| Saldo e movimentação física | `PecaAlocacao.cs`, `PecaMovimentacao.cs` e serviços de alocação. Saldo é de Peças por local/posição; Disponível considera compromissos pendentes e não retorna negativo. Quantidade usa `double`. | Saldo operacional por material, lote, unidade, HU e tipo de estoque; conversões precisas; relação explícita com saldo contábil SAP, trânsito e comprometimento. A movimentação em massa local não representa movimentação de lote SAP. |
| Reserva e separação | `Modules/ReservaModule.cs`, `SeparacaoModule.cs`, entidades `Reserva*`/`Separacao*` e páginas `src/pages/cadastrarReserva/`, `src/pages/editarSeparacao/`. Há reserva de Peças e validação para não retirar acima do disponível; inclusão de Peças e tratamento de excedente são restritos a Reservas de Obra. | Execução ligada a delivery/item/lote SAP, compromisso de estoque, ondas, tarefas, prioridade, fracionamento, confirmação de picking e ressuprimento. Reserva atual não é R.C. do PAM. |
| Recebimento/conferência | `Modules/RomaneioEntradaModule.cs`, entidades de Romaneio/conferência e telas `src/pages/listarRecebimentoRomaneios/`, `src/pages/recebimentoPecaRomaneio/`. O mobile tem fluxos online de conferência/confirmar/recusar romaneios. Para Obras/Fornecedores há recebimento total e conferência em massa por planilha; isso não se aplica ao Hub. | Recebimento por delivery SAP, identidade material/lote/origem, unidade/HU, evidência de avaria, divergência controlada, quarentena, GR e resposta ao SAP. Romaneio atual não é inbound delivery. |
| Expedição e paletes | `Modules/RomaneioSaidaModule.cs`, `PackListModule.cs`, entidades de Romaneio/Palete/PackList e telas `src/pages/realizarRomaneio/`, `src/pages/listarRomaneiosSeparacao/`. Há composição operacional de saída/paletes. | Picking/packing por delivery, lote e HU, staging/carga, soma conferida contra quantidades autorizadas, GI, status fiscal e bloqueio de saída até liberação válida. Palete atual não comprova HU persistente. |
| Contagem de inventário | `Modules/InventarioModule.cs`, entidades `Inventario*` e tela `src/pages/inventario/`; existem contagens, associação a posições e classificação por finalidade/local, incluindo Baixa de Sucata, Correção de Dados e Inventário Anual. | Contagem por material/lote/endereço/HU, aprovação segregada, ajustes SAP autorizados, estados concorrentes e conciliação com mensagens em trânsito. Os tipos atuais não comprovam posting fiscal/SAP. |
| Validação de planilha | `Modules/AnaliseListaModule.cs`, serviços `Services/AnaliseListaServices/` e página `src/pages/analiseListaPecas/`; também há modelo atualizado de Excel para Romaneio, validação no upload e conferência por planilha. | Validação de arquivos/dados de importação do CD: completude e consistência de material, unidade, origem e dados fiscais, duplicidades, versão, retorno de erros por linha e quarentena. Não é importador de produto ou de processo de importação internacional. |
| Gestão de acesso por estoque | `Modules/AcessoEstoqueModule.cs` e área de gestão de acesso do frontend permitem manter a relação entre usuários e estoques autorizados. | Aplicar RBAC por CD/depósito/operação e alçadas do WMS; a gestão atual não é autorização SAP nem prova de acesso configurado em ambiente. |
| Etiqueta e leitura mobile | Web tem `src/components/botaoEmitirEtiqueta/`; SigaMe usa `src/screens/leituraQrCode/` e `react-native-vision-camera`, lendo QR de Peça/etiqueta. Não foi encontrada leitura pela câmera de Code 128/GS1 nem impressão HU/SSCC. | Padrão de identificação logística, leitura de material/lote/HU/endereço, validação contra tarefa e documento, feedback de leitura, impressão e hardware compatível a decidir. |

#### Precisa ser criado no CD (não encontrado como capacidade no SIGA)

- **Integração SAP–CD transacional:** mestres e deliveries de entrada/saída, confirmações, GR/GI, bloqueios/ajustes, transporte ou eventos acordados. O back-end tem DataSync/Pub/Sub para eventos destinados ao Datalake, não conector/contrato SAP. As rotas/entidades “SAP” de Ordem de Serviço consultam/gravam dados locais e não comprovam chamada SAP.
- **Domínio WMS:** materiais SAP, lote, validade/origem nacional/importado e fiscal, unidades/embalagens, HU/LPN/SSCC, tipos de estoque e rastreio ponta a ponta material → lote → HU → delivery.
- **Execução e orquestração do armazém:** tarefas persistentes de put-away, movimentação, picking, packing, staging/carga; picking por onda/rota, ressuprimento e fracionamento. Há separação de Peças no SIGA, mas não este motor WMS por tarefas.
- **Controles de risco do CD:** conferência cega; quarentena/qualidade integrada; agenda/janela/check-in de doca; validação de origem e quantidade na carga; liberação fiscal de saída; evidências de avaria; dupla conferência por alçada.
- **Consistência entre sistemas:** idempotência e correlação de mensagens SAP, ordenação/versões, timeout após posting, monitor de exceções/reprocessamento e reconciliação SAP × CD × físico por chave de estoque.
- **Ciclos não cobertos pelo domínio atual:** devolução ao CD e estorno após posting com referência ao documento original, além de integração de transporte/POD/frete quando aprovada.
- **Canal WMS de coletor:** aplicativo próprio/adaptado do CD com tarefas guiadas, lote/HU/endereço, retomada segura, fila de exceções e suporte ao hardware escolhido. SigaMe é online e voltado aos fluxos de Peças; Realm/offline, sincronização e retentativa operacional não foram encontrados.
- **Painéis operacionais do WMS:** monitor de integração, quarentena, divergências, conciliação e indicadores de erro/quantidade/origem. Páginas e cards do SIGA são de seus domínios atuais; dashboard WMS não foi encontrado.

#### Padrões técnicos que podem informar a implementação (não são módulos de negócio prontos)

O SIGA oferece referências de organização por módulos e serviços, API REST, Module Federation, contextos e serviços front-end, autenticação/autorização Portal360, acesso por estoque, tratamento de erro, validação de entrada, paginação, feature flags, parâmetros e telemetria configurada na API. Esses elementos podem orientar o CD após avaliação de compatibilidade e governança. Não significam reutilização de código, API, banco ou implantação compartilhada; decisão conforme a fronteira independente descrita no [desenho da solução](./desenho-solucao.md).

**Leitura centrada em erro:** valide importações antes de avançar; bloqueie carga se quantidade, material ou origem não corresponderem ao autorizado; não libere veículo sem o estado fiscal definido; e permita investigação/correção rastreável sem duplicar lançamentos. A [análise de redução de erros](./principio-reducao-de-erros.md) descreve invariantes, testes de estresse e critérios propostos.

## 2. Processo de planejamento e abastecimento do CD

As respostas de negócio recebidas em 11/12/2026 registraram o seguinte entendimento inicial:

1. **Definição das obras atendidas:** o CD não abastecerá todas as obras. A seleção é gerenciada pelo próprio CD por meio da **Organização de Compras de Referência**.
2. **Definição dos materiais atendidos:** também é gerenciada pelo CD, via **LOF**.
3. **Origem da demanda:** as necessidades das obras geradas no **ECOPAM** alimentam o MRP do CD.
4. **Comportamento do MRP:** foi descrito como passivo, que organiza e apresenta necessidades sem gerar Ordens de Compra automaticamente. O AD0 posterior propõe PD/estratégia 40/PIRs e VB/VM; harmonizar as fontes antes de fixar a parametrização. Ausência de OC automática não significa ausência de cálculo MRP.
5. **Atendimento das obras:** ocorre a partir das Requisições de Compra (R.C.) colocadas pelo PAM, de acordo com os critérios acima. O **Contrato de Referência** indica ao encarregado da obra que o CD é o fornecedor.
6. **Gestão do abastecimento do CD:** os administradores cruzam as necessidades apresentadas pelo MRP com o estoque disponível no CD e o material em trânsito para administrar o abastecimento.

Esse esclarecimento posiciona a Organização de Compras de Referência, a LOF, as Requisições de Compra, o Contrato de Referência e o MRP no processo de negócio SAP/ECOPAM. **Não foi identificada evidência de que o SIGA atual implemente esses cadastros, o MRP passivo ou a geração/gestão das R.C.** O módulo atual de Reservas do SIGA não deve ser considerado equivalente às R.C. do PAM nem ao planejamento MRP: ele opera reservas de peças do domínio atual.

O cruzamento de necessidades, estoque e trânsito deve apoiar os administradores. Decidir entre SAP e painel do novo CD; não criar essa visão no SIGA de formas por padrão. O AD0 expande LOF como Lista de Opções de Fornecimento e distingue holding de SPE; nomes, governança e documentos ainda exigem alinhamento. A disponibilidade comercial que considera trânsito não é saldo físico separável.

## 3. Critérios de classificação para o SIGA atual

Esses status descrevem a relação da capacidade encontrada no SIGA com o requisito de negócio; **“Atendido” não significa que o código do SIGA possa ser reutilizado diretamente pelo produto CD independente**.

| Classificação | Significado |
|---|---|
| **Atendido** | A capacidade descrita corresponde ao requisito e há evidência de implementação atual. |
| **Parcial** | Existe funcionalidade relacionada, mas não cobre o processo, os dados ou a integração previstos para o CD. |
| **Não comprovado** | Não foi encontrada evidência de implementação atual nas fontes e no código/documentação consultados. Deve ser confirmado com os responsáveis do sistema e do ambiente. |
| **Fora do escopo do SIGA** | O material atribui o processo a outro sistema, como o faturamento e a emissão de NF-e pelo SAP. |

“Não comprovado” não significa que uma configuração eventualmente existente em um ambiente SAP foi inspecionada e considerada ausente. A análise está limitada às evidências disponíveis do SIGA e aos documentos fornecidos.

## 4. Requisitos operacionais do CD

| Capacidade/requisito | Situação no SIGA atual | Evidência e limite |
|---|---|---|
| Cadastro de Hub e localização de peças | **Parcial** | O domínio possui Hub, Fileira, Posição e alocação de peças em posição. Não há evidência do modelo completo proposto: tipos de depósito, seções, bins com capacidade, áreas de atividade, staging e docas. |
| Consulta e controle de estoque | **Parcial** | Há saldo e disponibilidade de peças nos locais do domínio (Hub, Obra e Fornecedor). Não equivale ao saldo SAP por centro, depósito, material, lote e tipo de estoque definido na matriz. |
| Recebimento e conferência | **Parcial** | Romaneios de Entrada permitem confirmação, conferência e registro de divergências de peças; para Obras/Fornecedores, há recebimento total e conferência em massa por planilha. Não foi comprovado o fluxo de inbound delivery SAP, criação de HU/SSCC, put-away por tarefa ou postagem de GR/101 no SAP. |
| Separação e expedição | **Parcial** | Reservas, Separações, Romaneios de Saída e composição de Paletes cobrem parte da preparação de envio. Não há evidência de ordens/tarefas derivadas de delivery SAP, picking por HU e lote, RF de armazém, staging, fechamento de carga e GI integrado. |
| Inventário físico | **Parcial** | Há inventários, contagens e associação a posições do Hub, com tipos locais para baixa de sucata, correção de dados e inventário anual. Não foi comprovado o envio de ajustes aprovados ao SAP, movimentos 701/702 ou reconciliação periódica SAP × SIGA por material e lote. |
| Movimentações entre locais | **Parcial** | O SIGA registra movimentações de peças e operações entre locais. Não está comprovada a integração de transferências entre depósitos SAP, com lote, HU e documentos de material. |
| Movimentação interna no Hub | **Parcial** | A movimentação em massa entre posições preserva o saldo reservado na origem; trata-se de operação local de Peças, não de tarefa WMS nem de transferência contábil SAP. |
| Gestão de acesso por estoque | **Parcial** | O frontend/API administram estoques associados a usuários e aplicam restrições locais. A autorização do novo CD deve ser própria e granular por CD/depósito/operação. |
| Dados mestres de WMS | **Não comprovado** | A matriz exige dados de produto para armazenagem, unidades, peso, volume, embalagem, material/lote e parceiros replicados do SAP. A existência de cadastros locais ou códigos SAP em entidades de peças não comprova essa replicação. |
| Lote, validade e origem fiscal | **Não comprovado** | Não há evidência do ciclo de lote por recebimento, classificação nacional/importado, validade, DI/FCI, determinação FEFO/FIFO ou validação do lote lido contra o lote da tarefa. |
| Handling Unit (HU) e SSCC | **Não comprovado** | O Palete do Romaneio de Saída é um agrupamento de peças; não comprova HU logística persistente, SSCC GS1-128, conteúdo por HU e rastreabilidade HU → lote → delivery. |
| Coletores RF e tarefas de armazém | **Parcial, por analogia** | O SigaMe é um app mobile online para operações de Romaneio e leitura de QR em fluxos específicos. Não há evidência de aplicativo WMS com tarefas de put-away/picking, leitura de bin/HU/lote e retomada idempotente de tarefa RF. |
| Transporte e frete | **Não comprovado / condicional** | O estudo atribui planejamento e liquidação ao SAP/TM. IF-15 e IF-16 só se aplicam se TM Basic for escolhido; o papel logístico do SIGA seria associar carga/veículo e retornar eventos, ainda sem integração comprovada. |
| Agendamento, janela e check-in de doca | **Não comprovado** | A especificação UX propõe agenda, validação de capacidade, registro de veículo/motorista e direcionamento para doca/pátio; não há evidência de YMS no SIGA. |
| Conferência cega e evidência de avaria | **Parcial / não comprovado** | O recebimento atual permite conferência e divergências de peças; não foi comprovado ocultar a quantidade esperada, fotografar ocorrências ou vincular evidências ao documento SAP. |
| Quarentena e estoque bloqueado por qualidade | **Parcial / não comprovado** | Há bloqueios locais relacionados a posições/estoque, mas não foi comprovado estado de quarentena integrado à qualidade SAP, com alçada e liberação. |
| LPN/HU por palete e conteúdo rastreável | **Não comprovado** | Paletes atuais de romaneio não comprovam unidade logística persistente, impressão de etiqueta, conteúdo por LPN/HU e vínculo com lote/delivery. |
| Sugestão de endereço, cross-docking e ressuprimento | **Não comprovado** | Não foi identificada execução de put-away por estratégia, cross-docking ou geração de tarefas de ressuprimento de picking. |
| Picking por onda/rota e fracionamento | **Parcial / não comprovado** | Há Separações e Paletes; ondas, otimização por corredor, reposição e picking fracionado ligado a delivery/lote não foram comprovados. |
| FEFO, tonalidade/calibre e conversão de unidades | **Não comprovado** | Não há evidência de seleção por validade, compatibilidade de lote/tonalidade ou conversões logísticas por SKU no fluxo atual de peças. |
| POD, devolução e logística reversa | **Não comprovado / condicional** | A especificação propõe POD, retorno de sobras/rejeições e ativos; integração com AWARE e ciclo de retorno ainda precisam de contrato e regras. |
| Operação offline-first no coletor | **Não comprovado** | O SigaMe atual é online; a especificação UX propõe fila local e reconciliação offline, requisito que depende de decisão de produto e desenho técnico. |
| Auditoria por LPN/lote/endereço/evidência | **Parcial / não comprovado** | O SIGA possui rastreabilidade de operações do domínio atual, mas não foi comprovada trilha logística completa com os identificadores e evidências propostos. |

A tabela combina BPD, estudos e propostas UX; não é aceite integral de escopo. A classificação das capacidades do SIGA foi atualizada com inspeção estática dos três repositórios em 28/12/2026. A reunião confirma que a UX partiu de inferências. ASN e offline-first não são premissas comprovadas; no novo CD, dispositivo/canal e conectividade precisam de decisão própria.

### Complementos da reunião e do BC

| Requisito/controle adicional | Situação de referência no SIGA | Tratamento no novo CD |
|---|---|---|
| Validação de lote/origem contra tarefa, inclusive na confirmação | **Não comprovado** como WMS integrado | Prioridade reforçada na reunião 37:22–43:43; impedir troca silenciosa de lote/HU/origem. |
| Devolução da obra e inspeção/destinação | **Não comprovado** no ciclo CD/SAP | BC informa go-live; definir documento, fiscal, retorno parcial/total e disponibilidade após inspeção. |
| Estorno após contabilização | **Não comprovado** no ciclo CD/SAP | BC informa go-live; precisa correlação ao original, autorização e confirmação SAP. Cancelamento pré-execução não basta. |
| Ondas, fracionamento e ressuprimento | **Não comprovado** como fluxo WMS | BC informa go-live; detalhar regra, prioridade, unidade e falta no picking. Não postergar só por ser “avançado” no EWM. |
| Separação entre carregado, GI confirmado e autorizado a sair | **Não comprovado** no ciclo CD/SAP | Proposta de segurança operacional/fiscal: liberação depende do status válido e de contingência aprovada, não só da carga. |
| Monitor de mensagens/tarefas com recuperação e conciliação | **Não comprovado** no ciclo CD/SAP | Deduplicação, resultado desconhecido, ordenação, responsável e tratamento sem monopolizar a fila. |

O BC é a fonte da inclusão desses ciclos no go-live; a transcrição não aprova explicitamente essa lista. Ratificar critérios, escopo e estimativa com Produto CD/SAP. Nenhum item foi implementado por esta atualização documental.

## 5. Matriz de interfaces — avaliação do estado atual

Os status abaixo avaliam evidência no SIGA da análise anterior, não se a interface está pronta no programa SAP. Os nomes “SIGA” e IDs IF foram preservados para rastrear a matriz histórica; **no desenho atual o destino é o novo WMS CD**, sem dependência da API/banco de formas.

| ID | Interface da planilha | Avaliação do SIGA atual |
|---|---|---|
| IF-01 | Produto/material SAP → SIGA | **Não comprovado.** Há catálogo de peças, mas não foi comprovada replicação de material SAP com dados de armazenagem e embalagem. |
| IF-02 | Centro e depósito SAP → SIGA | **Não comprovado.** Não foi identificada interface ou de-para operacional SAP–SIGA para centro e depósito. |
| IF-03 | Lote SAP → SIGA | **Não comprovado.** Não foi comprovada sincronização de lote, validade e origem. |
| IF-04 | Parceiros SAP → SIGA | **Não comprovado como interface.** Há cadastros locais de Obras e Fornecedores; isso não comprova replicação de parceiro, endereço e transportadora do SAP. |
| IF-05 | Remessa de entrada SAP → SIGA | **Parcial.** Há Romaneio de Entrada no domínio atual, mas não recebimento de inbound delivery SAP. |
| IF-06 | Divergência de recebimento SIGA → SAP | **Parcial.** A conferência atual pode registrar divergências; não foi comprovada sua transmissão e atualização na remessa SAP. |
| IF-07 | Confirmação de entrada/GR 101 SIGA → SAP | **Não comprovado.** A entrada atual atualiza o estoque operacional do SIGA; não há evidência de postagem SAP 101. |
| IF-08 | Alteração/cancelamento de remessa de entrada | **Não comprovado.** Não foi comprovado recebimento de eventos de alteração/cancelamento SAP nem bloqueio após início físico. |
| IF-09 | Remessa de saída SAP → SIGA | **Parcial.** Existem Romaneios de Saída, mas não foi comprovado que sejam criados a partir de outbound delivery SAP. |
| IF-10 | Alteração de remessa de saída SAP → SIGA | **Não comprovado.** Não foi identificada sincronização de alteração, cancelamento e versão da delivery. |
| IF-11 | Picking e packing SIGA → SAP | **Parcial.** Separação e montagem de Paletes existem; confirmação por item/lote, HU/SSCC e atualização de delivery não foram comprovadas. |
| IF-12 | Saída de mercadoria/GI SIGA → SAP | **Não comprovado.** A saída operacional de peças não comprova postagem SAP 601/641 nem seu retorno. |
| IF-13 | Faturamento/NF-e interno SAP | **Fora do escopo do SIGA.** A própria matriz indica que o SIGA não participa; o SAP executa faturamento e processo fiscal. |
| IF-14 | Volumes e peso para NF-e SIGA → SAP | **Não comprovado.** Não foi comprovado fechamento de HU com peso/volume propagado à delivery SAP. |
| IF-15 | Ordem de frete e carga SAP ↔ SIGA | **Não comprovado e condicional.** Depende da adoção de TM Basic e de contrato de integração aprovado. |
| IF-16 | Confirmação de carga/saída SIGA → SAP | **Não comprovado e condicional.** Não foi comprovado evento de carga que atualize SAP ou libere liquidação do frete. |
| IF-17 | Bloqueio/liberação de qualidade SIGA → SAP | **Não comprovado.** Bloqueios locais de posição/estoque não comprovam movimentos SAP 343/344 ou sincronização de estoque de qualidade. |
| IF-18 | Ajuste de inventário SIGA → SAP | **Parcial.** Há contagem e consolidação local; não foi comprovada aprovação e postagem SAP 701/702. |
| IF-19 | Transferência entre depósitos SAP ↔ SIGA | **Parcial.** Há movimentações operacionais de peças; não foi comprovada transferência de saldo entre depósitos SAP com documento, lote e HU. |
| IF-20 | Reconciliação de estoque SAP × SIGA | **Não comprovado.** Não foi identificado job/relatório integrado de comparação e fila de divergências por material, lote e depósito. |
| IF-21 | Impressão de etiqueta SSCC | **Parcial, por analogia.** Há etiquetas QR de peças, mas não foi comprovada criação/impressão de HU com SSCC GS1-128. |
| IF-22 | Coletores RF SIGA ↔ dispositivo | **Parcial, por analogia.** O app mobile oferece operações online e leitura QR em fluxos de peças; não comprova coletor RF e execução de tarefas WMS descritos na matriz. |

**Resultado da matriz:** nenhuma interface SAP está comprovada como integralmente implementada. As interfaces IF-05, IF-06, IF-09, IF-11, IF-18, IF-19, IF-21 e IF-22 têm sobreposição funcional parcial; a sobreposição não cobre os contratos SAP e os controles de WMS previstos.

## 6. Referências do SIGA e capacidades a implementar no CD

A classificação é referência funcional, não estimativa de esforço ou proposta de extensão do SIGA. As implementações pertencem ao novo CD. Modelos atuais são especializados em formas: não os transformar automaticamente em cadastro genérico nem compartilhar tabelas/API para acelerar.

### 6.1 Usar como referência funcional e reimplementar/adaptar no CD independente

| Módulo/capacidade atual | Referência recomendada para o CD | Limite principal |
|---|---|---|
| Hubs, Fileiras, Posições e bloqueios | Modelar navegação e operação de endereço físico. | Definir zonas, docas, áreas de staging, capacidade e tipos de endereço do CD. |
| Estoque, Alocações e Movimentações | Consultar saldo, disponibilidade e histórico de movimentações. | Trocar o modelo de Peça/Local de Estoque por material SAP, lote, unidade, estado e HU; distinguir saldo físico, comprometido e em trânsito. |
| Inventário | Contar e registrar divergência por local. | Definir contagem por material/lote/posição, alçadas, aprovação e ajustes SAP; não assumir aprovação operacional completa existente. |
| Recebimento, Separação, Romaneios e Paletes | Referenciar conferência física, preparação de saída e agrupamento de itens. | Criar vínculo com deliveries, tarefas, lote/HU, carga, lançamentos SAP e fluxo idempotente. Reserva e Romaneio atuais não substituem a R.C. do PAM nem a delivery SAP. |
| Análise de Lista/Excel | Referenciar validação de dados de entrada e apresentação de inconsistências. | Criar regras específicas de importação do CD; o atual analisa listas de Peças e não substitui controles de material/importação/fiscal. |
| SigaMe / app mobile | Referenciar experiência de navegação e leitura QR. | Criar ou adaptar canal próprio para tarefas guiadas, lote/HU/endereço e dispositivos; não assumir leitura GS1, extensão do SigaMe ou herança de offline. |

As referências a “reaproveitar” e “adaptar” na tabela significam implementação/adaptação no CD, sob seu ownership, não vínculo de execução com SIGA. Design system e infraestrutura corporativa podem ser comuns sem um core de negócio compartilhado.

### 6.2 Criar como novos módulos/capacidades

| Módulo/capacidade | Motivo |
|---|---|
| Integração SAP–CD para dados mestres, deliveries e confirmações | Não há conector do SIGA que possa ser considerado solução pronta. O CD precisa tratar mensagens, correlação, idempotência, ordem, reprocessamento, autenticação e monitoramento. |
| Domínio WMS para materiais, lotes e HU/SSCC | O modelo atual é especializado em Peças. A matriz requer material/lote, validade/origem, unidades de manuseio, etiquetas e rastreabilidade até delivery. |
| Execução de tarefas de armazém | Put-away, movimentação interna, replenishment, picking, staging, packing e carga por tarefa não estão comprovados no SIGA atual como um fluxo WMS. |
| Reconciliação SAP × CD | Comparação por centro/depósito/material/lote/tipo de estoque, corte temporal, mensagens pendentes, tratamento autorizado de diferenças e auditoria. |
| Devolução, estorno, ondas e fracionamento/ressuprimento | Completar o domínio e os contratos conforme escopo informado pelo BC, com regras e aceites ratificados. |
| Visão operacional das necessidades (condicional) | Criar consulta no CD somente se aprovado; não replicar MRP/compras do SAP/ECOPAM. |

### 6.3 Permanecer no processo SAP/ECOPAM/APS, não duplicar no CD

- Configuração da Organização de Compras de Referência para definir as obras atendidas.
- LOF para definir os materiais que o CD trabalhará.
- Recebimento das necessidades ECOPAM e planejamento MRP, com modelo a harmonizar.
- R.C. do PAM e Contrato de Referência que identifica o CD como fornecedor.
- Criação/aprovação de documentos de compra, importação/APS e regras fiscais/contábeis.

O WMS CD consome os resultados necessários à execução e, se aprovado, à consulta consolidada; não se torna uma segunda fonte de verdade de compras, fiscal ou MRP.

## 7. Arquitetura e decisões pendentes

Os materiais usam conceitos de SAP EWM e de WMS externo. O estudo descreve tanto customizing de EWM (incluindo objetos `/SCWM/*`) quanto a alternativa “SAP IM + sistema externo SIGA”. Esses modelos não devem ser tratados como equivalentes:

- **SAP EWM** é uma solução de gestão de armazém do ecossistema SAP, com seus próprios objetos e mecanismos.
- **SAP IM + WMS CD externo** mantém execução em produto próprio e exige contratos, monitoramento, idempotência, ordenação e recuperação próprios. O SIGA serve de referência, sem dependência de execução.

A planilha caracteriza o WMS fora da instância SAP e indica API/middleware. Descrições de qRFC, número de depósito EWM e customizing nos estudos não viram obrigações automáticas do CD: validar integração de WMS externo, release/edição, APIs/IDocs e responsabilidades. Independência do CD não o transforma no produto SAP EWM descentralizado.

Também são decisões de blueprint, não fatos implementados, o momento do GR 101, o gatilho do GI, o fluxo de TM/frete, o split de lote, o formato dos dados da NF-e e a contingência quando a confirmação física ocorre, mas o SAP rejeita o movimento.

## 8. Qualidade e limitações da matriz

A cópia numerada consultada no OneDrive lista IF-01 a IF-22 e opções de status (“A especificar”, “Em desenvolvimento”, “Em teste” e “Pronto”), sem comprovar status de implementação por interface. Contém abas de interfaces, campos de remessa, monitoramento e opções; não inferir progresso a partir de listas de seleção. A análise anterior da V2 não deve ser aplicada indistintamente a outra versão do arquivo.

“22 interfaces” não equivale a 22 APIs SAP: IF-13 é interna ao SAP, IF-14 compartilha conteúdo com IF-11, IF-21/22 são periféricos. Retorno/estorno pós-posting e status fiscal de liberação precisam de contratos adicionais ou detalhamento dos existentes. A inclusão no BC não os torna implementados.

Os nomes de APIs, IDocs, movimentos e campos SAP apresentados são referências a validar no release do projeto e nos contratos das APIs do CD a implementar. A inclusão desses detalhes na matriz deve ser tratada como proposta técnica, não como contrato homologado.

## 9. Fontes analisadas

- [BPD GL28 V1.5](<./Material/OneDrive/Importação e CD/SIGA para o CD/BPD_GL28_V1.5.docx>) — processos, GAPs e testes.
- [Estudo de interfaces SAP × SIGA](<./Material/OneDrive/Importação e CD/3. Estudo Interfaces SAP x SIGA.docx>) — responsabilidades e mecanismos propostos.
- [Estudo detalhado SIGA + IM SAP](<./Material/OneDrive/Importação e CD/2. Estudo Detalhado SIGA + IM SAP.docx>) — estrutura, HU, RF, lotes e WMS externo.
- [Matriz de interfaces — cópia numerada OneDrive](<./Material/OneDrive/Importação e CD/4. Matriz de interfaces SAP x SIGA.xlsx>) — IDs IF, campos e monitoramento; não prova progresso.
- [Reunião e novos materiais](./analise-reuniao-e-materiais-2026-12-23.md) — timestamps, BC, AD0, catálogo EWM, histórico PMO e limitações.
- [Especificação de escopo do CD Hub Offsite](./especifica_o_do_sistema_de_cd_hub_offsite_mrv_co.md) — personas, jornadas, controles e regras operacionais propostas pelo time de UI/UX; conteúdo a validar com negócio, SAP e operação.
- [API do SIGA — visão técnica para integração com o CD](../integracao/api-siga-cd.md) — capacidades observadas na API e limitações de integração SAP/CD.
- [SAP e PI/XI — situação atual](../integracao/sap.md) — ausência de conector SAP ativo identificada na API revisada.
- [SigaMe — App Mobile](../integracao/sigame.md) — operações móveis atuais e conectividade.
- [Entidades do domínio](../dominio/entidades.md) e [fluxos de negócio](../dominio/fluxos-de-negocio.md) — modelo e operações atuais de Hub, peças, Reservas, Separações, Romaneios e Inventários.

### 9.1 Código SIGA inspecionado

Inspeção estática dos repositórios de código em 28/12/2026: back-end `main`/`439edd37`, front-end `main`/`5ba0d8eb`, mobile `main`/`8a876df8`. Os caminhos abaixo são relativos à raiz indicada:

- `portal360-hubformas-back`: `src/hubformas-api/Modules/` (Hub, AcessoEstoque, Reserva, Separação, Romaneios, Inventário, Análise de Lista, PackList e Ordem de Serviço); `src/hubformas-api/Data/Database/Entities/` (Hub.cs, Fileira.cs, Posicao.cs, PecaAlocacao.cs, PecaMovimentacao.cs, Romaneio*.cs e Inventario*.cs); serviços de Excel para upload de Romaneio e conferência por planilha; `src/hubformas-api/DataSync/Services/` (eventos e retentativa).
- `portal360-hubformas-front`: `src/pages/listarPosicoes/`, `src/pages/recebimentoPecaRomaneio/`, `src/pages/realizarRomaneio/`, `src/pages/inventario/`, `src/pages/analiseListaPecas/` e gestão de acesso a estoques; `src/components/botaoEmitirEtiqueta/`; `src/infrastructure/api/` e `src/services/hubformas/`.
- `portal360-sigame-app`: `src/screens/leituraQrCode/`, `src/navigation/AppNavigator.tsx`, `src/infrastructure/services/` (Hub, Obra, Fornecedor, Romaneio e Peça), `src/infrastructure/auth/AuthMicrosoft.ts` e `src/infrastructure/storage/SensitiveStorage.ts`.

“Não encontrado” nesta análise significa que a capacidade não apareceu nos diretórios, entidades, módulos, telas ou buscas direcionadas consultadas; não é prova sobre configuração externa ou ambiente não inspecionado.

**Conclusão final:** SIGA oferece referências parciais de operação física e alguns padrões técnicos, mas nenhuma funcionalidade de negócio foi considerada pronta para o CD sem adaptação. Integração SAP, domínio de lote/origem, HU/SSCC, tarefas WMS, controles fiscais e conciliação precisam ser criados ou validados no produto independente. Priorizar a prevenção de erros de importação e de quantidade/origem na carga, com bloqueios verificáveis, correção rastreável e testes de estresse, conforme o [princípio orientador](./principio-reducao-de-erros.md).

## 10. Texto sugerido para resposta por e-mail

**Assunto:** Produto CD independente — referências SIGA e capacidades a implementar

Olá,

Após a reunião de 23/12, o direcionamento é desenvolver CD e SIGA como produtos independentes. Localização, conferência, inventário, separação e mobile do SIGA servirão de referência para implementar capacidades semelhantes no novo CD, sem compartilhar banco ou depender da API de formas.

Será necessário implementar domínio de materiais/lotes/HU, tarefas de armazém, integração SAP para deliveries e confirmações, reconciliação, monitoramento e recuperação. A análise anterior não comprova essas capacidades no SIGA atual. O BC inclui no go-live devolução, estorno pós-posting, fracionamento/ressuprimento e ondas, ainda a detalhar e ratificar.

Compras, planejamento, Comex e fiscal permanecem no processo SAP/ECOPAM/APS Import. Antes de estimar, precisamos harmonizar MRP e documentos holding/SPE, definir a jornada CD/SAP, o lote autorizado, GR/GI/liberação fiscal, transporte, canal operacional e data/aceite do WMS.

EWM será benchmark funcional e de testes, não cópia de tecnologia ou migração obrigatória. A arquitetura proposta e o escopo ainda precisam de formalização pelos responsáveis.

Atenciosamente,  
[Seu nome]
