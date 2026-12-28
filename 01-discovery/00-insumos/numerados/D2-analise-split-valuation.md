# D2 — analise-split-valuation.md

D2:L0001 | # Análise de Split Valuation
D2:L0002 | > **Origem:** `originais/documentos/analise-split-valuation.docx` · **Tipo:** Documento convertido · **Método:** pandoc (docx para Markdown) · **Validação:** Pendente
D2:L0003 | **Limites desta conversão:** Imagens não descritas, salvo indicação.
D2:L0004 | ---
D2:L0005 | **SPLIT VALUATION**
D2:L0006 | A ativação do mecanismo de *Split Valuation* (Avaliação Separada) no SAP S/4HANA é feita a nível global e por Centro (*Plant*), mas a aplicação prática ocorre **item a item**, diretamente no mestre de materiais (MM01/MM02).
D2:L0007 | Os materiais que não demandam essa quebra continuarão funcionando exatamente como estão hoje, sem qualquer impacto nas tabelas ou na operação diária.
D2:L0008 | O esforço de implantação não está na quantidade total de SKUs, mas sim na **estratégia de conversão dos itens que passarão a usar o Split Valuation**.
D2:L0009 | **Estratégia de Implementação:**
D2:L0010 | Para os SKUs que decidir migrar para *Split Valuation*, o esforço técnico e operacional é considerado de **médio a alto**.
D2:L0011 | O SAP possui uma trava sistêmica rígida: **não é possível ativar o Split Valuation em um material que possua saldo em estoque ou documentos abertos.
D2:L0012 | Esta situação NÃO se aplica a MRV, já que somente o CD terá Split Valuation e o estoque inicial é ZERO.**
D2:L0013 | Para cada SKU que for convertido, é preciso seguir este plano de ação:
D2:L0014 | \[Zerar o Estoque (MB1C/MIGO)\] ──► \[Limpar POs, Requisições e Ordens Abertas\] ──► \[Alterar o Cadastro (MM02)\] ──► \[Criar as Visões de Sub-Custo\] ──► \[Devolver o Estoque com o Tipo de Avaliação\]
D2:L0015 | **Passo 1: Limpeza de Dados**
D2:L0016 | - **Zerar o Estoque:** É preciso fazer a baixa temporária de todo o inventário físico do SKU para uma conta de compensação.
D2:L0017 | - **Encerrar Documentos:** Pedidos de Compras (POs) abertos, requisições, registros de inventário físico não estornados precisam ser eliminados ou concluídos.
D2:L0018 | **Passo 2: Alteração do Cadastro no Mestre de Materiais**
D2:L0019 | - Na visão de **Contabilidade 1**, você alterará o campo **Categoria de Avaliação**, inserindo X para lotes automáticos, B para origem (Importado/Nacional), etc.
D2:L0020 | - *Nota técnica:* O registro mestre principal (Cabeçalho) será obrigatoriamente forçado para o Controle de Preço **V** (Média Móvel), pois ele passará a consolidar a média ponderada das sub-visões.
D2:L0021 | **Passo 3: Criação das Visões de Sub-Custo**
D2:L0022 | - Você estenderá o material (MM01) criando os **Tipos de Avaliação**.
D2:L0023 | - Se o critério for Importado vs. Nacional, deverá ser criada a sub-visão IMPORTADO e a sub-visão NACIONAL. Cada uma dessas sub-visões pode ter seu próprio preço (seja *Standard* **S** ou Média Móvel **V**).
D2:L0024 | **Passo 4: Retorno do Estoque**
D2:L0025 | - Faz-se o upload do estoque novamente, mas agora apontando cada lote/quantidade para o seu respectivo *Tipo de Avaliação.*
D2:L0026 | **Estratégia de Mitigação de Impacto**
D2:L0027 | 1. **Filtro:** Identifique quantos SKUs realmente precisam de *Split Valuation*.
D2:L0028 | Geralmente, em Centros de Distribuição voltados para construção civil, o foco fica restrito a insumos críticos flutuantes (como estruturas metálicas, cabos, acabamentos importados de alto valor ou itens recuperáveis/remanufaturados).
D2:L0029 | 2. **Automação via LSMW / LTMC:** Para os itens selecionados, utilizar ferramentas de carga do S/4HANA (como o *Migrate Your Data* - LTMC) para criar as sub-visões de contabilidade em massa.
D2:L0030 | 3. **Virada de Mês:** Executar a janela de conversão estritamente no final do período contábil (após o corte do faturamento e antes da abertura do novo período), aproveitando o momento em que o inventário físico e os documentos já estão sendo naturalmente saneados pela Controladoria.
D2:L0031 | - **IMPACTO PARA A MRV:**
D2:L0032 | O *Split Valuation* exige a parametrização das regras de contabilização (BSX/WRX na OBYC).
D2:L0033 | Na prática, a configuração do SAP é feita em dois momentos: **ajuste global (Company Code)** e **Local de Operação (centro)**.
D2:L0034 | Significa que você ativa a *capacidade* de usar o Split Valuation para a empresa inteira, mas decide o *impacto financeiro* e a operação de forma isolada em cada filial, canteiro ou Centro de Distribuição.
D2:L0035 | Para quem gerencia o sistema e as finanças, isso traz implicações muito específicas no dia a dia:
D2:L0036 | **1. A Nível Global: O "Menu de Opções" é Único**
D2:L0037 | Configurar a nível global significa que a estrutura de como o estoque pode ser dividido é definida uma única vez para todo o ambiente SAP da empresa.
D2:L0038 | - **Categorias de Avaliação:** É definida globalmente os *critérios* de divisão. Por exemplo:
D2:L0039 | - Categoria **B**: Origem (Nacional vs. Importado).
D2:L0040 | - Categoria **H**: Origem (Interna vs. Externa).
D2:L0041 | - Categoria **X**: Automática por Lote.
D2:L0042 | - **Tipos de Avaliação:** São as subcontas permitidas dentro de cada critério (ex: NACIONAL e IMPORTADO).
D2:L0043 | **Na prática:** Criada a categoria "Origem" globalmente, essa opção estará disponível para qualquer filial da empresa no Brasil.
D2:L0044 | Um centro não pode criar um critério exclusivo que não tenha sido aprovado e configurado globalmente.
D2:L0045 | **2. A Nível de Centro (Plant):**
D2:L0046 | Mesmo que a estrutura seja global, **a ativação e o comportamento do custo são locais**.
D2:L0047 | **O mesmo SKU pode ser "Split" no CD e "Comum" na Obra**
D2:L0048 | O Centro de Distribuição (Centro CD01) faz as importações e precisa separar o custo do aço importado do aço nacional.
D2:L0049 | Já os canteiros de obras (Centros OB01 e OB02) apenas recebem o material e não querem essa complicação no inventário local.
D2:L0050 | - No Centro CD01, ativar o Split Valuation para aquele SKU. O estoque lá será dividido.
D2:L0051 | - No Centro OB01, **não** ativar. Para a obra, o material entra e sai pelo custo médio ponderado local, sem divisões.
D2:L0052 | **Determinação de Contas Contábeis (OBYC) Diferente por Centro**
D2:L0053 | Embora os tipos de avaliação (NACIONAL/IMPORTADO) sejam globais, deverá ser vinculada a ativação deles a uma **Classe de Avaliação** local.
D2:L0054 | - Se o Centro de Distribuição (CD01) estiver localizado em um estado com incentivo fiscal de importação, as contas contábeis de estoque e variação (via OBYC) podem ser direcionadas para uma conta específica do plano de contas daquela filial.
D2:L0055 | - O CD e as obras podem ter estratégias de preço diferentes para o mesmo Valuation Type (um centro usando preço *Standard* **S** e outro usando *Média Móvel* **V**).
D2:L0056 | **O Impacto no Mestre de Materiais (MM02)**
D2:L0057 | Quando for cadastrar ou alterar um material, essa divisão fica nítida nas visões de contabilidade:
D2:L0058 | 1. Ao abrir a tela, o SAP exige que você digite o **Centro**.
D2:L0059 | 2. Na visão *Accounting 1*, o campo **Valuation Category** (onde informa se o item é split ou não) muda o comportamento do cadastro **apenas para aquele centro digitado**.
D2:L0060 | 3. Se mudar de centro na tela, o campo estará em branco, permitindo que aquela filial trabalhe com o material de forma convencional.
D2:L0061 | **Resumo:** A TI configura o comportamento do Split Valuation de forma centralizada (Global) para manter o sistema limpo e padronizado, mas a Controladoria e o Suprimentos ligam e desligam essa ferramenta (Por Centro) onde for financeiramente estratégico para o negócio.
D2:L0062 | **IMPACTO NO AMBIENTE**
D2:L0063 | O impacto em relatórios e customizações (programas Z) acontece porque o mecanismo altera a **chave primária** de como o SAP enxerga o estoque e o custo.
D2:L0064 | Sem *Split Valuation*, o SAP busca o custo e o estoque com apenas duas variáveis: **Material + Centro**.
D2:L0065 | Com *Split Valuation*, o SAP passa a exigir três variáveis: **Material + Centro + Tipo de Avaliação.**
D2:L0066 | Se os relatórios atuais ignoram a terceira variável, eles vão **duplicar linhas**, **somar valores de forma errada** ou simplesmente **ignorar os custos reais** das sub-visões.
D2:L0067 | **Ajuste de código (ABAP/Consultas):**
D2:L0068 | Na prática, a adequação consiste em alterar as consultas ao banco de dados (comandos SELECT ou views CDS/HANA) e as estruturas de dados.
D2:L0069 | **1. Alteração nas Tabelas de Cadastro e Custo (**MBEW**)**
D2:L0070 | Até o ECC, a tabela principal de avaliação era a MBEW. No S/4HANA, embora existam as views de compatibilidade, a lógica de banco de dados mudou.
D2:L0071 | - **Como está hoje:** O seu programa faz um SELECT na MBEW passando MATNR (Material) e BWKEY (Centro). O SAP retorna **uma única linha** com o custo médio (VERPR) ou standard (STPRS).
D2:L0072 | - **Como deve ficar:** O programa precisa incluir o campo BWTAR **(Valuation Type)** no SELECT e nos agrupamentos (GROUP BY).
D2:L0073 | - Se o programa quiser o custo *específico* (ex: do lote Importado), deve passar o BWTAR = 'IMPORTADO'.
D2:L0074 | - Se o programa quiser o custo *total consolidado* do material no centro, ele deve buscar o registro onde o campo BWTAR está **vazio** (o SAP mantém uma linha com BWTAR em branco que representa a média ponderada do cabeçalho).
D2:L0075 | **2. Alteração nas Tabelas de Movimentação e Inventário (**MATDOC **/** MARD**)**
D2:L0076 | No S/4HANA, a tabela universal de documentos de material é a MATDOC.
D2:L0077 | - Todas as customizações que leem movimentações de estoque para calcular relatórios de consumo, ociosidade ou KPIs de giro precisam passar a ler e exibir o campo BWTAR. Caso contrário, o relatório mostrará que saiu material do centro, mas não saberá dizer se o consumo foi da fatia nacional ou importada.
D2:L0078 | Resumo:
D2:L0079 | | Tipo de Objeto | Complexidade | Ajuste |
D2:L0080 | |---|---|---|
D2:L0081 | | Relatórios Simples (ALV / Extrações) | **Baixa** | Adicionar o campo BWTAR na tela de seleção (filtro), na busca do banco de dados e exibir como uma nova coluna no relatório. |
D2:L0082 | | Robôs de Conciliação / Interfaces (SSIS/Python) | **Média** | Ajustar as queries de extração do SAP para trazer o BWTAR. Se o robô faz batimento de valores (ex: Nota Fiscal vs. Razão), a chave de amarração no Python/SSIS precisará concatenar Material + Centro + Tipo de Avaliação. |
D2:L0083 | | Processos Automatizados (BAdIs / User Exits) | **Alta** | Se você tem customizações que criam Pedidos de Compras automaticamente, fazem transferências automáticas entre centros ou lançam baixas de inventário por fora do padrão, esses programas vão **dar erro em tela (Dump)** se não forem alterados para injetar o Tipo de Avaliação correto no momento da criação do documento.
D2:L0084 | |
D2:L0085 | **Plano de Ajuste**
D2:L0086 | Para mapear exatamente o tamanho do trabalho na sua instalação, o procedimento recomendado é:
D2:L0087 | 1. **Varredura no Código (Análise de Impacto):** a equipe de ABAP deve rodar a transação CODE_SCANNER no ambiente de Desenvolvimento.
D2:L0088 | O objetivo é rastrear todos os programas Z que utilizam o termo MBEW, MATDOC, CKMLCR ou os campos VERPR (Preço Móvel) e STPRS (Preço Standard).
D2:L0089 | 2. **Criação de Filtro por Centro:** Como não será ativado o Split Valuation para XXX SKUs de uma vez e talvez nem para todos os centros, avaliar se os relatórios Z podem receber uma regra simples: *"Se o centro for o CD e o material tiver Split, use a lógica nova; se não, mantenha a lógica antiga"*.
D2:L0090 | Isso isola o impacto.
D2:L0091 | 3. **Foco no Fechamento (FI-CO):** Relatórios puramente gerenciais de engenharia/obras que apenas olham o consumo final na ponta quase não sofrerão impacto, pois eles enxergam a baixa do material já consolidada.
D2:L0092 | O grande esforço de ajuste se concentrará nos relatórios de auditoria do CD, almoxarifado central e conciliação fiscal.
D2:L0093 | > **Não informar o campo de Avaliação – Efeito**
D2:L0094 | >
D2:L0095 | > **Nas transações de consulta de estoque**
D2:L0096 | >
D2:L0097 | > Quando acessar MMBE, MM03 ou MB52 **sem filtrar por Valuation Type**, o SAP exibe e soma os dois estoques. O valor exibido é calculado assim:
D2:L0098 | >
D2:L0099 | > Qtd. total = Qtd. Nacional + Qtd. Importado
D2:L0100 | >
D2:L0101 | > Valor total = Valor contábil Nacional + Valor contábil importado
D2:L0102 | >
D2:L0103 | > MAP exibido = Valor total ÷ Qtd. total
D2:L0104 | >
D2:L0105 | > Portanto sim — o SAP soma as quantidades e apresenta um **MAP ponderado consolidado**.
D2:L0106 | Esse número existe, é matematicamente correto, mas é gerencialmente artificial: ele não corresponde ao custo real de nenhum dos dois tipos, é apenas a média dos dois pools.
D2:L0107 | >
D2:L0108 | > **O ponto mais importante: a MIGO não deixa em branco**
D2:L0109 | >
D2:L0110 | > Nas **consultas** (MMBE, MM03, MB52) o SAP exibe o consolidado quando nenhum tipo é informado — isso é tolerado porque é apenas leitura.
D2:L0111 | >
D2:L0112 | > Nos **movimentos de saída**, o comportamento é radicalmente diferente: quando um material tem Split Valuation ativo e existem dois tipos com saldo, o campo de Valuation Type se torna **obrigatório**.
D2:L0113 | O SAP não escolhe automaticamente, não distribui proporcionalmente, não usa o tipo com maior saldo.
D2:L0114 | Ele simplesmente bloqueia o lançamento com uma mensagem de erro exigindo o preenchimento do campo.
D2:L0115 | >
D2:L0116 | > Isso tem impacto direto na operação do CD da MRV:
D2:L0117 | - Almoxarifes que fazem saídas via MIGO para obras internas (WBS da MRV) ou para SPEs (via STO) precisam saber qual tipo está sendo movimentado;
D2:L0118 | - A omissão do campo não produz um "consumo médio" — produz um erro de lançamento;
D2:L0119 | - Em implementações mal configuradas onde o campo não está visível no layout da MIGO, os usuários recebem erro sem entender a causa.
D2:L0120 | > **Consequência fiscal relevante para MRV/SPEs**
D2:L0121 | >
D2:L0122 | > A distinção Nacional vs.
D2:L0123 | Importado no Split Valuation existe exatamente porque o custo de cada tipo carrega composições tributárias diferentes — o importado embute II, IPI não recuperável na importação, Siscomex, seguro internacional, frete internacional, despesas aduaneiras.
D2:L0124 | Quando a saída para uma SPE é feita pelo tipo errado:
D2:L0125 | - O custo transferido para a SPE via STO fica incorreto;
D2:L0126 | - A nota fiscal Intercompany é emitida com o valor do tipo errado;
D2:L0127 | - O ICMS calculado sobre a NF usa uma base de custo que não reflete a realidade do material transferido;
D2:L0128 | - No encerramento da obra, o custo de material da SPE fica distorcido em relação ao que foi efetivamente aplicado.
