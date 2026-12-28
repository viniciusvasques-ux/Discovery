# D21 — arquitetura-desenho-solucao.md

D21:L0001 | # Desenho preliminar da solução do Centro de Distribuição
D21:L0002 | **Atualização:** 24/12/2026
D21:L0003 | **Status:** proposta arquitetural baseada no direcionamento de 23/12, pendente de formalização e blueprint.
D21:L0004 | **Contexto:** WMS CD independente do SIGA, integrado ao ecossistema SAP/APS Import e ECOPAM/PAM.
D21:L0005 | ## 1. Objetivo e base de evidência
D21:L0006 | Definir a fronteira do novo produto CD, suas responsabilidades e integração, sem confundir capacidades atuais do SIGA com software pronto para o CD. A [consolidação das fontes](./analise-reuniao-e-materiais-2026-12-23.md) registra timestamps, proveniência, divergências e limites da análise.
D21:L0007 | O nome “SIGA para o CD” aparece nos materiais históricos de SAP e PMO. Neste desenho, **SIGA** é o produto de formas e **WMS CD** é o produto novo, ainda sem nome definitivo.
D21:L0008 | ## 2. Direcionamento arquitetural — opção 3
D21:L0009 | ### 2.1 Decisão a formalizar
D21:L0010 | Desenvolver **aplicações independentes**, usando o SIGA como referência de implementação, não como plataforma de negócio compartilhada. A reunião de 23/12 (12:19–14:39, especialmente 13:08–13:15) adia a extração de serviços comuns e confirma a referência; o solicitante explicita essa estratégia como opção 3.
D21:L0011 | - Frontend, canal operacional, API, modelo de domínio, banco, contratos e releases próprios do CD.
D21:L0012 | - Nenhuma chamada de negócio CD → SIGA, acesso ao banco SIGA ou sincronização entre seus estoques é necessária ao funcionamento do CD.
D21:L0013 | - Fluxos de localização, conferência, inventário, separação e leitura do SIGA são referências para **implementar e adaptar dentro do CD**, sob ownership do novo produto. Não migrar automaticamente saldos, entidades ou usuários.
D21:L0014 | - Não criar core/microsserviços/MFEs de negócio comuns como condição de início. Uma extração futura exige semântica comum comprovada, governança e decisão separada.
D21:L0015 | - Shell Portal 360, design system, Entra ID, APIM e infraestrutura corporativa podem ser reutilizados sem acoplar os domínios. Contratos de acesso, capacidade e custos precisam ser validados.
D21:L0016 | **Consequências:** evolução independente e isolamento do domínio de formas, em troca de sustentação própria, possível duplicação inicial de código semelhante e necessidade de evitar divergência de correções técnicas. Uma implementação de referência não elimina análise, testes ou estimativa do CD.
D21:L0017 | A proposta inicial é **backend modular próprio**, não uma decomposição imediata em vários microsserviços. Separação de produtos não exige fragmentação de cada produto.
D21:L0018 | ### 2.2 Solução definitiva e SAP EWM
D21:L0019 | EWM é benchmark funcional e fonte de cenários de teste, não tecnologia a reproduzir ou migração mandatória. O PMO anterior descreve SIGA temporário/EWM posterior; o BC atualizado em 23/12 informa diretriz de solução definitiva.
D21:L0020 | Esta última não está integralmente ratificada pela transcrição: alinhar governança e documentos executivos antes de tratá-la como decisão formal.
D21:L0021 | Evitar confundir três assuntos: **produtos SIGA/CD separados**, **telas operacionais CD/SAP** e **eventual escolha WMS próprio/EWM**. A reunião direciona o primeiro; não encerra todos os demais.
D21:L0022 | ### 2.3 Princípio orientador: minimizar erros
D21:L0023 | A reunião de 23/12 apontou **erro** como preocupação central: dados de importação incorretos ou faltantes e quantidades de carga incorretas por causa da parte fiscal, com impacto em atrasos, armazenagem, multas e perdas.
D21:L0024 | Este desenho adota a redução de erros como critério principal de arquitetura e de estresse, conforme o [princípio orientador](./principio-reducao-de-erros.md):
D21:L0025 | - Validar dados na entrada e **falhar fechado** nas etapas de maior risco: lote/origem, quantidade, fechamento de carga e liberação de saída.
D21:L0026 | - Confirmar pelo físico (leitura obrigatória), com conferência independente onde o risco justificar.
D21:L0027 | - Manter estados físico, integração, contábil e fiscal separados; corrigir por novo evento rastreável, nunca por sobrescrita.
D21:L0028 | - Isolar erros em quarentena sem bloquear os demais documentos.
D21:L0029 | - Provar as invariantes com testes de propriedade, entradas hostis, falhas de integração, execução paralela e piloto com conciliação diária.
D21:L0030 | Toda decisão de escopo, integração e plano de testes deve explicitar **qual erro previne, detecta ou contém**. Metas e tolerâncias numéricas ainda não foram definidas.
D21:L0031 | ## 3. Fronteiras de negócio e fontes de verdade
D21:L0032 | | Informação/processo | Responsável proposto | Limite/decisão |
D21:L0033 | |---|---|---|
D21:L0034 | | Necessidades, R.C. e orçamento de obras | ECOPAM/PAM e SAP | Reserva de formas não equivale a R.C., PIR ou delivery. |
D21:L0035 | | Obras elegíveis e materiais atendidos | Compras/CD no processo SAP | Organização de Compras de Referência e LOF; AD0 expande LOF como Lista de Opções de Fornecimento. Confirmar nomenclatura, manutenção e vigência. |
D21:L0036 | | Planejamento de reposição e compras | SAP/ECOPAM/Suprimentos | MRP passivo × PD/estratégia 40/PIRs ainda precisam de conciliação. Não implementar MRP ou compras no WMS. |
D21:L0037 | | Comércio exterior, nacionalização e custos de importação | SAP/APS Import e áreas responsáveis | Integração do WMS parte dos documentos necessários à execução, não de uma reprodução do Comex. |
D21:L0038 | | Material, parceiro, centro/depósito e lote classificado | SAP | CD recebe projeções operacionais, com carga inicial e alterações governadas. |
D21:L0039 | | Documento de atendimento e delivery | SAP | Validar STO para holding e cadeia de pedido/OV para SPE por cenário fiscal/societário. |
D21:L0040 | | Saldo oficial IM e documentos de material | SAP | Referência contábil por centro, depósito, material, lote e tipo de estoque. |
D21:L0041 | | Endereços, ocupação, HU, tarefas e histórico físico | WMS CD | Domínio e base próprios. Movimentação interna entre bins não altera automaticamente saldo IM. |
D21:L0042 | | Saldo físico, reservado, bloqueado e separável | WMS CD | Rastreável por material/lote/HU/endereço; conciliação com SAP. Não confundir saldo em trânsito com separável. |
D21:L0043 | | Fiscal, faturamento, NF-e e contabilização | SAP e processo fiscal corporativo | CD envia dados logísticos e consulta liberação; não calcula tributos nem emite NF-e. BPO fiscal é dependência externa, não módulo WMS. |
D21:L0044 | | Agenda, carga, trânsito e POD | AWARE/processo de transporte, a confirmar | Fronteira com WMS e eventual SAP TM ainda aberta. Não assumir TMS completo no CD. |
D21:L0045 | | Ativos, Reservas e operações de formas | SIGA | Fora da execução do novo CD; co-localização física não compartilha saldos. |
D21:L0046 | ### 3.1 Lote, origem e disponibilidade
D21:L0047 | As fontes reportam código único de material, lote classificado sem valoração separada, custo médio móvel e um lote por recebimento. A reunião reforça segregação física por lote/origem e bipagem correta. Validar com SAP/Fiscal a característica de origem, granularidade do lote, DI/FCI/validade e casos mistos.
D21:L0048 | A proposta inicial é **SAP determinar o lote e CD executar o lote autorizado**. Leitura de material/HU/lote/endereço incompatível bloqueia a confirmação e abre exceção. O operador não troca lote/origem silenciosamente para completar quantidade.
D21:L0049 | FIFO/FEFO/DI, mistura de lotes e eventual envio de critérios em vez de lote fixo exigem decisão.
D21:L0050 | NACIONAL/IMPORTADO não substitui os códigos legais de origem da NF-e. Prefixos de lote e alíquotas falados na reunião não são especificação fiscal.
D21:L0051 | A disponibilidade comercial proposta no AD0 considera estoque livre, trânsito e pedidos pendentes. A disponibilidade física para picking deve excluir trânsito, bloqueios e quantidades já comprometidas, sem duplicar reservas. Definir os cálculos e seu corte temporal com SAP/negócio.
D21:L0052 | ## 4. Componentes lógicos propostos
D21:L0053 | | Componente | Proposta | Responsabilidade |
D21:L0054 | |---|---|---|
D21:L0055 | | Frontend CD | Aplicação própria; React/TypeScript e integração ao Portal 360 são candidatos | Gestão operacional, consultas, supervisão e exceções. Não é uma página dentro do MFE SIGA. |
D21:L0056 | | Canal operacional CD | Experiência própria para coletor/mobile; tecnologia e dispositivo a decidir | Tarefas guiadas por leitura, conferência, movimentação, picking e inventário. SigaMe apenas como referência. |
D21:L0057 | | Gateway corporativo | APIM, sujeito a validação de rotas, identidade e capacidade | Autenticação, políticas e exposição de APIs CD; não executa regras de estoque. |
D21:L0058 | | API CD | Backend modular independente; .NET Minimal API é candidato pela experiência do time | Regras WMS, estados, concorrência, autorização, integrações e persistência. Versão suportada/deploy a decidir. |
D21:L0059 | | Persistência CD | Banco próprio; Azure SQL/EF Core são candidatos | Domínio novo de materiais, lotes, HUs, endereços, tarefas, mensagens e auditoria. Sem tabelas ou migrations do SIGA compartilhadas. |
D21:L0060 | | Processamento de integração CD | Recepção/envio duráveis, por exemplo inbox/outbox persistentes, a detalhar | Idempotência, versão, ordenação e recuperação do lado CD, sem depender de uma transação distribuída com SAP. |
D21:L0061 | | Camada de integração SAP | Serviço corporativo a confirmar com SAP/Basis | Mapeamento de contratos, transporte, correlação, retorno de resultado e operação de erros. APIs/IDocs disponíveis dependem do release. |
D21:L0062 | | Impressão/evidências | Serviço/dispositivos e armazenamento próprios ou corporativos, a especificar | Etiquetas, reimpressão auditada, fotos e documentos. Não presumir infraestrutura já provisionada. |
D21:L0063 | O [C4 de containers](./c4-containers-cd.drawio) representa essa separação lógica; não é inventário de infraestrutura implantada. Compartilhar um servidor/serviço corporativo não autoriza compartilhar domínio, banco lógico ou permissões.
D21:L0064 | ### 4.1 Domínio mínimo a modelar
D21:L0065 | - **Estrutura:** CD, depósito IM relacionado, zona/tipo de armazenagem, seção, endereço/bin, capacidade, restrição e bloqueio. Docas, staging e áreas de qualidade conforme layout aprovado.
D21:L0066 | - **Identificação:** material SAP, unidades e conversões, embalagem, lote e atributos, HU/LPN, conteúdo e histórico de divisão/consolidação.
D21:L0067 | - **Execução:** documento esperado, tarefa, agrupamento de tarefas/ordem, prioridade, fila/recurso, confirmação e exceção. O agrupamento em ondas precisa de regras próprias.
D21:L0068 | - **Estoque:** quantidade por chave operacional, estado, comprometimento e movimentos auditáveis; sem usar o modelo Peça como cadastro genérico.
D21:L0069 | - **Integração:** correlação documento/item/evento, versão, resultado técnico e funcional, documento material SAP, tentativas e pendências.
D21:L0070 | São conceitos de negócio, não obrigação de clonar tabelas, transações `/SCWM/*`, classes ou customizing SAP.
D21:L0071 | ## 5. Escopo operacional e benchmark
D21:L0072 | ### 5.1 Linha de base informada
D21:L0073 | O BC de 23/12 informa **devolução da obra, estorno após contabilização, picking fracionado com ressuprimento e ondas no go-live**. Tratar como escopo informado pelo BC a ratificar/detalhar, não como aprovação explícita dessa lista na reunião. Não retirar ondas só porque o benchmark as classifica como avançadas.
D21:L0074 | Núcleo proposto para o piloto, sujeito a aceite:
D21:L0075 | 1. Dados mestres saneados, estrutura física e carga inicial conciliada.
D21:L0076 | 2. Recebimento esperado, conferência/divergências, HU/etiqueta, put-away e confirmação SAP.
D21:L0077 | 3. Estoque rastreável, bloqueio/qualidade e movimentação dirigida.
D21:L0078 | 4. Delivery de saída, ondas conforme regra aprovada, picking fracionado, ressuprimento, packing/staging, conferência e carga.
D21:L0079 | 5. GI confirmado e liberação fiscal verificável antes da saída física, com contingência aprovada.
D21:L0080 | 6. Inventário com alçadas, devolução inspecionada e estorno correlacionado ao original.
D21:L0081 | 7. Monitor de tarefas/mensagens, reconciliação, controle de acesso e auditoria.
D21:L0082 | Piloto em São Paulo, mix e obras selecionados; importados antes de nacionais. Local e layout ainda pendentes. Sem robótica, RFID ou automação física no MVP. Multi-CD, produção/Fábrica de Kits, Kanban, slotting, cross-docking e TMS completo não entram automaticamente.
D21:L0083 | ### 5.2 Perfis e experiência
D21:L0084 | Portaria, recebimento, movimentação, separação, expedição, inventário, supervisão e suporte de integração são perfis a validar.
D21:L0085 | A [UX inicial](./especifica_o_do_sistema_de_cd_hub_offsite_mrv_co.md) propõe conferência cega, fotos de avaria, quarentena, LPN, agendamento, POD e offline-first; a reunião confirma sua origem inferencial.
D21:L0086 | Mapear ações, telas, permissões e exceções por perfil. **Operador somente no CD versus jornada CD/SAP continua em aberto**, apesar da integração pretendida. Agendamento/pátio e POD dependem também da definição AWARE/TM.
D21:L0087 | ASN de fornecedor não é premissa confirmada; uma delivery SAP pode alimentar pré-recebimento sem equivaler a ASN externo.
D21:L0088 | ### 5.3 Como usar os materiais EWM
D21:L0089 | Usar os cenários 1FS (entrada), 1FU (carga inicial), 1FW (inventário), 1FY (ressuprimento), 1G2 (saída), 1V5/1V7 (lotes) e 1V9 (qualidade) como referência de critérios de aceite. 7GP/7GQ orientam avaliação da fronteira transporte–armazém; 1VB/7VD são condicionais a produção/Kanban, fora do núcleo automático.
D21:L0090 | O catálogo anexo ao BC contém códigos reaproveitáveis para rastrear requisitos; para cada item registrar necessidade CD, fonte, aderência SIGA apenas como referência, implementação CD, prioridade, integração e teste de aceite. Não importar todo o catálogo para o backlog.
D21:L0091 | Basic/Advanced não equivale a obrigatório/opcional para o CD. O corpus mistura releases e diverge sobre cobertura; os roteiros 7GP/7GQ mencionam licenças de TM/EWM. Confirmar edição/release, contrato e Digital Access; código EWM relatado em QAS não prova licença, depósito configurado ou uso em produção.
D21:L0092 | ## 6. Integrações e consistência
D21:L0093 | A matriz IF-01 a IF-22 continua referência histórica, com **WMS CD no lugar do destinatário “SIGA”**. Não comprova endpoints prontos e inclui operação interna SAP e periféricos.
D21:L0094 | O estudo de interfaces não transforma WMS próprio em EWM descentralizado nem obriga ativar/configurar EWM no SAP: o desenho de integração de WMS externo deve ser validado pelo time SAP.
D21:L0095 | | Grupo | Fluxos a especificar |
D21:L0096 | |---|---|
D21:L0097 | | Mestres | Material, unidades/embalagens, parceiros, centro/depósito e lote; carga inicial, versão e dependências antes da delivery. |
D21:L0098 | | Entrada | Delivery esperada, alteração/cancelamento, divergência, GR e resposta/documento material. Momento do GR ainda a decidir. |
D21:L0099 | | Saída | Delivery, alterações, picking/packing, lote autorizado, HU, volumes/pesos, carga, GI, resultado SAP e status fiscal que autoriza saída. |
D21:L0100 | | Estoque | Bloqueio/liberação, inventário aprovado, transferências que afetam IM e conciliação por chave. |
D21:L0101 | | Retorno/estorno | Documento de devolução, recebimento/inspeção/destino e reversão pós-posting com referência ao original. **Completar a matriz**, que não tem interfaces dedicadas suficientes para esses ciclos. |
D21:L0102 | | Transporte | Agenda/coleta, veículo/carga, trânsito, POD e eventuais funções de frete; ownership AWARE/TM/CD a fechar. |
D21:L0103 | APIs citadas no fluxo anterior (`API_PURCHASEORDER_2`, `API_OUTBOUND_DELIVERY_SRV_0002`, `API_MATERIAL_DOCUMENT_SRV`), BAPIs/IDocs e movimentos 101/601/641/701/702 são **candidatos**, não contratos homologados.
D21:L0104 | Validar cenário, release, autenticação, operações permitidas e efeitos no SAP; não confundir venda e transferência.
D21:L0105 | Controles exigidos pelo desenho:
D21:L0106 | - Persistir intenção/confirmação física e mensagem de integração de forma consistente no CD; registrar ACK técnico separadamente do aceite funcional e do documento material SAP.
D21:L0107 | - ID técnico e chave funcional por documento/item/evento, deduplicação, controle de versão e ordem por documento. Proteger também a confirmação de tarefa/dispositivo.
D21:L0108 | - Retry limitado/controlado por tipo de erro, com responsável e fila de tratamento; um documento problemático não pode monopolizar indefinidamente todos os lotes de processamento.
D21:L0109 | - Em timeout com resultado desconhecido, consultar/correlacionar o lançamento SAP antes de reenviar. Reenvio não pode produzir novo GR/GI/ajuste indevido; HTTP ou qRFC, isoladamente, não garantem esse resultado ponta a ponta.
D21:L0110 | - Manter estados físico, integração, contábil e fiscal distintos. Não anunciar sucesso contábil antes do resultado SAP nem liberação de veículo apenas por estar carregado.
D21:L0111 | - Preservar movimentos entre bins do mesmo depósito como físicos quando não alterarem a chave/quantidade IM; mudanças de quantidade, lote, tipo de estoque, centro ou depósito exigem tratamento SAP.
D21:L0112 | - Conciliação por centro/depósito/material/lote/tipo de estoque, com corte temporal compatível e consideração de mensagens em trânsito. Diferença gera ocorrência, investigação e ajuste autorizado, não sobrescrita automática.
D21:L0113 | - Validar bloqueio/liberação da chave divergente e responsável pela correção: SAP é referência contábil, mas divergência não prova que seu saldo físico esteja correto.
D21:L0114 | Não reutilizar DataSync/Pub/Sub do SIGA como barramento SAP. Os ADRs atuais do SIGA descrevem aquele produto; escolhas de integração do CD precisam de decisão própria.
D21:L0115 | ## 7. Implantação, segurança e operação
D21:L0116 | - Identidade nominal, RBAC por CD/depósito/operação, alçadas distintas para contagem e aprovação, trilha de alterações e reprocessamentos. Segredos/certificados fora de logs e payloads de auditoria.
D21:L0117 | - Dispositivo, impressão, leitura GS1, luvas, iluminação e Wi-Fi devem ser testados no ambiente real. HU/LPN e SSCC não são automaticamente o mesmo identificador; definir padrão, geração e ciclo de vida.
D21:L0118 | - Online com retomada segura é a base de avaliação; offline-first é requisito a decidir, não capacidade herdada do SigaMe. Definir quais ações seriam permitidas sem rede e como prevenir dupla execução/conflitos.
D21:L0119 | - Dimensionar eventos/tarefas/confirmações por hora e pico, itens, HUs, concorrência, impressão, integração e consultas, além de usuários/dia. Definir metas de latência, disponibilidade, RTO/RPO e retenção.
D21:L0120 | - Preparar carga inicial, corte de saldos, saneamento, tratamento de documentos/tarefas abertos, ensaio de virada e conciliação. Roteiro de migração SAP não é solução de migração automática para o CD.
D21:L0121 | - Incluir treinamento, disciplina de etiqueta/segregação, gestão de mudança, suporte e contingência operacional/fiscal na prontidão do piloto.
D21:L0122 | ## 8. Marcos e custos — não confundir com compromisso do WMS
D21:L0123 | | Marco reportado | Leitura para o planejamento |
D21:L0124 | |---|---|
D21:L0125 | | Jan/2027: galpão/equipamentos/BPO e modelo operacional | Dependências de contratação/layout a confirmar; não são evidência de infraestrutura pronta. |
D21:L0126 | | Mar/2027: contratação da equipe CD | Definir representante operacional e dono de produto antes disso. |
D21:L0127 | | 15/04/2027: APS Import e primeira compra internacional | BC também informa necessidade do WMS nessa data, a confirmar. Definir prontidão técnica, teste e aceite próprios do CD. |
D21:L0128 | | Jun/2027: primeira carga no CD/teste assistido | Integração, dispositivos e operação precisam estar homologados antes da carga. |
D21:L0129 | | Ago/2027: nacionais e internacionais, integração física (indicativa) | Não implica compartilhamento de aplicações/estoques com SIGA/Hub/Fábrica de Kits. |
D21:L0130 | O BC atualizado desconsidera a estimativa antiga de EWM (20 semanas/900 horas/R$ 198 mil). Não há comparação econômica válida sem estimar, no mesmo escopo, produto CD, integrações SAP, licenças, infraestrutura, dados, testes, implantação e sustentação.
D21:L0131 | Savings do Global Sourcing não são automaticamente retorno atribuível ao WMS.
D21:L0132 | ## 9. Decisões pendentes para fechar a proposta
D21:L0133 | | ID | Decisão | Responsáveis sugeridos |
D21:L0134 | |---|---|---|
D21:L0135 | | D-01 | Formalizar opção 3 em ADR, fronteiras, repositórios e ownership; ratificar solução definitiva versus narrativa PMO de temporário/EWM. | Arquitetura, sponsor, Produto CD e governança |
D21:L0136 | | D-02 | Fechar MRP/PIR, OCR/LOF, disponibilidade comercial e documentos por holding/SPE; manter fora do WMS. | Suprimentos, SAP/ECOPAM e Fiscal |
D21:L0137 | | D-03 | Operador só no CD ou jornada dividida com SAP? Quais ações/telas para cada perfil? | Negócio CD, SAP e UX |
D21:L0138 | | D-04 | Aprovar escopo informado pelo BC, especialmente ondas, fracionamento/ressuprimento, devolução e estorno; fixar aceites e data WMS. | Produto CD, operação, sponsor e PMO |
D21:L0139 | | D-05 | Contratos de integração de WMS externo, middleware disponível, release/edição, APIs e licenciamento/Digital Access. | SAP/Basis, integração e arquitetura |
D21:L0140 | | D-06 | Momento GR/GI, sequência fiscal/liberação do veículo e contingências; retorno/estorno após posting. | SAP MM/SD, Fiscal e operação |
D21:L0141 | | D-07 | Lote fixo/critério, FIFO/FEFO/DI, origem legal, HU/SSCC, unidades e embalagens. | MDM, SAP/Fiscal e operação |
D21:L0142 | | D-08 | Transporte, agenda/pátio/doca, POD e frete: AWARE, TM e CD. | Logística, SAP e owners envolvidos |
D21:L0143 | | D-09 | Local/layout, mix, obras, volumes de pico, hardware/rede, conectividade/offline e SLAs. | Operação, UX, infraestrutura e arquitetura |
D21:L0144 | | D-10 | RACI de produto/compra/operação/integração, orçamento, suporte, contingência, dados e plano de virada. | Sponsor, Produto CD, Suprimentos e PMO |
D21:L0145 | | D-11 | Orçamento de erro: dados obrigatórios da importação, regras de quantidade/origem, tolerâncias, pontos de dupla conferência, critério de interrupção do piloto e dono de cada regra fiscal. | Fiscal, Comex, Suprimentos, Operações e Produto CD |
D21:L0146 | ## 10. Referências
D21:L0147 | - [Fontes e evidências consolidadas](./analise-reuniao-e-materiais-2026-12-23.md)
D21:L0148 | - [Princípio orientador — minimizar erros](./principio-reducao-de-erros.md)
D21:L0149 | - [Fluxos e critérios de validação](./fluxos-operacionais.md)
D21:L0150 | - [Aderência do SIGA como referência](./analise-requisitos-cd-siga.md)
D21:L0151 | - [C4 proposto do CD](./c4-containers-cd.drawio)
D21:L0152 | - [Arquitetura SIGA](../arquitetura/visao-containers.md), [stack](../arquitetura/stack-tecnologico.md) e [decisões SIGA](../arquitetura/decisoes/) — referências técnicas, não decisões automaticamente herdadas pelo novo produto.
