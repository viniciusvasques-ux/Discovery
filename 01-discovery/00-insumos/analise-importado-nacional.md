# Análise de opções Importado x Nacional

> **Origem:** `originais/documentos/analise-importado-nacional.docx` · **Tipo:** Documento convertido · **Método:** pandoc (docx para Markdown) · **Validação:** Pendente

**Limites desta conversão:** Imagens não descritas, salvo indicação.

---

**Segregação Nacional x Importado – Análise de Opções**

**Levando em conta que o RET não altera o custo de aquisição do material (preço médio móvel/Material Ledger), afetando apenas o tratamento fiscal na saída (CFOP, ICMS, campos de FCI/RET na NF-e), não é preciso usar a técnica de Split Valuation** — que é uma ferramenta de segregação de *valoração*, não de segregação fiscal.

**Alternativa 1 — Lote (Batch Management) sem valoração diferenciada**

Se o custo é o mesmo (ou a diferença é irrelevante para fins gerenciais), ative gestão de lotes no material único e use o lote como chave de segregação física/fiscal:

- **Segregação de estoque**: cada entrada (nacional via MIGO normal, importado via processo de importação) gera um lote distinto.
O lote já é um campo padrão em praticamente todas as tabelas transacionais (MSEG, MCHB, VBAP etc.), então o impacto nos sistemas satélites tende a ser muito menor do que introduzir Tipo de Valoração como chave adicional obrigatória.

- **Classificação do lote** (CT04/CL02, característica tipo "Origem Fiscal" com valores Nacional/Importado-RET): essa característica alimenta a determinação de imposto na NF-e (via BAdI/user-exit em J_1BTAX ou técnica de condição) automaticamente.
O sistema decide o CFOP/tratamento tributário pelo lote consumido, sem intervenção humana.

- **Determinação automática de lote** (transação COB1, estratégia de determinação): resolve exatamente a restrição — o encarregado da obra **seleciona o material necessário, sem saber origem ou lote**.
Defina a estratégia (ex.: FIFO por data de entrada, ou prioridade por origem se houver regra de negócio) e o sistema seleciona o lote na saída/STO automaticamente.

- **Rastreabilidade na venda para SPE**: como o fluxo intercompany STO (ME21N → VL10B → VL02N → MIGO) já carrega lote nativamente nesses documentos, o rastreio "estoque → consumo" fica garantido sem trabalho extra de mapeamento.

**Alternativa 2 — Valoração no nível de lote (Batch-Level Valuation)**

Se o custo realmente precisa ser diferente (o RET afeta o custo de aquisição capitalizado), existe um meio-termo pouco divulgado: **Split Valuation com Tipo de Valoração = Lote**, configurado de forma transparente.

- Tecnicamente ainda é Split Valuation por baixo dos panos (OMWC/OMCD), mas o sistema gera e associa o tipo de valoração automaticamente a cada lote no recebimento — o usuário nunca seleciona "tipo de valoração", só opera com lote normalmente.

- Isso resolve o problema de "o encarregado ter que optar" mesmo em cenário de custo diferenciado, porque a escolha do tipo de valoração fica embutida na determinação automática de lote (COB1), igual à Alternativa 1.

- O ponto de atenção real fica no Material Ledger/CKMLCP: com custeio real ativo, cada tipo de valoração roda apuração de custo separadamente — isso é overhead de processo mensal, não de operação diária dos encarregados.

- Ainda assim, o impacto nos "sistemas de suporte" é menor que dois materiais completos, porque a chave de negócio (código do material) permanece única — só a subchave interna de estoque muda.

**Alternativa 3 — Manter dois códigos de material, mas eliminar a decisão manual**

Se por algum motivo dois materiais ainda forem o preferível (ex.: para reporting gerencial mais simples), o problema do "encarregado ter que optar" pode ser resolvido sem tocar em lote/valoração:

- **Determinação/substituição automática de material** via técnica de condição (Listing/Exclusion — VB11/VB12, ou Material Determination na criação do pedido/STO): o sistema decide qual dos dois códigos usar com base em regra (estoque disponível, prioridade FIFO por origem, CD de origem), e o encarregado nunca vê a escolha — ele pede "o material X" e o sistema resolve internamente qual código sai fisicamente.

- Isso preserva a segregação total nos dois códigos (mais simples de auditar RET), mas empurra a complexidade de decisão para uma regra de sistema, não para o usuário de obra.

- Desvantagem: ainda multiplica mestre de material, MRP, BOM/PS (WBS) e qualquer integração que hoje trata "1 material = 1 registro" — que é exatamente o fato identificado como o maior custo.

**Camada complementar — segregação física no armazém (WM/EWM)**

Independente da opção lógica escolhida, vale técnica de **bin/depósito fixo por origem** (estratégia de picking/putaway) para separação física no CD, sem precisar de mais uma chave lógica — resolve o "onde fica" sem interferir no "como o sistema contabiliza".

**Recomendação**

Dado o cenário já mapeado (RET, ICMS 4%, FCI/nFCI — que são majoritariamente tratamento de *saída/tributação*, não custo de aquisição em si), a Alternativa 1 (lote sem valoração diferenciada + classificação de lote alimentando determinação fiscal automática) tende a resolver o problema com o menor raio de impacto nos sistemas de suporte, mantendo um único código de material e removendo completamente a decisão manual do encarregado via COB1.

**Custeio Único – Media Móvel**

A decisão de custeio único por média móvel é uma boa notícia para a arquitetura: ela **elimina a necessidade de qualquer segregação de valoração** e confirma exatamente o caminho da Alternativa 1 que discutimos — lote sem valoração diferenciada.
Vale destacar um ponto técnico importante: nem precisa "calcular manualmente" a média entre os dois estoques — é assim que o preço médio móvel já funciona nativamente quando as duas origens entram no mesmo estoque valorado (MBEW).
Cada entrada (nacional ou importada) atualiza o mesmo preço médio ponderado automaticamente; não é uma lógica adicional a construir.

**Desenho resultante**

**1. Gestão de lotes sem Split Valuation**: Ative o indicador de lote no material (view Compras/MRP2 — "Batch management"), mas **não** atribua Categoria de Valoração (Valuation Category) em nenhum lote.
Sem isso, o sistema nunca entra no fluxo de Split Valuation — os lotes compartilham um único MBEW/preço médio móvel por centro, exatamente o comportamento desejado.
Nenhum sistema satélite que hoje lê "material + centro" para custo precisa mudar.

**2. Classificação de lote carregando a informação fiscal**: Criar uma característica de lote (CT04/CL02 — algo como ZORIGEM_FISCAL: Nacional/Importado-RET) e, se fizer sentido para o rastreio da Duimp, um segundo atributo com o número da Declaração de Importação vinculada ao lote.
Isso dá a rastreabilidade fiscal (quem precisa provar a origem para o regime especial) **sem qualquer relação com o custo contábil**, que já está resolvido pela média móvel única.

**3. Determinação automática de lote na saída/STO** Configuração de estratégia em COB1 para a saída de estoque na entrega (VL10B) do fluxo intercompany.
O encarregado da obra não escolhe nada — pede o material, o sistema resolve o lote pela estratégia definida (tipicamente FIFO por data de entrada, mas pode ser outra regra se houver benefício fiscal em priorizar consumo de lote importado/RET).

**4. Determinação tributária automática a partir do lote** O CFOP/tratamento de RET/ICMS 4%/FCI na NF-e da STO (e na NF-e de entrada na SPE) passa a ser determinado lendo a característica de classificação do lote consumido — via BAdI de determinação de imposto (J_1BTAX) ou técnica de condição no TAXBRA — em vez de depender de escolha manual ou de um segundo código de material.

**Ponto em aberto:**

Como o custo já não diferencia mais nacional de importado, a única razão de negócio para a estratégia de consumo de lote (COB1) deixa de ser financeira e passa a ser puramente fiscal/documental — por exemplo, se a fiscalização do RET exigir vincular a saída a uma Duimp específica, pode haver necessidade de esgotar o lote importado antes do nacional (ou vice-versa), em vez de um FIFO simples por data.

**Ajuste no desenho**

**O lote/classificação é o determinante da origem**, mas a leitura dessa informação para determinar o RET só precisa acontecer no ponto de faturamento Intercompany (ISTO), não em cada movimento físico de estoque:

- **STO física dentro do CD (ou entre CD e a etapa não tributada)**: segue seu fluxo normal de MIGO com lote, sem nenhuma lógica fiscal adicional acoplada — é só rastreabilidade, o lote viaja no documento de material (MSEG-CHARG) sem gatilho de imposto.

- **ISTO (venda Intercompany para a SPE)**: é aqui que a característica de classificação do lote (ZORIGEM_FISCAL = Importado/RET) precisa ser lida para acionar o tratamento tributário — CFOP de RET, ICMS 4%, campos de FCI/nFCI na NF-e gerada em VF04. O hook fica na determinação de imposto do faturamento (J_1BTAX/TAXBRA), que já enxerga o lote via a entrega (VL02N) que originou a fatura.

Isso reduz o escopo de customização: não precisa instrumentar toda movimentação de estoque com lógica fiscal — só o ponto de faturamento da ISTO precisa "perguntar" ao lote qual é a origem.

**Um ponto que vale fechar**

Como o RET só nasce (do ponto de vista fiscal) no momento da ISTO, a rastreabilidade de lote precisa **sobreviver até esse ponto**, mesmo que o material tenha passado por movimentações internas não tributadas antes.
Isso já é garantido nativamente pelo SAP (o lote se propaga em toda a cadeia de documentos de estoque), mas vale confirmar um detalhe de processo:

Não é necessário rastrear no “estoque” da obra. Na verdade, o estoque da obra não existe já que todos os materiais são consumidos no fechamento mensal.

**Desenho fechado**

**No CD (estoque valorado):**

- Material único, gestão de lotes ativada, **sem** Categoria de Valoração (não entra em Split Valuation) — preço médio móvel único, misturando nacional e importado, como já decidido.

- Classificação de lote (ZORIGEM_FISCAL: Nacional/Importado-RET) só para identificar origem, sem vínculo com custo.

- Determinação automática de lote na saída (COB1) — encarregado/planejador não escolhe nada.

**Movimentação física interna (STO, não tributado):**

- Lote trafega normalmente no documento de material (MSEG-CHARG), sem nenhum gatilho fiscal.

**Faturamento Intercompany para a SPE (ISTO, tributado):**

- Único ponto onde a classificação do lote é lida para acionar CFOP de RET, ICMS 4% e campos de FCI/nFCI na NF-e (via determinação de imposto em J_1BTAX/TAXBRA).

**Na SPE/obra:**

- Recebimento sem necessidade de manter lote segregado — pode ser tratado como estoque "solto" (sem controle de saldo por lote) a partir da entrada, já que o consumo na obra não exige rastrear a origem.
A NF-e da ISTO já é o registro fiscal suficiente do RET.

Isso dá o menor raio de impacto possível: nenhuma mudança em sistemas satélites que leem "material + centro" para custo, nenhuma duplicação de material, e a única customização fiscal fica concentrada no ponto de faturamento Intercompany, que já é onde têm o framework J_1B rodando.

Configuração:

Antes de entrar na configuração, uma correção de precisão que vale a pena registrar: como a saída de estoque do fluxo ISTO acontece via entrega (VL02N), a determinação de lote relevante é a de **Vendas e Distribuição** (estratégia de busca de lote em entrega), não a COB1 pura.
COB1 é a transação de determinação de lote para **Gestão de Materiais standalone** (movimentos sem entrega, tipo 201/261/311 direto via MIGO/MB1B).
Como o fluxo MRV no CD será ME21N → VL10B → **VL02N** → MIGO → VF04, o ponto de determinação de lote fica no picking da entrega, configurado via **VCH1/VCH2/VCH3**.

**1. Determinação de lote na entrega (VCH1)**

**Customizing (SPRO):** Logistics Execution → Shipping → Picking → Batch Determination

Passos:

1. **Definir estratégia de busca** — em Batch Search Procedure Definition, crie um tipo de estratégia (ex: ZSTO_FIFO) associado à condição técnica padrão de determinação de lote.

2. **Definir critério de seleção/ordenação** — como não há exigência de priorizar RET, o critério de ordenação (Sort Sequence) pode ser simplesmente **data de criação do lote crescente (FIFO puro)**, usando o campo padrão de data de vencimento/criação do lote (LOBM_HSDAT ou LOBM_VFDAT conforme disponível).

3. **Atribuir a estratégia ao tipo de item de entrega** — vincule ZSTO_FIFO à combinação Tipo de Entrega + Categoria de Item (ex: NL / NLN, típico de STO) na tabela de determinação (OVRQ ou tela equivalente de atribuição de procedimento de busca).

4. **Ativar determinação automática de lote** — flag em Activate Automatic Batch Determination para o tipo de entrega usado no fluxo Intercompany, garantindo que o sistema resolva o lote no momento do VL10B/VL02N sem tela de seleção manual para o usuário.

5. **Manter o registro de estratégia** via VCH1, informando a combinação Centro/Material (chave da tabela de condição escolhida) e vinculando ao tipo de estratégia criado.

Resultado prático: o planejador/encarregado roda VL10B normalmente; o sistema já grava o lote determinado na entrega sem tela extra, e esse lote segue para o MIGO de saída e para o item de fatura (VBRP-CHARG).

*Se existir algum trecho do processo com saída direta via MIGO/MB1B (sem entrega) — por exemplo, ajustes de estoque internos ao CD — aí sim a configuração espelha em COB1, sob Logistics - General → Batch Management → Batch Determination and Check Activation, com a mesma lógica de estratégia/critério de ordenação.*

**2. Determinação fiscal do RET a partir do lote (na ISTO)**

Aqui a chave é trazer a classificação do lote (ZORIGEM_FISCAL) para dentro da estrutura de comunicação de preço/imposto, já que CHARG não é campo nativo em KOMP/KOMK.

**Passo A — Disponibilizar o campo:**

- Estrutura de apêndice KOMPAZ (ou include Z equivalente): criar campo ZZORIGEM.

- Rotina de preenchimento: USEREXIT_PRICING_PREPARE_TKOMP (em RV60AFZZ, já que o gatilho é na fatura VF04, lendo VBRP-CHARG) — a rotina lê a característica de classificação do lote via BAPI_OBJCL_GETDETAIL (ou leitura direta de AUSP/KSSK) e popula ZZORIGEM = Nacional/Importado.

- Incluir ZZORIGEM no catálogo de campos de condição (KOMG) via IMG Maintain Field Catalog for Pricing.

**Passo B — Tabela de condição e determinação de CFOP/imposto:**

- Criar tabela de condição nova (ex: Centro + ZZORIGEM) na sequência de acesso do tipo de condição responsável pela determinação de CFOP/código de imposto no procedimento TAXBRA.

- Manter registros: Centro CD + ZZORIGEM = Importado → CFOP/código de imposto de RET com ICMS 4%; Centro CD + ZZORIGEM = Nacional → tratamento padrão.

Essa parte fica **parametrizavel pelo time fiscal via tabela de condição** (transação de manutenção de condições), sem depender de ABAP a cada mudança de regra — o que reduz a dependência do time técnico no dia a dia.

**Passo C — Campos específicos de NF-e (FCI/nFCI, indicador RET, nº da Duimp):** Esses campos não fazem parte do procedimento de precificação — eles são preenchidos na geração do XML da NF-e.
Como o dado de origem (lote → Duimp vinculada) precisa ser buscado de qualquer forma, o caminho mais direto é uma **BAdI no ponto de saída da NF-e** (na sua versão, tipicamente a BAdI de mapeamento outbound do J_1BNFE/framework de NF-e do S/4HANA — vale confirmar o nome exato da BAdI na sua release, já que variou entre EHPs), lendo:

- O lote do item de fatura (VBRP-CHARG)

- A característica de classificação (ZORIGEM_FISCAL)

- Se necessário, uma tabela Z de vínculo Lote→Número da Duimp (populada uma única vez no MIGO de importação), para alimentar o campo nFCI/RET no XML.

**Recomendação de escopo:** usar técnica de condição (Passo A/B) para tudo que é CFOP/tributação "comercial" — isso mantém a lógica auditável e alterável sem ABAP. Reserve a BAdI (Passo C) só para os campos estruturais da NF-e que não têm lugar natural no procedimento de precificação (Duimp, FCI).
Isso limita a customização de código ao mínimo necessário, coerente com a preocupação de preservar sem impacto o ambiente customizado.

**Validação**

Depois de configurado, o teste de ponta a ponta é: VL10B → VL02N (confirmar lote determinado automaticamente na entrega) → VF01/VF04 (usar o botão **Análise** nas condições do item de fatura para confirmar que ZZORIGEM foi lido corretamente e que a condição de CFOP/RET foi acionada) → conferir XML gerado com os campos de FCI/RET preenchidos apenas quando ZZORIGEM = Importado.

Dado que essa é uma mudança fiscal (procedimento TAXBRA + BAdI de NF-e), faz sentido rodar essa implementação em um ambiente apartado para mudanças fiscais de alto risco antes de promover para QAS.

**Gerenciamento da Mudança:**

**O controle de material por lote** **não é a nível de material (MARA), é a nível de centro** (campo MARC-XCHPF, mantido na view de Compras ou MRP2 do mestre, por centro).
Isso é bom porque significa que dá para ativar lote **só no centro do CD** e manter os centros das SPEs/obra sem controle de lote — exatamente coerente com a decisão de não rastrear origem internamente na obra.

**Implicação para o desenho**

Como o indicador é por centro, o cenário "CD com lote → SPE sem lote" é um fluxo padrão suportado pelo SAP: ao entrar estoque em um centro não gerenciado por lote via STO/ISTO vindo de um centro que é, o sistema simplesmente não carrega mais o controle de saldo por lote no destino — o que bate exatamente com "internamente, na obra não é necessário rastrear".

**Procedimento para ativar em material já existente**

O SAP **não permite conversão de estoque existente** — não existe transação que "migre" saldo sem lote para lote. É sempre um corte (cutover), com regras rígidas de bloqueio:

**1. Pré-condições (bloqueantes)**

- Estoque zerado no centro do CD em **todos** os tipos de estoque (livre, bloqueado, qualidade, em trânsito) — confira via MMBE. Enquanto houver qualquer saldo, o MM02 recusa a mudança do indicador.

- Nenhum documento em aberto que ainda vá gerar movimento de mercadoria sem lote referenciando esse material nesse centro: pedidos de compra em aberto, ordens STO/ISTO em aberto, reservas, ordens de produção.
Esses documentos não recebem lote retroativamente — precisam ser encerrados/cancelados antes do corte e recriados depois.

- Essa restrição e o comportamento estão documentados na nota OSS clássica 30656 ("Switching on/off batch management"), que vale ter como referência formal no projeto.

**2. Sequência de corte**

1. Pesquisar via ME2M/ME2L (pedidos) e nas ordens STO/ISTO abertas tudo que referencia o material no centro do CD.

2. Zerar fisicamente o saldo (consumir ou transferir) até MMBE mostrar zero no centro.

3. Fechar/cancelar os documentos abertos identificados no passo 1.

4. Em MM02, view Compras (ou MRP2) **do centro do CD**, marcar o indicador "Gestão de lotes". Não tocar no indicador nos centros de obra/SPE.

5. Reabastecer o estoque (entrada de compra normal ou movimento 561 para saldo inicial) — a partir daqui todo recebimento exige informar lote, e é aí que entram a determinação automática (VCH1) e a classificação ZORIGEM_FISCAL que já desenhamos.

6. Recriar (não editar) qualquer pedido/STO que tenha sido cancelado no passo 3, já no cenário pós-corte.

**3. Ponto de atenção** Não existe estado intermediário — a partir do corte, todo movimento novo naquele centro exige lote; não é possível deixar o saldo antigo "sem lote" coexistindo com entradas novas "com lote" no mesmo centro.
Por isso o zeramento prévio é obrigatório, não opcional.

Se o material já tiver volume relevante de estoque no CD hoje, vale planejar o corte alinhado com uma janela de baixo movimento (ex.: início de mês, antes de reposição grande), já que o zeramento físico pode exigir consumir ou transferir saldo real, não é um ajuste só de sistema.

**ATENÇÃO:**

**O que continua funcionando sem ajuste**

No S/4HANA, as tabelas de estoque tradicionais (MARD, MCHB) são views de compatibilidade derivadas do documento de material (MATDOC), então **totalização de saldo por material/centro continua correta** — um relatório que soma estoque no nível centro/material (MMBE, MB52, ou Z-report que agrega) não perde visibilidade nem precisa mudar, porque o total é a soma dos lotes por trás.

Também não são afetados:

- **MRP** — o planejamento roda no nível material/centro; lote só é resolvido na execução (GR/GI), não na explosão de necessidades, a menos que vocês tenham MRP específico por lote ativo (não é o caso aqui).

- **Custeio/Material Ledger** — como não há Split Valuation, não existe preço por lote; o preço médio móvel continua único, sem qualquer impacto.

- **Listas técnicas, roteiros, informação de compras, listas de fonte** — operam acima do nível de lote.

**Onde realmente há risco**

1. **Qualquer processo que executa movimento de mercadoria sem informar lote vai falhar (erro bloqueante).** Este é um problema restrito ao CD. Isso inclui: programas customizados chamando BAPI_GOODSMVT_CREATE, sessões de batch-input para MB1B/MIGO, IDocs de movimento (WMMBXY/MBGMCR), qualquer RFC de terceiros que gere 101/201/261/311 para esse material nesse centro.
O sistema vai exigir o campo lote (mensagem tipo "informe o lote") e o processo para até ser corrigido — é erro, não corrupção de dado, mas derruba a automação que hoje roda sem essa tela.
Como somente o CD terá material loteado, será uma questão de fácil administração e implementação.

**2. Mitigação que evita reescrever a maioria desses programas:**

- **Numeração interna de lote** (IMG: Logistics General → Batch Management → Batch Number Assignment, nível cliente ou material): se ativa, o recebimento (101, seja da compra nacional ou da importação) gera o número de lote automaticamente, sem que o programa de entrada precise informá-lo.
Resolve o lado de recebimento praticamente sem tocar em interface.

- **Determinação automática de lote na saída/consumo** (a estratégia VCH1 mais a ativação equivalente para movimentos MM diretos via COB1/customizing de tipo de movimento): resolve o lado de saída pelo mesmo caminho.

Com essas duas frentes ativas, a maior parte dos "processos antigos" nem percebe a mudança — o lote é preenchido automaticamente por trás.

**3. O que precisa de levantamento manual, não automatizável:**

- Programas Z que fazem SELECT ... WHERE CHARG = ' ' (filtro explícito por lote em branco) para esse material — vão parar de retornar linha, já que o campo passa a vir preenchido.
É o tipo de coisa que só aparece testando, não tem mitigação de configuração.

- Processos de **inventário físico** (RM07MMBL e afins) — a contagem passa a ser por lote; se houver rotina de contagem cíclica customizada, as folhas de contagem mudam de formato.

- Se usarem **WM clássico** (não EWM) no CD, as ordens de transporte (TO) de picking passam a exigir split por lote na retirada — verificar se a estratégia de remoção de bin já está preparada, ou se precisa complementar a VCH1 com a estratégia de saída de WM.

**Recomendação prática**

Antes do corte, faça um levantamento em SE16N/ST05 (ou trace de autorização) de quais programas/BAPIs/IDocs tocam movimento de mercadoria para esse material nesse centro nos últimos meses — isso te dá a lista real de "quem vai quebrar" em vez de auditar código às cegas.
Ative numeração interna de lote e as duas determinações automáticas (VCH1 e a de MM direto) **antes** de reabastecer o estoque no passo 5 do corte já desenhado, e teste o conjunto no ambiente apartado com um ciclo completo (recebimento → STO → ISTO → consumo) antes de promover para homologação.

**Alternativa a estudar:**

- **Lote 0000000001 – Importado**

- **Lote 0000000002 – Nacional**

É viável e, tecnicamente, simplifica bastante o desenho — mas troca um tipo de risco (impacto em sistemas) por outro tipo (granularidade fiscal) que precisa ser validado antes de fechar.

O que essa simplificação resolve

Usar lote fixo por categoria (não um lote novo a cada recebimento) elimina praticamente toda a complexidade de determinação automática desenhada no inico do documento:

- Não precisa de estratégia FIFO em VCH1/COB1 — não há "qual lote escolher entre vários", só existem dois valores possíveis e a escolha decorre da origem do documento de compra, não de uma regra de ordenação de estoque.

- A determinação fiscal fica mais simples ainda que a classificação de lote — em vez de criar característica ZORIGEM_FISCAL e ler via BAPI_OBJCL_GETDETAIL/AUSP, o próprio número do lote já é o discriminador.
Basta mapear CHARG = '0000000001' → tratamento RET diretamente na tabela de condição (ou na rotina de preenchimento do campo Z, só que agora é um IF CHARG = '0000000001' em vez de uma leitura de classe).
Menos código, menos pontos de manutenção.

- Batch master (MSC1N) criado uma única vez por material — não há proliferação de lotes ao longo do tempo, então relatórios de estoque por lote (MCHB) ficam sempre com só duas linhas por material/centro.

O que esta simplificação impede:

Não é possível fazer rastreabilidade por Fornecedor/Remessa no mercado nacional e Processo de Importação/Duimp na compra internacional. No futuro, quando esta necessidade for imposta, será necessário alterar o modelo.

Dois riscos que precisam ser validados antes de adotar

1\. Risco fiscal — granularidade do FCI/nFCI (Convênio ICMS 38/2013) Este é o ponto que mais me preocupa e não decido por vocês: o FCI não é um atributo de "categoria importado", é um atributo de operação de importação específica — cada Duimp tem sua própria composição de custo (valor aduaneiro, II, IPI, frete) e, teoricamente, seu próprio código de FCI, que precisa ser recalculado/reemitido quando a composição de custo varia além do limite do convênio.
Se todo material importado for fisicamente misturado num único lote genérico, na hora de emitir a NF-e da ISTO qual FCI usar, se aquele lote acumula unidades de múltiplas Duimps com composições de custo potencialmente diferentes?

Isso não inviabiliza a ideia, mas exige uma decisão de governança fiscal explícita: por exemplo, manter um FCI "vigente" único por material, atualizado sempre que uma nova importação alterar a composição de custo além do limite legal, aceitando que o vínculo é por categoria e não por remessa.
Vale confirmar com quem responde pelo compliance do RET se essa aproximação é aceitável ou se existe exigência de rastreio por Duimp que o lote fixo perderia.

2\. Risco operacional — erro de digitação no recebimento Com lote dinâmico por recebimento (o desenho anterior), o erro mais comum (esquecer de informar lote) é bloqueante — o sistema recusa o movimento.
Com lote fixo, o erro mais provável é digitar o lote errado por engano (postar uma importação no lote nacional) — e isso não é bloqueado pelo sistema, porque ambos os lotes são válidos para o material.
Esse erro é silencioso: só aparece numa auditoria do RET, quando já é tarde.

Recomendação para mitigar: não deixe o usuário digitar o lote no MIGO. Implemente uma rotina simples (BAdI de MIGO, MB_MIGO_BADI ou substituição no EXIT_SAPMM07M) que preenche automaticamente o lote com base no tipo de documento de compra ou em um indicador no pedido (ex.: tipo de item de importação, ou um campo customizado no cabeçalho do PO indicando "operação de importação").
Assim, a decisão nacional/importado é feita uma vez, na criação do pedido de compra — que já é onde essa informação nasce naturalmente — e o recebimento só herda, sem intervenção humana repetida.

Ajustes de configuração necessários

- Nível de lote (OMCT): confirme que está em "nível de material" (padrão recomendado) — isso garante que o lote 0000000001 do Material A e o 0000000001 do Material B sejam registros de lote independentes, mesmo compartilhando o número.

- Numeração externa de lote: para forçar exatamente esses dois números (em vez de numeração interna sequencial), ative atribuição manual/externa de número de lote no material (ou defina uma faixa de numeração externa restrita a esses dois valores).

- Criação única dos lotes: via MSC1N, criar os dois registros de lote por material antes do corte de ativação que já desenhamos.

Recomendação: viabilizar a automação de preenchimento no recebimento (ponto 2) é o que realmente reduz o risco prático dessa simplificação — sem ela, o modelo de 2 lotes fixos transfere o risco de "sistema" para "erro humano recorrente", que é mais difícil de auditar depois.
O ponto 1 (FCI) deverá ser levado para confirmação formal com o time fiscal antes de fechar, porque é uma decisão de compliance, não de arquitetura SAP.
