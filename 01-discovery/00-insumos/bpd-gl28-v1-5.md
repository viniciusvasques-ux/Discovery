# BPD GL28 versão 1.5

> **Origem:** `originais/documentos/bpd-gl28-v1-5.docx` · **Tipo:** Documento convertido · **Método:** pandoc (docx para Markdown) · **Validação:** Pendente

**Limites desta conversão:** Imagens não descritas, salvo indicação.

---

Versão 1.5 — Revisão de arquitetura logística e integrações

**Objetivo principal:** definir o GL28 como hub logístico corporativo para recebimento, armazenagem e abastecimento das demais plantas.
A importação é um dos cenários de suprimento do hub, assim como compras nacionais, transferências e compra e venda intercompany.
Fluxo de referência: necessidade aprovada no ECOPAN → geração do documento de abastecimento no SAP → suprimento do GL28 → execução física no SIGA → transporte/AWARE → recebimento no destino, com importação e nacionalização quando aplicáveis.

| **Campo** | **Valor** |
|---|---|
| Documento | BPD GL28 — Centro de Distribuição |
| Versão | V1.5 — Revisão WMS descentralizado |
| Base | BPD GL28 V0 + Quadro Comparativo — Material CD V2 |
| Escopo SAP | MM / SD / FI / CO / PS + BP/CVI + integração WMS |
| Sistemas | SAP S/4HANA, ECOPAN, APASSOS, SIGA, AWARE e sistemas satélites |
| Decisão de material | Código único + lote sem valoração + classificação ZORIGEM_FISCAL |
| Status | Blueprint funcional/configuracional — pontos pendentes identificados |

Nota de controle: este documento consolida os requisitos e propostas constantes das fontes fornecidas.
Onde a fonte não fecha uma configuração, a BPD identifica explicitamente como “A definir/validar”, evitando transformar hipótese em desenho definitivo.

# Controle de versão e premissas

| **Versão** | **Descrição** | **Origem** |
|---|---|---|
| V0 | BPD inicial, com fluxo de importação, GL28, STO, intercompany, BP/CVI, FI/CO/PS, testes e RACI. | BPD GL28 V0 |
| V1.0 | Revisão integral; detalhamento de configurações; integração das orientações de material gerido por lote; matriz de decisões, testes e governança. | BPD + Quadro Comparativo Material CD V2 |
| V1.1 | Retirada do planejamento automático e da integração descontinuada; redefinição do SIGA como WMS descentralizado responsável por posições e execução física, com movimentos MM contabilizados no SAP. | Revisão de arquitetura logística e integrações |
| V1.5 | Consolidação do GL28 como hub logístico, integração ECOPAN, cenários operacionais, catálogo de GAPs e tratamento dos débitos posteriores à MIGO como custo do CD, com lançamentos, bloqueios, rateio e critérios de aceite. | Atualização da versão e consolidação das revisões do documento |

## Premissas funcionais consolidadas

- O CD GL28 é o hub logístico corporativo para recebimento, armazenagem e distribuição.

- A importação é um dos cenários de suprimento do hub GL28; o desenho também contempla compras nacionais, transferências e compra e venda intercompany para abastecimento das demais plantas.

- As necessidades serão formalizadas pelo processo de negócio das obras/SPEs e submetidas à aprovação antes da criação do documento de abastecimento.

- O abastecimento das SPEs/obras será suportado por demanda aprovada e transferência a partir do GL28.

- O cenário intercompany contempla STO, entrega/PGI, recebimento e, quando aplicável, compra e venda intercompany com pricing e faturamento.

- A solução de material deve manter um único código para materiais de mesma característica/aplicação e segregar a origem nacional/importada por lote.

- A alternativa funcional adotada para detalhamento é lote sem valoração + classificação ZORIGEM_FISCAL, com lote por recebimento.

## Pontos que permanecem como decisão/validação

- Modelo exato das interfaces APASSOS (IDoc/API/middleware/arquivo) e respectivos campos.

- Desenho definitivo do processo de demanda aprovada e definição do documento de abastecimento aplicável a cada cenário.

- Lista final de tipos de material e obrigatoriedades por tipo.

- Regras fiscais definitivas, inclusive RET, CFOP, ICMS, IPI, II, AFRMM, CBS/IBS e tratamento de FCI.

- Regra de baixa de lotes: FIFO ou determinação orientada por DI/FCI.

- Tratamento de entrega com múltiplos lotes e geração do documento fiscal por subitem/lote.

- Contas contábeis finais e condições de pricing, após validação FI/Fiscal.

# Sumário executivo

| **Seção** | **Conteúdo** |
|---|---|
| 1 | Objetivo e escopo |
| 2 | Princípios e arquitetura |
| 3 | Estrutura organizacional |
| 4 | Cadastros mestres |
| 5 | Material gerido por lote — desenho alvo |
| 6 | Business Partner e CVI |
| 7 | Importação — fluxo ponta a ponta |
| 8 | Custo de importação e contabilização |
| 9 | Abastecimento orientado por demanda |
| 10 | STO e abastecimento |
| 11 | Compra e venda intercompany |
| 12 | Pricing e determinação de parceiros |
| 13 | Fiscal e rastreabilidade |
| 14 | Integrações e catálogo de GAPs/desenvolvimentos |
| 15 | FI/CO/PS e cenários operacionais passo a passo |
| 16 | Governança/RACI |
| 17 | Casos SIT/UAT |
| 18 | Matriz de rastreabilidade |
| 19 | Cutover e dados |
| 20 | Anexos e checklist |

# 1. Objetivo e Escopo

O objetivo principal deste documento é definir o GL28 como hub logístico corporativo de suprimentos, responsável por centralizar recebimento, armazenagem, disponibilidade e distribuição para as demais plantas.
Nesse modelo, a importação é um dos cenários de entrada do hub, ao lado das compras nacionais; as saídas abrangem transferências intra e intercompany e operações de compra e venda intercompany.
O escopo contempla ainda a integração do SAP S/4HANA com ECOPAN, APASSOS, SIGA, AWARE e sistemas satélites, desde a formalização da necessidade até a execução e a contabilização do abastecimento.

## 1.1 Escopo funcional

| **Domínio** | **Incluído** |
|---|---|
| MM | Solicitação, compras internacionais, pedidos, recebimento, lote, estoque, custos complementares, STO |
| SD | Entrega, picking/saída, PGI, faturamento intercompany e determinação fiscal |
| FI | Contabilização de estoque, fornecedor, cliente, impostos, diferenças de preço/câmbio e MIRO |
| CO | Centro de lucro, objetos de custo e integração de resultados |
| PS | Integração com PEP/WBS das SPEs quando aplicável |
| BP/CVI | Fornecedor, cliente, áreas de compras/vendas e sincronização CVI |
| Comex | Proforma, pedido, booking, BL/AWB, packing list, commercial invoice, DI/DUIMP, LI/DUIMP, desembaraço e nacionalização |
| Integrações | APASSOS ↔ SAP, SAP ↔ SIGA, SAP ↔ AWARE e SAP ↔ satélites |

## 1.2 Fora do escopo / pendências

Países específicos de origem (China, Europa, América Latina e demais fornecedores globais), arquitetura técnica final de middleware, mapeamentos campo a campo e parametrizações fiscais definitivas permanecem sujeitos à confirmação.

# 2. Princípios de solução e arquitetura

## 2.1 Fluxo macro

Necessidade aprovada no ECOPAN → geração automática, conforme cenário, de ordem de transferência/STO ou pedido de compra → suprimento e disponibilidade no GL28 → execução física no SIGA → expedição e transporte/AWARE → recebimento na planta de destino → faturamento e MIRO quando houver compra e venda intercompany.
Para o cenário de importação, o fluxo de entrada inclui pedido internacional → embarque/documentos → desembaraço → nacionalização → entrada física no GL28 → estoque por lote/origem.
Assim, a importação integra o modelo do hub sem se confundir com seu objetivo principal.

## 2.2 Sistemas

| **Sistema** | **Responsabilidade alvo** | **Integração** |
|---|---|---|
| SAP S/4HANA | Sistema transacional central: MM, SD, FI, CO, PS, BP/CVI, estoque e documentos de material | APASSOS, SIGA, AWARE e satélites |
| APASSOS | Eventos e documentos de comércio exterior/logística | APASSOS → SAP / SAP → APASSOS |
| Satélites | Consumo de dados mestre, logística e/ou fiscal conforme interface existente | SAP ↔ satélites |
| ECOPAN | Sistema emissor das necessidades aprovadas das obras, SPEs e plantas consumidoras | ECOPAN → SAP, com retorno de status, documento gerado e erros |

## 2.3 Princípios de integração

- Priorizar APIs/objetos standard SAP quando disponíveis.

- Registrar necessidade de BAdI/enhancement somente quando a função standard não atender ao requisito.

- Para integração fiscal, validar necessidade de implementação em pontos específicos, inclusive cenários de NF Writer mencionados na BPD.

- Definir idempotência, chave externa, controle de reprocessamento, logs e monitoramento para cada interface.

- Manter o código único do material; origem fiscal será controlada no lote/classificação no CD.

# 3. Estrutura organizacional

| **Objeto** | **Definição necessária** | **Validações/configuração** |
|---|---|---|
| Company Code | Empresa responsável pela operação | Atribuição do centro; integração FI |
| Centro GL28 | Centro do CD | MM, estoque, valuation, shipping e integração WMS |
| Depósitos | Áreas físicas do CD | Storage Location; segregação operacional |
| Purchasing Organization | Organização de compras | Atribuição a company code/centros |
| Sales Organization | Organização para venda intercompany | Atribuição a company code |
| Distribution Channel | Canal de distribuição | Sales area |
| Division/Setor | Setor de atividade | Sales area |
| Shipping Point | Ponto de expedição | Determinação por centro/condições |
| Centro destino/SPE | Centros consumidores | Dados de demanda, STO, shipping e recebimento |

## 3.1 Checklist de configuração

- Validar atribuição Company Code ↔ Plant GL28.

- Validar Storage Locations do CD.

- Definir Shipping Point do GL28.

- Definir Sales Organization/Distribution Channel/Division utilizados no intercompany.

- Definir Purchasing Organization e grupos de compras.

- Definir plantas receptoras e relações de abastecimento.

- Documentar combinações permitidas GL28 → SPE/obra.

# 4. Cadastros Mestres

## 4.1 Material Master

O cadastro deve suportar tipos de material, unidades internacionais e conversões, textos em língua estrangeira quando necessários, origem, utilização, FCI, centro de lucro, valorização e dados específicos do GL28.

| **Bloco** | **Dados/Configuração** | **Regra alvo** |
|---|---|---|
| Basic Data | Descrição, UoM base, unidades alternativas, conversões | Manter padrão corporativo; evitar duplicidade |
| Purchasing | Grupo de compras, dados de pedido, tolerâncias conforme política | Preenchimento conforme processo de importação |
| Abastecimento | Parâmetros de compras, disponibilidade e integração WMS aplicáveis | Definir por família e fluxo de abastecimento aprovado |
| Plant/Storage | Centro, depósito, localização | Ativar lote no GL28 conforme estratégia |
| Accounting | Valuation class, price control, valuation area | Preço/custo único por material e centro |
| Sales | Sales org/channel, tax classification, item category relevance | Necessário para venda intercompany |
| Foreign Trade/Fiscal | Origem, NCM e dados fiscais aplicáveis | Derivação/integração conforme fiscal |
| Profitability | Centro de lucro e objetos de CO | Validar determinação automática |

## 4.2 Tipo de material

Os tipos efetivamente utilizados devem ser confirmados no MDM. Para cada tipo, a BPD deve registrar: telas obrigatórias, views permitidas, faixa de numeração, controle de lote, valuation class, procurement type, campos fiscais e regras de criação.

## 4.3 ZMAT

Caso exista o tipo ZMAT, deve ser levantado seu comportamento atual e comparado ao standard. Nenhum comportamento customizado deve ser assumido sem evidência do ambiente.

# 5. Material gerido por lote — desenho alvo

A necessidade consolidada é: separar estoque por origem nacional x importado, manter um único código para materiais de mesma característica/aplicação e preservar a chave operacional material + centro nos sistemas satélites.
O quadro comparativo avaliou cinco alternativas. fileciteturn0file1L31-L40

## 5.1 Decisão funcional

Adota-se como desenho-alvo a alternativa D: \*\*lote sem valoração + classificação ZORIGEM_FISCAL, com lote por recebimento\*\*, permitindo determinação automática de lote e rastreabilidade por DI/FCI. Essa alternativa mantém código único, preço médio móvel único e chave de custo material + centro, enquanto a origem fiscal fica disponível no lote. fileciteturn0file1L66-L68

| **Elemento** | **Configuração alvo** |
|---|---|
| Código material | Único para mesma característica/aplicação |
| Valoração | Valoração única por material e centro |
| Gestão de lote | Ativada no centro GL28 |
| Lote | Preferencialmente um lote por recebimento |
| Origem | Classificação de lote ZORIGEM_FISCAL |
| Valores de classificação | NACIONAL / IMPORTADO |
| DI/FCI | Atributos do lote ou referências vinculadas, conforme desenho fiscal |
| Determinação | Automática sempre que possível |
| Baixa | FIFO ou regra orientada por DI/FCI, a validar |
| SPE/obra | Sem lote, salvo requisito posterior |
| Fiscal | Regra de CFOP/ICMS e demais tributos derivada da origem/lote no processo de faturamento |

## 5.2 Comparativo das alternativas

| **Alternativa** | **Síntese** | **Tratamento na BPD** |
|---|---|---|
| A — Dois códigos | Fiscal simples, mas duplica BOM/PS/WBS/dados mestres e aumenta o impacto nos sistemas satélites. | Não adotada |
| D — Lote classificado | Código único, lote por recebimento e rastreabilidade por DI/FCI. | \*\*Desenho alvo\*\* |
| E — Lote fixo | Simples, mas perde granularidade por DI e exige controle adicional para impedir lote incorreto. | Alternativa condicionada a compliance |

## 5.3 Configurações SAP necessárias

- Ativar gestão de lote no material/centro GL28 (referência funcional: MARC-XCHPF).

- Definir estratégia de criação de lote: lote interno no recebimento, salvo exceções de processo.

- Definir classificação de lote e característica ZORIGEM_FISCAL.

- Definir domínio/valores controlados: NACIONAL e IMPORTADO; outros valores somente mediante governança.

- Definir características adicionais necessárias: DI, data de recebimento, fornecedor, país de origem, FCI quando aplicável, NCM/origem fiscal conforme solução fiscal.

- Configurar determinação automática de lote para entradas e saídas conforme estratégia aprovada.

- Definir procedimento para split de lote em entregas.

- Definir regra para impedir mistura indevida de origens em documentos fiscais.

- Validar comportamento do lote em STO, delivery, execução WMS, PGI, faturamento e integrações.

## 5.4 Regra de negócio do lote

1. Recebimento de material importado no GL28 cria/atribui lote de recebimento e classifica ZORIGEM_FISCAL = IMPORTADO.

2. Recebimento de material nacional cria/atribui lote e classifica ZORIGEM_FISCAL = NACIONAL.

3. O estoque físico permanece consolidado por código, mas os saldos são rastreáveis por lote.

4. Na saída para uma SPE/obra, o sistema deve determinar lote sem exigir escolha manual sempre que a regra puder ser automatizada.

5. Se a saída envolver mais de um lote, o delivery deve refletir os subitens/lotes necessários para preservar a rastreabilidade fiscal.

6. O faturamento deve receber a informação do lote/origem necessária para determinação de CFOP, ICMS e demais regras.

## 5.5 Controles e exceções

O quadro comparativo alerta que a diferenciação fiscal da alternativa D é customizada e que, se a entrega misturar origens, o faturamento deve gerar item/subitem por lote para não perder CHARG. A regra FIFO pode não ser suficiente quando houver exigência de baixa por DI. fileciteturn0file1L66-L68

# 6. Business Partner e CVI

## 6.1 Papéis necessários

| **Ator** | **BP Role** | **Aplicação** |
|---|---|---|
| Fornecedor empresa | FLVN00 | Dados gerais/contabilidade do fornecedor |
| Fornecedor compras | FLVN01 | Área de compras e dados de procurement |
| Cliente empresa | FLCU00 | Dados gerais/contabilidade do cliente |
| Cliente vendas | FLCU01 | Sales Area e dados de vendas |
| GL28 como fornecedor | FLVN00/FLVN01 | Cenário de abastecimento/intercompany |
| GL28 como cliente | FLCU00/FLCU01 | Cenário de compra/venda intercompany |
| Fornecedor internacional | FLVN00/FLVN01 | VAT, país, moeda, dados de compras e pagamento |
| Transportador/despachante | Papel a definir | Conforme necessidade de documentos/eventos |

## 6.2 Sales Area

Para clientes relevantes ao intercompany, ampliar BP com Sales Organization, Distribution Channel e Division/Setor de atividade.
Validar também condições de pagamento, pricing procedure relevante, incoterms e partner functions.

## 6.3 CVI

Validar sincronização BP ↔ fornecedor/cliente e consistência das tabelas/objetos citados na BPD: BUT000, CVI_VEND_LINK, CVI_CUST_LINK, LFA1 e KNA1.

# 7. Processo de Importação — fluxo ponta a ponta

## 7.1 Fluxo

| **Etapa** | **Entrada** | **Documento/Objeto** | **Saída/Controle** |
|---|---|---|---|
| Necessidade | Demanda/planejamento | PR ou processo de sourcing | Necessidade aprovada |
| Sourcing | Fornecedor homologado | Cotação/negociação | Fornecedor selecionado |
| Pedido | Dados comerciais | PO — ME21N/Fiori | Pedido internacional |
| Adiantamento | Proforma | Solicitação de adiantamento | Controle FI |
| Embarque | Booking | Evento APASSOS | Status de embarque |
| Transporte | BL/AWB | Documento APASSOS | Rastreabilidade |
| Documentos | Packing List / Commercial Invoice | Documentos APASSOS | Base para desembaraço |
| Aduana | DI/DUIMP / LI/DUIMP | Documento aduaneiro | Desembaraço |
| Nacionalização | Impostos/custos | Processo Comex/FI/MM | Mercadoria nacionalizada |
| Recebimento | Material + documentos | MIGO/101 | Estoque GL28 por lote |
| Custos | Frete/seguro/taxas etc. | Landed cost/MIRO/lançamentos | Custos aplicáveis ao material até a MIGO; débitos posteriores ao custo do CD, em centro de custo a definir e com posterior rateio |
| Disponibilidade | Estoque nacionalizado | Validação de saldo SAP e posição no SIGA | Abastecimento liberado |

## 7.2 Pedido internacional

ME21N ou app Fiori equivalente.
O pedido deve suportar, conforme o processo, país de origem, Incoterm, moeda, câmbio, textos/formulários em língua estrangeira, porto de embarque e porto de destino.
Esses campos devem ser definidos como obrigatórios apenas quando o processo realmente os exigir.

## 7.3 Documentos APASSOS

O desenho deve contemplar Proforma Invoice, Booking, BL/AWB, Packing List, Commercial Invoice, DI/DUIMP e LI/DUIMP. Cada evento deve possuir chave de correlação com PO/item/material e mecanismo de reprocessamento.

## 7.4 Nacionalização

A nacionalização é o ponto de transição entre o processo aduaneiro e a disponibilidade de estoque no GL28. O desenho definitivo de documentos e lançamentos deve ser validado com Comex, Fiscal e FI.

## 7.5 Entrada física

MIGO, movimento 101, com apropriação dos custos aplicáveis. O lote deve ser criado/determinado e classificado no recebimento, preservando a origem.

# 8. Composição do custo de importação e contabilização

## 8.1 Componentes

| **Componente** | **Tratamento a definir/configurar** |
|---|---|
| FOB | Base do valor da mercadoria |
| Frete internacional | Custo complementar conforme Incoterm/processo |
| Seguro | Custo complementar quando aplicável |
| II | Imposto de importação — regra fiscal |
| IPI | Imposto conforme classificação e operação |
| ICMS | Imposto conforme legislação/operação |
| AFRMM | Custo/tributo quando aplicável |
| Despesas portuárias | Custo complementar |
| Despachante | Custo/serviço associado |
| CBS/IBS | A tratar conforme legislação e desenho fiscal vigente no projeto |

A BPD original orienta que os valores sejam tratados como custos complementares e avalia concentrar despesas em condições de pricing de importação para refletir cada componente.
O desenho final deve definir se cada componente será condição de preço, planned delivery cost, lançamento separado ou combinação, evitando dupla apropriação. fileciteturn0file0L213-L224

## 8.2 Contabilizações a validar

| **Evento** | **Objeto SAP** | **Pontos de validação** |
|---|---|---|
| Recebimento | MIGO 101 | Estoque/GRIR, valuation class, lote |
| Invoice fornecedor | MIRO | GRIR, fornecedor, planned/unplanned delivery costs; débitos posteriores à MIGO destinados ao centro de custo do CD, sem incorporação ao material |
| Saída/PGI | VL02N | Estoque, COGS/conta de saída, lote |
| Faturamento | VF01 | Receita, impostos, cliente/intercompany |
| Diferença de preço | FI/MM | Conta específica e política de tolerância |
| Diferença cambial | FI | Contas de variação e momento de reconhecimento |

## 8.3 Contas

Devem ser definidas e documentadas contas para estoque (BSX), GR/IR, diferenças de preço, variação cambial, impostos e receitas/despesas intercompany.
A BPD original exige também tratamento de conta de diferença de preços e diferenças cambiais. fileciteturn0file0L458-L462

## 8.4 Débitos posteriores à MIGO — custo do CD e rateio

O lançamento da MIGO é o marco de encerramento da incorporação de débitos posteriores ao material recebido.
Valores complementares que chegarem após esse marco não devem aumentar o valor do estoque nem o custo do material; devem compor o custo do CD GL28, com lançamento em centro de custo a ser definido e posterior rateio.
O bloqueio deve impedir a destinação ao material, e não o reconhecimento do valor no objeto de custo correto.
FI/CO deverá definir contas, centro de custo, destinatários, critérios e periodicidade do rateio, mantendo a rastreabilidade entre origem da despesa, pedido/recebimento, lançamento e rateio.
Esta regra não constitui bloqueio geral de faturas na MIRO.

### 8.4.1 Modelo de lançamentos contábeis

Modelo funcional baseado na regra de negócio informada, sujeito à aprovação Contábil/Fiscal antes da implantação.
A data de chegada da cobrança não determina, isoladamente, seu tratamento contábil: separar custos já reconhecidos na MIGO de valores incrementais ainda não reconhecidos.
Não duplicar custos provisionados nem alterar políticas de reconhecimento de estoques por hipótese.
As denominações abaixo são funcionais, não códigos de contas ou objetos cadastrados.
Validar contas, tributos, competência, edição/release e canal de lançamento.

| Evento | Débito | Crédito | Objeto e controle |
|---|---|---|---|
| Valor incremental posterior à MIGO, não reconhecido anteriormente | Despesa/custo operacional do CD, por natureza, pelo valor não recuperável; tributos recuperáveis em conta própria somente se validados pelo Fiscal | Fornecedor/contas a pagar, pelo total da obrigação | Centro de custo do CD obrigatório na despesa. Débitos totais = créditos totais; nenhuma parcela incremental destinada ao estoque, ao preço do material ou à diferença de preço que resulte em revalorização. |
| Liquidação de custo já reconhecido/provisionado na MIGO | Conta de compensação/provisão correspondente, até o saldo efetivamente reconhecido | Fornecedor/contas a pagar | Não reconhecer novamente despesa nem estoque pelo valor já provisionado. Excedente positivo não reconhecido segue a linha anterior. Diferenças negativas, câmbio e tributos exigem análise específica FI/Fiscal. |
| Pagamento da obrigação | Fornecedor/contas a pagar | Banco/conta de compensação de pagamento conforme desenho de Tesouraria | Compensar a obrigação sem nova apropriação de custo; retenções e diferenças tratadas separadamente conforme configuração aprovada. |
| Rateio CO do custo incremental aprovado | Objetos receptores de custo aprovados, pela parcela alocada | Centro de custo emissor do CD, pelo mesmo total alocado | Distribuição preserva natureza primária; assessment utiliza elemento secundário e não preserva o detalhamento original no receptor. Escolher um método na especificação. Rateio não cria fornecedor, pagamento ou custo adicional consolidado, nem capitaliza material. |
| Estorno/correção | Inversão das partidas do documento original | Inversão das partidas do documento original | Referenciar documento e motivo, com aprovação. Se já rateado, reverter/corrigir também a alocação correspondente antes da reexecução; não duplicar custo nem liberar capitalização por estorno operacional. |

### 8.4.2 Bloqueios e desenho técnico a validar

A contabilização efetiva do recebimento no SAP — MIGO ou canal integrado equivalente — fecha a incorporação de novos débitos ao material para o recebimento associado.
Registrar pedido/item, documento material/exercício/item, lote, data/hora do evento e referência externa.
Antes da contabilização da cobrança, reler esse estado e simular as partidas: rejeitar a parcela incremental destinada ao material; permitir sua apropriação ao custo do CD apenas com conta e centro de custo válidos e aprovação.
Não utilizar bloqueio de pagamento como substituto desse erro de contabilização, pois o custo indevido já teria sido registrado.
Pré-registros podem permanecer pendentes para correção, sem contabilização definitiva.

A documentação SAP admite custos não planejados em conta contábil separada e compensação de custos planejados reconhecidos no recebimento.
Avaliar configuração standard antes de desenvolver.
Essa possibilidade não comprova um bloqueio temporal automático por MIGO nem centro de custo derivado no ambiente: validar a extensão necessária e os canais suportados.
Impedir distribuição incremental aos itens de material, lançamentos diretos que contornem a regra e alterações retroativas de condições com esse efeito, preservando a fatura original e a liquidação de provisões legítimas.
Para recebimentos parciais, correlacionar a cobrança à parcela recebida; referência ambígua, indisponibilidade de consulta, cadastro incompleto ou concorrência impede contabilização até resolução.
Retrodatação e reenvio não podem contornar o fechamento; estorno da MIGO não o reabre automaticamente.
O bloqueio é de valoração, não de movimentação física nem de pagamento autorizado.

# 9. Abastecimento orientado por demanda

## 9.1 Demanda

Não haverá planejamento automático de necessidades. A demanda de materiais será formalizada e aprovada pelo processo de negócio definido para as obras/SPEs e dará origem aos documentos de abastecimento aplicáveis.

## 9.2 Processamento

| **Cenário** | **Entrada** | **Tratamento** | **Resultado esperado** |
|---|---|---|---|
| Demanda de obra/SPE | Solicitação aprovada | Criação ou conversão controlada do documento de abastecimento | STO ou documento definido para o cenário |
| Material disponível no GL28 | Demanda aprovada e estoque disponível | Reserva/alocação e entrega para execução no SIGA | Ordem de execução no WMS e posterior movimentação MM |
| Material indisponível | Demanda aprovada sem saldo | Encaminhamento ao processo de compras ou importação | PR/PO conforme governança de suprimentos |

# 10. STO Intercompany e abastecimento

## 10.1 Fluxo alvo

SPE/obra formaliza a demanda aprovada → criação do STO → entrega → envio ao SIGA para execução física → confirmação do WMS → contabilização da saída no SAP MM → transporte → recebimento no destino.
Não haverá etapa de planejamento automático de necessidades.

## 10.2 Configuração STO

| **Configuração** | **Necessidade** |
|---|---|
| Planta fornecedora | GL28 |
| Planta receptora | SPE/centro destino |
| Tipo de STO | Definir cenário intercompany vs intra-company |
| Tipo de entrega | Determinar automaticamente conforme combinação de STO/centros |
| Shipping Point | Determinação no GL28 |
| Movimentos | Definir goods issue/receiving conforme cenário |
| Lote | Determinação automática no GL28 |
| Pricing/faturamento | Aplicável quando STO intercompany com venda |
| Partner determination | Fornecedor/cliente conforme cenário |
| Impostos | Determinação a partir de origem, destino, material, operação e lote |

## 10.3 Determinações automáticas

Configurar e testar a cadeia de determinação: tipo de documento de STO → fornecedor/cliente → delivery → shipping point → picking → PGI → recebimento → faturamento, quando aplicável.

## 10.4 Lote no STO

O lote deve ser transportado do GL28 ao destino. Caso o destino não seja gerido por lote, a informação deve continuar disponível no documento/interface quando necessária para rastreabilidade fiscal ou auditoria.

# 11. Processo de Compra e Venda Intercompany

## 11.1 Fluxo

Quando o abastecimento exigir operação comercial intercompany, a transação deve ser tratada como processo integrado MM + SD + FI: documento de compra/necessidade → entrega → PGI → faturamento intercompany → MIRO/contabilização no receptor.

## 11.2 Dados essenciais

| **Objeto** | **Dados** |
|---|---|
| Fornecedor/cliente | BP + CVI + funções de parceiro |
| Sales Area | Org. Vendas + Canal + Setor |
| Material | Código único + origem/lote |
| Delivery | Centro, shipping point, lote, quantidade |
| PGI | Movimento de saída e redução do estoque |
| Billing | Pricing, impostos, parceiro, referência à entrega |
| MIRO | Invoice verification e contabilização |

## 11.3 Controles

- Evitar duplicidade de faturamento para uma mesma entrega.

- Validar referência PO → STO → Delivery → Billing → MIRO.

- Preservar CHARG/lote durante o fluxo.

- Validar tratamento fiscal da origem importada.

- Controlar diferenças de preço/câmbio.

# 12. Pricing, transfer price e determinação de parceiros

## 12.1 Pricing

O desenho deve suportar Transfer Price, Markup e IC Profit, conforme política corporativa. As condições devem ser separadas de modo a permitir auditoria e manutenção.

| **Componente** | **Definição** |
|---|---|
| Transfer Price | Valor-base da transferência entre empresas |
| Markup | Margem adicional conforme política |
| IC Profit | Margem/lucro intercompany |
| Frete | Quando incluído no preço/condição |
| Tributos | Determinação fiscal conforme cenário |
| Condições de origem | Regra associada ao lote/classificação |

## 12.2 Partner determination

Definir funções de parceiro para fornecedor, cliente, sold-to, ship-to, payer e bill-to conforme o cenário. A determinação deve ser testada em BP, STO, delivery e billing.

# 13. Fiscal, origem e rastreabilidade

## 13.1 Origem importado x nacional

O quadro comparativo estabelece como premissa a necessidade de segregação do estoque por origem e a aplicação de RET nas operações comerciais com material importado, mantendo um único código para materiais equivalentes. fileciteturn0file1L31-L40

## 13.2 Regra de ICMS 4% — referência do documento fonte

O material de origem fornecido registra a Resolução do Senado Federal nº 13/2012 e o Convênio ICMS 38/2013 como base da operação interestadual a 4%, condicionada, entre outros pontos, à mercadoria com similar nacional, conteúdo de importação \> 40%, operação interestadual e ausência de industrialização que resulte em produto com NCM diferente. fileciteturn0file1L137-L149

A aplicação tributária deve ser validada pelo Fiscal para o cenário real e para a legislação vigente na data de implantação.
A BPD não deve transformar a referência legal em regra universal sem avaliar NCM, origem, industrialização, UF, operação e demais exceções.

## 13.3 FCI

A fonte destaca que FCI é relevante para material industrializado com conteúdo importado e que a revenda de importado sem industrialização possui tratamento distinto.
Portanto, o modelo de lote deve permitir granularidade suficiente para o cenário em que DI/FCI realmente seja necessário. fileciteturn0file1L127-L130

## 13.4 Condição fiscal no faturamento

A regra fiscal deverá considerar, no mínimo: material, origem do lote, UF origem/destino, operação, NCM, industrialização, classificação fiscal e demais parâmetros aplicáveis.
O desenho D pressupõe customização fiscal concentrada no faturamento/ISTO, mantendo a classificação do lote como fonte da origem.

# 14. Integrações APASSOS, SIGA, AWARE e satélites

## 14.1 Catálogo de interfaces

| **Interface** | **Direção** | **Conteúdo mínimo** | **Controles** |
|---|---|---|---|
| APASSOS — PO/documentos | APASSOS → SAP | PO, booking, BL/AWB, packing, invoice, DI/DUIMP, LI/DUIMP | Chave externa, status, duplicidade |
| SAP — eventos | SAP → APASSOS | PO/status, recebimento, estoque, eventos definidos | ACK, reprocessamento |
| ECOPAN — necessidades | ECOPAN ↔ SAP | Necessidade aprovada, versão, material, planta, quantidade e cenário; retorno de STO/ordem de transferência ou pedido de compra | Idempotência, decisão de cenário, alçada, correlação e reprocessamento |
| SAP — satélites | SAP ↔ satélites | Material, estoque, documentos, fiscal conforme interface | Reconciliação e logs |

[imagem: image1.png, não processada][imagem: image2.png, não processada][imagem: image3.png, não processada]

Figura 14-1 — Fluxos detalhados do WMS descentralizado: inbound, movimentação interna, outbound, inventário, contabilização MM, transporte, reconciliação e tratamento de erros

## 14.2 Integração ECOPAN → SAP para necessidades e documentos de abastecimento

A integração ECOPAN → SAP deve ser incorporada ao desenho central do hub GL28. O contrato já definido para envio de necessidades — identificação externa, versão, material, centro/obra, quantidade, unidade, datas, validações, retorno, idempotência, auditoria e reprocessamento — será mantido como fluxo-base.
A partir dele, serão disponibilizadas duas aplicações do mesmo padrão de integração, com contratos e monitoramento segregados: (a) geração automática de ordem de transferência/STO quando o abastecimento ocorrer a partir do estoque do GL28; e (b) geração automática de pedido de compra quando a necessidade exigir aquisição para o GL28 ou, conforme regra aprovada, atendimento direto da planta.
O ECOPAN permanece como autoridade da necessidade e de sua versão; o SAP permanece como autoridade sobre dados mestres, disponibilidade, determinação do cenário e documentos resultantes.

| Fluxo ECOPAN | Condição de aplicação | Documento SAP esperado | Retorno ao ECOPAN |
|---|---|---|---|
| Necessidade para transferência | Material disponível ou planejado no GL28 e relação de abastecimento válida | Ordem de transferência/STO, intra ou intercompany conforme centro e empresa | Número/item, status, versão e mensagens |
| Necessidade para compra | Ausência de saldo/cobertura no GL28 ou regra de aquisição definida para a planta | Pedido de compra ou solicitação de compra, conforme governança e alçadas | Número/item, status de aprovação, versão e mensagens |

## 14.2 Interface SAP / CD ↔ AWARE

O AWARE atua como camada de logística de atendimento do CD, recebendo informações dos documentos gerados no SAP para suportar a preparação, o acompanhamento e a confirmação das coletas, entregas e transferências destinadas às obras.
A integração deve manter a correlação entre pedido/STO, entrega, centro GL28, obra de destino, material, quantidade e status logístico.

**Direção SAP/CD → AWARE:** disponibilizar número e item do pedido ou STO, entrega, centro e depósito de origem, obra/centro de destino, material, descrição, quantidade, unidade de medida, lote quando aplicável, datas planejadas, prioridade, transportador e referências fiscais ou logísticas necessárias ao atendimento.

**Direção AWARE → SAP/CD:** retornar aceite do documento, agendamento, início e conclusão de coleta, expedição, entrega na obra, ocorrência, recusa, entrega parcial, comprovante de entrega e confirmação de transferência, com data/hora, identificador externo e motivo de exceção.

**Controles obrigatórios:** chave única de correlação por documento e item; idempotência; confirmação de recebimento; versionamento de alterações; bloqueio de duplicidade; tratamento de cancelamento e estorno; fila de reprocessamento; monitoramento por status; trilha de auditoria; reconciliação diária entre entregas SAP e atendimentos AWARE; e SLA para mensagens com erro.

### 14.2.1 Arquitetura e padrão de integração do AWARE

A integração deve privilegiar serviços A2X síncronos do SAP S/4HANA, publicados e governados pelo SAP Gateway ou por uma camada de middleware.
Para consulta e manutenção de entregas de saída, o serviço standard **API_OUTBOUND_DELIVERY_SRV_0002** suporta leitura, criação, alteração e exclusão; a criação pode referenciar pedido de venda, STO, acordo de remessas ou pedido de devolução.
O serviço expõe cabeçalho, itens, fluxo de documentos, parceiros, endereços, textos, unidades de manuseio e números de série.[SAP Help Portal — Outbound Delivery (A2X)](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/4bec9116ac56435ca1332e4a75998d51.html?locale=en-US)[^1][^2][^3][^4][^5][^6][^7][^8][^9][^10][^11][^12][^13][^14][^15][^16][^17][^18][^19][^20][^21][^22][^23][^24][^25]

O fluxo recomendado é: (1) SAP cria ou disponibiliza a entrega vinculada ao STO; (2) middleware consulta a entrega e transforma o conteúdo para o contrato canônico do AWARE; (3) AWARE confirma aceite e evolução logística; (4) somente eventos autorizados disparam atualização no S/4HANA. A criação de entrega via API deve usar referência ao documento precedente; a documentação standard informa que não é suportada criação de entrega sem documento de referência e que, havendo split de entrega, a lista completa deve ser obtida nas mensagens de resposta.[SAP Help Portal — Create Outbound Delivery](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/ab6845012ee148ba9c2694648c2a0685.html?locale=en-US)[^26][^27][^28][^29][^30][^31][^32][^33][^34][^35][^36][^37][^38][^39][^40][^41][^42][^43][^44][^45][^46][^47][^48][^49][^50]

### 14.2.2 Operações AWARE e mapeamento mínimo

| Evento | Operação standard sugerida | Dados principais | Regra |
|---|---|---|---|
| Consultar entrega/STO | GET em Outbound Delivery, com expansão de itens | DeliveryDocument, item, referência STO, centro, depósito, material, lote, quantidade, unidade, datas, parceiro e destino | Preferir consulta por chave; para cargas incrementais, filtrar e paginar |
| Criar entrega | POST em A_OutbDeliveryHeader com documento precedente | ReferenceSDDocument, item de referência, ShippingPoint e quantidade | Somente se o ownership da criação for atribuído à integração |
| Atualizar atributos permitidos | PATCH com controle de concorrência | Datas, textos ou campos liberados pela API/release | Não assumir que todo campo de leitura aceita escrita |
| Confirmar mercadoria | POST em API_MATERIAL_DOCUMENT_SRV | GoodsMovementCode, datas, referência, material, centro, depósito, lote, quantidade e documento precedente | Usar somente para o movimento aprovado no desenho e nunca para mera confirmação logística |

Para leitura de uma entrega, a API permite GET por número e expansão dos itens.
Consultas em massa podem usar filtros, limites e ordenação, respeitando as entidades acessíveis diretamente e as navegações disponibilizadas.[SAP Help Portal — Retrieve Outbound Delivery](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/364944fb5b1246c7b4de26401b5f1f82.html)[SAP Help Portal — Query Outbound Deliveries](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/d989130cf30b4184a978d8ca7c8a84b1.html)[^51][^52][^53][^54][^55][^56][^57][^58][^59][^60][^61][^62][^63][^64][^65][^66][^67][^68][^69][^70][^71][^72][^73][^74][^75]

## 14.3 Interface SAP S/4HANA ↔ SIGA — WMS descentralizado

**Validação documental:** as referências SAP desta seção foram confirmadas no SAP Help Portal.
Não foi localizada documentação pública oficial verificável do SIGA específico deste projeto que comprove endpoints, autenticação, payloads ou capacidades de integração.
Portanto, o papel do SIGA como WMS descentralizado e o contrato de interface descritos abaixo são requisitos de arquitetura do projeto e devem ser confirmados formalmente com o fornecedor/owner do SIGA antes do build.

O SIGA será o **WMS descentralizado** do CD GL28. Ele será o sistema de execução logística e o proprietário das posições físicas: estrutura de armazém, endereços, posições, ocupação, tarefas, filas, recursos, separação, reabastecimento interno, staging, carregamento e inventário físico por posição.
O SAP S/4HANA não operará posições de armazém; permanecerá como sistema de registro dos documentos de compras, STO, entrega, estoque em nível MM e documentos de material.

**SAP → SIGA:** enviar recebimentos esperados, entregas, STOs e ordens de execução liberadas, com centro GL28, depósito MM, material, lote quando aplicável, quantidade, unidade, documento precedente, origem/destino, datas e restrições.
O SIGA converte o documento em tarefas do WMS e define posição de recebimento, armazenagem, movimentação interna, picking, staging e doca, sem criar lançamento contábil no SAP.

**SIGA → SAP:** retornar confirmações de recebimento físico, armazenagem, separação, staging, carregamento, expedição, inventário e divergências conforme o contrato a ser aprovado com o fornecedor/owner do SIGA. Eventos que alterem o saldo MM — entrada, saída, transferência entre depósitos MM, ajuste de inventário, estorno e demais movimentos autorizados — solicitam ao SAP a contabilização pela API standard de documentos de material.
A documentação oficial confirma que **API_MATERIAL_DOCUMENT_SRV** permite consultar, criar e cancelar documentos de material no cabeçalho ou item.[SAP Help Portal — Material Documents: Read, Create](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/d4c919581bc30a02e10000000a44147b.html) O SAP devolve número, exercício e resultado; o SIGA somente encerra definitivamente o evento após confirmação positiva.

**Regra de consistência:** movimentações entre posições dentro do mesmo depósito MM são controladas pelo SIGA e não geram, por si só, documento material.
Alteração de quantidade, lote, tipo de estoque, centro ou depósito MM exige contabilização no SAP. Para criação, a documentação oficial exige cabeçalho e itens na mesma requisição e define códigos lógicos para recebimento, saída, transferência, outras entradas e estorno.[SAP Help Portal — Create Material Documents](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/8bb0d08295044ee3af444b4f2a6e4457.html) A requisição do projeto deve incluir a referência do evento WMS e os campos suportados pela release; em falha, o evento permanece pendente no SIGA até reprocessamento ou reversão controlada.

### 14.3.1 Matriz de ownership de status

| Objeto/status | Proprietário | Regra de integração |
|---|---|---|
| STO, entrega e documento material | SAP S/4HANA | SIGA mantém referência e versão; não altera o documento de origem |
| Posição, endereço, ocupação e tarefa WMS | SIGA | Não gera movimento MM enquanto permanecer no mesmo depósito e tipo de estoque |
| Recebimento, picking, staging e carregamento | SIGA | Confirma execução; quando houver impacto em saldo, solicita contabilização ao SAP |
| Quantidade, lote, centro, depósito MM e tipo de estoque | SAP S/4HANA | Alteração somente após documento material confirmado |
| Agendamento, coleta e entrega na obra | AWARE | SIGA e SAP recebem marcos e exceções necessárias |
| Reconciliação de saldo | SAP + SIGA | Comparar saldo MM por centro/depósito/material/lote com saldo operacional agregado do WMS |

### 14.3.2 Matriz de responsabilidades do WMS descentralizado

| Processo/objeto | SIGA — WMS | SAP S/4HANA | AWARE | Middleware/TI | CD GL28 |
|---|---|---|---|---|---|
| Estrutura física | **A/R:** endereços, posições, zonas, docas, capacidade e ocupação | **I:** mantém centro e depósito MM, sem posições | I | **C:** integra chaves organizacionais | **C:** aprova desenho físico |
| Recebimento esperado | **R:** recebe aviso, cria atividade e agenda doca | **A:** mantém PO/STO/entrega e quantidade esperada | I, quando houver transporte inbound | **R:** transforma, entrega e monitora mensagem | **C:** define janela e prioridade |
| Conferência física | **A/R:** registra quantidade, lote, avaria, sobra e falta | I até solicitação de contabilização | I | I | **R:** executa conferência e trata divergência |
| Entrada de mercadoria | **R:** solicita movimento e aguarda confirmação | **A/R:** valida e cria documento material | I | **R:** orquestra API, idempotência e retorno | **C:** aprova exceções |
| Armazenagem e putaway | **A/R:** determina posição, cria e confirma tarefa | I; sem documento MM dentro do mesmo depósito/tipo de estoque | I | I | **R:** executa tarefa |
| Movimentação interna | **A/R:** transfere entre posições e mantém rastreabilidade | I, salvo mudança de depósito MM, lote, quantidade ou tipo de estoque | I | I | **R:** executa movimentação |
| Reabastecimento interno | **A/R:** calcula necessidade da área de picking e cria tarefa | I | I | I | **R:** executa tarefa |
| Liberação outbound | **R:** recebe entrega liberada e cria onda/tarefas | **A:** mantém STO, entrega, bloqueios e quantidade | **C:** informa janela de coleta | **R:** distribui evento e controla versão | **C:** prioriza execução |
| Picking e lote | **A/R:** determina posição, confirma lote e quantidade separada | **A:** mantém lote e saldo MM; aceita confirmação autorizada | I | **R:** valida contrato e retorno | **R:** realiza separação |
| Staging e carregamento | **A/R:** consolida por rota/doca e confirma carregamento | I até PGI/movimento | **C:** fornece veículo, rota e coleta | I | **R:** executa e libera carga |
| Saída/PGI | **R:** solicita contabilização após confirmação física | **A/R:** valida, contabiliza e retorna documento | I | **R:** chama API, registra correlação e resposta | **C:** autoriza exceção |
| Transporte e entrega | I; encerra expedição após marco definido | I; mantém referências logísticas necessárias | **A/R:** agenda, rastreia, registra ocorrência e POD | **R:** distribui eventos | I |
| Inventário por posição | **A/R:** cria contagem, bloqueia posição e apura diferença física | **A/R:** contabiliza ajuste MM aprovado | I | **R:** transmite diferença e retorno | **R:** conta e aprova conforme alçada |
| Saldo e reconciliação | **R:** fornece saldo operacional agregado e detalhe por posição | **A:** mantém saldo oficial MM | I | **R:** executa comparação e alerta | **C:** analisa divergências |
| Erros e reprocessamento | **R:** mantém evento pendente, sem confirmação definitiva | **C:** fornece mensagem funcional e status do documento | **C:** informa falhas de transporte | **A/R:** monitora, aplica retry e fila de erro | **C:** decide correção operacional |

**Reconciliação obrigatória:** o saldo total do SIGA por centro, depósito MM, material, lote e tipo de estoque deve coincidir com o saldo do SAP. Diferenças bloqueiam novos movimentos para a chave afetada até análise.
A posição física detalhada existe apenas no SIGA; o SAP recebe o saldo agregado e os documentos de material.

**Referências oficiais validadas:** Outbound Delivery A2X — **API_OUTBOUND_DELIVERY_SRV_0002**, com leitura, criação, atualização e exclusão e criação com referência a pedido de venda, STO, acordo de remessas ou devolução de compras;[SAP Help Portal — Outbound Delivery (A2X)](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/4bec9116ac56435ca1332e4a75998d51.html?locale=en-US) Material Document — **API_MATERIAL_DOCUMENT_SRV**, com leitura, criação e cancelamento;[SAP Help Portal — Operations for Material Document API](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/1aef4e402acd4c8b8ec2ea2bfda7715b.html) e Purchase Order OData V4 — **API_PURCHASEORDER_2**, sujeita às restrições de tipo e categoria documentadas.
Não há, neste documento, referência a uma API pública oficial do SIGA.

## 14.4 APIs standard, segurança e operação

**Pedidos e STO:** a API OData V4 **API_PURCHASEORDER_2** está documentada para SAP S/4HANA 2023 e posteriores e permite criar, ler, atualizar e excluir pedidos dentro do escopo suportado.[SAP Help Portal — OData V4 API: Purchase Order](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f296651f454c4284ade361292c633d69/dbf882e32bac456eb506bc415f0d2df1.html) A documentação detalhada informa suporte aos tipos NB, NB2 e cópias customizadas correspondentes, além de categorias de item específicas.[SAP Help Portal — Purchase Order (OData V4)](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/c89eec80ec2043d980cb7b8c89e0a00a.html) Como o STO pode usar configuração e tipos de documento distintos, o uso desta API para STO deve permanecer condicionado à validação da release, do tipo de documento e da categoria de item no ambiente do projeto.

**Concorrência e idempotência:** usar chave externa única por sistema, documento, item e evento; armazenar o identificador SAP retornado; rejeitar repetição com mesmo conteúdo; versionar alterações; aplicar controle de concorrência conforme os recursos expostos pelo serviço e impedir que retry técnico gere nova entrega ou novo documento material.
Campos aceitos para leitura e escrita devem ser confirmados na metadata e na documentação oficial da API correspondente à release instalada.

**Segurança e operação:** exigir TLS, usuário técnico ou autenticação configurada no communication arrangement, autorizações mínimas por serviço, segregação entre leitura e escrita, mascaramento de dados sensíveis, rotação de credenciais e correlação ponta a ponta.
Registrar request ID, sistema emissor, API, operação, chave do negócio, horário, código HTTP, mensagem SAP e tentativa.
O monitoramento deve distinguir erro funcional, autorização, indisponibilidade, timeout, conflito de concorrência e payload inválido.
A documentação da API de materiais prevê destinatário e monitoramento técnico por Message Dashboard/Technical Message Monitoring, que devem ser incorporados ao runbook.[SAP Help Portal — monitoramento da API de documentos de material](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/d4c919581bc30a02e10000000a44147b.html)[^76][^77][^78][^79][^80][^81][^82][^83][^84][^85][^86][^87][^88][^89][^90][^91][^92][^93][^94][^95][^96][^97][^98][^99][^100]

**Pontos de validação antes do build:** confirmar edição e release do S/4HANA; ativação e versão exata dos serviços; comunicação direta ou via middleware; ownership de criação da entrega; momento do PGI; movimentos de estoque autorizados; tratamento de EWM, se existente; campos customizados e sua extensibilidade; lote e split; anexos e comprovantes; volume e paginação; janela de retry; retenção de logs; e estratégia de reconciliação.
A criação de outbound delivery deve seguir o escopo e as referências de documento suportadas oficialmente pela API Outbound Delivery (A2X), com validação na release instalada.[SAP Help Portal — Outbound Delivery (A2X)](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/4bec9116ac56435ca1332e4a75998d51.html?locale=en-US)

## 14.5 Arquitetura técnica a definir

- IDoc vs API vs arquivo vs middleware.

- Formato e versão do payload.

- Mapeamento campo a campo.

- Chaves de correlação.

- Tratamento de erro e reprocessamento.

- Monitoramento e SLA.

- Segurança/autenticação.

- Controle de duplicidade.

- Auditoria e retenção de logs.

## 14.6 Enhancements

A BPD original determina verificar a necessidade de BAdIs específicas quando funções/APIs standard forem chamadas, citando como exemplo a nota fiscal writer.
Essa análise deve ocorrer por interface/processo e ser registrada em catálogo de gaps.

## 14.7 GAPs — desenvolvimentos, integrações e controles do hub GL28

Este catálogo registra necessidades de desenvolvimento e adequação para os cenários do hub GL28; não representa funcionalidades já implementadas ou lacunas standard comprovadas.
Cada GAP deverá passar por análise de aderência, especificação funcional e técnica, aprovação e SIT/UAT. A retirada de travas na MIRO e no pedido de compras deve ser seletiva, vinculada ao cenário aprovado e documentada por mensagem/regra, sem eliminar indiscriminadamente controles fiscais, contábeis, de autorização ou de duplicidade.
Pontos técnicos de extensão, APIs, campos e mensagens dependem de levantamento no ambiente.

### 14.7.1 Integrações entre os sistemas

| GAP / sistema | Desenvolvimento e escopo | Funções responsáveis | Critério de aceite |
|---|---|---|---|
| GAP-INT-01 — INTEGRAÇÃO ECOPAN ↔ SAP | Reutilizar e duplicar logicamente a integração existente em dois fluxos: geração automática de transferência/STO e geração de compra conforme regra aprovada. Mapear necessidade, versão, planta, material, quantidade, unidade e documento retornado; segregar monitoramento. | Suprimentos, owner ECOPAN, SAP MM e Integrações | Necessidade aprovada gera o documento correto; reenvio não duplica; alteração e cancelamento mantêm correlação e retorno. |
| GAP-INT-02 — INTEGRAÇÃO APASSOS ↔ SAP | Integrar documentos e eventos de importação, pedido ZIMP/item, moeda, DI/DUIMP e referências necessárias à identificação do lote e à entrada fiscal. | Comex, Fiscal, SAP MM/FI e owner APASSOS | Pedido, documentos e eventos permanecem correlacionados; erro e reprocessamento não duplicam registros. |
| GAP-INT-03 — INTEGRAÇÃO SAP ↔ SIGA | Adequar recebimentos esperados, entregas e confirmações para transportar lote/CHARG, origem e características aprovadas, por item/subitem. Aplicar as mesmas regras de entrada e saída nos canais integrados e na contingência manual. | CD GL28, owner SIGA, SAP MM/SD e Integrações | Criação/entrada e saída preservam lote e características; confirmação física não duplica contabilização; falhas ficam pendentes e rastreáveis. |
| GAP-INT-04 — INTEGRAÇÃO SAP/SIGA ↔ AWARE | Propagar referências de entrega/STO, lote quando aplicável, avisos de produto perigoso e eventos logísticos, sem tratar mero status de transporte como movimento de estoque. | Logística, owner AWARE e Integrações | Coleta, entrega, ocorrência e POD mantêm correlação; aviso chega ao responsável operacional. |
| GAP-INT-05 — SAP ↔ demais satélites / middleware | Adequar contratos que hoje utilizam material + centro para incluir referência ao lote e características quando requeridas, sem alterar a chave corporativa de custo. Definir versionamento, auditoria, reconciliação e fila de erro. | Arquitetura, owners dos satélites e Integrações | Consumidores afetados recebem dados compatíveis; reconciliação identifica perdas de lote/origem e eventos duplicados. |

### 14.7.2 Pedido de compras ZIMP, MIRO e entrada fiscal

| GAP / ponto de atuação | Regra e desenvolvimento requerido | Funções responsáveis | Aceite / pendência |
|---|---|---|---|
| GAP-PC-01 — ZIMP / criação e alteração do pedido | Atrelar a moeda do pedido ZIMP à moeda cadastrada para o fornecedor no contexto de compras aplicável e impedir BRL. Aplicar validação também à criação por integração. Se a moeda do fornecedor estiver ausente ou for BRL, rejeitar o ZIMP e encaminhar correção cadastral, sem substituir a moeda silenciosamente. | Suprimentos, MDM/BP e SAP MM | ZIMP em BRL ou em moeda divergente é rejeitado; moeda válida é derivada do fornecedor. Confirmar campo de origem da moeda. |
| GAP-PC-02 — ZIMP / atualização do mestre | Ao criar com sucesso o pedido ZIMP, atualizar automaticamente MATORG do mestre do material para 2, conforme requisito informado para importado. Validar tecnicamente campo, nível organizacional e correspondência fiscal do valor antes do build; registrar valor anterior, pedido/item e resultado da atualização. | MDM, Fiscal, SAP MM e Desenvolvimento | Criação válida atualiza e audita; tentativa rejeitada não altera o mestre. Avaliar impacto em materiais com estoque nacional e importado; não reclassificar lotes históricos a partir do mestre. |
| GAP-PC-03 — Pedido / retirada seletiva de travas | Inventariar mensagens, validações customizadas e bloqueios que impedem os fluxos aprovados de importação, transferência e compra intercompany. Especificar quais serão retirados, ajustados ou convertidos em aviso, por tipo de documento e canal, mantendo as regras de moeda ZIMP e alçadas aplicáveis. | Suprimentos, SAP MM, Fiscal e Desenvolvimento | Lista de travas e exceções aprovada; fluxo autorizado funciona e cenário não autorizado continua protegido. Mensagens atuais ainda a levantar. |
| GAP-MIRO-01 — MIRO / retirada seletiva de travas | Levantar restrições atuais que inviabilizam a sequência aprovada de entrada fiscal, fatura e custos complementares. Remover ou adequar apenas as travas identificadas e aprovadas, incluindo equivalência nos canais integrados; preservar controles necessários de duplicidade, autorização e consistência contábil/fiscal. | Contas a pagar, Comex, Fiscal, SAP MM/FI e Desenvolvimento | Cenários permitidos contabilizam sem a trava indevida; cenários fora do escopo permanecem bloqueados. Não assumir liberação geral da MIRO. |
| GAP-FIS-01 — Flag de entrada fiscal antes da fatura | Prever indicador que identifique a entrada fiscal anterior à entrada da fatura, com documento de referência e rastreabilidade da sequência. Definir objeto/campo, responsável pela marcação, evento de atualização e efeito na MIRO e nas integrações. | Fiscal, Comex, SAP MM/FI e Integrações | Entrada fiscal fica identificada e vinculada à fatura posterior sem duplicidade. Confirmar se o flag apenas informa ou impõe pré-requisito de contabilização. |
| GAP-MIRO-02 — Débito posterior / fechamento | Implementar fechamento por recebimento SAP confirmado e validação antes da contabilização, conforme 8.4 e 15.5.9. Na MIRO, canais integrados e demais canais abrangidos, rejeitar débitos incrementais dirigidos ao material após a MIGO; permitir apropriação em conta de custo do CD com centro de custo válido. Separar compensação de custos já provisionados. Cobrir alteração retroativa de condições, lançamento direto e reenvio; não substituir erro de contabilização por bloqueio de pagamento. Correlacionar pedido/item, documento material/exercício/item, lote e evento; recebimento parcial ou referência ambígua requer segregação ou tratamento de exceção. | Comex, Contas a pagar, Fiscal, Controladoria e SAP MM/FI/CO | AC-DP-01: tentativa incremental de capitalização após recebimento confirmado é rejeitada antes de gerar documento/alterar valor ou preço do material. AC-DP-02: cobrança válida em conta/centro de custo do CD contabiliza uma vez. AC-DP-03: fatura original e compensação de provisão não são indevidamente bloqueadas. AC-DP-04: interface, retrodatação, concorrência, recebimento parcial, estorno e retry não contornam a regra; caso ambíguo fica pendente. Evidências: mensagem, partidas simuladas/efetivas, trilha de recebimento e comparação de estoque/preço isolando outros movimentos. |
| GAP-FICO-01 — Apropriação de débitos posteriores | Configurar contas por natureza, derivação/obrigatoriedade do centro de custo do CD, tributos validados e canal MIRO ou FI homologado. Separar parcela provisionada de incremental; simular e validar partidas conforme 8.4.1. Não inventar códigos; impedir contabilização enquanto conta/objeto obrigatório estiver indefinido. | Contabilidade, Fiscal, Contas a pagar, SAP FI/MM e Integrações | AC-DP-05: despesa no CD + tributos recuperáveis validados = obrigação do fornecedor; débito = crédito, sem efeito incremental no material. Cadastros inválidos impedem postagem. Provisões são compensadas sem dupla despesa; partidas e referências auditáveis. |
| GAP-FICO-02 — Rateio e reconciliação | Definir método, ciclo/segmentos, contas, emissor CD, receptores, base, periodicidade e autorização. Selecionar somente custos elegíveis não rateados; executar teste antes da execução real. Prever residual justificado, estorno e reexecução controlada; receptores não podem reintroduzir capitalização do material pelo rateio. | Controladoria, Contabilidade e SAP CO/FI | AC-DP-06: créditos do emissor = débitos dos receptores; custo elegível = alocado + residual aprovado. Sem nova obrigação ou custo consolidado adicional. AC-DP-07: duplicidade de execução impedida; estorno/reexecução reconcilia valores e mantém origem, período e documentos. |

### 14.7.3 Lote e características na criação, entrada e saída

| GAP / etapa | Desenvolvimento e controle | Funções / sistemas | Critério de aceite |
|---|---|---|---|
| GAP-LOT-01 — Criação/entrada na MIGO | Na entrada vinculada ao pedido ZIMP, criar ou atribuir lote por recebimento e preencher ZORIGEM_FISCAL = IMPORTADO na MIGO. Vincular pedido/item e referências documentais aprovadas. A alteração deve ocorrer no processo de entrada, não ser adiada para a MIRO. | CD GL28, SAP MM, Fiscal e Desenvolvimento; SAP / INTEGRAÇÃO SIGA → SAP | Entrada ZIMP não se conclui com lote sem identificação ou origem incompatível; entrada nacional mantém sua própria origem, mesmo se o mestre tiver sido atualizado por outro ZIMP. |
| GAP-LOT-02 — Características e identificação | Definir obrigatoriedade, domínio e origem de cada característica: origem, pedido/item, DI/DUIMP, FCI quando aplicável, fornecedor e data de recebimento. Adequar identificação operacional/etiqueta e consulta no SIGA para distinguir material de lote sem duplicar código de material. | MDM, Fiscal, CD e owner SIGA; SAP / SISTEMA SATÉLITE SIGA | Lote pode ser identificado e consultado com suas características; dados ausentes ou incompatíveis seguem tratamento de exceção aprovado. |
| GAP-LOT-03 — Saída, picking e PGI | Determinar e validar lote na saída conforme estratégia aprovada; transportar CHARG e características necessárias do picking à entrega/PGI e ao faturamento. Em múltiplos lotes, preservar itens/subitens e impedir perda ou substituição indevida da origem. | CD, SAP MM/SD, Fiscal e Integrações; SAP ↔ SIGA | Quantidade e lote expedidos correspondem ao confirmado; documento fiscal recebe a origem correta para cada lote/subitem. |
| GAP-LOT-04 — Transferência, estorno e movimentação interna | Preservar rastreabilidade nas transferências, devoluções, estornos e ajustes. No destino sem gestão de lote, manter referência documental/interface. Movimento apenas entre posições no mesmo depósito MM permanece no SIGA; não reclassificar lote histórico com base no MATORG atual. | CD, plantas receptoras, SAP MM e owner SIGA | Origem e documentos podem ser rastreados após movimentação ou estorno; saldo SAP × SIGA permanece conciliado. |
| GAP-SEG-01 — Warning de produtos perigosos | Prever aviso explícito para material identificado como produto perigoso nos pontos de pedido, recebimento e expedição afetados, propagando a informação aos satélites pertinentes. Definir fonte cadastral, mensagem, destinatário e registro do aviso; não substituir controles de segurança existentes. | Segurança operacional, MDM, Suprimentos, CD, SAP e owners SIGA/AWARE | Material sinalizado gera warning visível e rastreável no canal manual ou integrado; material não sinalizado não gera falso aviso. |

### 14.7.4 Especificação, dependências e homologação

Para cada GAP, registrar requisito e cenário relacionado (seções 5, 7, 8, 10, 11 e 15.5), comportamento atual comprovado, desenho alvo, configuração versus desenvolvimento, objeto técnico validado, campos/payload, mensagens, funções aprovadoras, dependências, estimativa, status e evidências de teste.
A homologação deve cobrir moeda ZIMP, atualização MATORG, classificação do lote na MIGO, entrada fiscal anterior à fatura, retirada seletiva de travas, warning, saída com lote único/múltiplo, recebimento parcial, estorno, concorrência e reprocessamento sem duplicidade.
A regra de débito posterior está definida: após a MIGO, não incorporar ao material; apropriar ao custo do CD em centro de custo a definir e posteriormente ratear.
Os lançamentos funcionais estão definidos em 8.4.1, os bloqueios em 8.4.2 e o fluxo em 15.5.9; homologar AC-DP-01 a AC-DP-07 conforme 14.7.5. Permanecem pendentes códigos de contas e centro de custo, método/base/receptores/periodicidade do rateio, validação Contábil/Fiscal e o efeito do flag fiscal.
Prioridades e estimativas serão definidas pela governança do projeto; os responsáveis indicados são funções propostas, não atribuições individuais confirmadas.

### 14.7.5 Homologação dos débitos posteriores — evidências obrigatórias

Homologar AC-DP-01 a AC-DP-07 dos GAPs MIRO-02, FICO-01 e FICO-02 nos canais habilitados.
Anexar documento material e instante de confirmação, cobrança de origem, simulação FI, documento contabilizado ou erro impeditivo, saldo/preço do material antes/depois isolando outros eventos, centro de custo, documento de rateio, parcelas receptoras e residual.
Testar cobrança apenas incremental e cobrança mista com provisão, ausência de centro de custo, recebimento parcial, referência ambígua, tentativa retrodatada, entrada simultânea à MIGO, falha/timeout com retry e estorno após rateio.
Aprovação Contábil/Fiscal, cadastros válidos e demonstração de ausência de dupla apropriação são pré-requisitos de produção, não evidência de implementação já concluída.

# 15. Integração FI / CO / PS

## 15.1 FI

Os eventos principais são MIGO, MIRO, VL02N/PGI e VF01. O desenho deve permitir rastrear o documento logístico até o documento contábil.

## 15.2 CO

Definir centro de lucro do GL28 e objetos de custo necessários.
Validar determinação automática e impactos em transfer price/intercompany.
Os débitos posteriores ao lançamento da MIGO devem ser apropriados ao custo do CD em centro de custo a ser definido, sem incorporação ao material, e posteriormente rateados.
Definir contas, destinatários, critérios, periodicidade e controles de reconciliação do rateio.

## 15.3 PS/PEP

Para SPEs, validar integração com PROJ, PRPS e AUFK, conforme realidade dos projetos. A demanda de materiais pode estar associada a WBS/PEP; o código único de material deve permanecer compatível com essa estrutura.

## 15.4 Reconciliação

| **Reconciliação** | **Controle** |
|---|---|
| Estoque MM x FI | Saldo de estoque e contas BSX |
| GR/IR | Recebimentos x invoices |
| Delivery x Billing | Quantidade/valor |
| Billing x FI | Receita/impostos |
| STO x MIRO | Transferência x invoice intercompany |
| Lote x estoque | Quantidade por CHARG e origem |

# 15.5 Cenários operacionais — passo a passo

## 15.5.1 Necessidade ECOPAN com atendimento por transferência

| Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
|---|---|---|---|---|
| 1\. Registrar e aprovar necessidade | Planejamento da obra/SPE e aprovador | **SISTEMA SATÉLITE — ECOPAN** | N/A — funcionalidade ECOPAN | Necessidade versionada e aprovada |
| 2\. Enviar necessidade ao SAP | Integrações/TI | **INTEGRAÇÃO ECOPAN → SAP** | API/serviço a confirmar | Chave externa, idempotência e log |
| 3\. Validar material, centro, saldo e relação de abastecimento | Suprimentos / SAP MM | SAP S/4HANA | Fiori de estoque; MMBE como referência | Cenário de transferência confirmado |
| 4\. Criar STO automaticamente | Integração / SAP MM | **INTEGRAÇÃO → SAP** | API_PURCHASEORDER_2 ou objeto aprovado; ME21N para contingência | STO criado sem duplicidade |
| 5\. Retornar número e status | Integrações/TI | **INTEGRAÇÃO SAP → ECOPAN** | Serviço de retorno | Correlação necessidade–STO |

## 15.5.2 Necessidade ECOPAN com atendimento por compra

| Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
|---|---|---|---|---|
| 1\. Registrar e aprovar necessidade | Planejamento da obra/SPE e aprovador | **SISTEMA SATÉLITE — ECOPAN** | N/A — funcionalidade ECOPAN | Necessidade aprovada |
| 2\. Enviar e validar a necessidade | Integrações/TI e Suprimentos | **INTEGRAÇÃO ECOPAN → SAP** | API/serviço a confirmar | Dados mestres e alçada validados |
| 3\. Confirmar ausência de cobertura no GL28 | Suprimentos / Planejamento | SAP S/4HANA | Fiori de estoque; MMBE como referência | Cenário de compra confirmado |
| 4\. Criar solicitação ou pedido de compra | Integração / Comprador | **INTEGRAÇÃO → SAP** / SAP S/4HANA | App de PR/PO; ME51N/ME21N para referência/contingência | Documento criado conforme alçada |
| 5\. Retornar documento e status | Integrações/TI | **INTEGRAÇÃO SAP → ECOPAN** | Serviço de retorno | Correlação e monitoramento |

## 15.5.3 Importação e nacionalização para o GL28

| Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
|---|---|---|---|---|
| 1\. Negociar e criar pedido internacional | Comprador / Comex | SAP S/4HANA | ME21N ou app Fiori equivalente | PO internacional aprovado |
| 2\. Registrar booking, embarque e documentos | Comex / Agente de carga | **SISTEMA SATÉLITE — APASSOS** | N/A — eventos e documentos APASSOS | BL/AWB, packing list e invoice correlacionados |
| 3\. Integrar eventos e documentos ao SAP | Integrações/TI | **INTEGRAÇÃO APASSOS ↔ SAP** | API/IDoc/middleware a confirmar | Status e documentos sincronizados |
| 4\. Executar desembaraço e nacionalização | Comex / Fiscal | **SISTEMA SATÉLITE — APASSOS** + SAP | Processo aduaneiro; lançamentos FI/MM definidos | DI/DUIMP e tributos validados |
| 5\. Registrar custos e fatura | Comex / Contas a pagar | SAP S/4HANA | MIRO e apps FI aplicáveis | Landed cost e GR/IR conciliados; débitos posteriores à MIGO excluídos do custo do material e destinados ao centro de custo do CD para posterior rateio |
| 6\. Liberar recebimento no GL28 | Comex / CD GL28 | **INTEGRAÇÃO SAP → SIGA** | Entrega/aviso de recebimento via API | Recebimento esperado no WMS |

Tratamento posterior ao recebimento: seguir o fluxo 15.5.9 e o modelo 8.4.1. Comex/Contas a pagar identifica a cobrança e separa parcela já provisionada de incremental; FI apropria o incremento ao centro de custo do CD sem atualizar custo do material; Controladoria realiza e reconcilia o rateio aprovado.
Canal de lançamento e mecanismo de rateio dependem de homologação FI/CO. As integrações preservam referências, fechamento do recebimento e idempotência, aplicando os mesmos bloqueios.

## 15.5.4 Compra nacional e recebimento no GL28

| Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
|---|---|---|---|---|
| 1\. Criar e aprovar pedido nacional | Comprador / Aprovador | SAP S/4HANA | ME21N ou app Fiori equivalente | PO liberado |
| 2\. Enviar recebimento esperado ao WMS | Integrações/TI | **INTEGRAÇÃO SAP → SIGA** | API/serviço de inbound | Aviso recebido sem duplicidade |
| 3\. Agendar e conferir fisicamente | Operação do CD GL28 | **SISTEMA SATÉLITE — SIGA** | N/A — tarefa WMS | Quantidade, lote e divergências registrados |
| 4\. Solicitar contabilização da entrada | SIGA / Integrações | **INTEGRAÇÃO SIGA → SAP** | API_MATERIAL_DOCUMENT_SRV; MIGO/101 para contingência | Documento material confirmado |
| 5\. Armazenar e confirmar posição | Operação do CD GL28 | **SISTEMA SATÉLITE — SIGA** | N/A — putaway WMS | Posição física atualizada |
| 6\. Verificar fatura | Contas a pagar | SAP S/4HANA | MIRO | GR/IR e fornecedor conciliados |

## 15.5.5 Transferência GL28 → planta, intra ou intercompany

| Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
|---|---|---|---|---|
| 1\. Liberar STO e criar entrega | Suprimentos / Expedição | SAP S/4HANA | VL10B, VL02N ou apps Fiori | Entrega vinculada ao STO |
| 2\. Enviar ordem de execução ao WMS | Integrações/TI | **INTEGRAÇÃO SAP → SIGA** | API_OUTBOUND_DELIVERY_SRV_0002 / contrato aprovado | Versão e itens recebidos pelo SIGA |
| 3\. Separar, confirmar lote e realizar staging | Operação do CD GL28 | **SISTEMA SATÉLITE — SIGA** | N/A — tarefas WMS | Carga pronta e divergências tratadas |
| 4\. Programar transporte | Logística de transportes | **SISTEMA SATÉLITE — AWARE** | N/A — agendamento e coleta | Veículo, rota e janela confirmados |
| 5\. Confirmar saída física e contabilizar PGI | CD GL28 / Integrações | **INTEGRAÇÃO SIGA → SAP** | API de documento material ou VL02N, conforme desenho | Saída contabilizada uma única vez |
| 6\. Receber no destino | Almoxarifado da planta | SAP S/4HANA | MIGO ou app Fiori de recebimento | Estoque em trânsito conciliado |

## 15.5.6 Compra e venda intercompany

| Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
|---|---|---|---|---|
| 1\. Criar documento de compra/STO intercompany | Suprimentos da empresa receptora | SAP S/4HANA | ME21N ou app Fiori equivalente | Fornecedor, centros e empresa validados |
| 2\. Criar entrega e executar expedição | Expedição GL28 | SAP + **SISTEMA SATÉLITE — SIGA** | VL10B/VL02N e tarefas WMS | Entrega, picking e lote confirmados |
| 3\. Contabilizar PGI | CD GL28 / Integrações | **INTEGRAÇÃO SIGA → SAP** | API de documento material ou VL02N | Estoque e documento FI atualizados |
| 4\. Gerar faturamento intercompany | Faturamento / Fiscal | SAP S/4HANA | VF01 ou app Fiori de billing | Pricing, impostos e cliente determinados |
| 5\. Receber mercadoria no destino | Almoxarifado da planta | SAP S/4HANA | MIGO ou app Fiori equivalente | Entrada e estoque em trânsito conciliados |
| 6\. Registrar invoice no receptor | Contas a pagar intercompany | SAP S/4HANA | MIRO | PO, billing, MIRO e FI reconciliados |

## 15.5.7 Transporte, entrega e confirmação na planta

| Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
|---|---|---|---|---|
| 1\. Receber entrega e dados de transporte | Integrações/TI | **INTEGRAÇÃO SAP/CD → AWARE** | Serviço de entrega/transportes | Documento aceito e correlacionado |
| 2\. Agendar coleta e atribuir transportador | Logística de transportes | **SISTEMA SATÉLITE — AWARE** | N/A — funcionalidade AWARE | Janela e veículo confirmados |
| 3\. Registrar coleta, trânsito e ocorrências | Transportador / Torre logística | **SISTEMA SATÉLITE — AWARE** | N/A — eventos logísticos | Rastreabilidade por data/hora |
| 4\. Confirmar entrega/POD | Transportador / Recebedor | **SISTEMA SATÉLITE — AWARE** | N/A — comprovante de entrega | POD, entrega parcial ou recusa registrados |
| 5\. Retornar eventos ao SAP e SIGA | Integrações/TI | **INTEGRAÇÃO AWARE → SAP/SIGA** | Serviço de eventos | Status sincronizado e exceções monitoradas |

## 15.5.8 Inventário, ajustes e reconciliação SAP × SIGA

| Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
|---|---|---|---|---|
| 1\. Planejar e bloquear posições para contagem | Gestor do CD GL28 | **SISTEMA SATÉLITE — SIGA** | N/A — inventário WMS | Escopo e janela aprovados |
| 2\. Executar contagem física por posição | Operação do CD GL28 | **SISTEMA SATÉLITE — SIGA** | N/A — coleta WMS | Contagem e divergências registradas |
| 3\. Aprovar diferenças conforme alçada | Gestor do CD / Controladoria | SIGA / workflow corporativo | N/A | Ajuste autorizado |
| 4\. Enviar ajuste para contabilização | Integrações/TI | **INTEGRAÇÃO SIGA → SAP** | API_MATERIAL_DOCUMENT_SRV; MI07/MIGO como referência de contingência | Documento material e FI confirmados |
| 5\. Reconciliar saldos agregados | Controladoria / CD / TI | SAP + **SISTEMA SATÉLITE — SIGA** | Relatórios de estoque; MMBE como referência | Saldo por centro, depósito, material e lote conciliado |
| 6\. Tratar falhas e reprocessar | Suporte de integração | **INTEGRAÇÃO / MIDDLEWARE** | Monitor técnico e fila de erro | Sem duplicidade de movimento |

## 15.5.9 Débitos posteriores à MIGO — fluxo operacional e bloqueios

| Passo / atividade | Função | Sistema / transação | Bloqueio / resultado |
|---|---|---|---|
| 1\. Confirmar recebimento e fechamento | CD GL28 / SAP MM / Integrações | SAP: MIGO ou canal integrado de documento material homologado; INTEGRAÇÃO SIGA → SAP | Somente confirmação SAP ativa fechamento para o recebimento. Evento físico SIGA isolado não basta; guardar documento/item, lote e data/hora. |
| 2\. Receber cobrança complementar | Comex / Contas a pagar | SAP / SISTEMA SATÉLITE APASSOS ou outro emissor; INTEGRAÇÃO → SAP quando aplicável | Exigir documento de origem e correlação. Identificar parcela incremental e parcela já provisionada; referência ambígua vai para análise. |
| 3\. Validar marco e destino contábil | SAP MM/FI / validação automática | SAP: MIRO/app ou canal FI homologado; validação equivalente nos canais integrados | Reler estado antes de contabilizar. Após MIGO, destino incremental ao material gera erro impeditivo, sem documento definitivo; não basta bloquear pagamento. |
| 4\. Definir imputação e aprovar | Contabilidade / Fiscal / gestor aprovador | SAP / processo de aprovação a definir | Conta por natureza e centro de custo CD válidos e obrigatórios. Simulação e tributos validados. Ausência de dados/aprovação mantém pendência, sem capitalização alternativa. |
| 5\. Contabilizar uma única vez | Contas a pagar / FI | SAP: MIRO com conta separada se aderente; caso contrário canal FI aprovado. App/transação/API exatos a homologar | Aplicar 8.4.1: despesa CD/tributos contra fornecedor; compensar provisão já reconhecida separadamente. Validar débito = crédito e ausência de incremento no material; retornar documento ao emissor. |
| 6\. Liquidar obrigação | Tesouraria / Contas a pagar | SAP FI: processo de pagamento aprovado | Compensar fornecedor; pagamento não reconhece novamente o custo. Preservar controles de pagamento existentes. |
| 7\. Preparar e simular rateio | Controladoria | SAP CO: ciclo de distribuição ou assessment, mecanismo conforme edição/release | Selecionar somente saldo elegível não rateado. Base, receptores e método aprovados; cadastro/base inválidos bloqueiam execução real. |
| 8\. Executar e reconciliar | Controladoria / Contabilidade | SAP CO/FI: alocação e relatórios homologados | Débitos receptores = crédito emissor; elegível = alocado + residual aprovado. Não capitalizar material nem criar nova obrigação. Registrar período, ciclo, execução e documentos. |
| 9\. Tratar estorno e retry | FI/CO / Suporte de integração | SAP + INTEGRAÇÃO/middleware quando aplicável | Reenvio consulta resultado existente antes de repetir. Correção aprovada reverte partidas e rateio relacionado; estorno MIGO não reabre capitalização automaticamente. Encerrar somente após reconciliação. |

# 16. Governança e RACI

| **Atividade** | **Suprimentos** | **Comex** | **CD GL28** | **Fiscal** | **Obras** |
|---|---|---|---|---|---|
| Compra Internacional | R | A | I | C | I |
| Desembaraço Aduaneiro | I | A | I | C | I |
| Nacionalização | C | A | R | C | I |
| STO para SPE | A | I | R | I | C |
| Recebimento na Obra | I | I | C | I | R/A |

## 16.1 Definições

| **Sigla** | **Significado** | **Aplicação** |
|---|---|---|
| R | Responsible | Executa a atividade |
| A | Accountable | Dono e aprovador final; um A por atividade |
| C | Consulted | Consultado antes da decisão/execução |
| I | Informed | Recebe informação |

## 16.2 Regra para integrações

Para Importação + APASSOS + SAP + GL28, a BPD propõe: Comex como A do processo de importação; Suprimentos e CD GL28 como R nas atividades sob sua responsabilidade; Fiscal e Controladoria como C; TI SAP/APASSOS como R nas integrações; Obras/SPE como I ou C conforme o processo.

# 17. Casos de Teste SIT/UAT

## 17.1 SIT — cenários recomendados

7. SIT-01: Compra internacional com material novo e lote IMPORTADO.

8. SIT-02: Recebimento parcial de PO internacional.

9. SIT-03: Recebimento com custo complementar de frete/seguro.

10. SIT-04: Recebimento com DI/DUIMP associado.

11. SIT-05: Criação automática de lote e classificação ZORIGEM_FISCAL.

12. SIT-06: Compra nacional do mesmo código e criação de lote NACIONAL.

13. SIT-07: Consulta de estoque consolidado por material e detalhado por lote.

14. SIT-08: Determinação automática de lote na saída.

15. SIT-09: STO GL28 → SPE com lote único.

16. SIT-10: STO GL28 → SPE com múltiplos lotes.

17. SIT-11: PGI preservando lote/CHARG.

18. SIT-12: Faturamento intercompany com material IMPORTADO.

19. SIT-13: Faturamento com material NACIONAL.

20. SIT-14: Regra fiscal diferenciando origem.

21. SIT-15: MIRO e reconciliação FI.

22. SIT-16: Erro de interface APASSOS e reprocessamento.

23. SIT-17: Erro de integração SIGA e reprocessamento sem duplicidade de movimento MM.

24. SIT-18: Demanda aprovada gerando o documento de abastecimento esperado.

25. SIT-18A: Necessidade ECOPAN com saldo/cobertura no GL28 gerando automaticamente ordem de transferência/STO, sem duplicidade em reenvio.

26. SIT-18B: Necessidade ECOPAN sem saldo/cobertura no GL28 gerando automaticamente solicitação ou pedido de compra conforme governança, com retorno do documento ao ECOPAN.

27. SIT-19: Determinação de partner functions.

28. SIT-20: Determinação de pricing intercompany.

## 17.2 UAT — cenários

29. UAT-01: Fluxo completo de importação ponta a ponta.

30. UAT-02: Importação com adiantamento.

31. UAT-03: Importação com atraso de embarque.

32. UAT-04: Importação com documentação incompleta.

33. UAT-05: Importação e nacionalização com custos múltiplos.

34. UAT-06: Recebimento nacional do mesmo material.

35. UAT-07: Estoque simultâneo nacional/importado.

36. UAT-08: Abastecimento de SPE por demanda aprovada e STO.

37. UAT-09: Seleção/determinação automática de lote.

38. UAT-10: Baixa conforme FIFO.

39. UAT-11: Baixa orientada por DI/FCI, caso requerida.

40. UAT-12: Delivery com split de lote.

41. UAT-13: Faturamento com origem importada.

42. UAT-14: Faturamento interestadual.

43. UAT-15: Faturamento intraestadual.

44. UAT-16: Intercompany completo MM/SD/FI.

45. UAT-17: Projeto/WBS associado à demanda.

46. UAT-18: Interface APASSOS.

47. UAT-19: Interface SIGA com posições WMS e contabilização MM no SAP.

48. UAT-20: Reprocessamento e auditoria de interface.

# 18. Matriz de rastreabilidade de requisitos

| **ID** | **Requisito** | **Processo** | **Config/Desenvolvimento** | **Teste** |
|---|---|---|---|---|
| REQ-001 | Código único por característica/aplicação | MDM | Material master/governança | SIT-01/06 |
| REQ-002 | Separar origem nacional/importado | Estoque/Fiscal | Batch + ZORIGEM_FISCAL | SIT-05/06/07 |
| REQ-003 | Rastrear DI/FCI | Importação/Fiscal | Classificação/integração | SIT-04/14 |
| REQ-004 | Determinação automática de lote | Logística | Batch determination | SIT-08/09 |
| REQ-006 | Abastecer SPE por demanda aprovada | Abastecimento | STO + integração SIGA | SIT-WMS-03 |
| REQ-007 | STO intercompany | MM/SD | STO/delivery/pricing | SIT-09/12 |
| REQ-008 | Faturamento por origem | SD/Fiscal | Pricing/tax determination | SIT-13/14 |
| REQ-009 | Integração APASSOS | Comex/IT | Interface | SIT-16 |
| REQ-010 | Integração SIGA WMS | Logística/IT | Posições WMS + movimentos MM | SIT-WMS-01/02/03 |
| REQ-011 | Integração FI | FI | Account determination | SIT-15 |
| REQ-012 | RACI | Governança | Roles | UAT |

# 19. Migração, cutover e governança de dados

## 19.1 Dados mestres

- Materiais: consolidar duplicidades e preservar código único.

- Classificação de lotes: definir estrutura e carregar apenas atributos necessários.

- Estoque inicial: carregar saldo por lote/origem no GL28.

- BP: garantir roles FLVN/FLCU e Sales Area.

- Dados fiscais: NCM/origem/FCI e parâmetros necessários.

- Centros/depósitos: validar relações logísticas.

## 19.2 Estoque inicial por lote

Para estoque inicial importado/nacional, cada saldo deve possuir origem e lote. O cutover deve impedir que material importado seja carregado em lote classificado como NACIONAL, e vice-versa.

## 19.3 Critérios de aceite

| **Critério** | **Aceite** |
|---|---|
| Material | Um código para mesma característica/aplicação |
| Lote | Origem preenchida e rastreável |
| Estoque | Saldo MM conciliado com FI |
| Fiscal | Regra validada pelo Fiscal |
| Abastecimento | Demanda aprovada convertida no documento esperado |
| STO | Delivery/PGI/recebimento consistentes |
| Intercompany | Pricing/faturamento/MIRO conciliados |
| Interfaces | Sem duplicidade e com reprocessamento |

# 20. Workbook de configuração — checklist

| **Área** | **Configuração** | **Objeto/Referência** | **Responsável** | **Status** |
|---|---|---|---|---|
| Org | Centro GL28 | Plant | MM/SD | A definir |
| Org | Storage Locations | LGORT | MM | A definir |
| Org | Shipping Point | Shipping point | SD/LE | A definir |
| Org | Sales Area | VKORG/VTWEG/SPART | SD | A definir |
| MM | Tipos de material | Material Types | MDM/MM | A definir |
| MM | Lote no GL28 | MARC-XCHPF | MM | A definir |
| MM | Classificação | ZORIGEM_FISCAL | MM/Fiscal | A definir |
| MM | Determinação de lote | Batch determination | MM | A definir |
| BP | Fornecedor empresa | FLVN00 | BP/CVI | A definir |
| BP | Fornecedor compras | FLVN01 | BP/CVI | A definir |
| BP | Cliente empresa | FLCU00 | BP/CVI | A definir |
| BP | Cliente vendas | FLCU01 | BP/CVI | A definir |
| SD | Delivery | Determination | SD/LE | A definir |
| SD | Pricing | Pricing procedure | SD/Fiscal | A definir |
| SD | Partner determination | Partner functions | SD | A definir |
| FI | BSX | Account determination | FI/MM | A definir |
| FI | GR/IR | Account determination | FI/MM | A definir |
| FI | Diferença preço | Account determination | FI | A definir |
| FI | Diferença cambial | Account determination | FI | A definir |
| Fiscal | Origem/lote | Tax determination | Fiscal/SD | A definir |
| Interfaces | APASSOS | API/IDoc/etc. | TI | A definir |

## 20.1 Caminhos SPRO

Os caminhos exatos devem ser preenchidos durante o workshop de configuração de acordo com a release S/4HANA e componentes instalados.
A BPD deve evitar registrar caminhos incorretos por diferença de release.
Como mínimo, devem ser cobertos: Enterprise Structure; Materials Management; Purchasing; Inventory Management; demanda aprovada; Batch Management; Sales and Distribution; Basic Functions/Pricing; Billing; Taxes; Financial Accounting; Controlling; Business Partner/CVI.

## 20.2 Transações/apps de referência

| **Área** | **Referências** |
|---|---|
| BP/MDM | BP, MM01, MM02 |
| Compras | ME21N, ME22N, ME23N |
| Logística | VL10B, VL02N, MIGO |
| Invoice | MIRO |
| Billing | VF01 |

# Anexo A — Registro formal da decisão de material

A decisão D foi incorporada ao desenho desta BPD porque o quadro comparativo informa que, com custo fora do escopo, ela atende simultaneamente à necessidade de código único e segregação por origem, preservando a chave material + centro e permitindo rastreio por DI/FCI. fileciteturn0file1L127-L130

| **Decisão** | **D — Lote sem valoração + ZORIGEM_FISCAL** |
|---|---|
| Código | Único |
| Valoração | Única por material e centro |
| Lote | Um lote por recebimento |
| Origem | Classificação |
| Fiscal | Customização no faturamento |
| Rastreabilidade | DI/FCI quando aplicável |
| Automação | Determinação de lote |
| Risco principal | Customização fiscal e split de lote no faturamento |
| Alternativa E | Só considerar se compliance aceitar DI/FCI por categoria |

# Anexo B — Pontos de decisão obrigatórios antes do build

- Confirmar Macros de processo de importação e documentos APASSOS.

- Confirmar modelo fiscal de material importado e condições de RET.

- Confirmar quando FCI é exigida e quais atributos devem residir no lote.

- Confirmar se lote deve ser baixado por FIFO ou por DI/FCI.

- Confirmar comportamento para múltiplos lotes em uma entrega.

- Confirmar se SPE/obra realmente não terá batch management.

- Confirmar se criação controlada de STO gera STR/STO automaticamente ou via conversão.

- Confirmar a regra de decisão entre transferência a partir do GL28 e compra, os tipos de documento SAP, as alçadas e o momento em que cada documento pode ser criado automaticamente pela integração ECOPAN.

- Confirmar desenho de STO intercompany e billing.

- Confirmar contas FI e valuation class.

- Confirmar interfaces e ownership de cada dado.

- Executar SIT antes de UAT.

# Anexo C — Checklist de go-live

- [ ] Dados mestres aprovados

- [ ] Materiais sem duplicidades

- [ ] Batch management ativo no GL28

- [ ] ZORIGEM_FISCAL classificado e testado

- [ ] Estoque inicial conciliado por lote/origem

- [ ] BP/CVI reconciliado

- [ ] Processo de demanda aprovada validado

- [ ] Regras de criação e aprovação do STO validadas

- [ ] STO testado

- [ ] Delivery/PGI testados

- [ ] Pricing intercompany aprovado

- [ ] Fiscal aprovado

- [ ] FI/CO reconciliado

- [ ] APASSOS testado

- [ ] SIGA testado como WMS descentralizado e reconciliado com o estoque MM

- [ ] Reprocessamento de interfaces testado

- [ ] SIT aprovado

- [ ] UAT aprovado

- [ ] RACI aprovado

- [ ] Cutover aprovado

Integração ECOPAN → SAP S/4HANA

Especificação funcional e técnica da interface de necessidades

**Versão:** 1.0 \| **Status:** desenho para validação \| **Direção:** ECOPAN → SAP S/4HANA

Este documento consolida exclusivamente as informações relacionadas ao ECOPAN e detalha a integração.
Itens não comprovados na fonte foram registrados como decisões pendentes, sem serem apresentados como configuração definitiva.

# 1. Objetivo, escopo e princípios

A integração tem como objetivo transportar do ECOPAN para o SAP S/4HANA as necessidades de materiais das obras, SPEs ou centros consumidores, mantendo rastreabilidade desde o registro de origem até o objeto criado no SAP. O ECOPAN é o sistema emissor das necessidades; o SAP é o sistema transacional de registro, validação e processamento corporativo.

## 1.1 Escopo incluído

- Envio de necessidades por material, centro/obra, período, quantidade, unidade e versão.

- Criação, alteração, cancelamento lógico e reenvio controlado.

- Validação de dados mestres e estruturas organizacionais.

- Correlação entre identificador ECOPAN e objeto SAP.

- Retorno técnico de aceite, rejeição, processamento e erro.

- Monitoramento, auditoria, reconciliação e reprocessamento.

## 1.2 Fora do escopo

- Processos de importação, APASSOS, AWARE, SIGA, faturamento, pricing ou contabilização.

- Definição automática de documentos posteriores ao registro da necessidade.

- Alteração de cadastros mestres pelo ECOPAN.

## 1.3 Princípios

- Contrato versionado e independente da tecnologia de transporte.

- Processamento idempotente e rastreável.

- SAP como autoridade para material, centro, unidade e objeto resultante.

- ECOPAN como autoridade para a necessidade e sua versão.

- Erros funcionais não devem provocar repetição automática ilimitada.

# 2. Arquitetura lógica e responsabilidades

## 2.1 Componentes

| Componente | Responsabilidade |
|---|---|
| ECOPAN | Originar, versionar e cancelar necessidades; manter chave externa estável; receber o resultado do processamento. |
| Camada de integração | Autenticar, validar o envelope, transformar o contrato canônico, rotear, controlar tentativas, correlacionar mensagens e expor observabilidade. |
| SAP S/4HANA | Validar material, centro, unidade, datas e autorizações; persistir o objeto de necessidade; devolver identificador e mensagens de negócio. |
| Monitoramento | Consolidar status, métricas, alertas, fila de exceção, trilha de auditoria e relatórios de reconciliação. |

## 2.2 Fluxo nominal

1. ECOPAN fecha ou libera uma necessidade e gera um identificador imutável.

2. A mensagem recebe versão, data/hora, sistema emissor, identificador de correlação e operação solicitada.

3. A camada de integração autentica o emissor, valida esquema e campos obrigatórios.

4. O SAP valida os dados de negócio e grava o objeto correspondente.

5. O SAP devolve status, identificador interno e mensagens detalhadas.

6. A camada de integração persiste a correlação e entrega o retorno ao ECOPAN.

7. As duas pontas atualizam seus controles sem perder o histórico das versões anteriores.

## 2.3 Padrões candidatos

A fonte não define se o transporte será API, arquivo, IDoc ou middleware.
A escolha deve considerar latência, volume, necessidade de resposta, capacidade do ECOPAN e release do SAP. Recomenda-se API assíncrona mediada quando houver necessidade de desacoplamento; API síncrona para baixos volumes com resposta imediata; e arquivo controlado apenas quando limitações técnicas impedirem integração por serviço.

# 3. Contrato de dados

## 3.1 Envelope da mensagem

| Campo | Tipo sugerido | Regra |
|---|---|---|
| messageId | UUID | Único por transmissão; usado para rastreio técnico. |
| correlationId | UUID/string | Preservado durante todas as etapas e respostas. |
| sourceSystem | String | Valor controlado ECOPAN. |
| schemaVersion | String | Versão semântica do contrato. |
| operation | Enum | CREATE, UPDATE, CANCEL ou RESEND. |
| sentAt | DateTime UTC | ISO 8601 com fuso. |
| producer | String | Aplicação ou componente emissor. |

## 3.2 Cabeçalho da necessidade

| Campo | Obrigatoriedade e validação |
|---|---|
| externalRequirementId | Obrigatório; chave funcional imutável no ECOPAN. |
| requirementVersion | Obrigatório; inteiro crescente ou versão comparável. |
| company/organization | Opcional conforme modelo; deve mapear estrutura válida. |
| receivingPlant | Obrigatório; centro SAP consumidor. |
| projectOrWork | Condicional; código de obra, SPE, projeto ou referência externa. |
| requirementType | Obrigatório; domínio governado de categoria de necessidade. |
| status | Obrigatório; DRAFT não deve ser enviado; RELEASED e CANCELLED devem ter regra explícita. |
| requestedBy | Identificação de auditoria, sem substituir autorização técnica. |

## 3.3 Item da necessidade

| Campo | Regra proposta |
|---|---|
| externalItemId | Único dentro da necessidade e estável entre versões. |
| material | Código SAP válido, sem conversão silenciosa. |
| quantity | Decimal positivo; escala acordada; zero apenas em cancelamento quando previsto. |
| unitOfMeasure | Unidade SAP ou unidade externa com mapeamento governado. |
| requirementDate | Data de necessidade; calendário e fuso definidos. |
| periodStart/periodEnd | Alternativa para necessidades agregadas por período. |
| storageLocation | Opcional; apenas se fizer parte do desenho aprovado. |
| projectElement | Condicional; referência de projeto/obra validada no SAP. |
| priority | Domínio controlado, sem alterar datas automaticamente. |
| itemText | Texto informativo com tamanho e caracteres limitados. |

# 4. Regras de processamento

## 4.1 Idempotência

A chave idempotente recomendada é a composição sistema emissor + identificador externo + item + versão + operação.
O reenvio da mesma combinação e mesmo conteúdo deve retornar o resultado já conhecido.
A mesma chave com conteúdo diferente deve ser rejeitada como conflito.
Uma nova versão deve ser processada somente se for superior à versão aceita.

## 4.2 Criação, alteração e cancelamento

- **Criação:** exige chave ainda não registrada e todos os campos obrigatórios válidos.

- **Alteração:** exige objeto existente, versão superior e estado SAP que permita mudança.

- **Cancelamento:** deve ser lógico e auditável; não deve apagar histórico nem reutilizar a chave.

- **Reenvio:** repete uma tentativa técnica sem criar nova versão funcional.

## 4.3 Ordenação e concorrência

Mensagens da mesma necessidade devem ser serializadas por chave funcional.
Caso a versão 3 chegue antes da versão 2, a política deve ser definida: reter a versão 3 por janela curta, rejeitar a versão 2 como obsoleta após aceite da 3, ou exigir reenvio sequencial.
Atualizações concorrentes devem utilizar controle otimista e resposta de conflito.

## 4.4 Carga inicial e incrementais

A carga inicial deve usar lote controlado, arquivo ou paginação com manifestos de contagem e totais.
Após a virada, somente deltas liberados devem ser transmitidos.
Cada lote deve possuir identificador, contagem esperada, contagem processada, rejeições e checksum quando aplicável.

## 4.5 Resposta funcional

| Status | Significado |
|---|---|
| RECEIVED | Envelope recebido, ainda sem validação completa. |
| VALIDATED | Validação técnica e funcional concluída. |
| PROCESSED | Objeto SAP registrado; retornar identificador interno. |
| REJECTED | Erro funcional; requer correção na origem. |
| TECHNICAL_ERROR | Falha transitória ou de infraestrutura; elegível a retry controlado. |
| CANCELLED | Cancelamento aceito e refletido no objeto alvo. |

# 5. Validações e mapeamento

## 5.1 Validações técnicas

- JSON/XML ou arquivo aderente ao esquema publicado.

- Encoding UTF-8, tamanho máximo, tipos, precisão decimal e formatos de data.

- Campos desconhecidos tratados conforme política de compatibilidade.

- Rejeição de payload incompleto, assinatura inválida ou versão não suportada.

## 5.2 Validações funcionais no SAP

- Material existente, ativo e estendido ao centro informado.

- Centro existente e autorizado para a necessidade.

- Unidade compatível com o material e conversões disponíveis.

- Quantidade dentro da precisão e limites acordados.

- Data válida, não bloqueada e coerente com o calendário operacional.

- Projeto, obra ou elemento organizacional existente quando obrigatório.

- Ausência de versão mais recente já processada.

## 5.3 Tabela de mapeamento a homologar

| ECOPAN | Conceito SAP | Transformação |
|---|---|---|
| externalRequirementId | Referência externa | Persistir integralmente em campo, extensão ou tabela de correlação. |
| receivingPlant | Centro | Conversão direta ou de-para governado. |
| material | Material | Normalizar zeros apenas por regra explícita; nunca por tentativa. |
| quantity | Quantidade | Preservar precisão; rejeitar arredondamento material. |
| unitOfMeasure | Unidade | Mapear para código interno SAP e validar conversão. |
| requirementDate | Data da necessidade | Converter fuso apenas para DateTime; data civil não deve deslocar. |
| requirementVersion | Versão externa | Persistir para evitar regressão e duplicidade. |

# 6. Segurança, operação e observabilidade

## 6.1 Segurança

- TLS em trânsito e criptografia dos repositórios de mensagens.

- OAuth 2.0, certificado ou credencial técnica gerenciada, conforme plataforma.

- Privilégio mínimo, segregação entre leitura, escrita, suporte e administração.

- Rotação de segredos, expiração controlada e proibição de credenciais em payload ou log.

- Allowlist de origem, proteção contra replay e limitação de taxa.

- Mascaramento de dados sensíveis e retenção conforme política corporativa.

## 6.2 Log mínimo

Cada evento deve registrar messageId, correlationId, chave funcional, versão, operação, sistema, horário UTC, duração, etapa, resultado, código técnico, mensagem funcional, tentativa, identificador SAP e hash do payload.
O payload completo deve ser armazenado somente quando autorizado e protegido.

## 6.3 Retry e fila de exceção

Falhas transitórias podem usar backoff exponencial com limite de tentativas.
Erros de autenticação, esquema, dado mestre ou regra funcional não devem ser repetidos automaticamente.
Após o limite, a mensagem segue para fila de exceção com diagnóstico, proprietário, prazo e ação de reprocessamento.

## 6.4 Indicadores

- Mensagens recebidas, processadas, rejeitadas e pendentes.

- Taxa de sucesso por período, operação e versão de contrato.

- Latência média, percentis e idade da mensagem mais antiga.

- Quantidade de retries, duplicidades evitadas e conflitos de versão.

- Diferenças de reconciliação ECOPAN × SAP.

## 6.5 SLA inicial para validação

Os valores de SLA não constam na fonte e devem ser aprovados.
O acordo deve definir disponibilidade, horário de operação, tempo de aceite técnico, tempo de processamento, recuperação de falhas, janela de manutenção e tempos de atendimento por severidade.

# 7. Reconciliação e governança

## 7.1 Reconciliação operacional

A reconciliação deve comparar, por período, as chaves e versões liberadas no ECOPAN com as recebidas, aceitas, rejeitadas, canceladas e registradas no SAP. O relatório deve apresentar totais por centro, material e data, além das divergências de quantidade e status.

## 7.2 Procedimento de divergência

1. Identificar se a diferença é de transmissão, transformação, validação ou persistência.

2. Preservar mensagens e logs associados à correlação.

3. Definir o sistema responsável pela correção.

4. Reprocessar pela mesma chave e versão quando a falha for técnica.

5. Gerar nova versão quando houver mudança funcional do conteúdo.

6. Registrar encerramento, evidência e responsável.

## 7.3 Governança do contrato

- Catálogo único de campos, domínios, obrigatoriedade e proprietário.

- Versionamento semântico: correção compatível, evolução compatível e quebra de contrato.

- Ambiente de testes com exemplos válidos e inválidos.

- Período de convivência entre versões e data de desativação.

- Aprovação conjunta de ECOPAN, integração, SAP funcional, segurança e operação.

## 7.4 Retenção

Devem ser aprovados prazos distintos para logs técnicos, payloads, correlação funcional, evidências de teste e relatórios de reconciliação. Exclusões devem preservar a trilha mínima requerida por auditoria.

# 8. Testes, implantação e aceite

## 8.1 Casos SIT

1. Criação válida de necessidade com um item.

2. Criação com múltiplos itens e unidades distintas.

3. Reenvio idempotente da mesma versão.

4. Conflito: mesma chave e versão com conteúdo diferente.

5. Alteração com versão superior.

6. Chegada fora de ordem e rejeição de versão obsoleta.

7. Cancelamento antes e depois do processamento.

8. Material, centro, unidade, quantidade ou data inválidos.

9. Falha temporária no SAP seguida de retry bem-sucedido.

10. Falha funcional direcionada à fila de exceção.

11. Reconciliação sem diferenças e com diferenças provocadas.

12. Teste de volume, paginação, timeout e retomada.

13. Autenticação inválida, replay, acesso indevido e rotação de credencial.

## 8.2 Casos UAT

- Liberação de necessidade real no ECOPAN e confirmação no SAP.

- Alteração de quantidade e data com histórico preservado.

- Cancelamento com retorno compreensível ao usuário.

- Correção de erro de cadastro e reenvio controlado.

- Consulta ponta a ponta por identificador externo.

- Relatório de reconciliação aprovado pelas áreas.

## 8.3 Cutover

1. Congelar alterações estruturais do contrato.

2. Concluir de-para e saneamento de material, centro e unidade.

3. Executar carga inicial em lote controlado.

4. Reconciliar contagens e totais antes da ativação de deltas.

5. Ativar credenciais, alertas, dashboards e escala de suporte.

6. Executar teste de fumaça e validar retorno ao ECOPAN.

7. Monitorar período de estabilização com reunião diária de incidentes.

## 8.4 Critérios de aceite

- Ausência de duplicidade para reenvios.

- Rastreabilidade ponta a ponta por chave e correlação.

- Validações funcionais consistentes e mensagens acionáveis.

- Reconciliação com contagens e quantidades equivalentes.

- Segurança, logging, retry e fila de exceção testados.

- Runbook e responsabilidades aprovados.

# 9. Decisões obrigatórias antes do build

| ID | Decisão | Impacto |
|---|---|---|
| D-01 | Objeto SAP final que armazenará a necessidade. | Define API/objeto, campos, transações e retorno. |
| D-02 | API, arquivo, IDoc ou middleware e padrão síncrono/assíncrono. | Arquitetura, latência, retry e operação. |
| D-03 | Lista final de campos e domínios ECOPAN. | Esquema, mapeamento e validações. |
| D-04 | Granularidade: item por data ou agregado por período. | Volume, reconciliação e alterações. |
| D-05 | Política de versões fora de ordem. | Concorrência e consistência. |
| D-06 | Tratamento de cancelamento e objetos já processados. | Reversão, bloqueio e auditoria. |
| D-07 | Autenticação, rede e gestão de credenciais. | Segurança e disponibilidade. |
| D-08 | Volumetria, picos, frequência e SLA. | Capacidade, paginação e alertas. |
| D-09 | Retenção de payloads e logs. | Auditoria, privacidade e custo. |
| D-10 | Responsáveis por erro funcional, técnico e reconciliação. | Runbook e tempos de atendimento. |

# 10. Checklist de prontidão

- [ ] Objeto SAP e release confirmados

- [ ] Contrato e exemplos homologados

- [ ] De-para e dados mestres saneados

- [ ] Idempotência e versionamento aprovados

- [ ] Segurança e conectividade testadas

- [ ] Monitoramento, alertas e suporte ativos

- [ ] SIT e UAT aprovados

- [ ] Carga inicial reconciliada

- [ ] Plano de retorno e estabilização aprovados

[^1]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/4bec9116ac56435ca1332e4a75998d51.html?locale=en-US)

[^2]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/PRODUCT_ID/2f36056ae9a044bba55bcbad204b7bc5/4bec9116ac56435ca1332e4a75998d51.html)

[^3]: [Create Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/ab6845012ee148ba9c2694648c2a0685.html?locale=en-US)

[^4]: [Retrieve Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/364944fb5b1246c7b4de26401b5f1f82.html)

[^5]: [Outbound Delivery – Read (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2f36056ae9a044bba55bcbad204b7bc5/fe294558c95b0946e10000000a441470.html)

[^6]: [Query Outbound Deliveries \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/d989130cf30b4184a978d8ca7c8a84b1.html)

[^7]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/c89eec80ec2043d980cb7b8c89e0a00a.html)

[^8]: [OData V4 API: Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f296651f454c4284ade361292c633d69/dbf882e32bac456eb506bc415f0d2df1.html)

[^9]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD_PE/af9ef57f504840d2b81be8667206d485/c89eec80ec2043d980cb7b8c89e0a00a.html)

[^10]: [API for Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/0864cb07010642b3bde45a20de4975bc/f7457296d3774e75bc87af7042efa13c.html?q=brazil)

[^11]: [Operations for Purchase Orders \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/649d14483a984b788f3753ac88b37810.html?locale=en-US)

[^12]: [API_PURCHASEORDER_PROCESS_SRV - A_PurchaseOrder \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6b120435270a45c8b81b203e74c62aae/7955d657867b6264e10000000a4450e5.html)

[^13]:

[^14]: [Solved: API create outbound delivery purchase order - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-create-outbound-delivery-purchase-order/qaq-p/12359751)

[^15]: [SAP S/4 HANA OData v4 APIs available - Quick Refer... - SAP Community](https://community.sap.com/t5/financial-management-blog-posts-by-sap/sap-s-4-hana-odata-v4-apis-available-quick-reference-and-available-in-sap/ba-p/14328827)

[^16]: [SAP S/4HANA Sourcing and Procurement \| SAP Community](https://pages.community.sap.com/topics/s4hana/procurement)

[^17]: [Manage Purchase Orders App FAQ \| SAP S/4HANA Cloud for Sourcing and ...](https://pages.community.sap.com/topics/s4hana-cloud-sourcing-procurement/manage-purchase-orders-faq)

[^18]: [API for Outbound Delivery S/4HANA Cloud - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-for-outbound-delivery-s-4hana-cloud/qaq-p/12521632)

[^19]: [Outbound Delivery API S4HC - Create Delivery and t... - SAP Community](https://community.sap.com/t5/technology-q-a/outbound-delivery-api-s4hc-create-delivery-and-transmit-header-fields-value/qaq-p/12653732)

[^20]: [Material Documents - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/d4c919581bc30a02e10000000a44147b.html)

[^21]: [Operations for Material Document API \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/1aef4e402acd4c8b8ec2ea2bfda7715b.html)

[^22]: [OData API: Material Document - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/bfe185a3e1ea4fe0a39b12d0683853ff.html)

[^23]: [OData API \| SAP Help Portal](https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/odata-api)

[^24]: [Domain APIs (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/529fe34b88c14b6283fcb9680c29e99c/c16ab45f3212497a9ae77a5c9dcb77ea.html)

[^25]: [Create Material Documents \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/8bb0d08295044ee3af444b4f2a6e4457.html)

[^26]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/4bec9116ac56435ca1332e4a75998d51.html?locale=en-US)

[^27]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/PRODUCT_ID/2f36056ae9a044bba55bcbad204b7bc5/4bec9116ac56435ca1332e4a75998d51.html)

[^28]: [Create Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/ab6845012ee148ba9c2694648c2a0685.html?locale=en-US)

[^29]: [Retrieve Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/364944fb5b1246c7b4de26401b5f1f82.html)

[^30]: [Outbound Delivery – Read (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2f36056ae9a044bba55bcbad204b7bc5/fe294558c95b0946e10000000a441470.html)

[^31]: [Query Outbound Deliveries \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/d989130cf30b4184a978d8ca7c8a84b1.html)

[^32]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/c89eec80ec2043d980cb7b8c89e0a00a.html)

[^33]: [OData V4 API: Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f296651f454c4284ade361292c633d69/dbf882e32bac456eb506bc415f0d2df1.html)

[^34]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD_PE/af9ef57f504840d2b81be8667206d485/c89eec80ec2043d980cb7b8c89e0a00a.html)

[^35]: [API for Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/0864cb07010642b3bde45a20de4975bc/f7457296d3774e75bc87af7042efa13c.html?q=brazil)

[^36]: [Operations for Purchase Orders \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/649d14483a984b788f3753ac88b37810.html?locale=en-US)

[^37]: [API_PURCHASEORDER_PROCESS_SRV - A_PurchaseOrder \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6b120435270a45c8b81b203e74c62aae/7955d657867b6264e10000000a4450e5.html)

[^38]:

[^39]: [Solved: API create outbound delivery purchase order - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-create-outbound-delivery-purchase-order/qaq-p/12359751)

[^40]: [SAP S/4 HANA OData v4 APIs available - Quick Refer... - SAP Community](https://community.sap.com/t5/financial-management-blog-posts-by-sap/sap-s-4-hana-odata-v4-apis-available-quick-reference-and-available-in-sap/ba-p/14328827)

[^41]: [SAP S/4HANA Sourcing and Procurement \| SAP Community](https://pages.community.sap.com/topics/s4hana/procurement)

[^42]: [Manage Purchase Orders App FAQ \| SAP S/4HANA Cloud for Sourcing and ...](https://pages.community.sap.com/topics/s4hana-cloud-sourcing-procurement/manage-purchase-orders-faq)

[^43]: [API for Outbound Delivery S/4HANA Cloud - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-for-outbound-delivery-s-4hana-cloud/qaq-p/12521632)

[^44]: [Outbound Delivery API S4HC - Create Delivery and t... - SAP Community](https://community.sap.com/t5/technology-q-a/outbound-delivery-api-s4hc-create-delivery-and-transmit-header-fields-value/qaq-p/12653732)

[^45]: [Material Documents - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/d4c919581bc30a02e10000000a44147b.html)

[^46]: [Operations for Material Document API \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/1aef4e402acd4c8b8ec2ea2bfda7715b.html)

[^47]: [OData API: Material Document - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/bfe185a3e1ea4fe0a39b12d0683853ff.html)

[^48]: [OData API \| SAP Help Portal](https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/odata-api)

[^49]: [Domain APIs (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/529fe34b88c14b6283fcb9680c29e99c/c16ab45f3212497a9ae77a5c9dcb77ea.html)

[^50]: [Create Material Documents \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/8bb0d08295044ee3af444b4f2a6e4457.html)

[^51]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/4bec9116ac56435ca1332e4a75998d51.html?locale=en-US)

[^52]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/PRODUCT_ID/2f36056ae9a044bba55bcbad204b7bc5/4bec9116ac56435ca1332e4a75998d51.html)

[^53]: [Create Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/ab6845012ee148ba9c2694648c2a0685.html?locale=en-US)

[^54]: [Retrieve Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/364944fb5b1246c7b4de26401b5f1f82.html)

[^55]: [Outbound Delivery – Read (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2f36056ae9a044bba55bcbad204b7bc5/fe294558c95b0946e10000000a441470.html)

[^56]: [Query Outbound Deliveries \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/d989130cf30b4184a978d8ca7c8a84b1.html)

[^57]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/c89eec80ec2043d980cb7b8c89e0a00a.html)

[^58]: [OData V4 API: Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f296651f454c4284ade361292c633d69/dbf882e32bac456eb506bc415f0d2df1.html)

[^59]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD_PE/af9ef57f504840d2b81be8667206d485/c89eec80ec2043d980cb7b8c89e0a00a.html)

[^60]: [API for Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/0864cb07010642b3bde45a20de4975bc/f7457296d3774e75bc87af7042efa13c.html?q=brazil)

[^61]: [Operations for Purchase Orders \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/649d14483a984b788f3753ac88b37810.html?locale=en-US)

[^62]: [API_PURCHASEORDER_PROCESS_SRV - A_PurchaseOrder \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6b120435270a45c8b81b203e74c62aae/7955d657867b6264e10000000a4450e5.html)

[^63]:

[^64]: [Solved: API create outbound delivery purchase order - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-create-outbound-delivery-purchase-order/qaq-p/12359751)

[^65]: [SAP S/4 HANA OData v4 APIs available - Quick Refer... - SAP Community](https://community.sap.com/t5/financial-management-blog-posts-by-sap/sap-s-4-hana-odata-v4-apis-available-quick-reference-and-available-in-sap/ba-p/14328827)

[^66]: [SAP S/4HANA Sourcing and Procurement \| SAP Community](https://pages.community.sap.com/topics/s4hana/procurement)

[^67]: [Manage Purchase Orders App FAQ \| SAP S/4HANA Cloud for Sourcing and ...](https://pages.community.sap.com/topics/s4hana-cloud-sourcing-procurement/manage-purchase-orders-faq)

[^68]: [API for Outbound Delivery S/4HANA Cloud - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-for-outbound-delivery-s-4hana-cloud/qaq-p/12521632)

[^69]: [Outbound Delivery API S4HC - Create Delivery and t... - SAP Community](https://community.sap.com/t5/technology-q-a/outbound-delivery-api-s4hc-create-delivery-and-transmit-header-fields-value/qaq-p/12653732)

[^70]: [Material Documents - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/d4c919581bc30a02e10000000a44147b.html)

[^71]: [Operations for Material Document API \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/1aef4e402acd4c8b8ec2ea2bfda7715b.html)

[^72]: [OData API: Material Document - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/bfe185a3e1ea4fe0a39b12d0683853ff.html)

[^73]: [OData API \| SAP Help Portal](https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/odata-api)

[^74]: [Domain APIs (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/529fe34b88c14b6283fcb9680c29e99c/c16ab45f3212497a9ae77a5c9dcb77ea.html)

[^75]: [Create Material Documents \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/8bb0d08295044ee3af444b4f2a6e4457.html)

[^76]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/4bec9116ac56435ca1332e4a75998d51.html?locale=en-US)

[^77]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/PRODUCT_ID/2f36056ae9a044bba55bcbad204b7bc5/4bec9116ac56435ca1332e4a75998d51.html)

[^78]: [Create Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/ab6845012ee148ba9c2694648c2a0685.html?locale=en-US)

[^79]: [Retrieve Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/364944fb5b1246c7b4de26401b5f1f82.html)

[^80]: [Outbound Delivery – Read (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2f36056ae9a044bba55bcbad204b7bc5/fe294558c95b0946e10000000a441470.html)

[^81]: [Query Outbound Deliveries \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/d989130cf30b4184a978d8ca7c8a84b1.html)

[^82]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/c89eec80ec2043d980cb7b8c89e0a00a.html)

[^83]: [OData V4 API: Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f296651f454c4284ade361292c633d69/dbf882e32bac456eb506bc415f0d2df1.html)

[^84]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD_PE/af9ef57f504840d2b81be8667206d485/c89eec80ec2043d980cb7b8c89e0a00a.html)

[^85]: [API for Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/0864cb07010642b3bde45a20de4975bc/f7457296d3774e75bc87af7042efa13c.html?q=brazil)

[^86]: [Operations for Purchase Orders \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/649d14483a984b788f3753ac88b37810.html?locale=en-US)

[^87]: [API_PURCHASEORDER_PROCESS_SRV - A_PurchaseOrder \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6b120435270a45c8b81b203e74c62aae/7955d657867b6264e10000000a4450e5.html)

[^88]:

[^89]: [Solved: API create outbound delivery purchase order - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-create-outbound-delivery-purchase-order/qaq-p/12359751)

[^90]: [SAP S/4 HANA OData v4 APIs available - Quick Refer... - SAP Community](https://community.sap.com/t5/financial-management-blog-posts-by-sap/sap-s-4-hana-odata-v4-apis-available-quick-reference-and-available-in-sap/ba-p/14328827)

[^91]: [SAP S/4HANA Sourcing and Procurement \| SAP Community](https://pages.community.sap.com/topics/s4hana/procurement)

[^92]: [Manage Purchase Orders App FAQ \| SAP S/4HANA Cloud for Sourcing and ...](https://pages.community.sap.com/topics/s4hana-cloud-sourcing-procurement/manage-purchase-orders-faq)

[^93]: [API for Outbound Delivery S/4HANA Cloud - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-for-outbound-delivery-s-4hana-cloud/qaq-p/12521632)

[^94]: [Outbound Delivery API S4HC - Create Delivery and t... - SAP Community](https://community.sap.com/t5/technology-q-a/outbound-delivery-api-s4hc-create-delivery-and-transmit-header-fields-value/qaq-p/12653732)

[^95]: [Material Documents - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/d4c919581bc30a02e10000000a44147b.html)

[^96]: [Operations for Material Document API \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/1aef4e402acd4c8b8ec2ea2bfda7715b.html)

[^97]: [OData API: Material Document - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/bfe185a3e1ea4fe0a39b12d0683853ff.html)

[^98]: [OData API \| SAP Help Portal](https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/odata-api)

[^99]: [Domain APIs (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/529fe34b88c14b6283fcb9680c29e99c/c16ab45f3212497a9ae77a5c9dcb77ea.html)

[^100]: [Create Material Documents \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/8bb0d08295044ee3af444b4f2a6e4457.html)
