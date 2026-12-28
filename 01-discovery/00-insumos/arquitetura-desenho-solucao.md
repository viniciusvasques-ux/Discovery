# Desenho preliminar da solução do Centro de Distribuição

**Atualização:** 24/12/2026  
**Status:** proposta arquitetural baseada no direcionamento de 23/12, pendente de formalização e blueprint.  
**Contexto:** WMS CD independente do SIGA, integrado ao ecossistema SAP/APS Import e ECOPAM/PAM.

## 1. Objetivo e base de evidência

Definir a fronteira do novo produto CD, suas responsabilidades e integração, sem confundir capacidades atuais do SIGA com software pronto para o CD. A [consolidação das fontes](./analise-reuniao-e-materiais-2026-12-23.md) registra timestamps, proveniência, divergências e limites da análise.

O nome “SIGA para o CD” aparece nos materiais históricos de SAP e PMO. Neste desenho, **SIGA** é o produto de formas e **WMS CD** é o produto novo, ainda sem nome definitivo.

## 2. Direcionamento arquitetural — opção 3

### 2.1 Decisão a formalizar

Desenvolver **aplicações independentes**, usando o SIGA como referência de implementação, não como plataforma de negócio compartilhada. A reunião de 23/12 (12:19–14:39, especialmente 13:08–13:15) adia a extração de serviços comuns e confirma a referência; o solicitante explicita essa estratégia como opção 3.

- Frontend, canal operacional, API, modelo de domínio, banco, contratos e releases próprios do CD.
- Nenhuma chamada de negócio CD → SIGA, acesso ao banco SIGA ou sincronização entre seus estoques é necessária ao funcionamento do CD.
- Fluxos de localização, conferência, inventário, separação e leitura do SIGA são referências para **implementar e adaptar dentro do CD**, sob ownership do novo produto. Não migrar automaticamente saldos, entidades ou usuários.
- Não criar core/microsserviços/MFEs de negócio comuns como condição de início. Uma extração futura exige semântica comum comprovada, governança e decisão separada.
- Shell Portal 360, design system, Entra ID, APIM e infraestrutura corporativa podem ser reutilizados sem acoplar os domínios. Contratos de acesso, capacidade e custos precisam ser validados.

**Consequências:** evolução independente e isolamento do domínio de formas, em troca de sustentação própria, possível duplicação inicial de código semelhante e necessidade de evitar divergência de correções técnicas. Uma implementação de referência não elimina análise, testes ou estimativa do CD.

A proposta inicial é **backend modular próprio**, não uma decomposição imediata em vários microsserviços. Separação de produtos não exige fragmentação de cada produto.

### 2.2 Solução definitiva e SAP EWM

EWM é benchmark funcional e fonte de cenários de teste, não tecnologia a reproduzir ou migração mandatória. O PMO anterior descreve SIGA temporário/EWM posterior; o BC atualizado em 23/12 informa diretriz de solução definitiva. Esta última não está integralmente ratificada pela transcrição: alinhar governança e documentos executivos antes de tratá-la como decisão formal.

Evitar confundir três assuntos: **produtos SIGA/CD separados**, **telas operacionais CD/SAP** e **eventual escolha WMS próprio/EWM**. A reunião direciona o primeiro; não encerra todos os demais.

### 2.3 Princípio orientador: minimizar erros

A reunião de 23/12 apontou **erro** como preocupação central: dados de importação incorretos ou faltantes e quantidades de carga incorretas por causa da parte fiscal, com impacto em atrasos, armazenagem, multas e perdas. Este desenho adota a redução de erros como critério principal de arquitetura e de estresse, conforme o [princípio orientador](./principio-reducao-de-erros.md):

- Validar dados na entrada e **falhar fechado** nas etapas de maior risco: lote/origem, quantidade, fechamento de carga e liberação de saída.
- Confirmar pelo físico (leitura obrigatória), com conferência independente onde o risco justificar.
- Manter estados físico, integração, contábil e fiscal separados; corrigir por novo evento rastreável, nunca por sobrescrita.
- Isolar erros em quarentena sem bloquear os demais documentos.
- Provar as invariantes com testes de propriedade, entradas hostis, falhas de integração, execução paralela e piloto com conciliação diária.

Toda decisão de escopo, integração e plano de testes deve explicitar **qual erro previne, detecta ou contém**. Metas e tolerâncias numéricas ainda não foram definidas.

## 3. Fronteiras de negócio e fontes de verdade

| Informação/processo | Responsável proposto | Limite/decisão |
|---|---|---|
| Necessidades, R.C. e orçamento de obras | ECOPAM/PAM e SAP | Reserva de formas não equivale a R.C., PIR ou delivery. |
| Obras elegíveis e materiais atendidos | Compras/CD no processo SAP | Organização de Compras de Referência e LOF; AD0 expande LOF como Lista de Opções de Fornecimento. Confirmar nomenclatura, manutenção e vigência. |
| Planejamento de reposição e compras | SAP/ECOPAM/Suprimentos | MRP passivo × PD/estratégia 40/PIRs ainda precisam de conciliação. Não implementar MRP ou compras no WMS. |
| Comércio exterior, nacionalização e custos de importação | SAP/APS Import e áreas responsáveis | Integração do WMS parte dos documentos necessários à execução, não de uma reprodução do Comex. |
| Material, parceiro, centro/depósito e lote classificado | SAP | CD recebe projeções operacionais, com carga inicial e alterações governadas. |
| Documento de atendimento e delivery | SAP | Validar STO para holding e cadeia de pedido/OV para SPE por cenário fiscal/societário. |
| Saldo oficial IM e documentos de material | SAP | Referência contábil por centro, depósito, material, lote e tipo de estoque. |
| Endereços, ocupação, HU, tarefas e histórico físico | WMS CD | Domínio e base próprios. Movimentação interna entre bins não altera automaticamente saldo IM. |
| Saldo físico, reservado, bloqueado e separável | WMS CD | Rastreável por material/lote/HU/endereço; conciliação com SAP. Não confundir saldo em trânsito com separável. |
| Fiscal, faturamento, NF-e e contabilização | SAP e processo fiscal corporativo | CD envia dados logísticos e consulta liberação; não calcula tributos nem emite NF-e. BPO fiscal é dependência externa, não módulo WMS. |
| Agenda, carga, trânsito e POD | AWARE/processo de transporte, a confirmar | Fronteira com WMS e eventual SAP TM ainda aberta. Não assumir TMS completo no CD. |
| Ativos, Reservas e operações de formas | SIGA | Fora da execução do novo CD; co-localização física não compartilha saldos. |

### 3.1 Lote, origem e disponibilidade

As fontes reportam código único de material, lote classificado sem valoração separada, custo médio móvel e um lote por recebimento. A reunião reforça segregação física por lote/origem e bipagem correta. Validar com SAP/Fiscal a característica de origem, granularidade do lote, DI/FCI/validade e casos mistos.

A proposta inicial é **SAP determinar o lote e CD executar o lote autorizado**. Leitura de material/HU/lote/endereço incompatível bloqueia a confirmação e abre exceção. O operador não troca lote/origem silenciosamente para completar quantidade. FIFO/FEFO/DI, mistura de lotes e eventual envio de critérios em vez de lote fixo exigem decisão.

NACIONAL/IMPORTADO não substitui os códigos legais de origem da NF-e. Prefixos de lote e alíquotas falados na reunião não são especificação fiscal.

A disponibilidade comercial proposta no AD0 considera estoque livre, trânsito e pedidos pendentes. A disponibilidade física para picking deve excluir trânsito, bloqueios e quantidades já comprometidas, sem duplicar reservas. Definir os cálculos e seu corte temporal com SAP/negócio.

## 4. Componentes lógicos propostos

| Componente | Proposta | Responsabilidade |
|---|---|---|
| Frontend CD | Aplicação própria; React/TypeScript e integração ao Portal 360 são candidatos | Gestão operacional, consultas, supervisão e exceções. Não é uma página dentro do MFE SIGA. |
| Canal operacional CD | Experiência própria para coletor/mobile; tecnologia e dispositivo a decidir | Tarefas guiadas por leitura, conferência, movimentação, picking e inventário. SigaMe apenas como referência. |
| Gateway corporativo | APIM, sujeito a validação de rotas, identidade e capacidade | Autenticação, políticas e exposição de APIs CD; não executa regras de estoque. |
| API CD | Backend modular independente; .NET Minimal API é candidato pela experiência do time | Regras WMS, estados, concorrência, autorização, integrações e persistência. Versão suportada/deploy a decidir. |
| Persistência CD | Banco próprio; Azure SQL/EF Core são candidatos | Domínio novo de materiais, lotes, HUs, endereços, tarefas, mensagens e auditoria. Sem tabelas ou migrations do SIGA compartilhadas. |
| Processamento de integração CD | Recepção/envio duráveis, por exemplo inbox/outbox persistentes, a detalhar | Idempotência, versão, ordenação e recuperação do lado CD, sem depender de uma transação distribuída com SAP. |
| Camada de integração SAP | Serviço corporativo a confirmar com SAP/Basis | Mapeamento de contratos, transporte, correlação, retorno de resultado e operação de erros. APIs/IDocs disponíveis dependem do release. |
| Impressão/evidências | Serviço/dispositivos e armazenamento próprios ou corporativos, a especificar | Etiquetas, reimpressão auditada, fotos e documentos. Não presumir infraestrutura já provisionada. |

O [C4 de containers](./c4-containers-cd.drawio) representa essa separação lógica; não é inventário de infraestrutura implantada. Compartilhar um servidor/serviço corporativo não autoriza compartilhar domínio, banco lógico ou permissões.

### 4.1 Domínio mínimo a modelar

- **Estrutura:** CD, depósito IM relacionado, zona/tipo de armazenagem, seção, endereço/bin, capacidade, restrição e bloqueio. Docas, staging e áreas de qualidade conforme layout aprovado.
- **Identificação:** material SAP, unidades e conversões, embalagem, lote e atributos, HU/LPN, conteúdo e histórico de divisão/consolidação.
- **Execução:** documento esperado, tarefa, agrupamento de tarefas/ordem, prioridade, fila/recurso, confirmação e exceção. O agrupamento em ondas precisa de regras próprias.
- **Estoque:** quantidade por chave operacional, estado, comprometimento e movimentos auditáveis; sem usar o modelo Peça como cadastro genérico.
- **Integração:** correlação documento/item/evento, versão, resultado técnico e funcional, documento material SAP, tentativas e pendências.

São conceitos de negócio, não obrigação de clonar tabelas, transações `/SCWM/*`, classes ou customizing SAP.

## 5. Escopo operacional e benchmark

### 5.1 Linha de base informada

O BC de 23/12 informa **devolução da obra, estorno após contabilização, picking fracionado com ressuprimento e ondas no go-live**. Tratar como escopo informado pelo BC a ratificar/detalhar, não como aprovação explícita dessa lista na reunião. Não retirar ondas só porque o benchmark as classifica como avançadas.

Núcleo proposto para o piloto, sujeito a aceite:

1. Dados mestres saneados, estrutura física e carga inicial conciliada.
2. Recebimento esperado, conferência/divergências, HU/etiqueta, put-away e confirmação SAP.
3. Estoque rastreável, bloqueio/qualidade e movimentação dirigida.
4. Delivery de saída, ondas conforme regra aprovada, picking fracionado, ressuprimento, packing/staging, conferência e carga.
5. GI confirmado e liberação fiscal verificável antes da saída física, com contingência aprovada.
6. Inventário com alçadas, devolução inspecionada e estorno correlacionado ao original.
7. Monitor de tarefas/mensagens, reconciliação, controle de acesso e auditoria.

Piloto em São Paulo, mix e obras selecionados; importados antes de nacionais. Local e layout ainda pendentes. Sem robótica, RFID ou automação física no MVP. Multi-CD, produção/Fábrica de Kits, Kanban, slotting, cross-docking e TMS completo não entram automaticamente.

### 5.2 Perfis e experiência

Portaria, recebimento, movimentação, separação, expedição, inventário, supervisão e suporte de integração são perfis a validar. A [UX inicial](./especifica_o_do_sistema_de_cd_hub_offsite_mrv_co.md) propõe conferência cega, fotos de avaria, quarentena, LPN, agendamento, POD e offline-first; a reunião confirma sua origem inferencial.

Mapear ações, telas, permissões e exceções por perfil. **Operador somente no CD versus jornada CD/SAP continua em aberto**, apesar da integração pretendida. Agendamento/pátio e POD dependem também da definição AWARE/TM. ASN de fornecedor não é premissa confirmada; uma delivery SAP pode alimentar pré-recebimento sem equivaler a ASN externo.

### 5.3 Como usar os materiais EWM

Usar os cenários 1FS (entrada), 1FU (carga inicial), 1FW (inventário), 1FY (ressuprimento), 1G2 (saída), 1V5/1V7 (lotes) e 1V9 (qualidade) como referência de critérios de aceite. 7GP/7GQ orientam avaliação da fronteira transporte–armazém; 1VB/7VD são condicionais a produção/Kanban, fora do núcleo automático.

O catálogo anexo ao BC contém códigos reaproveitáveis para rastrear requisitos; para cada item registrar necessidade CD, fonte, aderência SIGA apenas como referência, implementação CD, prioridade, integração e teste de aceite. Não importar todo o catálogo para o backlog.

Basic/Advanced não equivale a obrigatório/opcional para o CD. O corpus mistura releases e diverge sobre cobertura; os roteiros 7GP/7GQ mencionam licenças de TM/EWM. Confirmar edição/release, contrato e Digital Access; código EWM relatado em QAS não prova licença, depósito configurado ou uso em produção.

## 6. Integrações e consistência

A matriz IF-01 a IF-22 continua referência histórica, com **WMS CD no lugar do destinatário “SIGA”**. Não comprova endpoints prontos e inclui operação interna SAP e periféricos. O estudo de interfaces não transforma WMS próprio em EWM descentralizado nem obriga ativar/configurar EWM no SAP: o desenho de integração de WMS externo deve ser validado pelo time SAP.

| Grupo | Fluxos a especificar |
|---|---|
| Mestres | Material, unidades/embalagens, parceiros, centro/depósito e lote; carga inicial, versão e dependências antes da delivery. |
| Entrada | Delivery esperada, alteração/cancelamento, divergência, GR e resposta/documento material. Momento do GR ainda a decidir. |
| Saída | Delivery, alterações, picking/packing, lote autorizado, HU, volumes/pesos, carga, GI, resultado SAP e status fiscal que autoriza saída. |
| Estoque | Bloqueio/liberação, inventário aprovado, transferências que afetam IM e conciliação por chave. |
| Retorno/estorno | Documento de devolução, recebimento/inspeção/destino e reversão pós-posting com referência ao original. **Completar a matriz**, que não tem interfaces dedicadas suficientes para esses ciclos. |
| Transporte | Agenda/coleta, veículo/carga, trânsito, POD e eventuais funções de frete; ownership AWARE/TM/CD a fechar. |

APIs citadas no fluxo anterior (`API_PURCHASEORDER_2`, `API_OUTBOUND_DELIVERY_SRV_0002`, `API_MATERIAL_DOCUMENT_SRV`), BAPIs/IDocs e movimentos 101/601/641/701/702 são **candidatos**, não contratos homologados. Validar cenário, release, autenticação, operações permitidas e efeitos no SAP; não confundir venda e transferência.

Controles exigidos pelo desenho:

- Persistir intenção/confirmação física e mensagem de integração de forma consistente no CD; registrar ACK técnico separadamente do aceite funcional e do documento material SAP.
- ID técnico e chave funcional por documento/item/evento, deduplicação, controle de versão e ordem por documento. Proteger também a confirmação de tarefa/dispositivo.
- Retry limitado/controlado por tipo de erro, com responsável e fila de tratamento; um documento problemático não pode monopolizar indefinidamente todos os lotes de processamento.
- Em timeout com resultado desconhecido, consultar/correlacionar o lançamento SAP antes de reenviar. Reenvio não pode produzir novo GR/GI/ajuste indevido; HTTP ou qRFC, isoladamente, não garantem esse resultado ponta a ponta.
- Manter estados físico, integração, contábil e fiscal distintos. Não anunciar sucesso contábil antes do resultado SAP nem liberação de veículo apenas por estar carregado.
- Preservar movimentos entre bins do mesmo depósito como físicos quando não alterarem a chave/quantidade IM; mudanças de quantidade, lote, tipo de estoque, centro ou depósito exigem tratamento SAP.
- Conciliação por centro/depósito/material/lote/tipo de estoque, com corte temporal compatível e consideração de mensagens em trânsito. Diferença gera ocorrência, investigação e ajuste autorizado, não sobrescrita automática.
- Validar bloqueio/liberação da chave divergente e responsável pela correção: SAP é referência contábil, mas divergência não prova que seu saldo físico esteja correto.

Não reutilizar DataSync/Pub/Sub do SIGA como barramento SAP. Os ADRs atuais do SIGA descrevem aquele produto; escolhas de integração do CD precisam de decisão própria.

## 7. Implantação, segurança e operação

- Identidade nominal, RBAC por CD/depósito/operação, alçadas distintas para contagem e aprovação, trilha de alterações e reprocessamentos. Segredos/certificados fora de logs e payloads de auditoria.
- Dispositivo, impressão, leitura GS1, luvas, iluminação e Wi-Fi devem ser testados no ambiente real. HU/LPN e SSCC não são automaticamente o mesmo identificador; definir padrão, geração e ciclo de vida.
- Online com retomada segura é a base de avaliação; offline-first é requisito a decidir, não capacidade herdada do SigaMe. Definir quais ações seriam permitidas sem rede e como prevenir dupla execução/conflitos.
- Dimensionar eventos/tarefas/confirmações por hora e pico, itens, HUs, concorrência, impressão, integração e consultas, além de usuários/dia. Definir metas de latência, disponibilidade, RTO/RPO e retenção.
- Preparar carga inicial, corte de saldos, saneamento, tratamento de documentos/tarefas abertos, ensaio de virada e conciliação. Roteiro de migração SAP não é solução de migração automática para o CD.
- Incluir treinamento, disciplina de etiqueta/segregação, gestão de mudança, suporte e contingência operacional/fiscal na prontidão do piloto.

## 8. Marcos e custos — não confundir com compromisso do WMS

| Marco reportado | Leitura para o planejamento |
|---|---|
| Jan/2027: galpão/equipamentos/BPO e modelo operacional | Dependências de contratação/layout a confirmar; não são evidência de infraestrutura pronta. |
| Mar/2027: contratação da equipe CD | Definir representante operacional e dono de produto antes disso. |
| 15/04/2027: APS Import e primeira compra internacional | BC também informa necessidade do WMS nessa data, a confirmar. Definir prontidão técnica, teste e aceite próprios do CD. |
| Jun/2027: primeira carga no CD/teste assistido | Integração, dispositivos e operação precisam estar homologados antes da carga. |
| Ago/2027: nacionais e internacionais, integração física (indicativa) | Não implica compartilhamento de aplicações/estoques com SIGA/Hub/Fábrica de Kits. |

O BC atualizado desconsidera a estimativa antiga de EWM (20 semanas/900 horas/R$ 198 mil). Não há comparação econômica válida sem estimar, no mesmo escopo, produto CD, integrações SAP, licenças, infraestrutura, dados, testes, implantação e sustentação. Savings do Global Sourcing não são automaticamente retorno atribuível ao WMS.

## 9. Decisões pendentes para fechar a proposta

| ID | Decisão | Responsáveis sugeridos |
|---|---|---|
| D-01 | Formalizar opção 3 em ADR, fronteiras, repositórios e ownership; ratificar solução definitiva versus narrativa PMO de temporário/EWM. | Arquitetura, sponsor, Produto CD e governança |
| D-02 | Fechar MRP/PIR, OCR/LOF, disponibilidade comercial e documentos por holding/SPE; manter fora do WMS. | Suprimentos, SAP/ECOPAM e Fiscal |
| D-03 | Operador só no CD ou jornada dividida com SAP? Quais ações/telas para cada perfil? | Negócio CD, SAP e UX |
| D-04 | Aprovar escopo informado pelo BC, especialmente ondas, fracionamento/ressuprimento, devolução e estorno; fixar aceites e data WMS. | Produto CD, operação, sponsor e PMO |
| D-05 | Contratos de integração de WMS externo, middleware disponível, release/edição, APIs e licenciamento/Digital Access. | SAP/Basis, integração e arquitetura |
| D-06 | Momento GR/GI, sequência fiscal/liberação do veículo e contingências; retorno/estorno após posting. | SAP MM/SD, Fiscal e operação |
| D-07 | Lote fixo/critério, FIFO/FEFO/DI, origem legal, HU/SSCC, unidades e embalagens. | MDM, SAP/Fiscal e operação |
| D-08 | Transporte, agenda/pátio/doca, POD e frete: AWARE, TM e CD. | Logística, SAP e owners envolvidos |
| D-09 | Local/layout, mix, obras, volumes de pico, hardware/rede, conectividade/offline e SLAs. | Operação, UX, infraestrutura e arquitetura |
| D-10 | RACI de produto/compra/operação/integração, orçamento, suporte, contingência, dados e plano de virada. | Sponsor, Produto CD, Suprimentos e PMO |
| D-11 | Orçamento de erro: dados obrigatórios da importação, regras de quantidade/origem, tolerâncias, pontos de dupla conferência, critério de interrupção do piloto e dono de cada regra fiscal. | Fiscal, Comex, Suprimentos, Operações e Produto CD |

## 10. Referências

- [Fontes e evidências consolidadas](./analise-reuniao-e-materiais-2026-12-23.md)
- [Princípio orientador — minimizar erros](./principio-reducao-de-erros.md)
- [Fluxos e critérios de validação](./fluxos-operacionais.md)
- [Aderência do SIGA como referência](./analise-requisitos-cd-siga.md)
- [C4 proposto do CD](./c4-containers-cd.drawio)
- [Arquitetura SIGA](../arquitetura/visao-containers.md), [stack](../arquitetura/stack-tecnologico.md) e [decisões SIGA](../arquitetura/decisoes/) — referências técnicas, não decisões automaticamente herdadas pelo novo produto.
