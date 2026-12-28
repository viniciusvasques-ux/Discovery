# D3 — bpd-gl28-v1-5.md

D3:L0001 | # BPD GL28 versão 1.5
D3:L0002 | > **Origem:** `originais/documentos/bpd-gl28-v1-5.docx` · **Tipo:** Documento convertido · **Método:** pandoc (docx para Markdown) · **Validação:** Pendente
D3:L0003 | **Limites desta conversão:** Imagens não descritas, salvo indicação.
D3:L0004 | ---
D3:L0005 | Versão 1.5 — Revisão de arquitetura logística e integrações
D3:L0006 | **Objetivo principal:** definir o GL28 como hub logístico corporativo para recebimento, armazenagem e abastecimento das demais plantas.
D3:L0007 | A importação é um dos cenários de suprimento do hub, assim como compras nacionais, transferências e compra e venda intercompany.
D3:L0008 | Fluxo de referência: necessidade aprovada no ECOPAN → geração do documento de abastecimento no SAP → suprimento do GL28 → execução física no SIGA → transporte/AWARE → recebimento no destino, com importação e nacionalização quando aplicáveis.
D3:L0009 | | **Campo** | **Valor** |
D3:L0010 | |---|---|
D3:L0011 | | Documento | BPD GL28 — Centro de Distribuição |
D3:L0012 | | Versão | V1.5 — Revisão WMS descentralizado |
D3:L0013 | | Base | BPD GL28 V0 + Quadro Comparativo — Material CD V2 |
D3:L0014 | | Escopo SAP | MM / SD / FI / CO / PS + BP/CVI + integração WMS |
D3:L0015 | | Sistemas | SAP S/4HANA, ECOPAN, APASSOS, SIGA, AWARE e sistemas satélites |
D3:L0016 | | Decisão de material | Código único + lote sem valoração + classificação ZORIGEM_FISCAL |
D3:L0017 | | Status | Blueprint funcional/configuracional — pontos pendentes identificados |
D3:L0018 | Nota de controle: este documento consolida os requisitos e propostas constantes das fontes fornecidas.
D3:L0019 | Onde a fonte não fecha uma configuração, a BPD identifica explicitamente como “A definir/validar”, evitando transformar hipótese em desenho definitivo.
D3:L0020 | # Controle de versão e premissas
D3:L0021 | | **Versão** | **Descrição** | **Origem** |
D3:L0022 | |---|---|---|
D3:L0023 | | V0 | BPD inicial, com fluxo de importação, GL28, STO, intercompany, BP/CVI, FI/CO/PS, testes e RACI. | BPD GL28 V0 |
D3:L0024 | | V1.0 | Revisão integral; detalhamento de configurações; integração das orientações de material gerido por lote; matriz de decisões, testes e governança. | BPD + Quadro Comparativo Material CD V2 |
D3:L0025 | | V1.1 | Retirada do planejamento automático e da integração descontinuada; redefinição do SIGA como WMS descentralizado responsável por posições e execução física, com movimentos MM contabilizados no SAP. | Revisão de arquitetura logística e integrações |
D3:L0026 | | V1.5 | Consolidação do GL28 como hub logístico, integração ECOPAN, cenários operacionais, catálogo de GAPs e tratamento dos débitos posteriores à MIGO como custo do CD, com lançamentos, bloqueios, rateio e critérios de aceite. | Atualização da versão e consolidação das revisões do documento |
D3:L0027 | ## Premissas funcionais consolidadas
D3:L0028 | - O CD GL28 é o hub logístico corporativo para recebimento, armazenagem e distribuição.
D3:L0029 | - A importação é um dos cenários de suprimento do hub GL28; o desenho também contempla compras nacionais, transferências e compra e venda intercompany para abastecimento das demais plantas.
D3:L0030 | - As necessidades serão formalizadas pelo processo de negócio das obras/SPEs e submetidas à aprovação antes da criação do documento de abastecimento.
D3:L0031 | - O abastecimento das SPEs/obras será suportado por demanda aprovada e transferência a partir do GL28.
D3:L0032 | - O cenário intercompany contempla STO, entrega/PGI, recebimento e, quando aplicável, compra e venda intercompany com pricing e faturamento.
D3:L0033 | - A solução de material deve manter um único código para materiais de mesma característica/aplicação e segregar a origem nacional/importada por lote.
D3:L0034 | - A alternativa funcional adotada para detalhamento é lote sem valoração + classificação ZORIGEM_FISCAL, com lote por recebimento.
D3:L0035 | ## Pontos que permanecem como decisão/validação
D3:L0036 | - Modelo exato das interfaces APASSOS (IDoc/API/middleware/arquivo) e respectivos campos.
D3:L0037 | - Desenho definitivo do processo de demanda aprovada e definição do documento de abastecimento aplicável a cada cenário.
D3:L0038 | - Lista final de tipos de material e obrigatoriedades por tipo.
D3:L0039 | - Regras fiscais definitivas, inclusive RET, CFOP, ICMS, IPI, II, AFRMM, CBS/IBS e tratamento de FCI.
D3:L0040 | - Regra de baixa de lotes: FIFO ou determinação orientada por DI/FCI.
D3:L0041 | - Tratamento de entrega com múltiplos lotes e geração do documento fiscal por subitem/lote.
D3:L0042 | - Contas contábeis finais e condições de pricing, após validação FI/Fiscal.
D3:L0043 | # Sumário executivo
D3:L0044 | | **Seção** | **Conteúdo** |
D3:L0045 | |---|---|
D3:L0046 | | 1 | Objetivo e escopo |
D3:L0047 | | 2 | Princípios e arquitetura |
D3:L0048 | | 3 | Estrutura organizacional |
D3:L0049 | | 4 | Cadastros mestres |
D3:L0050 | | 5 | Material gerido por lote — desenho alvo |
D3:L0051 | | 6 | Business Partner e CVI |
D3:L0052 | | 7 | Importação — fluxo ponta a ponta |
D3:L0053 | | 8 | Custo de importação e contabilização |
D3:L0054 | | 9 | Abastecimento orientado por demanda |
D3:L0055 | | 10 | STO e abastecimento |
D3:L0056 | | 11 | Compra e venda intercompany |
D3:L0057 | | 12 | Pricing e determinação de parceiros |
D3:L0058 | | 13 | Fiscal e rastreabilidade |
D3:L0059 | | 14 | Integrações e catálogo de GAPs/desenvolvimentos |
D3:L0060 | | 15 | FI/CO/PS e cenários operacionais passo a passo |
D3:L0061 | | 16 | Governança/RACI |
D3:L0062 | | 17 | Casos SIT/UAT |
D3:L0063 | | 18 | Matriz de rastreabilidade |
D3:L0064 | | 19 | Cutover e dados |
D3:L0065 | | 20 | Anexos e checklist |
D3:L0066 | # 1. Objetivo e Escopo
D3:L0067 | O objetivo principal deste documento é definir o GL28 como hub logístico corporativo de suprimentos, responsável por centralizar recebimento, armazenagem, disponibilidade e distribuição para as demais plantas.
D3:L0068 | Nesse modelo, a importação é um dos cenários de entrada do hub, ao lado das compras nacionais; as saídas abrangem transferências intra e intercompany e operações de compra e venda intercompany.
D3:L0069 | O escopo contempla ainda a integração do SAP S/4HANA com ECOPAN, APASSOS, SIGA, AWARE e sistemas satélites, desde a formalização da necessidade até a execução e a contabilização do abastecimento.
D3:L0070 | ## 1.1 Escopo funcional
D3:L0071 | | **Domínio** | **Incluído** |
D3:L0072 | |---|---|
D3:L0073 | | MM | Solicitação, compras internacionais, pedidos, recebimento, lote, estoque, custos complementares, STO |
D3:L0074 | | SD | Entrega, picking/saída, PGI, faturamento intercompany e determinação fiscal |
D3:L0075 | | FI | Contabilização de estoque, fornecedor, cliente, impostos, diferenças de preço/câmbio e MIRO |
D3:L0076 | | CO | Centro de lucro, objetos de custo e integração de resultados |
D3:L0077 | | PS | Integração com PEP/WBS das SPEs quando aplicável |
D3:L0078 | | BP/CVI | Fornecedor, cliente, áreas de compras/vendas e sincronização CVI |
D3:L0079 | | Comex | Proforma, pedido, booking, BL/AWB, packing list, commercial invoice, DI/DUIMP, LI/DUIMP, desembaraço e nacionalização |
D3:L0080 | | Integrações | APASSOS ↔ SAP, SAP ↔ SIGA, SAP ↔ AWARE e SAP ↔ satélites |
D3:L0081 | ## 1.2 Fora do escopo / pendências
D3:L0082 | Países específicos de origem (China, Europa, América Latina e demais fornecedores globais), arquitetura técnica final de middleware, mapeamentos campo a campo e parametrizações fiscais definitivas permanecem sujeitos à confirmação.
D3:L0083 | # 2. Princípios de solução e arquitetura
D3:L0084 | ## 2.1 Fluxo macro
D3:L0085 | Necessidade aprovada no ECOPAN → geração automática, conforme cenário, de ordem de transferência/STO ou pedido de compra → suprimento e disponibilidade no GL28 → execução física no SIGA → expedição e transporte/AWARE → recebimento na planta de destino → faturamento e MIRO quando houver compra e venda intercompany.
D3:L0086 | Para o cenário de importação, o fluxo de entrada inclui pedido internacional → embarque/documentos → desembaraço → nacionalização → entrada física no GL28 → estoque por lote/origem.
D3:L0087 | Assim, a importação integra o modelo do hub sem se confundir com seu objetivo principal.
D3:L0088 | ## 2.2 Sistemas
D3:L0089 | | **Sistema** | **Responsabilidade alvo** | **Integração** |
D3:L0090 | |---|---|---|
D3:L0091 | | SAP S/4HANA | Sistema transacional central: MM, SD, FI, CO, PS, BP/CVI, estoque e documentos de material | APASSOS, SIGA, AWARE e satélites |
D3:L0092 | | APASSOS | Eventos e documentos de comércio exterior/logística | APASSOS → SAP / SAP → APASSOS |
D3:L0093 | | Satélites | Consumo de dados mestre, logística e/ou fiscal conforme interface existente | SAP ↔ satélites |
D3:L0094 | | ECOPAN | Sistema emissor das necessidades aprovadas das obras, SPEs e plantas consumidoras | ECOPAN → SAP, com retorno de status, documento gerado e erros |
D3:L0095 | ## 2.3 Princípios de integração
D3:L0096 | - Priorizar APIs/objetos standard SAP quando disponíveis.
D3:L0097 | - Registrar necessidade de BAdI/enhancement somente quando a função standard não atender ao requisito.
D3:L0098 | - Para integração fiscal, validar necessidade de implementação em pontos específicos, inclusive cenários de NF Writer mencionados na BPD.
D3:L0099 | - Definir idempotência, chave externa, controle de reprocessamento, logs e monitoramento para cada interface.
D3:L0100 | - Manter o código único do material; origem fiscal será controlada no lote/classificação no CD.
D3:L0101 | # 3. Estrutura organizacional
D3:L0102 | | **Objeto** | **Definição necessária** | **Validações/configuração** |
D3:L0103 | |---|---|---|
D3:L0104 | | Company Code | Empresa responsável pela operação | Atribuição do centro; integração FI |
D3:L0105 | | Centro GL28 | Centro do CD | MM, estoque, valuation, shipping e integração WMS |
D3:L0106 | | Depósitos | Áreas físicas do CD | Storage Location; segregação operacional |
D3:L0107 | | Purchasing Organization | Organização de compras | Atribuição a company code/centros |
D3:L0108 | | Sales Organization | Organização para venda intercompany | Atribuição a company code |
D3:L0109 | | Distribution Channel | Canal de distribuição | Sales area |
D3:L0110 | | Division/Setor | Setor de atividade | Sales area |
D3:L0111 | | Shipping Point | Ponto de expedição | Determinação por centro/condições |
D3:L0112 | | Centro destino/SPE | Centros consumidores | Dados de demanda, STO, shipping e recebimento |
D3:L0113 | ## 3.1 Checklist de configuração
D3:L0114 | - Validar atribuição Company Code ↔ Plant GL28.
D3:L0115 | - Validar Storage Locations do CD.
D3:L0116 | - Definir Shipping Point do GL28.
D3:L0117 | - Definir Sales Organization/Distribution Channel/Division utilizados no intercompany.
D3:L0118 | - Definir Purchasing Organization e grupos de compras.
D3:L0119 | - Definir plantas receptoras e relações de abastecimento.
D3:L0120 | - Documentar combinações permitidas GL28 → SPE/obra.
D3:L0121 | # 4. Cadastros Mestres
D3:L0122 | ## 4.1 Material Master
D3:L0123 | O cadastro deve suportar tipos de material, unidades internacionais e conversões, textos em língua estrangeira quando necessários, origem, utilização, FCI, centro de lucro, valorização e dados específicos do GL28.
D3:L0124 | | **Bloco** | **Dados/Configuração** | **Regra alvo** |
D3:L0125 | |---|---|---|
D3:L0126 | | Basic Data | Descrição, UoM base, unidades alternativas, conversões | Manter padrão corporativo; evitar duplicidade |
D3:L0127 | | Purchasing | Grupo de compras, dados de pedido, tolerâncias conforme política | Preenchimento conforme processo de importação |
D3:L0128 | | Abastecimento | Parâmetros de compras, disponibilidade e integração WMS aplicáveis | Definir por família e fluxo de abastecimento aprovado |
D3:L0129 | | Plant/Storage | Centro, depósito, localização | Ativar lote no GL28 conforme estratégia |
D3:L0130 | | Accounting | Valuation class, price control, valuation area | Preço/custo único por material e centro |
D3:L0131 | | Sales | Sales org/channel, tax classification, item category relevance | Necessário para venda intercompany |
D3:L0132 | | Foreign Trade/Fiscal | Origem, NCM e dados fiscais aplicáveis | Derivação/integração conforme fiscal |
D3:L0133 | | Profitability | Centro de lucro e objetos de CO | Validar determinação automática |
D3:L0134 | ## 4.2 Tipo de material
D3:L0135 | Os tipos efetivamente utilizados devem ser confirmados no MDM. Para cada tipo, a BPD deve registrar: telas obrigatórias, views permitidas, faixa de numeração, controle de lote, valuation class, procurement type, campos fiscais e regras de criação.
D3:L0136 | ## 4.3 ZMAT
D3:L0137 | Caso exista o tipo ZMAT, deve ser levantado seu comportamento atual e comparado ao standard. Nenhum comportamento customizado deve ser assumido sem evidência do ambiente.
D3:L0138 | # 5. Material gerido por lote — desenho alvo
D3:L0139 | A necessidade consolidada é: separar estoque por origem nacional x importado, manter um único código para materiais de mesma característica/aplicação e preservar a chave operacional material + centro nos sistemas satélites.
D3:L0140 | O quadro comparativo avaliou cinco alternativas. fileciteturn0file1L31-L40
D3:L0141 | ## 5.1 Decisão funcional
D3:L0142 | Adota-se como desenho-alvo a alternativa D: \*\*lote sem valoração + classificação ZORIGEM_FISCAL, com lote por recebimento\*\*, permitindo determinação automática de lote e rastreabilidade por DI/FCI.
D3:L0143 | Essa alternativa mantém código único, preço médio móvel único e chave de custo material + centro, enquanto a origem fiscal fica disponível no lote. fileciteturn0file1L66-L68
D3:L0144 | | **Elemento** | **Configuração alvo** |
D3:L0145 | |---|---|
D3:L0146 | | Código material | Único para mesma característica/aplicação |
D3:L0147 | | Valoração | Valoração única por material e centro |
D3:L0148 | | Gestão de lote | Ativada no centro GL28 |
D3:L0149 | | Lote | Preferencialmente um lote por recebimento |
D3:L0150 | | Origem | Classificação de lote ZORIGEM_FISCAL |
D3:L0151 | | Valores de classificação | NACIONAL / IMPORTADO |
D3:L0152 | | DI/FCI | Atributos do lote ou referências vinculadas, conforme desenho fiscal |
D3:L0153 | | Determinação | Automática sempre que possível |
D3:L0154 | | Baixa | FIFO ou regra orientada por DI/FCI, a validar |
D3:L0155 | | SPE/obra | Sem lote, salvo requisito posterior |
D3:L0156 | | Fiscal | Regra de CFOP/ICMS e demais tributos derivada da origem/lote no processo de faturamento |
D3:L0157 | ## 5.2 Comparativo das alternativas
D3:L0158 | | **Alternativa** | **Síntese** | **Tratamento na BPD** |
D3:L0159 | |---|---|---|
D3:L0160 | | A — Dois códigos | Fiscal simples, mas duplica BOM/PS/WBS/dados mestres e aumenta o impacto nos sistemas satélites. | Não adotada |
D3:L0161 | | D — Lote classificado | Código único, lote por recebimento e rastreabilidade por DI/FCI. | \*\*Desenho alvo\*\* |
D3:L0162 | | E — Lote fixo | Simples, mas perde granularidade por DI e exige controle adicional para impedir lote incorreto. | Alternativa condicionada a compliance |
D3:L0163 | ## 5.3 Configurações SAP necessárias
D3:L0164 | - Ativar gestão de lote no material/centro GL28 (referência funcional: MARC-XCHPF).
D3:L0165 | - Definir estratégia de criação de lote: lote interno no recebimento, salvo exceções de processo.
D3:L0166 | - Definir classificação de lote e característica ZORIGEM_FISCAL.
D3:L0167 | - Definir domínio/valores controlados: NACIONAL e IMPORTADO; outros valores somente mediante governança.
D3:L0168 | - Definir características adicionais necessárias: DI, data de recebimento, fornecedor, país de origem, FCI quando aplicável, NCM/origem fiscal conforme solução fiscal.
D3:L0169 | - Configurar determinação automática de lote para entradas e saídas conforme estratégia aprovada.
D3:L0170 | - Definir procedimento para split de lote em entregas.
D3:L0171 | - Definir regra para impedir mistura indevida de origens em documentos fiscais.
D3:L0172 | - Validar comportamento do lote em STO, delivery, execução WMS, PGI, faturamento e integrações.
D3:L0173 | ## 5.4 Regra de negócio do lote
D3:L0174 | 1. Recebimento de material importado no GL28 cria/atribui lote de recebimento e classifica ZORIGEM_FISCAL = IMPORTADO.
D3:L0175 | 2. Recebimento de material nacional cria/atribui lote e classifica ZORIGEM_FISCAL = NACIONAL.
D3:L0176 | 3. O estoque físico permanece consolidado por código, mas os saldos são rastreáveis por lote.
D3:L0177 | 4. Na saída para uma SPE/obra, o sistema deve determinar lote sem exigir escolha manual sempre que a regra puder ser automatizada.
D3:L0178 | 5. Se a saída envolver mais de um lote, o delivery deve refletir os subitens/lotes necessários para preservar a rastreabilidade fiscal.
D3:L0179 | 6. O faturamento deve receber a informação do lote/origem necessária para determinação de CFOP, ICMS e demais regras.
D3:L0180 | ## 5.5 Controles e exceções
D3:L0181 | O quadro comparativo alerta que a diferenciação fiscal da alternativa D é customizada e que, se a entrega misturar origens, o faturamento deve gerar item/subitem por lote para não perder CHARG. A regra FIFO pode não ser suficiente quando houver exigência de baixa por DI. fileciteturn0file1L66-L68
D3:L0182 | # 6. Business Partner e CVI
D3:L0183 | ## 6.1 Papéis necessários
D3:L0184 | | **Ator** | **BP Role** | **Aplicação** |
D3:L0185 | |---|---|---|
D3:L0186 | | Fornecedor empresa | FLVN00 | Dados gerais/contabilidade do fornecedor |
D3:L0187 | | Fornecedor compras | FLVN01 | Área de compras e dados de procurement |
D3:L0188 | | Cliente empresa | FLCU00 | Dados gerais/contabilidade do cliente |
D3:L0189 | | Cliente vendas | FLCU01 | Sales Area e dados de vendas |
D3:L0190 | | GL28 como fornecedor | FLVN00/FLVN01 | Cenário de abastecimento/intercompany |
D3:L0191 | | GL28 como cliente | FLCU00/FLCU01 | Cenário de compra/venda intercompany |
D3:L0192 | | Fornecedor internacional | FLVN00/FLVN01 | VAT, país, moeda, dados de compras e pagamento |
D3:L0193 | | Transportador/despachante | Papel a definir | Conforme necessidade de documentos/eventos |
D3:L0194 | ## 6.2 Sales Area
D3:L0195 | Para clientes relevantes ao intercompany, ampliar BP com Sales Organization, Distribution Channel e Division/Setor de atividade.
D3:L0196 | Validar também condições de pagamento, pricing procedure relevante, incoterms e partner functions.
D3:L0197 | ## 6.3 CVI
D3:L0198 | Validar sincronização BP ↔ fornecedor/cliente e consistência das tabelas/objetos citados na BPD: BUT000, CVI_VEND_LINK, CVI_CUST_LINK, LFA1 e KNA1.
D3:L0199 | # 7. Processo de Importação — fluxo ponta a ponta
D3:L0200 | ## 7.1 Fluxo
D3:L0201 | | **Etapa** | **Entrada** | **Documento/Objeto** | **Saída/Controle** |
D3:L0202 | |---|---|---|---|
D3:L0203 | | Necessidade | Demanda/planejamento | PR ou processo de sourcing | Necessidade aprovada |
D3:L0204 | | Sourcing | Fornecedor homologado | Cotação/negociação | Fornecedor selecionado |
D3:L0205 | | Pedido | Dados comerciais | PO — ME21N/Fiori | Pedido internacional |
D3:L0206 | | Adiantamento | Proforma | Solicitação de adiantamento | Controle FI |
D3:L0207 | | Embarque | Booking | Evento APASSOS | Status de embarque |
D3:L0208 | | Transporte | BL/AWB | Documento APASSOS | Rastreabilidade |
D3:L0209 | | Documentos | Packing List / Commercial Invoice | Documentos APASSOS | Base para desembaraço |
D3:L0210 | | Aduana | DI/DUIMP / LI/DUIMP | Documento aduaneiro | Desembaraço |
D3:L0211 | | Nacionalização | Impostos/custos | Processo Comex/FI/MM | Mercadoria nacionalizada |
D3:L0212 | | Recebimento | Material + documentos | MIGO/101 | Estoque GL28 por lote |
D3:L0213 | | Custos | Frete/seguro/taxas etc. | Landed cost/MIRO/lançamentos | Custos aplicáveis ao material até a MIGO; débitos posteriores ao custo do CD, em centro de custo a definir e com posterior rateio |
D3:L0214 | | Disponibilidade | Estoque nacionalizado | Validação de saldo SAP e posição no SIGA | Abastecimento liberado |
D3:L0215 | ## 7.2 Pedido internacional
D3:L0216 | ME21N ou app Fiori equivalente.
D3:L0217 | O pedido deve suportar, conforme o processo, país de origem, Incoterm, moeda, câmbio, textos/formulários em língua estrangeira, porto de embarque e porto de destino.
D3:L0218 | Esses campos devem ser definidos como obrigatórios apenas quando o processo realmente os exigir.
D3:L0219 | ## 7.3 Documentos APASSOS
D3:L0220 | O desenho deve contemplar Proforma Invoice, Booking, BL/AWB, Packing List, Commercial Invoice, DI/DUIMP e LI/DUIMP. Cada evento deve possuir chave de correlação com PO/item/material e mecanismo de reprocessamento.
D3:L0221 | ## 7.4 Nacionalização
D3:L0222 | A nacionalização é o ponto de transição entre o processo aduaneiro e a disponibilidade de estoque no GL28. O desenho definitivo de documentos e lançamentos deve ser validado com Comex, Fiscal e FI.
D3:L0223 | ## 7.5 Entrada física
D3:L0224 | MIGO, movimento 101, com apropriação dos custos aplicáveis. O lote deve ser criado/determinado e classificado no recebimento, preservando a origem.
D3:L0225 | # 8. Composição do custo de importação e contabilização
D3:L0226 | ## 8.1 Componentes
D3:L0227 | | **Componente** | **Tratamento a definir/configurar** |
D3:L0228 | |---|---|
D3:L0229 | | FOB | Base do valor da mercadoria |
D3:L0230 | | Frete internacional | Custo complementar conforme Incoterm/processo |
D3:L0231 | | Seguro | Custo complementar quando aplicável |
D3:L0232 | | II | Imposto de importação — regra fiscal |
D3:L0233 | | IPI | Imposto conforme classificação e operação |
D3:L0234 | | ICMS | Imposto conforme legislação/operação |
D3:L0235 | | AFRMM | Custo/tributo quando aplicável |
D3:L0236 | | Despesas portuárias | Custo complementar |
D3:L0237 | | Despachante | Custo/serviço associado |
D3:L0238 | | CBS/IBS | A tratar conforme legislação e desenho fiscal vigente no projeto |
D3:L0239 | A BPD original orienta que os valores sejam tratados como custos complementares e avalia concentrar despesas em condições de pricing de importação para refletir cada componente.
D3:L0240 | O desenho final deve definir se cada componente será condição de preço, planned delivery cost, lançamento separado ou combinação, evitando dupla apropriação. fileciteturn0file0L213-L224
D3:L0241 | ## 8.2 Contabilizações a validar
D3:L0242 | | **Evento** | **Objeto SAP** | **Pontos de validação** |
D3:L0243 | |---|---|---|
D3:L0244 | | Recebimento | MIGO 101 | Estoque/GRIR, valuation class, lote |
D3:L0245 | | Invoice fornecedor | MIRO | GRIR, fornecedor, planned/unplanned delivery costs; débitos posteriores à MIGO destinados ao centro de custo do CD, sem incorporação ao material |
D3:L0246 | | Saída/PGI | VL02N | Estoque, COGS/conta de saída, lote |
D3:L0247 | | Faturamento | VF01 | Receita, impostos, cliente/intercompany |
D3:L0248 | | Diferença de preço | FI/MM | Conta específica e política de tolerância |
D3:L0249 | | Diferença cambial | FI | Contas de variação e momento de reconhecimento |
D3:L0250 | ## 8.3 Contas
D3:L0251 | Devem ser definidas e documentadas contas para estoque (BSX), GR/IR, diferenças de preço, variação cambial, impostos e receitas/despesas intercompany.
D3:L0252 | A BPD original exige também tratamento de conta de diferença de preços e diferenças cambiais. fileciteturn0file0L458-L462
D3:L0253 | ## 8.4 Débitos posteriores à MIGO — custo do CD e rateio
D3:L0254 | O lançamento da MIGO é o marco de encerramento da incorporação de débitos posteriores ao material recebido.
D3:L0255 | Valores complementares que chegarem após esse marco não devem aumentar o valor do estoque nem o custo do material; devem compor o custo do CD GL28, com lançamento em centro de custo a ser definido e posterior rateio.
D3:L0256 | O bloqueio deve impedir a destinação ao material, e não o reconhecimento do valor no objeto de custo correto.
D3:L0257 | FI/CO deverá definir contas, centro de custo, destinatários, critérios e periodicidade do rateio, mantendo a rastreabilidade entre origem da despesa, pedido/recebimento, lançamento e rateio.
D3:L0258 | Esta regra não constitui bloqueio geral de faturas na MIRO.
D3:L0259 | ### 8.4.1 Modelo de lançamentos contábeis
D3:L0260 | Modelo funcional baseado na regra de negócio informada, sujeito à aprovação Contábil/Fiscal antes da implantação.
D3:L0261 | A data de chegada da cobrança não determina, isoladamente, seu tratamento contábil: separar custos já reconhecidos na MIGO de valores incrementais ainda não reconhecidos.
D3:L0262 | Não duplicar custos provisionados nem alterar políticas de reconhecimento de estoques por hipótese.
D3:L0263 | As denominações abaixo são funcionais, não códigos de contas ou objetos cadastrados.
D3:L0264 | Validar contas, tributos, competência, edição/release e canal de lançamento.
D3:L0265 | | Evento | Débito | Crédito | Objeto e controle |
D3:L0266 | |---|---|---|---|
D3:L0267 | | Valor incremental posterior à MIGO, não reconhecido anteriormente | Despesa/custo operacional do CD, por natureza, pelo valor não recuperável; tributos recuperáveis em conta própria somente se validados pelo Fiscal | Fornecedor/contas a pagar, pelo total da obrigação | Centro de custo do CD obrigatório na despesa.
D3:L0268 | Débitos totais = créditos totais; nenhuma parcela incremental destinada ao estoque, ao preço do material ou à diferença de preço que resulte em revalorização. |
D3:L0269 | | Liquidação de custo já reconhecido/provisionado na MIGO | Conta de compensação/provisão correspondente, até o saldo efetivamente reconhecido | Fornecedor/contas a pagar | Não reconhecer novamente despesa nem estoque pelo valor já provisionado. Excedente positivo não reconhecido segue a linha anterior.
D3:L0270 | Diferenças negativas, câmbio e tributos exigem análise específica FI/Fiscal. |
D3:L0271 | | Pagamento da obrigação | Fornecedor/contas a pagar | Banco/conta de compensação de pagamento conforme desenho de Tesouraria | Compensar a obrigação sem nova apropriação de custo; retenções e diferenças tratadas separadamente conforme configuração aprovada. |
D3:L0272 | | Rateio CO do custo incremental aprovado | Objetos receptores de custo aprovados, pela parcela alocada | Centro de custo emissor do CD, pelo mesmo total alocado | Distribuição preserva natureza primária; assessment utiliza elemento secundário e não preserva o detalhamento original no receptor.
D3:L0273 | Escolher um método na especificação. Rateio não cria fornecedor, pagamento ou custo adicional consolidado, nem capitaliza material. |
D3:L0274 | | Estorno/correção | Inversão das partidas do documento original | Inversão das partidas do documento original | Referenciar documento e motivo, com aprovação. Se já rateado, reverter/corrigir também a alocação correspondente antes da reexecução; não duplicar custo nem liberar capitalização por estorno operacional. |
D3:L0275 | ### 8.4.2 Bloqueios e desenho técnico a validar
D3:L0276 | A contabilização efetiva do recebimento no SAP — MIGO ou canal integrado equivalente — fecha a incorporação de novos débitos ao material para o recebimento associado.
D3:L0277 | Registrar pedido/item, documento material/exercício/item, lote, data/hora do evento e referência externa.
D3:L0278 | Antes da contabilização da cobrança, reler esse estado e simular as partidas: rejeitar a parcela incremental destinada ao material; permitir sua apropriação ao custo do CD apenas com conta e centro de custo válidos e aprovação.
D3:L0279 | Não utilizar bloqueio de pagamento como substituto desse erro de contabilização, pois o custo indevido já teria sido registrado.
D3:L0280 | Pré-registros podem permanecer pendentes para correção, sem contabilização definitiva.
D3:L0281 | A documentação SAP admite custos não planejados em conta contábil separada e compensação de custos planejados reconhecidos no recebimento.
D3:L0282 | Avaliar configuração standard antes de desenvolver.
D3:L0283 | Essa possibilidade não comprova um bloqueio temporal automático por MIGO nem centro de custo derivado no ambiente: validar a extensão necessária e os canais suportados.
D3:L0284 | Impedir distribuição incremental aos itens de material, lançamentos diretos que contornem a regra e alterações retroativas de condições com esse efeito, preservando a fatura original e a liquidação de provisões legítimas.
D3:L0285 | Para recebimentos parciais, correlacionar a cobrança à parcela recebida; referência ambígua, indisponibilidade de consulta, cadastro incompleto ou concorrência impede contabilização até resolução.
D3:L0286 | Retrodatação e reenvio não podem contornar o fechamento; estorno da MIGO não o reabre automaticamente.
D3:L0287 | O bloqueio é de valoração, não de movimentação física nem de pagamento autorizado.
D3:L0288 | # 9. Abastecimento orientado por demanda
D3:L0289 | ## 9.1 Demanda
D3:L0290 | Não haverá planejamento automático de necessidades. A demanda de materiais será formalizada e aprovada pelo processo de negócio definido para as obras/SPEs e dará origem aos documentos de abastecimento aplicáveis.
D3:L0291 | ## 9.2 Processamento
D3:L0292 | | **Cenário** | **Entrada** | **Tratamento** | **Resultado esperado** |
D3:L0293 | |---|---|---|---|
D3:L0294 | | Demanda de obra/SPE | Solicitação aprovada | Criação ou conversão controlada do documento de abastecimento | STO ou documento definido para o cenário |
D3:L0295 | | Material disponível no GL28 | Demanda aprovada e estoque disponível | Reserva/alocação e entrega para execução no SIGA | Ordem de execução no WMS e posterior movimentação MM |
D3:L0296 | | Material indisponível | Demanda aprovada sem saldo | Encaminhamento ao processo de compras ou importação | PR/PO conforme governança de suprimentos |
D3:L0297 | # 10. STO Intercompany e abastecimento
D3:L0298 | ## 10.1 Fluxo alvo
D3:L0299 | SPE/obra formaliza a demanda aprovada → criação do STO → entrega → envio ao SIGA para execução física → confirmação do WMS → contabilização da saída no SAP MM → transporte → recebimento no destino.
D3:L0300 | Não haverá etapa de planejamento automático de necessidades.
D3:L0301 | ## 10.2 Configuração STO
D3:L0302 | | **Configuração** | **Necessidade** |
D3:L0303 | |---|---|
D3:L0304 | | Planta fornecedora | GL28 |
D3:L0305 | | Planta receptora | SPE/centro destino |
D3:L0306 | | Tipo de STO | Definir cenário intercompany vs intra-company |
D3:L0307 | | Tipo de entrega | Determinar automaticamente conforme combinação de STO/centros |
D3:L0308 | | Shipping Point | Determinação no GL28 |
D3:L0309 | | Movimentos | Definir goods issue/receiving conforme cenário |
D3:L0310 | | Lote | Determinação automática no GL28 |
D3:L0311 | | Pricing/faturamento | Aplicável quando STO intercompany com venda |
D3:L0312 | | Partner determination | Fornecedor/cliente conforme cenário |
D3:L0313 | | Impostos | Determinação a partir de origem, destino, material, operação e lote |
D3:L0314 | ## 10.3 Determinações automáticas
D3:L0315 | Configurar e testar a cadeia de determinação: tipo de documento de STO → fornecedor/cliente → delivery → shipping point → picking → PGI → recebimento → faturamento, quando aplicável.
D3:L0316 | ## 10.4 Lote no STO
D3:L0317 | O lote deve ser transportado do GL28 ao destino. Caso o destino não seja gerido por lote, a informação deve continuar disponível no documento/interface quando necessária para rastreabilidade fiscal ou auditoria.
D3:L0318 | # 11. Processo de Compra e Venda Intercompany
D3:L0319 | ## 11.1 Fluxo
D3:L0320 | Quando o abastecimento exigir operação comercial intercompany, a transação deve ser tratada como processo integrado MM + SD + FI: documento de compra/necessidade → entrega → PGI → faturamento intercompany → MIRO/contabilização no receptor.
D3:L0321 | ## 11.2 Dados essenciais
D3:L0322 | | **Objeto** | **Dados** |
D3:L0323 | |---|---|
D3:L0324 | | Fornecedor/cliente | BP + CVI + funções de parceiro |
D3:L0325 | | Sales Area | Org. Vendas + Canal + Setor |
D3:L0326 | | Material | Código único + origem/lote |
D3:L0327 | | Delivery | Centro, shipping point, lote, quantidade |
D3:L0328 | | PGI | Movimento de saída e redução do estoque |
D3:L0329 | | Billing | Pricing, impostos, parceiro, referência à entrega |
D3:L0330 | | MIRO | Invoice verification e contabilização |
D3:L0331 | ## 11.3 Controles
D3:L0332 | - Evitar duplicidade de faturamento para uma mesma entrega.
D3:L0333 | - Validar referência PO → STO → Delivery → Billing → MIRO.
D3:L0334 | - Preservar CHARG/lote durante o fluxo.
D3:L0335 | - Validar tratamento fiscal da origem importada.
D3:L0336 | - Controlar diferenças de preço/câmbio.
D3:L0337 | # 12. Pricing, transfer price e determinação de parceiros
D3:L0338 | ## 12.1 Pricing
D3:L0339 | O desenho deve suportar Transfer Price, Markup e IC Profit, conforme política corporativa. As condições devem ser separadas de modo a permitir auditoria e manutenção.
D3:L0340 | | **Componente** | **Definição** |
D3:L0341 | |---|---|
D3:L0342 | | Transfer Price | Valor-base da transferência entre empresas |
D3:L0343 | | Markup | Margem adicional conforme política |
D3:L0344 | | IC Profit | Margem/lucro intercompany |
D3:L0345 | | Frete | Quando incluído no preço/condição |
D3:L0346 | | Tributos | Determinação fiscal conforme cenário |
D3:L0347 | | Condições de origem | Regra associada ao lote/classificação |
D3:L0348 | ## 12.2 Partner determination
D3:L0349 | Definir funções de parceiro para fornecedor, cliente, sold-to, ship-to, payer e bill-to conforme o cenário. A determinação deve ser testada em BP, STO, delivery e billing.
D3:L0350 | # 13. Fiscal, origem e rastreabilidade
D3:L0351 | ## 13.1 Origem importado x nacional
D3:L0352 | O quadro comparativo estabelece como premissa a necessidade de segregação do estoque por origem e a aplicação de RET nas operações comerciais com material importado, mantendo um único código para materiais equivalentes. fileciteturn0file1L31-L40
D3:L0353 | ## 13.2 Regra de ICMS 4% — referência do documento fonte
D3:L0354 | O material de origem fornecido registra a Resolução do Senado Federal nº 13/2012 e o Convênio ICMS 38/2013 como base da operação interestadual a 4%, condicionada, entre outros pontos, à mercadoria com similar nacional, conteúdo de importação \> 40%, operação interestadual e ausência de industrialização que resulte em produto com NCM diferente.
D3:L0355 | fileciteturn0file1L137-L149
D3:L0356 | A aplicação tributária deve ser validada pelo Fiscal para o cenário real e para a legislação vigente na data de implantação.
D3:L0357 | A BPD não deve transformar a referência legal em regra universal sem avaliar NCM, origem, industrialização, UF, operação e demais exceções.
D3:L0358 | ## 13.3 FCI
D3:L0359 | A fonte destaca que FCI é relevante para material industrializado com conteúdo importado e que a revenda de importado sem industrialização possui tratamento distinto.
D3:L0360 | Portanto, o modelo de lote deve permitir granularidade suficiente para o cenário em que DI/FCI realmente seja necessário. fileciteturn0file1L127-L130
D3:L0361 | ## 13.4 Condição fiscal no faturamento
D3:L0362 | A regra fiscal deverá considerar, no mínimo: material, origem do lote, UF origem/destino, operação, NCM, industrialização, classificação fiscal e demais parâmetros aplicáveis.
D3:L0363 | O desenho D pressupõe customização fiscal concentrada no faturamento/ISTO, mantendo a classificação do lote como fonte da origem.
D3:L0364 | # 14. Integrações APASSOS, SIGA, AWARE e satélites
D3:L0365 | ## 14.1 Catálogo de interfaces
D3:L0366 | | **Interface** | **Direção** | **Conteúdo mínimo** | **Controles** |
D3:L0367 | |---|---|---|---|
D3:L0368 | | APASSOS — PO/documentos | APASSOS → SAP | PO, booking, BL/AWB, packing, invoice, DI/DUIMP, LI/DUIMP | Chave externa, status, duplicidade |
D3:L0369 | | SAP — eventos | SAP → APASSOS | PO/status, recebimento, estoque, eventos definidos | ACK, reprocessamento |
D3:L0370 | | ECOPAN — necessidades | ECOPAN ↔ SAP | Necessidade aprovada, versão, material, planta, quantidade e cenário; retorno de STO/ordem de transferência ou pedido de compra | Idempotência, decisão de cenário, alçada, correlação e reprocessamento |
D3:L0371 | | SAP — satélites | SAP ↔ satélites | Material, estoque, documentos, fiscal conforme interface | Reconciliação e logs |
D3:L0372 | [imagem: image1.png, não processada][imagem: image2.png, não processada][imagem: image3.png, não processada]
D3:L0373 | Figura 14-1 — Fluxos detalhados do WMS descentralizado: inbound, movimentação interna, outbound, inventário, contabilização MM, transporte, reconciliação e tratamento de erros
D3:L0374 | ## 14.2 Integração ECOPAN → SAP para necessidades e documentos de abastecimento
D3:L0375 | A integração ECOPAN → SAP deve ser incorporada ao desenho central do hub GL28. O contrato já definido para envio de necessidades — identificação externa, versão, material, centro/obra, quantidade, unidade, datas, validações, retorno, idempotência, auditoria e reprocessamento — será mantido como fluxo-base.
D3:L0376 | A partir dele, serão disponibilizadas duas aplicações do mesmo padrão de integração, com contratos e monitoramento segregados: (a) geração automática de ordem de transferência/STO quando o abastecimento ocorrer a partir do estoque do GL28; e (b) geração automática de pedido de compra quando a necessidade exigir aquisição para o GL28 ou, conforme regra aprovada, atendimento direto da planta.
D3:L0377 | O ECOPAN permanece como autoridade da necessidade e de sua versão; o SAP permanece como autoridade sobre dados mestres, disponibilidade, determinação do cenário e documentos resultantes.
D3:L0378 | | Fluxo ECOPAN | Condição de aplicação | Documento SAP esperado | Retorno ao ECOPAN |
D3:L0379 | |---|---|---|---|
D3:L0380 | | Necessidade para transferência | Material disponível ou planejado no GL28 e relação de abastecimento válida | Ordem de transferência/STO, intra ou intercompany conforme centro e empresa | Número/item, status, versão e mensagens |
D3:L0381 | | Necessidade para compra | Ausência de saldo/cobertura no GL28 ou regra de aquisição definida para a planta | Pedido de compra ou solicitação de compra, conforme governança e alçadas | Número/item, status de aprovação, versão e mensagens |
D3:L0382 | ## 14.2 Interface SAP / CD ↔ AWARE
D3:L0383 | O AWARE atua como camada de logística de atendimento do CD, recebendo informações dos documentos gerados no SAP para suportar a preparação, o acompanhamento e a confirmação das coletas, entregas e transferências destinadas às obras.
D3:L0384 | A integração deve manter a correlação entre pedido/STO, entrega, centro GL28, obra de destino, material, quantidade e status logístico.
D3:L0385 | **Direção SAP/CD → AWARE:** disponibilizar número e item do pedido ou STO, entrega, centro e depósito de origem, obra/centro de destino, material, descrição, quantidade, unidade de medida, lote quando aplicável, datas planejadas, prioridade, transportador e referências fiscais ou logísticas necessárias ao atendimento.
D3:L0386 | **Direção AWARE → SAP/CD:** retornar aceite do documento, agendamento, início e conclusão de coleta, expedição, entrega na obra, ocorrência, recusa, entrega parcial, comprovante de entrega e confirmação de transferência, com data/hora, identificador externo e motivo de exceção.
D3:L0387 | **Controles obrigatórios:** chave única de correlação por documento e item; idempotência; confirmação de recebimento; versionamento de alterações; bloqueio de duplicidade; tratamento de cancelamento e estorno; fila de reprocessamento; monitoramento por status; trilha de auditoria; reconciliação diária entre entregas SAP e atendimentos AWARE; e SLA para mensagens com erro.
D3:L0388 | ### 14.2.1 Arquitetura e padrão de integração do AWARE
D3:L0389 | A integração deve privilegiar serviços A2X síncronos do SAP S/4HANA, publicados e governados pelo SAP Gateway ou por uma camada de middleware.
D3:L0390 | Para consulta e manutenção de entregas de saída, o serviço standard **API_OUTBOUND_DELIVERY_SRV_0002** suporta leitura, criação, alteração e exclusão; a criação pode referenciar pedido de venda, STO, acordo de remessas ou pedido de devolução.
D3:L0391 | O serviço expõe cabeçalho, itens, fluxo de documentos, parceiros, endereços, textos, unidades de manuseio e números de série.[SAP Help Portal — Outbound Delivery (A2X)](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/4bec9116ac56435ca1332e4a75998d51.html?locale=en-US)[^1][^2][^3][^4][^5][^6][^7][^8][^9][^10][^11][^12][^13][^14][^15][^16][^17][^18][^19][^20][^21][^22][^23][^24][^25]
D3:L0392 | O fluxo recomendado é: (1) SAP cria ou disponibiliza a entrega vinculada ao STO; (2) middleware consulta a entrega e transforma o conteúdo para o contrato canônico do AWARE; (3) AWARE confirma aceite e evolução logística; (4) somente eventos autorizados disparam atualização no S/4HANA.
D3:L0393 | A criação de entrega via API deve usar referência ao documento precedente; a documentação standard informa que não é suportada criação de entrega sem documento de referência e que, havendo split de entrega, a lista completa deve ser obtida nas mensagens de resposta.[SAP Help Portal — Create Outbound Delivery](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/ab6845012ee148ba9c2694648c2a0685.html?locale=en-US)[^26][^27][^28][^29][^30][^31][^32][^33][^34][^35][^36][^37][^38][^39][^40][^41][^42][^43][^44][^45][^46][^47][^48][^49][^50]
D3:L0394 | ### 14.2.2 Operações AWARE e mapeamento mínimo
D3:L0395 | | Evento | Operação standard sugerida | Dados principais | Regra |
D3:L0396 | |---|---|---|---|
D3:L0397 | | Consultar entrega/STO | GET em Outbound Delivery, com expansão de itens | DeliveryDocument, item, referência STO, centro, depósito, material, lote, quantidade, unidade, datas, parceiro e destino | Preferir consulta por chave; para cargas incrementais, filtrar e paginar |
D3:L0398 | | Criar entrega | POST em A_OutbDeliveryHeader com documento precedente | ReferenceSDDocument, item de referência, ShippingPoint e quantidade | Somente se o ownership da criação for atribuído à integração |
D3:L0399 | | Atualizar atributos permitidos | PATCH com controle de concorrência | Datas, textos ou campos liberados pela API/release | Não assumir que todo campo de leitura aceita escrita |
D3:L0400 | | Confirmar mercadoria | POST em API_MATERIAL_DOCUMENT_SRV | GoodsMovementCode, datas, referência, material, centro, depósito, lote, quantidade e documento precedente | Usar somente para o movimento aprovado no desenho e nunca para mera confirmação logística |
D3:L0401 | Para leitura de uma entrega, a API permite GET por número e expansão dos itens.
D3:L0402 | Consultas em massa podem usar filtros, limites e ordenação, respeitando as entidades acessíveis diretamente e as navegações disponibilizadas.[SAP Help Portal — Retrieve Outbound Delivery](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/364944fb5b1246c7b4de26401b5f1f82.html)[SAP Help Portal — Query Outbound Deliveries](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/d989130cf30b4184a978d8ca7c8a84b1.html)[^51][^52][^53][^54][^55][^56][^57][^58][^59][^60][^61][^62][^63][^64][^65][^66][^67][^68][^69][^70][^71][^72][^73][^74][^75]
D3:L0403 | ## 14.3 Interface SAP S/4HANA ↔ SIGA — WMS descentralizado
D3:L0404 | **Validação documental:** as referências SAP desta seção foram confirmadas no SAP Help Portal.
D3:L0405 | Não foi localizada documentação pública oficial verificável do SIGA específico deste projeto que comprove endpoints, autenticação, payloads ou capacidades de integração.
D3:L0406 | Portanto, o papel do SIGA como WMS descentralizado e o contrato de interface descritos abaixo são requisitos de arquitetura do projeto e devem ser confirmados formalmente com o fornecedor/owner do SIGA antes do build.
D3:L0407 | O SIGA será o **WMS descentralizado** do CD GL28. Ele será o sistema de execução logística e o proprietário das posições físicas: estrutura de armazém, endereços, posições, ocupação, tarefas, filas, recursos, separação, reabastecimento interno, staging, carregamento e inventário físico por posição.
D3:L0408 | O SAP S/4HANA não operará posições de armazém; permanecerá como sistema de registro dos documentos de compras, STO, entrega, estoque em nível MM e documentos de material.
D3:L0409 | **SAP → SIGA:** enviar recebimentos esperados, entregas, STOs e ordens de execução liberadas, com centro GL28, depósito MM, material, lote quando aplicável, quantidade, unidade, documento precedente, origem/destino, datas e restrições.
D3:L0410 | O SIGA converte o documento em tarefas do WMS e define posição de recebimento, armazenagem, movimentação interna, picking, staging e doca, sem criar lançamento contábil no SAP.
D3:L0411 | **SIGA → SAP:** retornar confirmações de recebimento físico, armazenagem, separação, staging, carregamento, expedição, inventário e divergências conforme o contrato a ser aprovado com o fornecedor/owner do SIGA.
D3:L0412 | Eventos que alterem o saldo MM — entrada, saída, transferência entre depósitos MM, ajuste de inventário, estorno e demais movimentos autorizados — solicitam ao SAP a contabilização pela API standard de documentos de material.
D3:L0413 | A documentação oficial confirma que **API_MATERIAL_DOCUMENT_SRV** permite consultar, criar e cancelar documentos de material no cabeçalho ou item.[SAP Help Portal — Material Documents: Read, Create](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/d4c919581bc30a02e10000000a44147b.html) O SAP devolve número, exercício e resultado; o SIGA somente encerra definitivamente o evento após confirmação positiva.
D3:L0414 | **Regra de consistência:** movimentações entre posições dentro do mesmo depósito MM são controladas pelo SIGA e não geram, por si só, documento material.
D3:L0415 | Alteração de quantidade, lote, tipo de estoque, centro ou depósito MM exige contabilização no SAP.
D3:L0416 | Para criação, a documentação oficial exige cabeçalho e itens na mesma requisição e define códigos lógicos para recebimento, saída, transferência, outras entradas e estorno.[SAP Help Portal — Create Material Documents](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/8bb0d08295044ee3af444b4f2a6e4457.html) A requisição do projeto deve incluir a referência do evento WMS e os campos suportados pela release; em falha, o evento permanece pendente no SIGA até reprocessamento ou reversão controlada.
D3:L0417 | ### 14.3.1 Matriz de ownership de status
D3:L0418 | | Objeto/status | Proprietário | Regra de integração |
D3:L0419 | |---|---|---|
D3:L0420 | | STO, entrega e documento material | SAP S/4HANA | SIGA mantém referência e versão; não altera o documento de origem |
D3:L0421 | | Posição, endereço, ocupação e tarefa WMS | SIGA | Não gera movimento MM enquanto permanecer no mesmo depósito e tipo de estoque |
D3:L0422 | | Recebimento, picking, staging e carregamento | SIGA | Confirma execução; quando houver impacto em saldo, solicita contabilização ao SAP |
D3:L0423 | | Quantidade, lote, centro, depósito MM e tipo de estoque | SAP S/4HANA | Alteração somente após documento material confirmado |
D3:L0424 | | Agendamento, coleta e entrega na obra | AWARE | SIGA e SAP recebem marcos e exceções necessárias |
D3:L0425 | | Reconciliação de saldo | SAP + SIGA | Comparar saldo MM por centro/depósito/material/lote com saldo operacional agregado do WMS |
D3:L0426 | ### 14.3.2 Matriz de responsabilidades do WMS descentralizado
D3:L0427 | | Processo/objeto | SIGA — WMS | SAP S/4HANA | AWARE | Middleware/TI | CD GL28 |
D3:L0428 | |---|---|---|---|---|---|
D3:L0429 | | Estrutura física | **A/R:** endereços, posições, zonas, docas, capacidade e ocupação | **I:** mantém centro e depósito MM, sem posições | I | **C:** integra chaves organizacionais | **C:** aprova desenho físico |
D3:L0430 | | Recebimento esperado | **R:** recebe aviso, cria atividade e agenda doca | **A:** mantém PO/STO/entrega e quantidade esperada | I, quando houver transporte inbound | **R:** transforma, entrega e monitora mensagem | **C:** define janela e prioridade |
D3:L0431 | | Conferência física | **A/R:** registra quantidade, lote, avaria, sobra e falta | I até solicitação de contabilização | I | I | **R:** executa conferência e trata divergência |
D3:L0432 | | Entrada de mercadoria | **R:** solicita movimento e aguarda confirmação | **A/R:** valida e cria documento material | I | **R:** orquestra API, idempotência e retorno | **C:** aprova exceções |
D3:L0433 | | Armazenagem e putaway | **A/R:** determina posição, cria e confirma tarefa | I; sem documento MM dentro do mesmo depósito/tipo de estoque | I | I | **R:** executa tarefa |
D3:L0434 | | Movimentação interna | **A/R:** transfere entre posições e mantém rastreabilidade | I, salvo mudança de depósito MM, lote, quantidade ou tipo de estoque | I | I | **R:** executa movimentação |
D3:L0435 | | Reabastecimento interno | **A/R:** calcula necessidade da área de picking e cria tarefa | I | I | I | **R:** executa tarefa |
D3:L0436 | | Liberação outbound | **R:** recebe entrega liberada e cria onda/tarefas | **A:** mantém STO, entrega, bloqueios e quantidade | **C:** informa janela de coleta | **R:** distribui evento e controla versão | **C:** prioriza execução |
D3:L0437 | | Picking e lote | **A/R:** determina posição, confirma lote e quantidade separada | **A:** mantém lote e saldo MM; aceita confirmação autorizada | I | **R:** valida contrato e retorno | **R:** realiza separação |
D3:L0438 | | Staging e carregamento | **A/R:** consolida por rota/doca e confirma carregamento | I até PGI/movimento | **C:** fornece veículo, rota e coleta | I | **R:** executa e libera carga |
D3:L0439 | | Saída/PGI | **R:** solicita contabilização após confirmação física | **A/R:** valida, contabiliza e retorna documento | I | **R:** chama API, registra correlação e resposta | **C:** autoriza exceção |
D3:L0440 | | Transporte e entrega | I; encerra expedição após marco definido | I; mantém referências logísticas necessárias | **A/R:** agenda, rastreia, registra ocorrência e POD | **R:** distribui eventos | I |
D3:L0441 | | Inventário por posição | **A/R:** cria contagem, bloqueia posição e apura diferença física | **A/R:** contabiliza ajuste MM aprovado | I | **R:** transmite diferença e retorno | **R:** conta e aprova conforme alçada |
D3:L0442 | | Saldo e reconciliação | **R:** fornece saldo operacional agregado e detalhe por posição | **A:** mantém saldo oficial MM | I | **R:** executa comparação e alerta | **C:** analisa divergências |
D3:L0443 | | Erros e reprocessamento | **R:** mantém evento pendente, sem confirmação definitiva | **C:** fornece mensagem funcional e status do documento | **C:** informa falhas de transporte | **A/R:** monitora, aplica retry e fila de erro | **C:** decide correção operacional |
D3:L0444 | **Reconciliação obrigatória:** o saldo total do SIGA por centro, depósito MM, material, lote e tipo de estoque deve coincidir com o saldo do SAP. Diferenças bloqueiam novos movimentos para a chave afetada até análise.
D3:L0445 | A posição física detalhada existe apenas no SIGA; o SAP recebe o saldo agregado e os documentos de material.
D3:L0446 | **Referências oficiais validadas:** Outbound Delivery A2X — **API_OUTBOUND_DELIVERY_SRV_0002**, com leitura, criação, atualização e exclusão e criação com referência a pedido de venda, STO, acordo de remessas ou devolução de compras;[SAP Help Portal — Outbound Delivery (A2X)](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/4bec9116ac56435ca1332e4a75998d51.html?locale=en-US) Material Document — **API_MATERIAL_DOCUMENT_SRV**, com leitura, criação e cancelamento;[SAP Help Portal — Operations for Material Document API](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/1aef4e402acd4c8b8ec2ea2bfda7715b.html) e Purchase Order OData V4 — **API_PURCHASEORDER_2**, sujeita às restrições de tipo e categoria documentadas.
D3:L0447 | Não há, neste documento, referência a uma API pública oficial do SIGA.
D3:L0448 | ## 14.4 APIs standard, segurança e operação
D3:L0449 | **Pedidos e STO:** a API OData V4 **API_PURCHASEORDER_2** está documentada para SAP S/4HANA 2023 e posteriores e permite criar, ler, atualizar e excluir pedidos dentro do escopo suportado.[SAP Help Portal — OData V4 API: Purchase Order](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f296651f454c4284ade361292c633d69/dbf882e32bac456eb506bc415f0d2df1.html) A documentação detalhada informa suporte aos tipos NB, NB2 e cópias customizadas correspondentes, além de categorias de item específicas.[SAP Help Portal — Purchase Order (OData V4)](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/c89eec80ec2043d980cb7b8c89e0a00a.html) Como o STO pode usar configuração e tipos de documento distintos, o uso desta API para STO deve permanecer condicionado à validação da release, do tipo de documento e da categoria de item no ambiente do projeto.
D3:L0450 | **Concorrência e idempotência:** usar chave externa única por sistema, documento, item e evento; armazenar o identificador SAP retornado; rejeitar repetição com mesmo conteúdo; versionar alterações; aplicar controle de concorrência conforme os recursos expostos pelo serviço e impedir que retry técnico gere nova entrega ou novo documento material.
D3:L0451 | Campos aceitos para leitura e escrita devem ser confirmados na metadata e na documentação oficial da API correspondente à release instalada.
D3:L0452 | **Segurança e operação:** exigir TLS, usuário técnico ou autenticação configurada no communication arrangement, autorizações mínimas por serviço, segregação entre leitura e escrita, mascaramento de dados sensíveis, rotação de credenciais e correlação ponta a ponta.
D3:L0453 | Registrar request ID, sistema emissor, API, operação, chave do negócio, horário, código HTTP, mensagem SAP e tentativa.
D3:L0454 | O monitoramento deve distinguir erro funcional, autorização, indisponibilidade, timeout, conflito de concorrência e payload inválido.
D3:L0455 | A documentação da API de materiais prevê destinatário e monitoramento técnico por Message Dashboard/Technical Message Monitoring, que devem ser incorporados ao runbook.[SAP Help Portal — monitoramento da API de documentos de material](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/d4c919581bc30a02e10000000a44147b.html)[^76][^77][^78][^79][^80][^81][^82][^83][^84][^85][^86][^87][^88][^89][^90][^91][^92][^93][^94][^95][^96][^97][^98][^99][^100]
D3:L0456 | **Pontos de validação antes do build:** confirmar edição e release do S/4HANA; ativação e versão exata dos serviços; comunicação direta ou via middleware; ownership de criação da entrega; momento do PGI; movimentos de estoque autorizados; tratamento de EWM, se existente; campos customizados e sua extensibilidade; lote e split; anexos e comprovantes; volume e paginação; janela de retry; retenção de logs; e estratégia de reconciliação.
D3:L0457 | A criação de outbound delivery deve seguir o escopo e as referências de documento suportadas oficialmente pela API Outbound Delivery (A2X), com validação na release instalada.[SAP Help Portal — Outbound Delivery (A2X)](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/4bec9116ac56435ca1332e4a75998d51.html?locale=en-US)
D3:L0458 | ## 14.5 Arquitetura técnica a definir
D3:L0459 | - IDoc vs API vs arquivo vs middleware.
D3:L0460 | - Formato e versão do payload.
D3:L0461 | - Mapeamento campo a campo.
D3:L0462 | - Chaves de correlação.
D3:L0463 | - Tratamento de erro e reprocessamento.
D3:L0464 | - Monitoramento e SLA.
D3:L0465 | - Segurança/autenticação.
D3:L0466 | - Controle de duplicidade.
D3:L0467 | - Auditoria e retenção de logs.
D3:L0468 | ## 14.6 Enhancements
D3:L0469 | A BPD original determina verificar a necessidade de BAdIs específicas quando funções/APIs standard forem chamadas, citando como exemplo a nota fiscal writer.
D3:L0470 | Essa análise deve ocorrer por interface/processo e ser registrada em catálogo de gaps.
D3:L0471 | ## 14.7 GAPs — desenvolvimentos, integrações e controles do hub GL28
D3:L0472 | Este catálogo registra necessidades de desenvolvimento e adequação para os cenários do hub GL28; não representa funcionalidades já implementadas ou lacunas standard comprovadas.
D3:L0473 | Cada GAP deverá passar por análise de aderência, especificação funcional e técnica, aprovação e SIT/UAT.
D3:L0474 | A retirada de travas na MIRO e no pedido de compras deve ser seletiva, vinculada ao cenário aprovado e documentada por mensagem/regra, sem eliminar indiscriminadamente controles fiscais, contábeis, de autorização ou de duplicidade.
D3:L0475 | Pontos técnicos de extensão, APIs, campos e mensagens dependem de levantamento no ambiente.
D3:L0476 | ### 14.7.1 Integrações entre os sistemas
D3:L0477 | | GAP / sistema | Desenvolvimento e escopo | Funções responsáveis | Critério de aceite |
D3:L0478 | |---|---|---|---|
D3:L0479 | | GAP-INT-01 — INTEGRAÇÃO ECOPAN ↔ SAP | Reutilizar e duplicar logicamente a integração existente em dois fluxos: geração automática de transferência/STO e geração de compra conforme regra aprovada. Mapear necessidade, versão, planta, material, quantidade, unidade e documento retornado; segregar monitoramento.
D3:L0480 | | Suprimentos, owner ECOPAN, SAP MM e Integrações | Necessidade aprovada gera o documento correto; reenvio não duplica; alteração e cancelamento mantêm correlação e retorno. |
D3:L0481 | | GAP-INT-02 — INTEGRAÇÃO APASSOS ↔ SAP | Integrar documentos e eventos de importação, pedido ZIMP/item, moeda, DI/DUIMP e referências necessárias à identificação do lote e à entrada fiscal.
D3:L0482 | | Comex, Fiscal, SAP MM/FI e owner APASSOS | Pedido, documentos e eventos permanecem correlacionados; erro e reprocessamento não duplicam registros. |
D3:L0483 | | GAP-INT-03 — INTEGRAÇÃO SAP ↔ SIGA | Adequar recebimentos esperados, entregas e confirmações para transportar lote/CHARG, origem e características aprovadas, por item/subitem. Aplicar as mesmas regras de entrada e saída nos canais integrados e na contingência manual.
D3:L0484 | | CD GL28, owner SIGA, SAP MM/SD e Integrações | Criação/entrada e saída preservam lote e características; confirmação física não duplica contabilização; falhas ficam pendentes e rastreáveis. |
D3:L0485 | | GAP-INT-04 — INTEGRAÇÃO SAP/SIGA ↔ AWARE | Propagar referências de entrega/STO, lote quando aplicável, avisos de produto perigoso e eventos logísticos, sem tratar mero status de transporte como movimento de estoque.
D3:L0486 | | Logística, owner AWARE e Integrações | Coleta, entrega, ocorrência e POD mantêm correlação; aviso chega ao responsável operacional. |
D3:L0487 | | GAP-INT-05 — SAP ↔ demais satélites / middleware | Adequar contratos que hoje utilizam material + centro para incluir referência ao lote e características quando requeridas, sem alterar a chave corporativa de custo. Definir versionamento, auditoria, reconciliação e fila de erro.
D3:L0488 | | Arquitetura, owners dos satélites e Integrações | Consumidores afetados recebem dados compatíveis; reconciliação identifica perdas de lote/origem e eventos duplicados. |
D3:L0489 | ### 14.7.2 Pedido de compras ZIMP, MIRO e entrada fiscal
D3:L0490 | | GAP / ponto de atuação | Regra e desenvolvimento requerido | Funções responsáveis | Aceite / pendência |
D3:L0491 | |---|---|---|---|
D3:L0492 | | GAP-PC-01 — ZIMP / criação e alteração do pedido | Atrelar a moeda do pedido ZIMP à moeda cadastrada para o fornecedor no contexto de compras aplicável e impedir BRL. Aplicar validação também à criação por integração.
D3:L0493 | Se a moeda do fornecedor estiver ausente ou for BRL, rejeitar o ZIMP e encaminhar correção cadastral, sem substituir a moeda silenciosamente. | Suprimentos, MDM/BP e SAP MM | ZIMP em BRL ou em moeda divergente é rejeitado; moeda válida é derivada do fornecedor. Confirmar campo de origem da moeda. |
D3:L0494 | | GAP-PC-02 — ZIMP / atualização do mestre | Ao criar com sucesso o pedido ZIMP, atualizar automaticamente MATORG do mestre do material para 2, conforme requisito informado para importado.
D3:L0495 | Validar tecnicamente campo, nível organizacional e correspondência fiscal do valor antes do build; registrar valor anterior, pedido/item e resultado da atualização. | MDM, Fiscal, SAP MM e Desenvolvimento | Criação válida atualiza e audita; tentativa rejeitada não altera o mestre.
D3:L0496 | Avaliar impacto em materiais com estoque nacional e importado; não reclassificar lotes históricos a partir do mestre. |
D3:L0497 | | GAP-PC-03 — Pedido / retirada seletiva de travas | Inventariar mensagens, validações customizadas e bloqueios que impedem os fluxos aprovados de importação, transferência e compra intercompany.
D3:L0498 | Especificar quais serão retirados, ajustados ou convertidos em aviso, por tipo de documento e canal, mantendo as regras de moeda ZIMP e alçadas aplicáveis. | Suprimentos, SAP MM, Fiscal e Desenvolvimento | Lista de travas e exceções aprovada; fluxo autorizado funciona e cenário não autorizado continua protegido.
D3:L0499 | Mensagens atuais ainda a levantar. |
D3:L0500 | | GAP-MIRO-01 — MIRO / retirada seletiva de travas | Levantar restrições atuais que inviabilizam a sequência aprovada de entrada fiscal, fatura e custos complementares.
D3:L0501 | Remover ou adequar apenas as travas identificadas e aprovadas, incluindo equivalência nos canais integrados; preservar controles necessários de duplicidade, autorização e consistência contábil/fiscal.
D3:L0502 | | Contas a pagar, Comex, Fiscal, SAP MM/FI e Desenvolvimento | Cenários permitidos contabilizam sem a trava indevida; cenários fora do escopo permanecem bloqueados. Não assumir liberação geral da MIRO. |
D3:L0503 | | GAP-FIS-01 — Flag de entrada fiscal antes da fatura | Prever indicador que identifique a entrada fiscal anterior à entrada da fatura, com documento de referência e rastreabilidade da sequência. Definir objeto/campo, responsável pela marcação, evento de atualização e efeito na MIRO e nas integrações.
D3:L0504 | | Fiscal, Comex, SAP MM/FI e Integrações | Entrada fiscal fica identificada e vinculada à fatura posterior sem duplicidade. Confirmar se o flag apenas informa ou impõe pré-requisito de contabilização. |
D3:L0505 | | GAP-MIRO-02 — Débito posterior / fechamento | Implementar fechamento por recebimento SAP confirmado e validação antes da contabilização, conforme 8.4 e 15.5.9.
D3:L0506 | Na MIRO, canais integrados e demais canais abrangidos, rejeitar débitos incrementais dirigidos ao material após a MIGO; permitir apropriação em conta de custo do CD com centro de custo válido. Separar compensação de custos já provisionados.
D3:L0507 | Cobrir alteração retroativa de condições, lançamento direto e reenvio; não substituir erro de contabilização por bloqueio de pagamento. Correlacionar pedido/item, documento material/exercício/item, lote e evento; recebimento parcial ou referência ambígua requer segregação ou tratamento de exceção.
D3:L0508 | | Comex, Contas a pagar, Fiscal, Controladoria e SAP MM/FI/CO | AC-DP-01: tentativa incremental de capitalização após recebimento confirmado é rejeitada antes de gerar documento/alterar valor ou preço do material. AC-DP-02: cobrança válida em conta/centro de custo do CD contabiliza uma vez.
D3:L0509 | AC-DP-03: fatura original e compensação de provisão não são indevidamente bloqueadas. AC-DP-04: interface, retrodatação, concorrência, recebimento parcial, estorno e retry não contornam a regra; caso ambíguo fica pendente.
D3:L0510 | Evidências: mensagem, partidas simuladas/efetivas, trilha de recebimento e comparação de estoque/preço isolando outros movimentos. |
D3:L0511 | | GAP-FICO-01 — Apropriação de débitos posteriores | Configurar contas por natureza, derivação/obrigatoriedade do centro de custo do CD, tributos validados e canal MIRO ou FI homologado. Separar parcela provisionada de incremental; simular e validar partidas conforme 8.4.1.
D3:L0512 | Não inventar códigos; impedir contabilização enquanto conta/objeto obrigatório estiver indefinido. | Contabilidade, Fiscal, Contas a pagar, SAP FI/MM e Integrações | AC-DP-05: despesa no CD + tributos recuperáveis validados = obrigação do fornecedor; débito = crédito, sem efeito incremental no material.
D3:L0513 | Cadastros inválidos impedem postagem. Provisões são compensadas sem dupla despesa; partidas e referências auditáveis. |
D3:L0514 | | GAP-FICO-02 — Rateio e reconciliação | Definir método, ciclo/segmentos, contas, emissor CD, receptores, base, periodicidade e autorização. Selecionar somente custos elegíveis não rateados; executar teste antes da execução real.
D3:L0515 | Prever residual justificado, estorno e reexecução controlada; receptores não podem reintroduzir capitalização do material pelo rateio. | Controladoria, Contabilidade e SAP CO/FI | AC-DP-06: créditos do emissor = débitos dos receptores; custo elegível = alocado + residual aprovado.
D3:L0516 | Sem nova obrigação ou custo consolidado adicional. AC-DP-07: duplicidade de execução impedida; estorno/reexecução reconcilia valores e mantém origem, período e documentos. |
D3:L0517 | ### 14.7.3 Lote e características na criação, entrada e saída
D3:L0518 | | GAP / etapa | Desenvolvimento e controle | Funções / sistemas | Critério de aceite |
D3:L0519 | |---|---|---|---|
D3:L0520 | | GAP-LOT-01 — Criação/entrada na MIGO | Na entrada vinculada ao pedido ZIMP, criar ou atribuir lote por recebimento e preencher ZORIGEM_FISCAL = IMPORTADO na MIGO. Vincular pedido/item e referências documentais aprovadas. A alteração deve ocorrer no processo de entrada, não ser adiada para a MIRO.
D3:L0521 | | CD GL28, SAP MM, Fiscal e Desenvolvimento; SAP / INTEGRAÇÃO SIGA → SAP | Entrada ZIMP não se conclui com lote sem identificação ou origem incompatível; entrada nacional mantém sua própria origem, mesmo se o mestre tiver sido atualizado por outro ZIMP. |
D3:L0522 | | GAP-LOT-02 — Características e identificação | Definir obrigatoriedade, domínio e origem de cada característica: origem, pedido/item, DI/DUIMP, FCI quando aplicável, fornecedor e data de recebimento.
D3:L0523 | Adequar identificação operacional/etiqueta e consulta no SIGA para distinguir material de lote sem duplicar código de material.
D3:L0524 | | MDM, Fiscal, CD e owner SIGA; SAP / SISTEMA SATÉLITE SIGA | Lote pode ser identificado e consultado com suas características; dados ausentes ou incompatíveis seguem tratamento de exceção aprovado. |
D3:L0525 | | GAP-LOT-03 — Saída, picking e PGI | Determinar e validar lote na saída conforme estratégia aprovada; transportar CHARG e características necessárias do picking à entrega/PGI e ao faturamento. Em múltiplos lotes, preservar itens/subitens e impedir perda ou substituição indevida da origem.
D3:L0526 | | CD, SAP MM/SD, Fiscal e Integrações; SAP ↔ SIGA | Quantidade e lote expedidos correspondem ao confirmado; documento fiscal recebe a origem correta para cada lote/subitem. |
D3:L0527 | | GAP-LOT-04 — Transferência, estorno e movimentação interna | Preservar rastreabilidade nas transferências, devoluções, estornos e ajustes. No destino sem gestão de lote, manter referência documental/interface.
D3:L0528 | Movimento apenas entre posições no mesmo depósito MM permanece no SIGA; não reclassificar lote histórico com base no MATORG atual. | CD, plantas receptoras, SAP MM e owner SIGA | Origem e documentos podem ser rastreados após movimentação ou estorno; saldo SAP × SIGA permanece conciliado. |
D3:L0529 | | GAP-SEG-01 — Warning de produtos perigosos | Prever aviso explícito para material identificado como produto perigoso nos pontos de pedido, recebimento e expedição afetados, propagando a informação aos satélites pertinentes.
D3:L0530 | Definir fonte cadastral, mensagem, destinatário e registro do aviso; não substituir controles de segurança existentes.
D3:L0531 | | Segurança operacional, MDM, Suprimentos, CD, SAP e owners SIGA/AWARE | Material sinalizado gera warning visível e rastreável no canal manual ou integrado; material não sinalizado não gera falso aviso. |
D3:L0532 | ### 14.7.4 Especificação, dependências e homologação
D3:L0533 | Para cada GAP, registrar requisito e cenário relacionado (seções 5, 7, 8, 10, 11 e 15.5), comportamento atual comprovado, desenho alvo, configuração versus desenvolvimento, objeto técnico validado, campos/payload, mensagens, funções aprovadoras, dependências, estimativa, status e evidências de teste.
D3:L0534 | A homologação deve cobrir moeda ZIMP, atualização MATORG, classificação do lote na MIGO, entrada fiscal anterior à fatura, retirada seletiva de travas, warning, saída com lote único/múltiplo, recebimento parcial, estorno, concorrência e reprocessamento sem duplicidade.
D3:L0535 | A regra de débito posterior está definida: após a MIGO, não incorporar ao material; apropriar ao custo do CD em centro de custo a definir e posteriormente ratear.
D3:L0536 | Os lançamentos funcionais estão definidos em 8.4.1, os bloqueios em 8.4.2 e o fluxo em 15.5.9; homologar AC-DP-01 a AC-DP-07 conforme 14.7.5. Permanecem pendentes códigos de contas e centro de custo, método/base/receptores/periodicidade do rateio, validação Contábil/Fiscal e o efeito do flag fiscal.
D3:L0537 | Prioridades e estimativas serão definidas pela governança do projeto; os responsáveis indicados são funções propostas, não atribuições individuais confirmadas.
D3:L0538 | ### 14.7.5 Homologação dos débitos posteriores — evidências obrigatórias
D3:L0539 | Homologar AC-DP-01 a AC-DP-07 dos GAPs MIRO-02, FICO-01 e FICO-02 nos canais habilitados.
D3:L0540 | Anexar documento material e instante de confirmação, cobrança de origem, simulação FI, documento contabilizado ou erro impeditivo, saldo/preço do material antes/depois isolando outros eventos, centro de custo, documento de rateio, parcelas receptoras e residual.
D3:L0541 | Testar cobrança apenas incremental e cobrança mista com provisão, ausência de centro de custo, recebimento parcial, referência ambígua, tentativa retrodatada, entrada simultânea à MIGO, falha/timeout com retry e estorno após rateio.
D3:L0542 | Aprovação Contábil/Fiscal, cadastros válidos e demonstração de ausência de dupla apropriação são pré-requisitos de produção, não evidência de implementação já concluída.
D3:L0543 | # 15. Integração FI / CO / PS
D3:L0544 | ## 15.1 FI
D3:L0545 | Os eventos principais são MIGO, MIRO, VL02N/PGI e VF01. O desenho deve permitir rastrear o documento logístico até o documento contábil.
D3:L0546 | ## 15.2 CO
D3:L0547 | Definir centro de lucro do GL28 e objetos de custo necessários.
D3:L0548 | Validar determinação automática e impactos em transfer price/intercompany.
D3:L0549 | Os débitos posteriores ao lançamento da MIGO devem ser apropriados ao custo do CD em centro de custo a ser definido, sem incorporação ao material, e posteriormente rateados.
D3:L0550 | Definir contas, destinatários, critérios, periodicidade e controles de reconciliação do rateio.
D3:L0551 | ## 15.3 PS/PEP
D3:L0552 | Para SPEs, validar integração com PROJ, PRPS e AUFK, conforme realidade dos projetos. A demanda de materiais pode estar associada a WBS/PEP; o código único de material deve permanecer compatível com essa estrutura.
D3:L0553 | ## 15.4 Reconciliação
D3:L0554 | | **Reconciliação** | **Controle** |
D3:L0555 | |---|---|
D3:L0556 | | Estoque MM x FI | Saldo de estoque e contas BSX |
D3:L0557 | | GR/IR | Recebimentos x invoices |
D3:L0558 | | Delivery x Billing | Quantidade/valor |
D3:L0559 | | Billing x FI | Receita/impostos |
D3:L0560 | | STO x MIRO | Transferência x invoice intercompany |
D3:L0561 | | Lote x estoque | Quantidade por CHARG e origem |
D3:L0562 | # 15.5 Cenários operacionais — passo a passo
D3:L0563 | ## 15.5.1 Necessidade ECOPAN com atendimento por transferência
D3:L0564 | | Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
D3:L0565 | |---|---|---|---|---|
D3:L0566 | | 1\. Registrar e aprovar necessidade | Planejamento da obra/SPE e aprovador | **SISTEMA SATÉLITE — ECOPAN** | N/A — funcionalidade ECOPAN | Necessidade versionada e aprovada |
D3:L0567 | | 2\. Enviar necessidade ao SAP | Integrações/TI | **INTEGRAÇÃO ECOPAN → SAP** | API/serviço a confirmar | Chave externa, idempotência e log |
D3:L0568 | | 3\. Validar material, centro, saldo e relação de abastecimento | Suprimentos / SAP MM | SAP S/4HANA | Fiori de estoque; MMBE como referência | Cenário de transferência confirmado |
D3:L0569 | | 4\. Criar STO automaticamente | Integração / SAP MM | **INTEGRAÇÃO → SAP** | API_PURCHASEORDER_2 ou objeto aprovado; ME21N para contingência | STO criado sem duplicidade |
D3:L0570 | | 5\. Retornar número e status | Integrações/TI | **INTEGRAÇÃO SAP → ECOPAN** | Serviço de retorno | Correlação necessidade–STO |
D3:L0571 | ## 15.5.2 Necessidade ECOPAN com atendimento por compra
D3:L0572 | | Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
D3:L0573 | |---|---|---|---|---|
D3:L0574 | | 1\. Registrar e aprovar necessidade | Planejamento da obra/SPE e aprovador | **SISTEMA SATÉLITE — ECOPAN** | N/A — funcionalidade ECOPAN | Necessidade aprovada |
D3:L0575 | | 2\. Enviar e validar a necessidade | Integrações/TI e Suprimentos | **INTEGRAÇÃO ECOPAN → SAP** | API/serviço a confirmar | Dados mestres e alçada validados |
D3:L0576 | | 3\. Confirmar ausência de cobertura no GL28 | Suprimentos / Planejamento | SAP S/4HANA | Fiori de estoque; MMBE como referência | Cenário de compra confirmado |
D3:L0577 | | 4\. Criar solicitação ou pedido de compra | Integração / Comprador | **INTEGRAÇÃO → SAP** / SAP S/4HANA | App de PR/PO; ME51N/ME21N para referência/contingência | Documento criado conforme alçada |
D3:L0578 | | 5\. Retornar documento e status | Integrações/TI | **INTEGRAÇÃO SAP → ECOPAN** | Serviço de retorno | Correlação e monitoramento |
D3:L0579 | ## 15.5.3 Importação e nacionalização para o GL28
D3:L0580 | | Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
D3:L0581 | |---|---|---|---|---|
D3:L0582 | | 1\. Negociar e criar pedido internacional | Comprador / Comex | SAP S/4HANA | ME21N ou app Fiori equivalente | PO internacional aprovado |
D3:L0583 | | 2\. Registrar booking, embarque e documentos | Comex / Agente de carga | **SISTEMA SATÉLITE — APASSOS** | N/A — eventos e documentos APASSOS | BL/AWB, packing list e invoice correlacionados |
D3:L0584 | | 3\. Integrar eventos e documentos ao SAP | Integrações/TI | **INTEGRAÇÃO APASSOS ↔ SAP** | API/IDoc/middleware a confirmar | Status e documentos sincronizados |
D3:L0585 | | 4\. Executar desembaraço e nacionalização | Comex / Fiscal | **SISTEMA SATÉLITE — APASSOS** + SAP | Processo aduaneiro; lançamentos FI/MM definidos | DI/DUIMP e tributos validados |
D3:L0586 | | 5\. Registrar custos e fatura | Comex / Contas a pagar | SAP S/4HANA | MIRO e apps FI aplicáveis | Landed cost e GR/IR conciliados; débitos posteriores à MIGO excluídos do custo do material e destinados ao centro de custo do CD para posterior rateio |
D3:L0587 | | 6\. Liberar recebimento no GL28 | Comex / CD GL28 | **INTEGRAÇÃO SAP → SIGA** | Entrega/aviso de recebimento via API | Recebimento esperado no WMS |
D3:L0588 | Tratamento posterior ao recebimento: seguir o fluxo 15.5.9 e o modelo 8.4.1. Comex/Contas a pagar identifica a cobrança e separa parcela já provisionada de incremental; FI apropria o incremento ao centro de custo do CD sem atualizar custo do material; Controladoria realiza e reconcilia o rateio aprovado.
D3:L0589 | Canal de lançamento e mecanismo de rateio dependem de homologação FI/CO. As integrações preservam referências, fechamento do recebimento e idempotência, aplicando os mesmos bloqueios.
D3:L0590 | ## 15.5.4 Compra nacional e recebimento no GL28
D3:L0591 | | Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
D3:L0592 | |---|---|---|---|---|
D3:L0593 | | 1\. Criar e aprovar pedido nacional | Comprador / Aprovador | SAP S/4HANA | ME21N ou app Fiori equivalente | PO liberado |
D3:L0594 | | 2\. Enviar recebimento esperado ao WMS | Integrações/TI | **INTEGRAÇÃO SAP → SIGA** | API/serviço de inbound | Aviso recebido sem duplicidade |
D3:L0595 | | 3\. Agendar e conferir fisicamente | Operação do CD GL28 | **SISTEMA SATÉLITE — SIGA** | N/A — tarefa WMS | Quantidade, lote e divergências registrados |
D3:L0596 | | 4\. Solicitar contabilização da entrada | SIGA / Integrações | **INTEGRAÇÃO SIGA → SAP** | API_MATERIAL_DOCUMENT_SRV; MIGO/101 para contingência | Documento material confirmado |
D3:L0597 | | 5\. Armazenar e confirmar posição | Operação do CD GL28 | **SISTEMA SATÉLITE — SIGA** | N/A — putaway WMS | Posição física atualizada |
D3:L0598 | | 6\. Verificar fatura | Contas a pagar | SAP S/4HANA | MIRO | GR/IR e fornecedor conciliados |
D3:L0599 | ## 15.5.5 Transferência GL28 → planta, intra ou intercompany
D3:L0600 | | Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
D3:L0601 | |---|---|---|---|---|
D3:L0602 | | 1\. Liberar STO e criar entrega | Suprimentos / Expedição | SAP S/4HANA | VL10B, VL02N ou apps Fiori | Entrega vinculada ao STO |
D3:L0603 | | 2\. Enviar ordem de execução ao WMS | Integrações/TI | **INTEGRAÇÃO SAP → SIGA** | API_OUTBOUND_DELIVERY_SRV_0002 / contrato aprovado | Versão e itens recebidos pelo SIGA |
D3:L0604 | | 3\. Separar, confirmar lote e realizar staging | Operação do CD GL28 | **SISTEMA SATÉLITE — SIGA** | N/A — tarefas WMS | Carga pronta e divergências tratadas |
D3:L0605 | | 4\. Programar transporte | Logística de transportes | **SISTEMA SATÉLITE — AWARE** | N/A — agendamento e coleta | Veículo, rota e janela confirmados |
D3:L0606 | | 5\. Confirmar saída física e contabilizar PGI | CD GL28 / Integrações | **INTEGRAÇÃO SIGA → SAP** | API de documento material ou VL02N, conforme desenho | Saída contabilizada uma única vez |
D3:L0607 | | 6\. Receber no destino | Almoxarifado da planta | SAP S/4HANA | MIGO ou app Fiori de recebimento | Estoque em trânsito conciliado |
D3:L0608 | ## 15.5.6 Compra e venda intercompany
D3:L0609 | | Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
D3:L0610 | |---|---|---|---|---|
D3:L0611 | | 1\. Criar documento de compra/STO intercompany | Suprimentos da empresa receptora | SAP S/4HANA | ME21N ou app Fiori equivalente | Fornecedor, centros e empresa validados |
D3:L0612 | | 2\. Criar entrega e executar expedição | Expedição GL28 | SAP + **SISTEMA SATÉLITE — SIGA** | VL10B/VL02N e tarefas WMS | Entrega, picking e lote confirmados |
D3:L0613 | | 3\. Contabilizar PGI | CD GL28 / Integrações | **INTEGRAÇÃO SIGA → SAP** | API de documento material ou VL02N | Estoque e documento FI atualizados |
D3:L0614 | | 4\. Gerar faturamento intercompany | Faturamento / Fiscal | SAP S/4HANA | VF01 ou app Fiori de billing | Pricing, impostos e cliente determinados |
D3:L0615 | | 5\. Receber mercadoria no destino | Almoxarifado da planta | SAP S/4HANA | MIGO ou app Fiori equivalente | Entrada e estoque em trânsito conciliados |
D3:L0616 | | 6\. Registrar invoice no receptor | Contas a pagar intercompany | SAP S/4HANA | MIRO | PO, billing, MIRO e FI reconciliados |
D3:L0617 | ## 15.5.7 Transporte, entrega e confirmação na planta
D3:L0618 | | Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
D3:L0619 | |---|---|---|---|---|
D3:L0620 | | 1\. Receber entrega e dados de transporte | Integrações/TI | **INTEGRAÇÃO SAP/CD → AWARE** | Serviço de entrega/transportes | Documento aceito e correlacionado |
D3:L0621 | | 2\. Agendar coleta e atribuir transportador | Logística de transportes | **SISTEMA SATÉLITE — AWARE** | N/A — funcionalidade AWARE | Janela e veículo confirmados |
D3:L0622 | | 3\. Registrar coleta, trânsito e ocorrências | Transportador / Torre logística | **SISTEMA SATÉLITE — AWARE** | N/A — eventos logísticos | Rastreabilidade por data/hora |
D3:L0623 | | 4\. Confirmar entrega/POD | Transportador / Recebedor | **SISTEMA SATÉLITE — AWARE** | N/A — comprovante de entrega | POD, entrega parcial ou recusa registrados |
D3:L0624 | | 5\. Retornar eventos ao SAP e SIGA | Integrações/TI | **INTEGRAÇÃO AWARE → SAP/SIGA** | Serviço de eventos | Status sincronizado e exceções monitoradas |
D3:L0625 | ## 15.5.8 Inventário, ajustes e reconciliação SAP × SIGA
D3:L0626 | | Passo / atividade | Função responsável | Sistema | Transação/app/API | Resultado/controle |
D3:L0627 | |---|---|---|---|---|
D3:L0628 | | 1\. Planejar e bloquear posições para contagem | Gestor do CD GL28 | **SISTEMA SATÉLITE — SIGA** | N/A — inventário WMS | Escopo e janela aprovados |
D3:L0629 | | 2\. Executar contagem física por posição | Operação do CD GL28 | **SISTEMA SATÉLITE — SIGA** | N/A — coleta WMS | Contagem e divergências registradas |
D3:L0630 | | 3\. Aprovar diferenças conforme alçada | Gestor do CD / Controladoria | SIGA / workflow corporativo | N/A | Ajuste autorizado |
D3:L0631 | | 4\. Enviar ajuste para contabilização | Integrações/TI | **INTEGRAÇÃO SIGA → SAP** | API_MATERIAL_DOCUMENT_SRV; MI07/MIGO como referência de contingência | Documento material e FI confirmados |
D3:L0632 | | 5\. Reconciliar saldos agregados | Controladoria / CD / TI | SAP + **SISTEMA SATÉLITE — SIGA** | Relatórios de estoque; MMBE como referência | Saldo por centro, depósito, material e lote conciliado |
D3:L0633 | | 6\. Tratar falhas e reprocessar | Suporte de integração | **INTEGRAÇÃO / MIDDLEWARE** | Monitor técnico e fila de erro | Sem duplicidade de movimento |
D3:L0634 | ## 15.5.9 Débitos posteriores à MIGO — fluxo operacional e bloqueios
D3:L0635 | | Passo / atividade | Função | Sistema / transação | Bloqueio / resultado |
D3:L0636 | |---|---|---|---|
D3:L0637 | | 1\. Confirmar recebimento e fechamento | CD GL28 / SAP MM / Integrações | SAP: MIGO ou canal integrado de documento material homologado; INTEGRAÇÃO SIGA → SAP | Somente confirmação SAP ativa fechamento para o recebimento. Evento físico SIGA isolado não basta; guardar documento/item, lote e data/hora. |
D3:L0638 | | 2\. Receber cobrança complementar | Comex / Contas a pagar | SAP / SISTEMA SATÉLITE APASSOS ou outro emissor; INTEGRAÇÃO → SAP quando aplicável | Exigir documento de origem e correlação. Identificar parcela incremental e parcela já provisionada; referência ambígua vai para análise. |
D3:L0639 | | 3\. Validar marco e destino contábil | SAP MM/FI / validação automática | SAP: MIRO/app ou canal FI homologado; validação equivalente nos canais integrados | Reler estado antes de contabilizar. Após MIGO, destino incremental ao material gera erro impeditivo, sem documento definitivo; não basta bloquear pagamento. |
D3:L0640 | | 4\. Definir imputação e aprovar | Contabilidade / Fiscal / gestor aprovador | SAP / processo de aprovação a definir | Conta por natureza e centro de custo CD válidos e obrigatórios. Simulação e tributos validados. Ausência de dados/aprovação mantém pendência, sem capitalização alternativa. |
D3:L0641 | | 5\. Contabilizar uma única vez | Contas a pagar / FI | SAP: MIRO com conta separada se aderente; caso contrário canal FI aprovado. App/transação/API exatos a homologar | Aplicar 8.4.1: despesa CD/tributos contra fornecedor; compensar provisão já reconhecida separadamente.
D3:L0642 | Validar débito = crédito e ausência de incremento no material; retornar documento ao emissor. |
D3:L0643 | | 6\. Liquidar obrigação | Tesouraria / Contas a pagar | SAP FI: processo de pagamento aprovado | Compensar fornecedor; pagamento não reconhece novamente o custo. Preservar controles de pagamento existentes. |
D3:L0644 | | 7\. Preparar e simular rateio | Controladoria | SAP CO: ciclo de distribuição ou assessment, mecanismo conforme edição/release | Selecionar somente saldo elegível não rateado. Base, receptores e método aprovados; cadastro/base inválidos bloqueiam execução real. |
D3:L0645 | | 8\. Executar e reconciliar | Controladoria / Contabilidade | SAP CO/FI: alocação e relatórios homologados | Débitos receptores = crédito emissor; elegível = alocado + residual aprovado. Não capitalizar material nem criar nova obrigação. Registrar período, ciclo, execução e documentos. |
D3:L0646 | | 9\. Tratar estorno e retry | FI/CO / Suporte de integração | SAP + INTEGRAÇÃO/middleware quando aplicável | Reenvio consulta resultado existente antes de repetir. Correção aprovada reverte partidas e rateio relacionado; estorno MIGO não reabre capitalização automaticamente. Encerrar somente após reconciliação. |
D3:L0647 | # 16. Governança e RACI
D3:L0648 | | **Atividade** | **Suprimentos** | **Comex** | **CD GL28** | **Fiscal** | **Obras** |
D3:L0649 | |---|---|---|---|---|---|
D3:L0650 | | Compra Internacional | R | A | I | C | I |
D3:L0651 | | Desembaraço Aduaneiro | I | A | I | C | I |
D3:L0652 | | Nacionalização | C | A | R | C | I |
D3:L0653 | | STO para SPE | A | I | R | I | C |
D3:L0654 | | Recebimento na Obra | I | I | C | I | R/A |
D3:L0655 | ## 16.1 Definições
D3:L0656 | | **Sigla** | **Significado** | **Aplicação** |
D3:L0657 | |---|---|---|
D3:L0658 | | R | Responsible | Executa a atividade |
D3:L0659 | | A | Accountable | Dono e aprovador final; um A por atividade |
D3:L0660 | | C | Consulted | Consultado antes da decisão/execução |
D3:L0661 | | I | Informed | Recebe informação |
D3:L0662 | ## 16.2 Regra para integrações
D3:L0663 | Para Importação + APASSOS + SAP + GL28, a BPD propõe: Comex como A do processo de importação; Suprimentos e CD GL28 como R nas atividades sob sua responsabilidade; Fiscal e Controladoria como C; TI SAP/APASSOS como R nas integrações; Obras/SPE como I ou C conforme o processo.
D3:L0664 | # 17. Casos de Teste SIT/UAT
D3:L0665 | ## 17.1 SIT — cenários recomendados
D3:L0666 | 7. SIT-01: Compra internacional com material novo e lote IMPORTADO.
D3:L0667 | 8. SIT-02: Recebimento parcial de PO internacional.
D3:L0668 | 9. SIT-03: Recebimento com custo complementar de frete/seguro.
D3:L0669 | 10. SIT-04: Recebimento com DI/DUIMP associado.
D3:L0670 | 11. SIT-05: Criação automática de lote e classificação ZORIGEM_FISCAL.
D3:L0671 | 12. SIT-06: Compra nacional do mesmo código e criação de lote NACIONAL.
D3:L0672 | 13. SIT-07: Consulta de estoque consolidado por material e detalhado por lote.
D3:L0673 | 14. SIT-08: Determinação automática de lote na saída.
D3:L0674 | 15. SIT-09: STO GL28 → SPE com lote único.
D3:L0675 | 16. SIT-10: STO GL28 → SPE com múltiplos lotes.
D3:L0676 | 17. SIT-11: PGI preservando lote/CHARG.
D3:L0677 | 18. SIT-12: Faturamento intercompany com material IMPORTADO.
D3:L0678 | 19. SIT-13: Faturamento com material NACIONAL.
D3:L0679 | 20. SIT-14: Regra fiscal diferenciando origem.
D3:L0680 | 21. SIT-15: MIRO e reconciliação FI.
D3:L0681 | 22. SIT-16: Erro de interface APASSOS e reprocessamento.
D3:L0682 | 23. SIT-17: Erro de integração SIGA e reprocessamento sem duplicidade de movimento MM.
D3:L0683 | 24. SIT-18: Demanda aprovada gerando o documento de abastecimento esperado.
D3:L0684 | 25. SIT-18A: Necessidade ECOPAN com saldo/cobertura no GL28 gerando automaticamente ordem de transferência/STO, sem duplicidade em reenvio.
D3:L0685 | 26. SIT-18B: Necessidade ECOPAN sem saldo/cobertura no GL28 gerando automaticamente solicitação ou pedido de compra conforme governança, com retorno do documento ao ECOPAN.
D3:L0686 | 27. SIT-19: Determinação de partner functions.
D3:L0687 | 28. SIT-20: Determinação de pricing intercompany.
D3:L0688 | ## 17.2 UAT — cenários
D3:L0689 | 29. UAT-01: Fluxo completo de importação ponta a ponta.
D3:L0690 | 30. UAT-02: Importação com adiantamento.
D3:L0691 | 31. UAT-03: Importação com atraso de embarque.
D3:L0692 | 32. UAT-04: Importação com documentação incompleta.
D3:L0693 | 33. UAT-05: Importação e nacionalização com custos múltiplos.
D3:L0694 | 34. UAT-06: Recebimento nacional do mesmo material.
D3:L0695 | 35. UAT-07: Estoque simultâneo nacional/importado.
D3:L0696 | 36. UAT-08: Abastecimento de SPE por demanda aprovada e STO.
D3:L0697 | 37. UAT-09: Seleção/determinação automática de lote.
D3:L0698 | 38. UAT-10: Baixa conforme FIFO.
D3:L0699 | 39. UAT-11: Baixa orientada por DI/FCI, caso requerida.
D3:L0700 | 40. UAT-12: Delivery com split de lote.
D3:L0701 | 41. UAT-13: Faturamento com origem importada.
D3:L0702 | 42. UAT-14: Faturamento interestadual.
D3:L0703 | 43. UAT-15: Faturamento intraestadual.
D3:L0704 | 44. UAT-16: Intercompany completo MM/SD/FI.
D3:L0705 | 45. UAT-17: Projeto/WBS associado à demanda.
D3:L0706 | 46. UAT-18: Interface APASSOS.
D3:L0707 | 47. UAT-19: Interface SIGA com posições WMS e contabilização MM no SAP.
D3:L0708 | 48. UAT-20: Reprocessamento e auditoria de interface.
D3:L0709 | # 18. Matriz de rastreabilidade de requisitos
D3:L0710 | | **ID** | **Requisito** | **Processo** | **Config/Desenvolvimento** | **Teste** |
D3:L0711 | |---|---|---|---|---|
D3:L0712 | | REQ-001 | Código único por característica/aplicação | MDM | Material master/governança | SIT-01/06 |
D3:L0713 | | REQ-002 | Separar origem nacional/importado | Estoque/Fiscal | Batch + ZORIGEM_FISCAL | SIT-05/06/07 |
D3:L0714 | | REQ-003 | Rastrear DI/FCI | Importação/Fiscal | Classificação/integração | SIT-04/14 |
D3:L0715 | | REQ-004 | Determinação automática de lote | Logística | Batch determination | SIT-08/09 |
D3:L0716 | | REQ-006 | Abastecer SPE por demanda aprovada | Abastecimento | STO + integração SIGA | SIT-WMS-03 |
D3:L0717 | | REQ-007 | STO intercompany | MM/SD | STO/delivery/pricing | SIT-09/12 |
D3:L0718 | | REQ-008 | Faturamento por origem | SD/Fiscal | Pricing/tax determination | SIT-13/14 |
D3:L0719 | | REQ-009 | Integração APASSOS | Comex/IT | Interface | SIT-16 |
D3:L0720 | | REQ-010 | Integração SIGA WMS | Logística/IT | Posições WMS + movimentos MM | SIT-WMS-01/02/03 |
D3:L0721 | | REQ-011 | Integração FI | FI | Account determination | SIT-15 |
D3:L0722 | | REQ-012 | RACI | Governança | Roles | UAT |
D3:L0723 | # 19. Migração, cutover e governança de dados
D3:L0724 | ## 19.1 Dados mestres
D3:L0725 | - Materiais: consolidar duplicidades e preservar código único.
D3:L0726 | - Classificação de lotes: definir estrutura e carregar apenas atributos necessários.
D3:L0727 | - Estoque inicial: carregar saldo por lote/origem no GL28.
D3:L0728 | - BP: garantir roles FLVN/FLCU e Sales Area.
D3:L0729 | - Dados fiscais: NCM/origem/FCI e parâmetros necessários.
D3:L0730 | - Centros/depósitos: validar relações logísticas.
D3:L0731 | ## 19.2 Estoque inicial por lote
D3:L0732 | Para estoque inicial importado/nacional, cada saldo deve possuir origem e lote. O cutover deve impedir que material importado seja carregado em lote classificado como NACIONAL, e vice-versa.
D3:L0733 | ## 19.3 Critérios de aceite
D3:L0734 | | **Critério** | **Aceite** |
D3:L0735 | |---|---|
D3:L0736 | | Material | Um código para mesma característica/aplicação |
D3:L0737 | | Lote | Origem preenchida e rastreável |
D3:L0738 | | Estoque | Saldo MM conciliado com FI |
D3:L0739 | | Fiscal | Regra validada pelo Fiscal |
D3:L0740 | | Abastecimento | Demanda aprovada convertida no documento esperado |
D3:L0741 | | STO | Delivery/PGI/recebimento consistentes |
D3:L0742 | | Intercompany | Pricing/faturamento/MIRO conciliados |
D3:L0743 | | Interfaces | Sem duplicidade e com reprocessamento |
D3:L0744 | # 20. Workbook de configuração — checklist
D3:L0745 | | **Área** | **Configuração** | **Objeto/Referência** | **Responsável** | **Status** |
D3:L0746 | |---|---|---|---|---|
D3:L0747 | | Org | Centro GL28 | Plant | MM/SD | A definir |
D3:L0748 | | Org | Storage Locations | LGORT | MM | A definir |
D3:L0749 | | Org | Shipping Point | Shipping point | SD/LE | A definir |
D3:L0750 | | Org | Sales Area | VKORG/VTWEG/SPART | SD | A definir |
D3:L0751 | | MM | Tipos de material | Material Types | MDM/MM | A definir |
D3:L0752 | | MM | Lote no GL28 | MARC-XCHPF | MM | A definir |
D3:L0753 | | MM | Classificação | ZORIGEM_FISCAL | MM/Fiscal | A definir |
D3:L0754 | | MM | Determinação de lote | Batch determination | MM | A definir |
D3:L0755 | | BP | Fornecedor empresa | FLVN00 | BP/CVI | A definir |
D3:L0756 | | BP | Fornecedor compras | FLVN01 | BP/CVI | A definir |
D3:L0757 | | BP | Cliente empresa | FLCU00 | BP/CVI | A definir |
D3:L0758 | | BP | Cliente vendas | FLCU01 | BP/CVI | A definir |
D3:L0759 | | SD | Delivery | Determination | SD/LE | A definir |
D3:L0760 | | SD | Pricing | Pricing procedure | SD/Fiscal | A definir |
D3:L0761 | | SD | Partner determination | Partner functions | SD | A definir |
D3:L0762 | | FI | BSX | Account determination | FI/MM | A definir |
D3:L0763 | | FI | GR/IR | Account determination | FI/MM | A definir |
D3:L0764 | | FI | Diferença preço | Account determination | FI | A definir |
D3:L0765 | | FI | Diferença cambial | Account determination | FI | A definir |
D3:L0766 | | Fiscal | Origem/lote | Tax determination | Fiscal/SD | A definir |
D3:L0767 | | Interfaces | APASSOS | API/IDoc/etc. | TI | A definir |
D3:L0768 | ## 20.1 Caminhos SPRO
D3:L0769 | Os caminhos exatos devem ser preenchidos durante o workshop de configuração de acordo com a release S/4HANA e componentes instalados.
D3:L0770 | A BPD deve evitar registrar caminhos incorretos por diferença de release.
D3:L0771 | Como mínimo, devem ser cobertos: Enterprise Structure; Materials Management; Purchasing; Inventory Management; demanda aprovada; Batch Management; Sales and Distribution; Basic Functions/Pricing; Billing; Taxes; Financial Accounting; Controlling; Business Partner/CVI.
D3:L0772 | ## 20.2 Transações/apps de referência
D3:L0773 | | **Área** | **Referências** |
D3:L0774 | |---|---|
D3:L0775 | | BP/MDM | BP, MM01, MM02 |
D3:L0776 | | Compras | ME21N, ME22N, ME23N |
D3:L0777 | | Logística | VL10B, VL02N, MIGO |
D3:L0778 | | Invoice | MIRO |
D3:L0779 | | Billing | VF01 |
D3:L0780 | # Anexo A — Registro formal da decisão de material
D3:L0781 | A decisão D foi incorporada ao desenho desta BPD porque o quadro comparativo informa que, com custo fora do escopo, ela atende simultaneamente à necessidade de código único e segregação por origem, preservando a chave material + centro e permitindo rastreio por DI/FCI. fileciteturn0file1L127-L130
D3:L0782 | | **Decisão** | **D — Lote sem valoração + ZORIGEM_FISCAL** |
D3:L0783 | |---|---|
D3:L0784 | | Código | Único |
D3:L0785 | | Valoração | Única por material e centro |
D3:L0786 | | Lote | Um lote por recebimento |
D3:L0787 | | Origem | Classificação |
D3:L0788 | | Fiscal | Customização no faturamento |
D3:L0789 | | Rastreabilidade | DI/FCI quando aplicável |
D3:L0790 | | Automação | Determinação de lote |
D3:L0791 | | Risco principal | Customização fiscal e split de lote no faturamento |
D3:L0792 | | Alternativa E | Só considerar se compliance aceitar DI/FCI por categoria |
D3:L0793 | # Anexo B — Pontos de decisão obrigatórios antes do build
D3:L0794 | - Confirmar Macros de processo de importação e documentos APASSOS.
D3:L0795 | - Confirmar modelo fiscal de material importado e condições de RET.
D3:L0796 | - Confirmar quando FCI é exigida e quais atributos devem residir no lote.
D3:L0797 | - Confirmar se lote deve ser baixado por FIFO ou por DI/FCI.
D3:L0798 | - Confirmar comportamento para múltiplos lotes em uma entrega.
D3:L0799 | - Confirmar se SPE/obra realmente não terá batch management.
D3:L0800 | - Confirmar se criação controlada de STO gera STR/STO automaticamente ou via conversão.
D3:L0801 | - Confirmar a regra de decisão entre transferência a partir do GL28 e compra, os tipos de documento SAP, as alçadas e o momento em que cada documento pode ser criado automaticamente pela integração ECOPAN.
D3:L0802 | - Confirmar desenho de STO intercompany e billing.
D3:L0803 | - Confirmar contas FI e valuation class.
D3:L0804 | - Confirmar interfaces e ownership de cada dado.
D3:L0805 | - Executar SIT antes de UAT.
D3:L0806 | # Anexo C — Checklist de go-live
D3:L0807 | - [ ] Dados mestres aprovados
D3:L0808 | - [ ] Materiais sem duplicidades
D3:L0809 | - [ ] Batch management ativo no GL28
D3:L0810 | - [ ] ZORIGEM_FISCAL classificado e testado
D3:L0811 | - [ ] Estoque inicial conciliado por lote/origem
D3:L0812 | - [ ] BP/CVI reconciliado
D3:L0813 | - [ ] Processo de demanda aprovada validado
D3:L0814 | - [ ] Regras de criação e aprovação do STO validadas
D3:L0815 | - [ ] STO testado
D3:L0816 | - [ ] Delivery/PGI testados
D3:L0817 | - [ ] Pricing intercompany aprovado
D3:L0818 | - [ ] Fiscal aprovado
D3:L0819 | - [ ] FI/CO reconciliado
D3:L0820 | - [ ] APASSOS testado
D3:L0821 | - [ ] SIGA testado como WMS descentralizado e reconciliado com o estoque MM
D3:L0822 | - [ ] Reprocessamento de interfaces testado
D3:L0823 | - [ ] SIT aprovado
D3:L0824 | - [ ] UAT aprovado
D3:L0825 | - [ ] RACI aprovado
D3:L0826 | - [ ] Cutover aprovado
D3:L0827 | Integração ECOPAN → SAP S/4HANA
D3:L0828 | Especificação funcional e técnica da interface de necessidades
D3:L0829 | **Versão:** 1.0 \| **Status:** desenho para validação \| **Direção:** ECOPAN → SAP S/4HANA
D3:L0830 | Este documento consolida exclusivamente as informações relacionadas ao ECOPAN e detalha a integração.
D3:L0831 | Itens não comprovados na fonte foram registrados como decisões pendentes, sem serem apresentados como configuração definitiva.
D3:L0832 | # 1. Objetivo, escopo e princípios
D3:L0833 | A integração tem como objetivo transportar do ECOPAN para o SAP S/4HANA as necessidades de materiais das obras, SPEs ou centros consumidores, mantendo rastreabilidade desde o registro de origem até o objeto criado no SAP.
D3:L0834 | O ECOPAN é o sistema emissor das necessidades; o SAP é o sistema transacional de registro, validação e processamento corporativo.
D3:L0835 | ## 1.1 Escopo incluído
D3:L0836 | - Envio de necessidades por material, centro/obra, período, quantidade, unidade e versão.
D3:L0837 | - Criação, alteração, cancelamento lógico e reenvio controlado.
D3:L0838 | - Validação de dados mestres e estruturas organizacionais.
D3:L0839 | - Correlação entre identificador ECOPAN e objeto SAP.
D3:L0840 | - Retorno técnico de aceite, rejeição, processamento e erro.
D3:L0841 | - Monitoramento, auditoria, reconciliação e reprocessamento.
D3:L0842 | ## 1.2 Fora do escopo
D3:L0843 | - Processos de importação, APASSOS, AWARE, SIGA, faturamento, pricing ou contabilização.
D3:L0844 | - Definição automática de documentos posteriores ao registro da necessidade.
D3:L0845 | - Alteração de cadastros mestres pelo ECOPAN.
D3:L0846 | ## 1.3 Princípios
D3:L0847 | - Contrato versionado e independente da tecnologia de transporte.
D3:L0848 | - Processamento idempotente e rastreável.
D3:L0849 | - SAP como autoridade para material, centro, unidade e objeto resultante.
D3:L0850 | - ECOPAN como autoridade para a necessidade e sua versão.
D3:L0851 | - Erros funcionais não devem provocar repetição automática ilimitada.
D3:L0852 | # 2. Arquitetura lógica e responsabilidades
D3:L0853 | ## 2.1 Componentes
D3:L0854 | | Componente | Responsabilidade |
D3:L0855 | |---|---|
D3:L0856 | | ECOPAN | Originar, versionar e cancelar necessidades; manter chave externa estável; receber o resultado do processamento. |
D3:L0857 | | Camada de integração | Autenticar, validar o envelope, transformar o contrato canônico, rotear, controlar tentativas, correlacionar mensagens e expor observabilidade. |
D3:L0858 | | SAP S/4HANA | Validar material, centro, unidade, datas e autorizações; persistir o objeto de necessidade; devolver identificador e mensagens de negócio. |
D3:L0859 | | Monitoramento | Consolidar status, métricas, alertas, fila de exceção, trilha de auditoria e relatórios de reconciliação. |
D3:L0860 | ## 2.2 Fluxo nominal
D3:L0861 | 1. ECOPAN fecha ou libera uma necessidade e gera um identificador imutável.
D3:L0862 | 2. A mensagem recebe versão, data/hora, sistema emissor, identificador de correlação e operação solicitada.
D3:L0863 | 3. A camada de integração autentica o emissor, valida esquema e campos obrigatórios.
D3:L0864 | 4. O SAP valida os dados de negócio e grava o objeto correspondente.
D3:L0865 | 5. O SAP devolve status, identificador interno e mensagens detalhadas.
D3:L0866 | 6. A camada de integração persiste a correlação e entrega o retorno ao ECOPAN.
D3:L0867 | 7. As duas pontas atualizam seus controles sem perder o histórico das versões anteriores.
D3:L0868 | ## 2.3 Padrões candidatos
D3:L0869 | A fonte não define se o transporte será API, arquivo, IDoc ou middleware.
D3:L0870 | A escolha deve considerar latência, volume, necessidade de resposta, capacidade do ECOPAN e release do SAP.
D3:L0871 | Recomenda-se API assíncrona mediada quando houver necessidade de desacoplamento; API síncrona para baixos volumes com resposta imediata; e arquivo controlado apenas quando limitações técnicas impedirem integração por serviço.
D3:L0872 | # 3. Contrato de dados
D3:L0873 | ## 3.1 Envelope da mensagem
D3:L0874 | | Campo | Tipo sugerido | Regra |
D3:L0875 | |---|---|---|
D3:L0876 | | messageId | UUID | Único por transmissão; usado para rastreio técnico. |
D3:L0877 | | correlationId | UUID/string | Preservado durante todas as etapas e respostas. |
D3:L0878 | | sourceSystem | String | Valor controlado ECOPAN. |
D3:L0879 | | schemaVersion | String | Versão semântica do contrato. |
D3:L0880 | | operation | Enum | CREATE, UPDATE, CANCEL ou RESEND. |
D3:L0881 | | sentAt | DateTime UTC | ISO 8601 com fuso. |
D3:L0882 | | producer | String | Aplicação ou componente emissor. |
D3:L0883 | ## 3.2 Cabeçalho da necessidade
D3:L0884 | | Campo | Obrigatoriedade e validação |
D3:L0885 | |---|---|
D3:L0886 | | externalRequirementId | Obrigatório; chave funcional imutável no ECOPAN. |
D3:L0887 | | requirementVersion | Obrigatório; inteiro crescente ou versão comparável. |
D3:L0888 | | company/organization | Opcional conforme modelo; deve mapear estrutura válida. |
D3:L0889 | | receivingPlant | Obrigatório; centro SAP consumidor. |
D3:L0890 | | projectOrWork | Condicional; código de obra, SPE, projeto ou referência externa. |
D3:L0891 | | requirementType | Obrigatório; domínio governado de categoria de necessidade. |
D3:L0892 | | status | Obrigatório; DRAFT não deve ser enviado; RELEASED e CANCELLED devem ter regra explícita. |
D3:L0893 | | requestedBy | Identificação de auditoria, sem substituir autorização técnica. |
D3:L0894 | ## 3.3 Item da necessidade
D3:L0895 | | Campo | Regra proposta |
D3:L0896 | |---|---|
D3:L0897 | | externalItemId | Único dentro da necessidade e estável entre versões. |
D3:L0898 | | material | Código SAP válido, sem conversão silenciosa. |
D3:L0899 | | quantity | Decimal positivo; escala acordada; zero apenas em cancelamento quando previsto. |
D3:L0900 | | unitOfMeasure | Unidade SAP ou unidade externa com mapeamento governado. |
D3:L0901 | | requirementDate | Data de necessidade; calendário e fuso definidos. |
D3:L0902 | | periodStart/periodEnd | Alternativa para necessidades agregadas por período. |
D3:L0903 | | storageLocation | Opcional; apenas se fizer parte do desenho aprovado. |
D3:L0904 | | projectElement | Condicional; referência de projeto/obra validada no SAP. |
D3:L0905 | | priority | Domínio controlado, sem alterar datas automaticamente. |
D3:L0906 | | itemText | Texto informativo com tamanho e caracteres limitados. |
D3:L0907 | # 4. Regras de processamento
D3:L0908 | ## 4.1 Idempotência
D3:L0909 | A chave idempotente recomendada é a composição sistema emissor + identificador externo + item + versão + operação.
D3:L0910 | O reenvio da mesma combinação e mesmo conteúdo deve retornar o resultado já conhecido.
D3:L0911 | A mesma chave com conteúdo diferente deve ser rejeitada como conflito.
D3:L0912 | Uma nova versão deve ser processada somente se for superior à versão aceita.
D3:L0913 | ## 4.2 Criação, alteração e cancelamento
D3:L0914 | - **Criação:** exige chave ainda não registrada e todos os campos obrigatórios válidos.
D3:L0915 | - **Alteração:** exige objeto existente, versão superior e estado SAP que permita mudança.
D3:L0916 | - **Cancelamento:** deve ser lógico e auditável; não deve apagar histórico nem reutilizar a chave.
D3:L0917 | - **Reenvio:** repete uma tentativa técnica sem criar nova versão funcional.
D3:L0918 | ## 4.3 Ordenação e concorrência
D3:L0919 | Mensagens da mesma necessidade devem ser serializadas por chave funcional.
D3:L0920 | Caso a versão 3 chegue antes da versão 2, a política deve ser definida: reter a versão 3 por janela curta, rejeitar a versão 2 como obsoleta após aceite da 3, ou exigir reenvio sequencial.
D3:L0921 | Atualizações concorrentes devem utilizar controle otimista e resposta de conflito.
D3:L0922 | ## 4.4 Carga inicial e incrementais
D3:L0923 | A carga inicial deve usar lote controlado, arquivo ou paginação com manifestos de contagem e totais.
D3:L0924 | Após a virada, somente deltas liberados devem ser transmitidos.
D3:L0925 | Cada lote deve possuir identificador, contagem esperada, contagem processada, rejeições e checksum quando aplicável.
D3:L0926 | ## 4.5 Resposta funcional
D3:L0927 | | Status | Significado |
D3:L0928 | |---|---|
D3:L0929 | | RECEIVED | Envelope recebido, ainda sem validação completa. |
D3:L0930 | | VALIDATED | Validação técnica e funcional concluída. |
D3:L0931 | | PROCESSED | Objeto SAP registrado; retornar identificador interno. |
D3:L0932 | | REJECTED | Erro funcional; requer correção na origem. |
D3:L0933 | | TECHNICAL_ERROR | Falha transitória ou de infraestrutura; elegível a retry controlado. |
D3:L0934 | | CANCELLED | Cancelamento aceito e refletido no objeto alvo. |
D3:L0935 | # 5. Validações e mapeamento
D3:L0936 | ## 5.1 Validações técnicas
D3:L0937 | - JSON/XML ou arquivo aderente ao esquema publicado.
D3:L0938 | - Encoding UTF-8, tamanho máximo, tipos, precisão decimal e formatos de data.
D3:L0939 | - Campos desconhecidos tratados conforme política de compatibilidade.
D3:L0940 | - Rejeição de payload incompleto, assinatura inválida ou versão não suportada.
D3:L0941 | ## 5.2 Validações funcionais no SAP
D3:L0942 | - Material existente, ativo e estendido ao centro informado.
D3:L0943 | - Centro existente e autorizado para a necessidade.
D3:L0944 | - Unidade compatível com o material e conversões disponíveis.
D3:L0945 | - Quantidade dentro da precisão e limites acordados.
D3:L0946 | - Data válida, não bloqueada e coerente com o calendário operacional.
D3:L0947 | - Projeto, obra ou elemento organizacional existente quando obrigatório.
D3:L0948 | - Ausência de versão mais recente já processada.
D3:L0949 | ## 5.3 Tabela de mapeamento a homologar
D3:L0950 | | ECOPAN | Conceito SAP | Transformação |
D3:L0951 | |---|---|---|
D3:L0952 | | externalRequirementId | Referência externa | Persistir integralmente em campo, extensão ou tabela de correlação. |
D3:L0953 | | receivingPlant | Centro | Conversão direta ou de-para governado. |
D3:L0954 | | material | Material | Normalizar zeros apenas por regra explícita; nunca por tentativa. |
D3:L0955 | | quantity | Quantidade | Preservar precisão; rejeitar arredondamento material. |
D3:L0956 | | unitOfMeasure | Unidade | Mapear para código interno SAP e validar conversão. |
D3:L0957 | | requirementDate | Data da necessidade | Converter fuso apenas para DateTime; data civil não deve deslocar. |
D3:L0958 | | requirementVersion | Versão externa | Persistir para evitar regressão e duplicidade. |
D3:L0959 | # 6. Segurança, operação e observabilidade
D3:L0960 | ## 6.1 Segurança
D3:L0961 | - TLS em trânsito e criptografia dos repositórios de mensagens.
D3:L0962 | - OAuth 2.0, certificado ou credencial técnica gerenciada, conforme plataforma.
D3:L0963 | - Privilégio mínimo, segregação entre leitura, escrita, suporte e administração.
D3:L0964 | - Rotação de segredos, expiração controlada e proibição de credenciais em payload ou log.
D3:L0965 | - Allowlist de origem, proteção contra replay e limitação de taxa.
D3:L0966 | - Mascaramento de dados sensíveis e retenção conforme política corporativa.
D3:L0967 | ## 6.2 Log mínimo
D3:L0968 | Cada evento deve registrar messageId, correlationId, chave funcional, versão, operação, sistema, horário UTC, duração, etapa, resultado, código técnico, mensagem funcional, tentativa, identificador SAP e hash do payload.
D3:L0969 | O payload completo deve ser armazenado somente quando autorizado e protegido.
D3:L0970 | ## 6.3 Retry e fila de exceção
D3:L0971 | Falhas transitórias podem usar backoff exponencial com limite de tentativas.
D3:L0972 | Erros de autenticação, esquema, dado mestre ou regra funcional não devem ser repetidos automaticamente.
D3:L0973 | Após o limite, a mensagem segue para fila de exceção com diagnóstico, proprietário, prazo e ação de reprocessamento.
D3:L0974 | ## 6.4 Indicadores
D3:L0975 | - Mensagens recebidas, processadas, rejeitadas e pendentes.
D3:L0976 | - Taxa de sucesso por período, operação e versão de contrato.
D3:L0977 | - Latência média, percentis e idade da mensagem mais antiga.
D3:L0978 | - Quantidade de retries, duplicidades evitadas e conflitos de versão.
D3:L0979 | - Diferenças de reconciliação ECOPAN × SAP.
D3:L0980 | ## 6.5 SLA inicial para validação
D3:L0981 | Os valores de SLA não constam na fonte e devem ser aprovados.
D3:L0982 | O acordo deve definir disponibilidade, horário de operação, tempo de aceite técnico, tempo de processamento, recuperação de falhas, janela de manutenção e tempos de atendimento por severidade.
D3:L0983 | # 7. Reconciliação e governança
D3:L0984 | ## 7.1 Reconciliação operacional
D3:L0985 | A reconciliação deve comparar, por período, as chaves e versões liberadas no ECOPAN com as recebidas, aceitas, rejeitadas, canceladas e registradas no SAP. O relatório deve apresentar totais por centro, material e data, além das divergências de quantidade e status.
D3:L0986 | ## 7.2 Procedimento de divergência
D3:L0987 | 1. Identificar se a diferença é de transmissão, transformação, validação ou persistência.
D3:L0988 | 2. Preservar mensagens e logs associados à correlação.
D3:L0989 | 3. Definir o sistema responsável pela correção.
D3:L0990 | 4. Reprocessar pela mesma chave e versão quando a falha for técnica.
D3:L0991 | 5. Gerar nova versão quando houver mudança funcional do conteúdo.
D3:L0992 | 6. Registrar encerramento, evidência e responsável.
D3:L0993 | ## 7.3 Governança do contrato
D3:L0994 | - Catálogo único de campos, domínios, obrigatoriedade e proprietário.
D3:L0995 | - Versionamento semântico: correção compatível, evolução compatível e quebra de contrato.
D3:L0996 | - Ambiente de testes com exemplos válidos e inválidos.
D3:L0997 | - Período de convivência entre versões e data de desativação.
D3:L0998 | - Aprovação conjunta de ECOPAN, integração, SAP funcional, segurança e operação.
D3:L0999 | ## 7.4 Retenção
D3:L1000 | Devem ser aprovados prazos distintos para logs técnicos, payloads, correlação funcional, evidências de teste e relatórios de reconciliação. Exclusões devem preservar a trilha mínima requerida por auditoria.
D3:L1001 | # 8. Testes, implantação e aceite
D3:L1002 | ## 8.1 Casos SIT
D3:L1003 | 1. Criação válida de necessidade com um item.
D3:L1004 | 2. Criação com múltiplos itens e unidades distintas.
D3:L1005 | 3. Reenvio idempotente da mesma versão.
D3:L1006 | 4. Conflito: mesma chave e versão com conteúdo diferente.
D3:L1007 | 5. Alteração com versão superior.
D3:L1008 | 6. Chegada fora de ordem e rejeição de versão obsoleta.
D3:L1009 | 7. Cancelamento antes e depois do processamento.
D3:L1010 | 8. Material, centro, unidade, quantidade ou data inválidos.
D3:L1011 | 9. Falha temporária no SAP seguida de retry bem-sucedido.
D3:L1012 | 10. Falha funcional direcionada à fila de exceção.
D3:L1013 | 11. Reconciliação sem diferenças e com diferenças provocadas.
D3:L1014 | 12. Teste de volume, paginação, timeout e retomada.
D3:L1015 | 13. Autenticação inválida, replay, acesso indevido e rotação de credencial.
D3:L1016 | ## 8.2 Casos UAT
D3:L1017 | - Liberação de necessidade real no ECOPAN e confirmação no SAP.
D3:L1018 | - Alteração de quantidade e data com histórico preservado.
D3:L1019 | - Cancelamento com retorno compreensível ao usuário.
D3:L1020 | - Correção de erro de cadastro e reenvio controlado.
D3:L1021 | - Consulta ponta a ponta por identificador externo.
D3:L1022 | - Relatório de reconciliação aprovado pelas áreas.
D3:L1023 | ## 8.3 Cutover
D3:L1024 | 1. Congelar alterações estruturais do contrato.
D3:L1025 | 2. Concluir de-para e saneamento de material, centro e unidade.
D3:L1026 | 3. Executar carga inicial em lote controlado.
D3:L1027 | 4. Reconciliar contagens e totais antes da ativação de deltas.
D3:L1028 | 5. Ativar credenciais, alertas, dashboards e escala de suporte.
D3:L1029 | 6. Executar teste de fumaça e validar retorno ao ECOPAN.
D3:L1030 | 7. Monitorar período de estabilização com reunião diária de incidentes.
D3:L1031 | ## 8.4 Critérios de aceite
D3:L1032 | - Ausência de duplicidade para reenvios.
D3:L1033 | - Rastreabilidade ponta a ponta por chave e correlação.
D3:L1034 | - Validações funcionais consistentes e mensagens acionáveis.
D3:L1035 | - Reconciliação com contagens e quantidades equivalentes.
D3:L1036 | - Segurança, logging, retry e fila de exceção testados.
D3:L1037 | - Runbook e responsabilidades aprovados.
D3:L1038 | # 9. Decisões obrigatórias antes do build
D3:L1039 | | ID | Decisão | Impacto |
D3:L1040 | |---|---|---|
D3:L1041 | | D-01 | Objeto SAP final que armazenará a necessidade. | Define API/objeto, campos, transações e retorno. |
D3:L1042 | | D-02 | API, arquivo, IDoc ou middleware e padrão síncrono/assíncrono. | Arquitetura, latência, retry e operação. |
D3:L1043 | | D-03 | Lista final de campos e domínios ECOPAN. | Esquema, mapeamento e validações. |
D3:L1044 | | D-04 | Granularidade: item por data ou agregado por período. | Volume, reconciliação e alterações. |
D3:L1045 | | D-05 | Política de versões fora de ordem. | Concorrência e consistência. |
D3:L1046 | | D-06 | Tratamento de cancelamento e objetos já processados. | Reversão, bloqueio e auditoria. |
D3:L1047 | | D-07 | Autenticação, rede e gestão de credenciais. | Segurança e disponibilidade. |
D3:L1048 | | D-08 | Volumetria, picos, frequência e SLA. | Capacidade, paginação e alertas. |
D3:L1049 | | D-09 | Retenção de payloads e logs. | Auditoria, privacidade e custo. |
D3:L1050 | | D-10 | Responsáveis por erro funcional, técnico e reconciliação. | Runbook e tempos de atendimento. |
D3:L1051 | # 10. Checklist de prontidão
D3:L1052 | - [ ] Objeto SAP e release confirmados
D3:L1053 | - [ ] Contrato e exemplos homologados
D3:L1054 | - [ ] De-para e dados mestres saneados
D3:L1055 | - [ ] Idempotência e versionamento aprovados
D3:L1056 | - [ ] Segurança e conectividade testadas
D3:L1057 | - [ ] Monitoramento, alertas e suporte ativos
D3:L1058 | - [ ] SIT e UAT aprovados
D3:L1059 | - [ ] Carga inicial reconciliada
D3:L1060 | - [ ] Plano de retorno e estabilização aprovados
D3:L1061 | [^1]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/4bec9116ac56435ca1332e4a75998d51.html?locale=en-US)
D3:L1062 | [^2]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/PRODUCT_ID/2f36056ae9a044bba55bcbad204b7bc5/4bec9116ac56435ca1332e4a75998d51.html)
D3:L1063 | [^3]: [Create Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/ab6845012ee148ba9c2694648c2a0685.html?locale=en-US)
D3:L1064 | [^4]: [Retrieve Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/364944fb5b1246c7b4de26401b5f1f82.html)
D3:L1065 | [^5]: [Outbound Delivery – Read (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2f36056ae9a044bba55bcbad204b7bc5/fe294558c95b0946e10000000a441470.html)
D3:L1066 | [^6]: [Query Outbound Deliveries \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/d989130cf30b4184a978d8ca7c8a84b1.html)
D3:L1067 | [^7]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/c89eec80ec2043d980cb7b8c89e0a00a.html)
D3:L1068 | [^8]: [OData V4 API: Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f296651f454c4284ade361292c633d69/dbf882e32bac456eb506bc415f0d2df1.html)
D3:L1069 | [^9]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD_PE/af9ef57f504840d2b81be8667206d485/c89eec80ec2043d980cb7b8c89e0a00a.html)
D3:L1070 | [^10]: [API for Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/0864cb07010642b3bde45a20de4975bc/f7457296d3774e75bc87af7042efa13c.html?q=brazil)
D3:L1071 | [^11]: [Operations for Purchase Orders \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/649d14483a984b788f3753ac88b37810.html?locale=en-US)
D3:L1072 | [^12]: [API_PURCHASEORDER_PROCESS_SRV - A_PurchaseOrder \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6b120435270a45c8b81b203e74c62aae/7955d657867b6264e10000000a4450e5.html)
D3:L1073 | [^13]:
D3:L1074 | [^14]: [Solved: API create outbound delivery purchase order - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-create-outbound-delivery-purchase-order/qaq-p/12359751)
D3:L1075 | [^15]: [SAP S/4 HANA OData v4 APIs available - Quick Refer... - SAP Community](https://community.sap.com/t5/financial-management-blog-posts-by-sap/sap-s-4-hana-odata-v4-apis-available-quick-reference-and-available-in-sap/ba-p/14328827)
D3:L1076 | [^16]: [SAP S/4HANA Sourcing and Procurement \| SAP Community](https://pages.community.sap.com/topics/s4hana/procurement)
D3:L1077 | [^17]: [Manage Purchase Orders App FAQ \| SAP S/4HANA Cloud for Sourcing and ...](https://pages.community.sap.com/topics/s4hana-cloud-sourcing-procurement/manage-purchase-orders-faq)
D3:L1078 | [^18]: [API for Outbound Delivery S/4HANA Cloud - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-for-outbound-delivery-s-4hana-cloud/qaq-p/12521632)
D3:L1079 | [^19]: [Outbound Delivery API S4HC - Create Delivery and t... - SAP Community](https://community.sap.com/t5/technology-q-a/outbound-delivery-api-s4hc-create-delivery-and-transmit-header-fields-value/qaq-p/12653732)
D3:L1080 | [^20]: [Material Documents - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/d4c919581bc30a02e10000000a44147b.html)
D3:L1081 | [^21]: [Operations for Material Document API \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/1aef4e402acd4c8b8ec2ea2bfda7715b.html)
D3:L1082 | [^22]: [OData API: Material Document - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/bfe185a3e1ea4fe0a39b12d0683853ff.html)
D3:L1083 | [^23]: [OData API \| SAP Help Portal](https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/odata-api)
D3:L1084 | [^24]: [Domain APIs (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/529fe34b88c14b6283fcb9680c29e99c/c16ab45f3212497a9ae77a5c9dcb77ea.html)
D3:L1085 | [^25]: [Create Material Documents \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/8bb0d08295044ee3af444b4f2a6e4457.html)
D3:L1086 | [^26]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/4bec9116ac56435ca1332e4a75998d51.html?locale=en-US)
D3:L1087 | [^27]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/PRODUCT_ID/2f36056ae9a044bba55bcbad204b7bc5/4bec9116ac56435ca1332e4a75998d51.html)
D3:L1088 | [^28]: [Create Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/ab6845012ee148ba9c2694648c2a0685.html?locale=en-US)
D3:L1089 | [^29]: [Retrieve Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/364944fb5b1246c7b4de26401b5f1f82.html)
D3:L1090 | [^30]: [Outbound Delivery – Read (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2f36056ae9a044bba55bcbad204b7bc5/fe294558c95b0946e10000000a441470.html)
D3:L1091 | [^31]: [Query Outbound Deliveries \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/d989130cf30b4184a978d8ca7c8a84b1.html)
D3:L1092 | [^32]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/c89eec80ec2043d980cb7b8c89e0a00a.html)
D3:L1093 | [^33]: [OData V4 API: Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f296651f454c4284ade361292c633d69/dbf882e32bac456eb506bc415f0d2df1.html)
D3:L1094 | [^34]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD_PE/af9ef57f504840d2b81be8667206d485/c89eec80ec2043d980cb7b8c89e0a00a.html)
D3:L1095 | [^35]: [API for Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/0864cb07010642b3bde45a20de4975bc/f7457296d3774e75bc87af7042efa13c.html?q=brazil)
D3:L1096 | [^36]: [Operations for Purchase Orders \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/649d14483a984b788f3753ac88b37810.html?locale=en-US)
D3:L1097 | [^37]: [API_PURCHASEORDER_PROCESS_SRV - A_PurchaseOrder \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6b120435270a45c8b81b203e74c62aae/7955d657867b6264e10000000a4450e5.html)
D3:L1098 | [^38]:
D3:L1099 | [^39]: [Solved: API create outbound delivery purchase order - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-create-outbound-delivery-purchase-order/qaq-p/12359751)
D3:L1100 | [^40]: [SAP S/4 HANA OData v4 APIs available - Quick Refer... - SAP Community](https://community.sap.com/t5/financial-management-blog-posts-by-sap/sap-s-4-hana-odata-v4-apis-available-quick-reference-and-available-in-sap/ba-p/14328827)
D3:L1101 | [^41]: [SAP S/4HANA Sourcing and Procurement \| SAP Community](https://pages.community.sap.com/topics/s4hana/procurement)
D3:L1102 | [^42]: [Manage Purchase Orders App FAQ \| SAP S/4HANA Cloud for Sourcing and ...](https://pages.community.sap.com/topics/s4hana-cloud-sourcing-procurement/manage-purchase-orders-faq)
D3:L1103 | [^43]: [API for Outbound Delivery S/4HANA Cloud - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-for-outbound-delivery-s-4hana-cloud/qaq-p/12521632)
D3:L1104 | [^44]: [Outbound Delivery API S4HC - Create Delivery and t... - SAP Community](https://community.sap.com/t5/technology-q-a/outbound-delivery-api-s4hc-create-delivery-and-transmit-header-fields-value/qaq-p/12653732)
D3:L1105 | [^45]: [Material Documents - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/d4c919581bc30a02e10000000a44147b.html)
D3:L1106 | [^46]: [Operations for Material Document API \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/1aef4e402acd4c8b8ec2ea2bfda7715b.html)
D3:L1107 | [^47]: [OData API: Material Document - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/bfe185a3e1ea4fe0a39b12d0683853ff.html)
D3:L1108 | [^48]: [OData API \| SAP Help Portal](https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/odata-api)
D3:L1109 | [^49]: [Domain APIs (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/529fe34b88c14b6283fcb9680c29e99c/c16ab45f3212497a9ae77a5c9dcb77ea.html)
D3:L1110 | [^50]: [Create Material Documents \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/8bb0d08295044ee3af444b4f2a6e4457.html)
D3:L1111 | [^51]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/4bec9116ac56435ca1332e4a75998d51.html?locale=en-US)
D3:L1112 | [^52]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/PRODUCT_ID/2f36056ae9a044bba55bcbad204b7bc5/4bec9116ac56435ca1332e4a75998d51.html)
D3:L1113 | [^53]: [Create Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/ab6845012ee148ba9c2694648c2a0685.html?locale=en-US)
D3:L1114 | [^54]: [Retrieve Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/364944fb5b1246c7b4de26401b5f1f82.html)
D3:L1115 | [^55]: [Outbound Delivery – Read (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2f36056ae9a044bba55bcbad204b7bc5/fe294558c95b0946e10000000a441470.html)
D3:L1116 | [^56]: [Query Outbound Deliveries \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/d989130cf30b4184a978d8ca7c8a84b1.html)
D3:L1117 | [^57]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/c89eec80ec2043d980cb7b8c89e0a00a.html)
D3:L1118 | [^58]: [OData V4 API: Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f296651f454c4284ade361292c633d69/dbf882e32bac456eb506bc415f0d2df1.html)
D3:L1119 | [^59]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD_PE/af9ef57f504840d2b81be8667206d485/c89eec80ec2043d980cb7b8c89e0a00a.html)
D3:L1120 | [^60]: [API for Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/0864cb07010642b3bde45a20de4975bc/f7457296d3774e75bc87af7042efa13c.html?q=brazil)
D3:L1121 | [^61]: [Operations for Purchase Orders \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/649d14483a984b788f3753ac88b37810.html?locale=en-US)
D3:L1122 | [^62]: [API_PURCHASEORDER_PROCESS_SRV - A_PurchaseOrder \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6b120435270a45c8b81b203e74c62aae/7955d657867b6264e10000000a4450e5.html)
D3:L1123 | [^63]:
D3:L1124 | [^64]: [Solved: API create outbound delivery purchase order - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-create-outbound-delivery-purchase-order/qaq-p/12359751)
D3:L1125 | [^65]: [SAP S/4 HANA OData v4 APIs available - Quick Refer... - SAP Community](https://community.sap.com/t5/financial-management-blog-posts-by-sap/sap-s-4-hana-odata-v4-apis-available-quick-reference-and-available-in-sap/ba-p/14328827)
D3:L1126 | [^66]: [SAP S/4HANA Sourcing and Procurement \| SAP Community](https://pages.community.sap.com/topics/s4hana/procurement)
D3:L1127 | [^67]: [Manage Purchase Orders App FAQ \| SAP S/4HANA Cloud for Sourcing and ...](https://pages.community.sap.com/topics/s4hana-cloud-sourcing-procurement/manage-purchase-orders-faq)
D3:L1128 | [^68]: [API for Outbound Delivery S/4HANA Cloud - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-for-outbound-delivery-s-4hana-cloud/qaq-p/12521632)
D3:L1129 | [^69]: [Outbound Delivery API S4HC - Create Delivery and t... - SAP Community](https://community.sap.com/t5/technology-q-a/outbound-delivery-api-s4hc-create-delivery-and-transmit-header-fields-value/qaq-p/12653732)
D3:L1130 | [^70]: [Material Documents - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/d4c919581bc30a02e10000000a44147b.html)
D3:L1131 | [^71]: [Operations for Material Document API \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/1aef4e402acd4c8b8ec2ea2bfda7715b.html)
D3:L1132 | [^72]: [OData API: Material Document - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/bfe185a3e1ea4fe0a39b12d0683853ff.html)
D3:L1133 | [^73]: [OData API \| SAP Help Portal](https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/odata-api)
D3:L1134 | [^74]: [Domain APIs (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/529fe34b88c14b6283fcb9680c29e99c/c16ab45f3212497a9ae77a5c9dcb77ea.html)
D3:L1135 | [^75]: [Create Material Documents \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/8bb0d08295044ee3af444b4f2a6e4457.html)
D3:L1136 | [^76]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/4bec9116ac56435ca1332e4a75998d51.html?locale=en-US)
D3:L1137 | [^77]: [Outbound Delivery (A2X) \| SAP Help Portal](https://help.sap.com/docs/PRODUCT_ID/2f36056ae9a044bba55bcbad204b7bc5/4bec9116ac56435ca1332e4a75998d51.html)
D3:L1138 | [^78]: [Create Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/ab6845012ee148ba9c2694648c2a0685.html?locale=en-US)
D3:L1139 | [^79]: [Retrieve Outbound Delivery \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/364944fb5b1246c7b4de26401b5f1f82.html)
D3:L1140 | [^80]: [Outbound Delivery – Read (A2X) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2f36056ae9a044bba55bcbad204b7bc5/fe294558c95b0946e10000000a441470.html)
D3:L1141 | [^81]: [Query Outbound Deliveries \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/d989130cf30b4184a978d8ca7c8a84b1.html)
D3:L1142 | [^82]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/c89eec80ec2043d980cb7b8c89e0a00a.html)
D3:L1143 | [^83]: [OData V4 API: Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f296651f454c4284ade361292c633d69/dbf882e32bac456eb506bc415f0d2df1.html)
D3:L1144 | [^84]: [Purchase Order (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD_PE/af9ef57f504840d2b81be8667206d485/c89eec80ec2043d980cb7b8c89e0a00a.html)
D3:L1145 | [^85]: [API for Purchase Order \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/0864cb07010642b3bde45a20de4975bc/f7457296d3774e75bc87af7042efa13c.html?q=brazil)
D3:L1146 | [^86]: [Operations for Purchase Orders \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/649d14483a984b788f3753ac88b37810.html?locale=en-US)
D3:L1147 | [^87]: [API_PURCHASEORDER_PROCESS_SRV - A_PurchaseOrder \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6b120435270a45c8b81b203e74c62aae/7955d657867b6264e10000000a4450e5.html)
D3:L1148 | [^88]:
D3:L1149 | [^89]: [Solved: API create outbound delivery purchase order - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-create-outbound-delivery-purchase-order/qaq-p/12359751)
D3:L1150 | [^90]: [SAP S/4 HANA OData v4 APIs available - Quick Refer... - SAP Community](https://community.sap.com/t5/financial-management-blog-posts-by-sap/sap-s-4-hana-odata-v4-apis-available-quick-reference-and-available-in-sap/ba-p/14328827)
D3:L1151 | [^91]: [SAP S/4HANA Sourcing and Procurement \| SAP Community](https://pages.community.sap.com/topics/s4hana/procurement)
D3:L1152 | [^92]: [Manage Purchase Orders App FAQ \| SAP S/4HANA Cloud for Sourcing and ...](https://pages.community.sap.com/topics/s4hana-cloud-sourcing-procurement/manage-purchase-orders-faq)
D3:L1153 | [^93]: [API for Outbound Delivery S/4HANA Cloud - SAP Community](https://community.sap.com/t5/enterprise-resource-planning-q-a/api-for-outbound-delivery-s-4hana-cloud/qaq-p/12521632)
D3:L1154 | [^94]: [Outbound Delivery API S4HC - Create Delivery and t... - SAP Community](https://community.sap.com/t5/technology-q-a/outbound-delivery-api-s4hc-create-delivery-and-transmit-header-fields-value/qaq-p/12653732)
D3:L1155 | [^95]: [Material Documents - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/d4c919581bc30a02e10000000a44147b.html)
D3:L1156 | [^96]: [Operations for Material Document API \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/1aef4e402acd4c8b8ec2ea2bfda7715b.html)
D3:L1157 | [^97]: [OData API: Material Document - Read, Create \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/bfe185a3e1ea4fe0a39b12d0683853ff.html)
D3:L1158 | [^98]: [OData API \| SAP Help Portal](https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/odata-api)
D3:L1159 | [^99]: [Domain APIs (OData V4) \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/529fe34b88c14b6283fcb9680c29e99c/c16ab45f3212497a9ae77a5c9dcb77ea.html)
D3:L1160 | [^100]: [Create Material Documents \| SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/8bb0d08295044ee3af444b4f2a6e4457.html)
