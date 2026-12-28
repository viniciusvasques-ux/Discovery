# D7 — estudo-siga-im-sap.md

D7:L0001 | # Estudo detalhado SIGA + IM SAP
D7:L0002 | > **Origem:** `originais/documentos/estudo-siga-im-sap.docx` · **Tipo:** Documento convertido · **Método:** pandoc (docx para Markdown) · **Validação:** Pendente
D7:L0003 | **Limites desta conversão:** Imagens não descritas, salvo indicação.
D7:L0004 | ---
D7:L0005 | **CD – EWM SIGA**
D7:L0006 | **1. Estrutura física do armazém (seção, rua, prateleira) – Compatibilizar com o SIGA**
D7:L0007 | A hierarquia standard do EWM SAP é esta:
D7:L0008 | Warehouse Number (ex.: CD01)
D7:L0009 | └─ Storage Type (tipo de depósito: porta-palete, bloco, picking, área de entrada/saída)
D7:L0010 | └─ Storage Section (seção: ex. "A" = elétrico, "B" = hidráulica etc.)
D7:L0011 | └─ Storage Bin (endereço: Rua – Posição – Nível)
D7:L0012 | Procurar ter a mesma estrutura no SIGA para facilitar entendimento e evolução.
D7:L0013 | Os elementos de apoio são:
D7:L0014 | - **Activity Area:** agrupa bins para a ordem de picking e para o roteiro do operador.
D7:L0015 | - **Staging Area / Door / Work Center:** são as áreas de recebimento, expedição, embalagem e conferência.
D7:L0016 | - **Bin Structure:** define o formato do endereço, por exemplo AA-PPP-NN (rua, posição, nível). Esta é a parametrização no Customizing SAP, com a rua e a prateleira virando campos do próprio bin.
D7:L0017 | - **Storage Bin Type:** define dimensão e capacidade (peso, volume, nº de HUs) e é a base da verificação de capacidade.
D7:L0018 | **Exemplo de endereçamento:**
D7:L0019 | | Parâmetro | Valor |
D7:L0020 | |---|---|
D7:L0021 | | Storage Type | 0010 Porta-palete |
D7:L0022 | | Section | A Cimento |
D7:L0023 | | Bin | A-12-03 (rua A, posição 12, nível 3) |
D7:L0024 | | Bin type | PP-1T (capacidade de 1 t, 1 palete) |
D7:L0025 | | Activity Area | AA-CIM |
D7:L0026 | **3. Etiquetagem na entrada (Handling Unit + etiqueta)**
D7:L0027 | O núcleo é o **Handling Unit (HU)**, que representa o palete, a caixa ou o fardo. Ele recebe um **SSCC** (identificador de 18 dígitos, padrão GS1-128) e carrega material, lote e quantidade.
D7:L0028 | **Fluxo na entrada:**
D7:L0029 | 1. **Inbound Delivery:** é criada a partir do pedido de compra (ou ASN) e replicada para o EWM.
D7:L0030 | 2. **Descarga e conferência:** o recebedor confere contra a delivery.
D7:L0031 | 3. **Criação do HU:** o EWM cria o HU de acordo com a **Packaging Specification**. Essa especificação define quantos itens cabem por palete e qual o tipo de material de embalagem.
D7:L0032 | 4. **Impressão da etiqueta:** o formulário Adobe (ADS) sai pelo **Post Processing Framework** e pela impressão de HU (a transação costuma ser /SCWM/PRHU; confirme no release MRV).
D7:L0033 | A etiqueta é de HU e traz o **SSCC (AI 00)**, o **lote (AI 10)**, a **quantidade (AI 37)** e, se aplicável, a **validade (AI 15/17)**.
D7:L0034 | 5. **Put-away:** o EWM gera a Warehouse Task, e o operador confirma no RF.
D7:L0035 | Há também a **etiqueta de bin** (endereço), impressa no mesmo padrão e usada na **verificação de destino**: ao armazenar, o operador bipa a etiqueta do bin para confirmar que está no endereço certo.
D7:L0036 | **Exemplo:** chegam 20 paletes de cimento CP-II, lote L2611A, 40 sacos de 50 kg cada. O EWM cria 20 HUs, imprime 20 etiquetas com SSCC e lote, e gera 20 tarefas de put-away. O palete 1 vai para A-12-03.
D7:L0037 | **4. Leitura de etiquetas com RF (leitor apropriado)**
D7:L0038 | **Hardware:** coletor industrial Android, como Zebra ou Honeywell, com scanner 1D/2D. A integração mais simples é o modo **keyboard wedge** (DataWedge, no caso da Zebra).
D7:L0039 | Nesse modo o scanner "digita" no campo do SAP, e o EWM não precisa de driver proprietário.
D7:L0040 | **Software standard:** a interface é o **RF Framework** do EWM (transação /SCWM/RFUI), com menus configurados por *Logical Transactions* e *Presentation Profiles*.
D7:L0041 | Ele roda em tela reduzida, via ITS mobile ou SAP GUI for HTML.
D7:L0042 | **Controles de leitura (Verification Profile):**
D7:L0043 | - No put-away, o operador **bipa o HU (SSCC)** e depois o **bin de destino**. Se o bin não for o planejado, o sistema bloqueia ou exige confirmação.
D7:L0044 | - No picking, ele bipa o **bin de origem**, o **HU/produto** e, se configurado, o **lote**. O sistema recusa se o lote lido diferir do lote da tarefa.
D7:L0045 | - O parsing de GS1-128 (Application Identifiers) quebra o código em SSCC, lote e quantidade.
D7:L0046 | **Exemplo de ganho:** o picking para a obra pede o lote L2611A. O operador bipa um palete do lote L2610B, e o RF rejeita a leitura. Sem esse controle, o erro só apareceria na obra.
D7:L0047 | **5. Controle por lote no CD**
D7:L0048 | Os recursos standard para lote são:
D7:L0049 | - **Estoque por lote e por bin.** O EWM controla material + lote + bin + HU.
D7:L0050 | - **Mistura de lotes.** Cada Storage Type define se aceita mistura de lotes no mesmo bin. Para cimento, por exemplo, o recomendado é **não misturar**.
D7:L0051 | - **Estratégias de saída:** FIFO por data de entrada, FEFO por validade e LIFO. O FEFO combina bem com cimento e argamassa, que têm prazo de validade.
D7:L0052 | - **Determinação de lote:** é feita no SAP (OV ou delivery) e o EWM respeita o lote determinado.
D7:L0053 | Isso conversa direto com o fluxo de OV com split por lote importado/nacional: o split ocorre antes, e o EWM só executa o picking do lote correto.
D7:L0054 | - **Características de lote (classe 023):** permitem, por exemplo, marcar origem importada ou nacional como característica do lote e usá-la na determinação.
D7:L0055 | - **Rastreabilidade:** o HU preserva o histórico lote → bin → entrega → cliente.
D7:L0056 | **6. Do CD para a obra (visão ponta a ponta)**
D7:L0057 | 1. **Entrada:** inbound delivery, descarga, HU com etiqueta SSCC e put-away.
D7:L0058 | 2. **Armazenagem:** bin por seção e rua, sem mistura de lote.
D7:L0059 | 3. **Demanda da obra/SPE:** STO ou OV. O lote é determinado no SAP.
D7:L0060 | 4. **Expedição:** outbound delivery vai para o EWM, que gera as tarefas de picking com FEFO ou FIFO. O operador confirma no RF com bipagem de bin, HU e lote.
D7:L0061 | 5. **Saída:** conferência, carga, saída de mercadoria e NF-e, que continua sendo emitida pelo SAP.
D7:L0062 | 6. **Recebimento na obra:** o depósito da obra permanece como está hoje, **sem EWM**. O EWM fica apenas no CD.
D7:L0063 | **7. Pontos de atenção**
D7:L0064 | - **Fiscal Brasil:** o EWM **não substitui** a localização brasileira.
D7:L0065 | NF-e de entrada, CFOP, ICMS e FCI continuam no ERP (J_1B).
D7:L0066 | O EWM cuida só da logística física.
D7:L0067 | Validar o encaixe do documento fiscal de entrada com a inbound delivery neste fluxo.
D7:L0068 | - **Etiqueta de fornecedor:** se o fornecedor não enviar SSCC, o CD gera o HU na entrada. Para ter etiqueta de fornecedor padronizada, é preciso ASN e acordo GS1.
D7:L0069 | - **Material Importado:** O loteamento da mercadoria importada será feito automaticamente no SAP, via controle do SW de Importação.
D7:L0070 | - **Master data:** cada material precisa de dados de armazenagem (unidade, dimensões, peso, packaging spec) para o put-away e a capacidade funcionarem. É a principal causa de projeto EWM travar.
D7:L0071 | **Fluxo de Entrada**
D7:L0072 | [imagem: image1.png, não processada]
D7:L0073 | **Fluxo de Saída**
D7:L0074 | [imagem: image2.png, não processada]
D7:L0075 | Os dois fluxos seguem o mesmo princípio: o SAP cuida do documento (pedido, delivery, lote, NF-e) e o EWM cuida da execução física (HU, etiqueta, bin, RF).
D7:L0076 | **Pontos de controle nos fluxos**
D7:L0077 | - **Entrada, etiqueta SSCC:** o HU nasce na conferência e a etiqueta traz o lote. Depois dela, todo movimento no CD é feito por leitura, não por digitação.
D7:L0078 | - **Entrada, put-away:** o operador bipa o HU e depois o bin. Se o endereço não for o planejado, o RF bloqueia.
D7:L0079 | - **Saída, determinação de lote:** acontece no SAP, antes da entrega. É aqui que entra o seu split por lote importado ou nacional, e o EWM só executa o lote já definido.
D7:L0080 | - **Saída, pick no RF:** o operador bipa bin, HU e lote. Um lote diferente do da tarefa é recusado na hora, antes de chegar à obra.
D7:L0081 | - **Fiscal:** a NF-e de entrada e a de saída ficam no SAP. O EWM não emite documento fiscal.
D7:L0082 | - **Obra ou SPE:** pode ficar só em IM, sem EWM, com a entrada normal por STO ou OV.
D7:L0083 | **
D7:L0084 | **
D7:L0085 | **Estrutura de Áreas (Proposta)**
D7:L0086 | | \# | Macroprocesso | Área física | Para que serve | Estoque disponível para atendimento? |
D7:L0087 | |---|---|---|---|---|
D7:L0088 | | **1** | Recebimento | Pátio / portaria | Veículo aguardando doca; controle de entrada e saída | Não (material ainda no caminhão) |
D7:L0089 | | **2** | Recebimento | Recebimento e conferência | Descarga, conferência, criação do volume e etiqueta | Não |
D7:L0090 | | **3** | Recebimento | Qualidade (PNC – produto não conforme) | Avaria, divergência e quarentena | Não |
D7:L0091 | | **4** | Recebimento → Armazenagem | Área intermediária (equivalente ao 902) | Material já conferido e etiquetado aguardando a armazenagem; área física separada da conferência | Não |
D7:L0092 | | **5** | Armazenagem | Blocado | Pesados e volumosos empilhados no piso (ex.: piso laminado) | Sim |
D7:L0093 | | **6** | Armazenagem | Porta-paletes com setorização | Armazenagem por setor de grupo de mercadoria (13 grupos) | Sim |
D7:L0094 | | **7** | Separação | Área de separação (picking) | Material já retirado da posição, separado por entrega/obra, pronto para a expedição | Não (já reservado para a entrega) |
D7:L0095 | | **8** | Expedição | Conferência final | Conferência do separado contra a entrega e o lote | Não |
D7:L0096 | | **9** | Expedição | Doca de expedição | Carga no veículo e saída após a NF-e | Não; baixa no fechamento da carga |
D7:L0097 | **Ponto a definir**: se haverá área de picking fracionado (estante de caixas e unidades). Ela não está na lista acima, mas o atendimento fracionado foi apontado como inevitável nas reuniões anteriores.
D7:L0098 | **
D7:L0099 | **
D7:L0100 | ## **Caminho do material entre as áreas**
D7:L0101 | O material passa por até 8 movimentos, cada um confirmado por leitura. O estoque só fica disponível para atendimento no passo 4, quando a posição de armazenagem é confirmada.
D7:L0102 | | Etapa | De → Para | O que acontece |
D7:L0103 | |---|---|---|
D7:L0104 | | **1** | Pátio → doca de recebimento | Veículo liberado para a doca |
D7:L0105 | | **2** | Doca → recebimento e conferência | Descarga e conferência contra o aviso de entrega; volume criado e etiquetado com lote |
D7:L0106 | | **2a** | Recebimento → qualidade (PNC) | Avaria ou divergência na conferência |
D7:L0107 | | **3** | Recebimento → área intermediária | Volume conferido sai da conferência e aguarda armazenagem |
D7:L0108 | | **4** | Intermediária → blocado ou porta-palete | Sistema sugere a posição no setor do grupo de mercadoria; operador guarda |
D7:L0109 | | **4a** | Armazenagem → qualidade (PNC) | Avaria na movimentação ou no armazenamento |
D7:L0110 | | **5** | Armazenagem → área de separação | Tarefa de separação da entrega; lote conferido pelo leitor |
D7:L0111 | | **6** | Separação → conferência final | Conferência do separado contra a entrega |
D7:L0112 | | **7** | Conferência final → doca de expedição | Carga no veículo da rota |
D7:L0113 | | **8** | Doca → saída | NF-e autorizada; portaria libera |
D7:L0114 | **
D7:L0115 | **
D7:L0116 | **Processo com EWM Externo (SIGA)**
D7:L0117 | **IM standard no SAP + sistema externo de etiqueta e localização (SIGA)**
D7:L0118 | Nesse desenho o SAP fica só com o estoque por centro, depósito e lote (sem bin) e com o faturamento. O SIGA cuida da etiqueta, do endereçamento e da leitura. A integração é o ponto crítico.
D7:L0119 | **1. Quem é dono de quê**
D7:L0120 | | Dado ou função | SAP | SIGA |
D7:L0121 | |---|---|---|
D7:L0122 | | Quantidade por material e lote | **Fonte real** | Espelho |
D7:L0123 | | Localização (rua, prateleira, bin) | Não existe | **Fonte real** |
D7:L0124 | | Etiqueta SSCC e HU | Não existe | **Fonte real** |
D7:L0125 | | Determinação do lote (FEFO, origem) | **Decide** | Obedece |
D7:L0126 | | Delivery, GI, faturamento e NF-e | **Fonte real** | Só dispara eventos |
D7:L0127 | | Leitura RF e conferência | Não faz | **Executa** |
D7:L0128 | **2. Interfaces (eventos)**
D7:L0129 | Os nomes de API e BAPI são referências. Confirme no SAP Business Accelerator Hub e na release da MRV.
D7:L0130 | | Evento | Sentido | Conteúdo | Técnica provável |
D7:L0131 | |---|---|---|---|
D7:L0132 | | PC e ASN | SAP → SIGA | Material, lote, quantidade, fornecedor, referência da NF-e | IDoc ou API de entrega de entrada |
D7:L0133 | | Entrada confirmada | SIGA → SAP | Material, lote, quantidade por palete | BAPI_GOODSMVT_CREATE ou API de documento de material |
D7:L0134 | | Delivery liberada | SAP → SIGA | Delivery, itens, **lote já determinado**, destino | API de entrega de saída ou IDoc de delivery |
D7:L0135 | | Picking confirmado | SIGA → SAP | Quantidade, **lote real lido**, volumes e peso | BAPI_OUTB_DELIVERY_CONFIRM_DEC ou API de entrega |
D7:L0136 | | Carga fechada | SIGA → SAP | Delivery, hora, placa | Mesma API, dispara o GI |
D7:L0137 | | Cancelamento ou estorno | SAP → SIGA | Delivery cancelada ou GI estornado | Evento ou IDoc |
D7:L0138 | | Conciliação de estoque | SIGA → SAP | Saldo por lote e localização | Job de comparação e relatório |
D7:L0139 | [imagem: image3.png, não processada]
D7:L0140 | **3. Regras que não podem falhar**
D7:L0141 | - **Lote dirigido pelo SAP.** O SAP determina o lote na delivery, e o SIGA só separa aquele lote. Se o palete lido for de outro lote, o SIGA bloqueia e devolve exceção, sem trocar o lote por conta própria.
D7:L0142 | - **Volumes e peso voltam ao SAP.** O SIGA devolve nº de volumes e peso para a delivery (campos de embalagem e peso), de onde a NF-e pega os dados de transporte (confirmar os campos na release MRV).
D7:L0143 | - **GI só depois da carga.** O gatilho do GI é a "carga fechada" do SIGA. Se o SIGA falhar, o GI não pode seguir sozinho: precisa de contingência.
D7:L0144 | - **Repetição do Processo.** Cada mensagem tem chave (delivery, item, SSCC) para que um reenvio não duplique picking ou GI.
D7:L0145 | - **Conciliação diária.** O saldo do SAP por lote é comparado com o do SIGA. Diferença vira inventário no SAP, com aprovação.
D7:L0146 | **Exemplo:** a OV de cimento pede o lote L2611A (nacional).
D7:L0147 | O SAP cria a delivery e envia ao SIGA, que gera a lista por localização (A1-012-03).
D7:L0148 | O operador bipa o palete, e o SIGA confirma que é L2611A e devolve 18 volumes e 7,2 t.
D7:L0149 | O SAP atualiza a delivery.
D7:L0150 | Quando a carga fecha, o GI é disparado e o job de faturamento emite a NF-e.
D7:L0151 | Se o palete bipado fosse L2610B, o SIGA recusaria antes de qualquer documento.
D7:L0152 | **
D7:L0153 | Tratamento de Frete – Analisar Impacto**
D7:L0154 | **Etapa de transporte (frete contratado pelo CD entre a conferência e a NF-e)**
D7:L0155 | **1. Etapas que entram no fluxo**
D7:L0156 | Entre "Conferência" e "NF-e saída" ficam as etapas abaixo. A etapa de carga sai da conferência e passa a depender da transportadora.
D7:L0157 | | \# | Etapa | Sistema | Resultado |
D7:L0158 | |---|---|---|---|
D7:L0159 | | 1 | Planejar o transporte | SAP / TM | Agrupa entregas por rota, obra e veículo |
D7:L0160 | | 2 | Contratar a transportadora | SAP / TM | Transportadora definida (tabela ou cotação) e frete calculado |
D7:L0161 | | 3 | Carregar | SIGA | Carga por veículo e placa, saída pela doca |
D7:L0162 | | 4 | Saída da Mercadoria | SIGA → SAP | Baixa de estoque |
D7:L0163 | | 5 | NF-e de saída | SAP | NF-e com transportadora, placa e modFrete |
D7:L0164 | | 6 | Liquidar o frete | SAP / TM | CT-e conferido e pago à transportadora |
D7:L0165 | | 7 | Alocar ou repassar o custo | SAP | Frete apropriado à obra ou repassado à SPE |
D7:L0166 | **2. Qual ferramenta SAP usar**
D7:L0167 | São dois caminhos standard no S/4HANA.
D7:L0168 | | Critério | LE-TRA (shipment + shipment cost) | Transportation Management embedded, escopo Basic |
D7:L0169 | |---|---|---|
D7:L0170 | | Documento de transporte | Shipment | Freight order e freight unit |
D7:L0171 | | Cálculo do frete | Shipment cost document | Freight agreement e freight settlement |
D7:L0172 | | Licença | Faz parte do SAP MRV | Oferece funcionalidade comparável ao LE-TRA sem custo adicional de licença |
D7:L0173 | | Futuro | Fica no compatibility scope, até o fim de vida | Caminho estratégico da SAP |
D7:L0174 | | Integração com EWM | A shipment pode ser enviada ao EWM por IDoc, e depois o ERP gera o shipment cost para liquidar com o transportador | A delivery é propagada ao EWM e ao TM, e a transportation unit é criada a partir da freight order |
D7:L0175 | **Recomendação:** O escopo Basic do TM cobre o planejamento manual, a liquidação de frete, os acordos de frete e a cotação direta com transportadoras.
D7:L0176 | Também funciona com EWM Basic: o mesmo processo roda com EWM Basic e TM Basic usando planejamento baseado em delivery.
D7:L0177 | Avaliar impacto no SIGA.
D7:L0178 | **3. Customizing por etapa (TM Basic)**
D7:L0179 | Os nomes são atividades de configuração a localizar no SPRO ou no Fiori. Os códigos são sugestões.
D7:L0180 | | Etapa | O que configurar | Exemplo no CD |
D7:L0181 | |---|---|---|
D7:L0182 | | Planejar o transporte | Rede de transporte (zonas, lanes), tipo de freight unit e regra de criação (delivery-based), perfil de planejamento. | Zonas por estado e município da obra, uma lane CD → cada região |
D7:L0183 | | Contratar a transportadora | Transportadora como business Partner (BP) e fornecedor, freight agreement com calculation sheet (preço por t/km, faixa de peso, mínimo), regra de seleção. | Contrato por região, preço por tonelada e faixa de distância |
D7:L0184 | | Carregar | Tipo de freight order, meio de transporte, transportation unit no EWM, assignment da TU à porta de expedição. | Carreta de 24 paletes, doca 2 |
D7:L0185 | | Saída de Mercadoria | WPT de saída e postagem automática de GI após o fechamento da carga. | GI disparado quando a TU fecha |
D7:L0186 | | NF-e de saída | Parceiro "transportadora" na NF, modalidade de frete, placa e UF do veículo (costuma exigir ajuste para ler da freight order). | modFrete = 0, CNPJ da transportadora, placa |
D7:L0187 | | Liquidar o frete | Freight settlement document, service PO e entrada de serviço, conferência contra o CT-e e MIRO. | CT-e do transportador confrontado com o valor calculado |
D7:L0188 | | Alocar ou repassar | Regra de rateio por obra/centro, conta de frete, condição de frete na OV/STO se houver repasse. | Frete apropriado ao centro da obra |
D7:L0189 | **Exemplo ponta a ponta:** três obras em Belo Horizonte pedem cimento e argamassa no mesmo dia.
D7:L0190 | O TM agrupa as três entregas numa freight order, a transportadora X é selecionada pelo contrato da região, e o EWM monta a TU com os 18 paletes.
D7:L0191 | Depois do GI saem 3 NF-e com a mesma placa.
D7:L0192 | Dias depois chega 1 CT-e, que é conferido contra o frete calculado (R\$ por tonelada e faixa de distância) e liquidado.
D7:L0193 | **4. Liquidação do frete**
D7:L0194 | Fluxo standard:
D7:L0195 | 1. O TM ou o shipment cost calcula o valor esperado do frete.
D7:L0196 | 2. A transportadora emite o **CT-e** (XML) no ato do transporte.
D7:L0197 | 3. O sistema compara o CT-e com o valor calculado e abre a diferença para aprovação.
D7:L0198 | 4. O pagamento sai via service PO, entrada de serviço e MIRO.
D7:L0199 | Se a transportadora for autônoma, tratar **CIOT** e vale-pedágio.
D7:L0200 | O **MDF-e** é emitido pelo transportador, mas convém confirmar com o fiscal quem emite em cada caso.
D7:L0201 | Tratamento de ICMS, PIS e COFINS sobre o frete também é decisão fiscal.
D7:L0202 | **5. Alocação e repasse: dois casos distintos**
D7:L0203 | - **Transferência para a obra (STO).** Não há venda, então não há repasse.
D7:L0204 | O frete é custo, e as opções são: (a) ficar como despesa do CD, (b) ser apropriado à obra, ou (c) compor o custo de entrega do material.
D7:L0205 | O LE-TRA permite tratar o frete como custo de entrega no recebimento, mas o uso equivalente com TM integrado é uma dúvida aberta na comunidade.
D7:L0206 | Validar antes de se basear nisso.
D7:L0207 | - **Venda às SPEs (OV).** Aqui existe repasse e o desenho fiscal importa: o frete cobrado do destinatário normalmente integra a base de cálculo do ICMS. Como as SPEs não são contribuintes de ICMS, as vendas para outro estado podem levar DIFAL, e o frete entra nessa base.
D7:L0208 | Pontos para o fiscal fechar:
D7:L0209 | - frete destacado na NF-e do produto, ou embutido no preço;
D7:L0210 | - frete estimado (condição de preço por rota e peso) ou real (valor do CT-e);
D7:L0211 | - como tratar a diferença entre estimado e real.
D7:L0212 | **Sugestão:** **frete estimado por tabela na OV** para fechar a NF-e antes do transporte real, com o real apropriado depois como custo e a diferença tratada como variação. Isso evita nota complementar de frete.
D7:L0213 | **6. Pontos em aberto para validar**
D7:L0214 | - **Integração TM com EWM externo (SIGA):** confirme o escopo de integração.
D7:L0215 | - **Origem dos dados na NF-e:** transportadora e placa vindos da freight order costumam exigir enhancement no Brasil.
D7:L0216 | - **Premissa de frete:** confirme se todas as saídas são CIF (frete do remetente) ou se alguma SPE retira por conta própria.
D7:L0217 | - **Tolerância CT-e vs. calculado:** defina o limite de diferença aceito sem aprovação.
D7:L0218 | As etapas novas são planejamento, contratação, carga e frete e custo. Elas ficam entre a conferência e a NF-e, e a liquidação do frete vem depois da NF-e.
D7:L0219 | - **Planejamento e contratação:** o TM agrupa as entregas por rota, escolhe a transportadora pelo contrato e calcula o frete esperado.
D7:L0220 | - **Carga:** continua no EWM (SIGA), mas agora pela transportation unit (placa e doca). O GI só dispara quando a carga fecha.
D7:L0221 | - **GI e NF-e:** a NF-e sai com a transportadora, a placa e modFrete = 0 (frete do remetente).
D7:L0222 | - **Frete e custo:** o CT-e chega depois do transporte, é conferido contra o valor calculado e liquidado via MIRO. Em seguida o frete é rateado. Para a obra é custo (transferência), e para a SPE é repasse (venda).
D7:L0223 | [imagem: image4.png, não processada]
D7:L0224 | **Customizing do EWM Embedded para o CD (por etapa dos fluxos) – Referência SAP**
D7:L0225 | Os caminhos IMG abaixo são referência.
D7:L0226 | O nome da atividade é o que vale, então localize pela busca do SPRO e confira na sua release.
D7:L0227 | Os códigos de exemplo (CD01, 1010, A-12-03) são sugestões para o seu cenário, não valores standard.
D7:L0228 | **0. Fundação (antes de qualquer etapa)**
D7:L0229 | | Item | O que configurar | Exemplo no CD |
D7:L0230 | |---|---|---|
D7:L0231 | | Warehouse number | Atividade "Define Warehouse Number" no EWM. No lado ERP, associar centro e depósito ao warehouse number. | Warehouse CD01, centro do CD, depósito CD01 EWM-managed |
D7:L0232 | | Business partner | BP da unidade de abastecimento (supply chain unit) do CD, ligado ao warehouse number. | BP "CD MRV" |
D7:L0233 | | Mapeamento ERP↔EWM | "Map Document Types from ERP System to EWM" e "Map Item Types from ERP System to EWM". | Tipo de entrega de compra → inbound delivery EWM, tipo de OV/STO → outbound delivery EWM |
D7:L0234 | | Produto de armazém | Dados de armazém por material (/SCWM/MAT1): putaway/stock removal control indicator, dimensões, peso, unidades, relevância de lote e validade. | Cimento CP-II: PCI "paletizado", SRCI "FEFO" |
D7:L0235 | | Depósito da obra | Mantê-lo como IM-only, fora do EWM. | Depósitos das SPEs e obras |
D7:L0236 | **Ponto crítico:** o mapeamento de tipos de documento é o que faz a delivery do SAP aparecer no EWM. Sem ele nada flui, e é o primeiro erro típico de projeto.
D7:L0237 | **
D7:L0238 | **
D7:L0239 | **1. Estrutura física (base das etapas de put-away e picking)**
D7:L0240 | | Objeto | Configuração | Exemplo |
D7:L0241 | |---|---|---|
D7:L0242 | | Storage type | "Define Storage Type": papel (recebimento, saída, armazenagem), comportamento (padrão, paletizado, bloco), mistura de lote (não permitir), verificação de capacidade. | 9010 recebimento, 1010 porta-palete, 1020 estante, 1030 bloco, 9020 expedições |
D7:L0243 | | Storage section | "Define Storage Section". | A cimentícios, B hidráulica, C elétrica |
D7:L0244 | | Bin type | "Define Storage Bin Type": capacidade em peso, volume e nº de HUs. | PP-1T (1 paleta, 1 t) |
D7:L0245 | | Estrutura do bin | "Define Storage Bin Structure": formato rua-posição-nível. | RR-PPP-NN gera A1-012-03 |
D7:L0246 | | Criação dos bins | Criação individual em /SCWM/LS01 ou carga em massa (migração/BAPI) para centenas de endereços. | Ruas A1 a A9, posições 001 a 030, níveis 01 a 04 |
D7:L0247 | | Activity area | "Define Activity Area" e atribuição dos bins. Define o roteiro de picking. | AA-CIM, AA-HID |
D7:L0248 | | Door e staging | Portas de recebimento e expedição, e áreas de staging. | Docas 1 a 4 |
D7:L0249 | **2. Entrada: etapa por etapa**
D7:L0250 | | Etapa | Customizing | Observação |
D7:L0251 | |---|---|---|
D7:L0252 | | Pedido de compra e aviso de entrega | Tipo de entrega de entrada no SAP e relevância para o EWM. Controle de ASN com o fornecedor. | A delivery nasce no SAP e é replicada. |
D7:L0253 | | Descarga e conferência | Warehouse process type (WPT) de recebimento (ex.: 1010), determinação do WPT, door e staging area, controle de tolerância. | O WPT define o storage control e a tarefa gerada. |
D7:L0254 | | Criar HU | Packaging specification (/SCWM/PACKSPEC) por material (itens por palete, material de embalagem), tipo de HU e numeração (SSCC). | Sem packspec o HU não nasce correto. |
D7:L0255 | | Etiqueta SSCC | Formulário Adobe de HU, PPF e condition records de impressão, definição de impressora e spool. Transação de reimpressão /SCWM/PRHU. | Conteúdo mínimo: SSCC, material, lote, quantidade, validade. |
D7:L0256 | | Put-away | Putaway control indicator (PCI) por material, "Storage Type Search Sequence" e "Storage Section Search Sequence" para putaway, regra de capacidade. | Cimento: tipo 1010, seção A, sem mistura de lote. |
D7:L0257 | | Confirmação RF | Menu RF, perfil de apresentação, perfil de verificação (bin, HU, produto), usuário RF. | Ver bloco 4. |
D7:L0258 | | GR e fiscal | Postagem de GR no ERP a partir do EWM, e integração com NF-e e MIRO. | O EWM não cobre NF-e, esse fluxo continua no ERP. |
D7:L0259 | **Exemplo de sequência de pesquisa de putaway para cimento:** primeiro 1010 na seção A, depois 1010 em qualquer seção, e por último 1030 (overflow em bloco). Isso evita erro de put-away por falta de bin livre.
D7:L0260 | **3. Saída: etapa por etapa**
D7:L0261 | | Etapa | Customizing | Observação |
D7:L0262 | |---|---|---|
D7:L0263 | | OV ou STO | Tipos de documento relevantes para o EWM e mapeamento (bloco 0). | O depósito de origem é o do CD. |
D7:L0264 | | Determinação de lote | Estratégia de busca de lote no ERP, classe 023 e características (origem, validade). | Ver o seu fluxo de OV por lote importado e nacional. |
D7:L0265 | | Entrega de saída | Mapeamento de tipos, WPT de picking (ex.: 2010 OV, 2020 STO), determinação do WPT. | O WPT define se há packing e conferência. |
D7:L0266 | | Picking | Stock removal control indicator (SRCI), "Storage Type Search Sequence" para saída, "Define Stock Removal Rule" (FEFO ou FIFO), regra de quantidade. | Cimento e argamassa: FEFO por validade. |
D7:L0267 | | Pick no RF | Perfil de verificação com lote, confirmação de bin e HU. | O lote lido deve bater com o da tarefa. |
D7:L0268 | | Conferência e packing | Work center de packing, controle de estoque de saída, área de staging de saída (9020). | Opcional no Basic, depende do WPT. |
D7:L0269 | | Goods issue | Postagem de GI do EWM para o ERP e controle de saída. | Dispara a base da NF-e. |
D7:L0270 | | NF-e de saída | Fluxo fiscal standard do ERP (J_1B), fora do EWM. | Nenhum customizing EWM. |
D7:L0271 | **4. RF e leitor (transversal)**
D7:L0272 | | Item | Configuração |
D7:L0273 | |---|---|
D7:L0274 | | Menu RF | "Define Menu" e "Define Logical Transaction" (recebimento, put-away, picking, consulta). |
D7:L0275 | | Perfil de apresentação | Layout para a tela do coletor (resolução pequena). |
D7:L0276 | | Perfil de verificação | Quais campos o operador deve bipar (bin, HU, produto, lote) e a tolerância. |
D7:L0277 | | Usuário RF | Associação usuário, perfil e menu, em /SCWM/RFUSER. |
D7:L0278 | | Execução | Transação /SCWM/RFUI, via ITS mobile ou SAP GUI for HTML. |
D7:L0279 | | Hardware | Coletor Zebra ou Honeywell, DataWedge em keyboard wedge, parsing GS1-128 (AI 00, 10, 37, 15/17). |
D7:L0280 | **5. Ordem de implantação sugerida**
D7:L0281 | 1. Estrutura física e ajuste dos bins.
D7:L0282 | 2. Dados de produto de armazém e packaging specifications.
D7:L0283 | 3. Entrada completa com etiqueta e RF.
D7:L0284 | 4. Saída completa com FEFO por lote.
D7:L0285 | 5. Testes integrados com fiscal (NF-e entrada e saída) e piloto com uma obra.
D7:L0286 | **Critério de aceite por etapa** (para homologação):
D7:L0287 | - Entrada: 1 palete de lote L2611A entra, gera 1 HU com etiqueta correta e é armazenado em A1-012-03.
D7:L0288 | - Saída: OV com lote L2611A gera tarefa de picking naquele bin, e a leitura de outro lote é recusada.
D7:L0289 | - Fiscal: NF-e emitida sem diferença de quantidade ou lote.
D7:L0290 | **6. Riscos a validar no ambiente MRV**
D7:L0291 | - **Master data:** sem peso, dimensão e packspec, o put-away e a capacidade não funcionam. Reserve tempo para a carga.
D7:L0292 | - **Fiscal de entrada:** defina com o time fiscal se a NF-e precisa existir antes do GR e como isso se encaixa na inbound delivery.
D7:L0293 | **
D7:L0294 | **
D7:L0295 | **Detalhamento dos documentos gerados por etapa**
D7:L0296 | [imagem: image5.png, não processada]
D7:L0297 | Relação dos documentos, com onde cada um nasce e como se liga ao anterior. As transações e apps são referências para localizar no seu sistema.
D7:L0298 | | \# | Etapa | Documento SAP | Sistema | Nasce de | Observação | Etapa nova? |
D7:L0299 | |---|---|---|---|---|---|---|
D7:L0300 | | **1** | Pedido e lote | OV (VA01) ou pedido de STO (ME21N) | ERP | Demanda da obra ou da SPE | O lote é determinado aqui, antes da entrega. | Não |
D7:L0301 | | **2** | Entrega, picking | Delivery de saída (VL01N / VL10B) e Warehouse Task (WT) | ERP e EWM | OV ou STO | A delivery é replicada ao EWM como outbound delivery order, e o EWM gera as WTs de picking. | Não |
D7:L0302 | | **3** | Conferência | HU empacotado | EWM | WT de picking confirmada | Carrega material, lote e quantidade, com o SSCC. | Não |
D7:L0303 | | **4** | Planejamento | Freight unit | TM | Delivery (planejamento baseado em delivery) | Representa a demanda de transporte da entrega. | Sim |
D7:L0304 | | **5** | Contratação | Freight order | TM | Freight units agrupadas | Substitui a shipment do LE-TRA e traz transportadora, veículo e frete calculado. | Sim |
D7:L0305 | | **6** | Carga | Transportation unit (TU) | EWM | Freight order | Define placa e doca. A carga dos HUs é feita sobre ela. | Sim |
D7:L0306 | | **7** | GI e NF-e | Documento de material (GI) e NF-e | ERP | TU carregada e fechada | O GI baixa o estoque, e a NF-e sai pelo fluxo J_1B com modFrete, transportadora e placa. | Não |
D7:L0307 | | **8** | Frete e custo | FSD, CT-e e MIRO | TM e ERP | Freight order executada | O freight settlement document gera o service PO e a entrada de serviço, e a MIRO fecha com o CT-e. | Sim |
D7:L0308 | A cadeia de ligação é: **OV/STO → delivery → freight unit → freight order → TU → GI/NF-e → FSD → MIRO**. O estoque é baixado pelo documento de material do passo 7, e o frete corre numa trilha paralela até o FSD.
D7:L0309 | **Exemplo de rastreio:** a OV de cimento para a obra X gera a delivery.
D7:L0310 | Dessa delivery saem as WTs de picking (lote L2611A) e a freight unit.
D7:L0311 | A freight unit entra na freight order da transportadora, que vira a TU com a placa.
D7:L0312 | Após a Saída da Mercadoria (GI) sai a NF-e, e semanas depois o CT-e é conferido contra o FSD e pago na MIRO.
D7:L0313 | Para a obra via STO, a chave de ligação é o pedido de STO, e o documento de frete segue o mesmo caminho.
D7:L0314 | **
D7:L0315 | **
D7:L0316 | **Mapeamento de Tabelas SAP**
D7:L0317 | **Tabelas-chave (base SAP ECC) por documento do fluxo de saída**
D7:L0318 | **1. Mapa por documento**
D7:L0319 | | \# | Documento | Tabelas principais | Chave de ligação | Observação S/4HANA |
D7:L0320 | |---|---|---|---|---|
D7:L0321 | | **1** | OV | VBAK (cabeçalho), VBAP (item), VBEP (divisão de remessa), VBKD (dados comerciais, Incoterm), VBPA (parceiros), VBFA (fluxo de documentos) | VBELN + POSNR | As condições de preço ficam em PRCD_ELEMENTS (substitui a KONV). O lote do item está em VBAP-CHARG. |
D7:L0322 | | **1** | Pedido de STO | EKKO, EKPO, EKET, EKBE (histórico) | EBELN + EBELP | O STO gera a delivery pela VL10B e liga por LIPS-VGBEL/VGPOS. |
D7:L0323 | | **2** | Delivery (ERP) | LIKP (cabeçalho), LIPS (item, com CHARG) | VBELN + POSNR | Em S/4 os status migraram para LIKP e LIPS, então VBUK e VBUP não são mais usadas. |
D7:L0324 | | **2** | Outbound delivery order (EWM) | /SCDL/DB_PROCH_O (cabeçalho), /SCDL/DB_PROCI_O (item) (confirmar) | Número da delivery do ERP como referência do documento | Consulta pela transação /SCWM/PRDO. |
D7:L0325 | | **2** | Warehouse Task | /SCWM/ORDIM_O (aberta), /SCWM/ORDIM_C (confirmada), /SCWM/WHO (warehouse order) | Nº da WT, bin de origem e destino, HU | Ao confirmar, a WT passa de ORDIM_O para ORDIM_C. |
D7:L0326 | | **3** | HU (EWM) | /SCWM/HUHDR (cabeçalho), /SCWM/HUITM (itens) | ID do HU (SSCC) | Para depósitos EWM-managed o HU vive aqui, não na VEKP. |
D7:L0327 | | **3** | HU (ERP / HUM) | VEKP, VEPO | VENUM | Só se algum depósito usar HUM sem EWM. |
D7:L0328 | | **3** | Estoque por lote e bin | /SCWM/QUAN (quants), MCHA e MCH1 (mestre de lote), AUSP (características) | Bin + HU + produto + lote | A classificação de lote (classe 023) está em AUSP. |
D7:L0329 | | **4** | Freight unit | /SCMTMS/D_TORROT (raiz), /SCMTMS/D_TORITE (itens) | TOR_ID, categoria FU | A demanda baseada em delivery fica em /SCMTMS/D_TRQROT e /SCMTMS/D_TRQITM (confirmar). |
D7:L0330 | | **5** | Freight order | /SCMTMS/D_TORROT, /SCMTMS/D_TORITE, /SCMTMS/D_TORSTP (paradas) | TOR_ID, categoria TO | Os freight units ficam ligados à freight order pela estrutura de itens. |
D7:L0331 | | **6** | Transportation unit (EWM) | Tabelas /SCWM/TU\_\* (confirmar em SE11) | Nº da TU e placa | Criada a partir da freight order. |
D7:L0332 | | **7** | Documento de material (GI) | MATDOC | MBLNR + MJAHR + ZEILE | Em S/4 a MATDOC substitui MKPF e MSEG, que viram views de compatibilidade. |
D7:L0333 | | **7** | Contábil do GI | BKPF, ACDOCA | BELNR + BUKRS + GJAHR | O razão universal é a ACDOCA. |
D7:L0334 | | **7** | NF-e | J_1BNFDOC (cabeçalho), J_1BNFLIN (item), J_1BNFSTX (impostos), J_1BNFNAD (parceiros), J_1BNFE_ACTIVE (chave de acesso e status) | DOCNUM | A J_1BNFE_ACTIVE guarda a chave de 44 dígitos e o status da autorização. |
D7:L0335 | | **8** | Freight settlement document (FSD) | Tabelas /SCMTMS/D\_\* do FSD e do pedido de fatura de frete (confirmar) | Nº do FSD e TOR_ID da freight order | Gera o service PO. |
D7:L0336 | | **8** | Service PO e entrada de serviço | EKKO, EKPO, ESSR (entrada de serviço), ESLH e ESLL (linhas) | EBELN | |
D7:L0337 | | **8** | MIRO | RBKP (cabeçalho), RSEG (item) | BELNR + GJAHR | |
D7:L0338 | | **8** | CT-e | Depende da solução de recebimento (confirmar) | Chave de acesso do CT-e | Se for pelo framework de NF-e, deve aparecer na J_1BNFE_ACTIVE. |
D7:L0339 | **2. Como seguir a cadeia entre os documentos**
D7:L0340 | OV (VBAK/VBAP) ──VBFA──► Delivery (LIKP/LIPS)
D7:L0341 | │
D7:L0342 | ├─► ODO no EWM (/SCDL/DB_PROCH_O)
D7:L0343 | │ └─► WT (/SCWM/ORDIM_C) ──► HU (/SCWM/HUHDR)
D7:L0344 | │
D7:L0345 | └─► Freight unit (/SCMTMS/D_TORROT, FU)
D7:L0346 | └─► Freight order (TO) ──► TU (EWM)
D7:L0347 | └─► FSD ──► Service PO (EKKO) ──► MIRO (RBKP)
D7:L0348 | Delivery ──► GI (MATDOC) ──► NF-e (J_1BNFDOC) ──► chave (J_1BNFE_ACTIVE)
D7:L0349 | **Exemplo de rastreio por lote e por NF-e:** para saber onde foi parar o lote L2611A de cimento:
D7:L0350 | 1. Em LIPS, filtrar CHARG = 'L2611A' e obter a delivery.
D7:L0351 | 2. Na MATDOC, achar o GI dessa delivery e o DOCNUM da NF-e em J_1BNFLIN, que faz referência a delivery.
D7:L0352 | 3. Na J_1BNFDOC conferir o destinatário e na J_1BNFE_ACTIVE a chave autorizada.
D7:L0353 | 4. Para o frete, partir da delivery até a freight unit em /SCMTMS/D_TORROT e subir à freight order e ao FSD.
D7:L0354 | **3. Pontos de atenção**
D7:L0355 | - **S/4HANA mudou o modelo:** MATDOC no lugar de MKPF/MSEG, PRCD_ELEMENTS no lugar de KONV, e status de delivery dentro de LIKP/LIPS. Rever se relatórios antigos na MRV foram ajustados.
D7:L0356 | - **Documentos do EWM e do TM são consultados por transação, não por SE16N:** a leitura direta das tabelas /SCWM/\* e /SCMTMS/\* serve para análise, mas não para alteração. Ver como consultar no SIGA.
D7:L0357 | - **Ligação SAP↔EWM:** o número da delivery do SAP é a chave. Se ele não aparecer na ODO, o mapeamento de tipos de documento do bloco 0 do customizing está incompleto. Como fica com o SIGA?
D7:L0358 | - **Frete e NF-e:** a NF-e não guarda o número da freig
D7:L0359 | - ht order. A ligação com o frete passa pela delivery, então use a delivery como chave de conciliação.
D7:L0360 | **
D7:L0361 | **
D7:L0362 | | Termos Técnicos EWM | Descrição | OBS |
D7:L0363 | |---|---|---|
D7:L0364 | | EWM | Extended Warehouse Management | SIGA |
D7:L0365 | | Warehouse Number | Identificação do Armazem (Centro) é a unidade organizacional de nível mais alto que representa um complexo físico de armazenagem (ou um depósito completo), agrupando áreas como storage types, storage sections, storage bins e activity areas sob uma mesma gestão. |       |
D7:L0366 | | Storage Type | Tipo de Deposito é uma subdivisão física ou lógica de um depósito (Warehouse Number), formada por um ou mais endereços (Storage Bins) e definida por suas características físicas, função ou fluxo de movimentação |       |
D7:L0367 | | Storage Section | Seção de Armazenagem é uma subdivisão lógica de um storage type (tipo de depósito) que agrupa storage bins (endereços/posições) com características semelhantes para apoiar regras de armazenagem (putaway) e separação (picking). |       |
D7:L0368 | | Storage Bin | Posição no deposito (Rua, Posição, Nível). é a menor unidade espacial do armazém e representa o endereço exato onde os produtos ou unidades de manipulação (HUs) ficam armazenados.
D7:L0369 | Ele funciona como uma coordenada (por exemplo, 01-02-03 para corredor, pilha e nível) e é único dentro do número de depósito |       |
D7:L0370 | | Activity Area | Area de Atividade é um agrupamento lógico de posições de depósito (storage bins) criado para organizar e otimizar a execução de atividades específicas no armazém, como picking, putaway (abastecimento/armazenagem), replenishment (reposição) ou inventário físico. |       |
D7:L0371 | | Bin Structure | Estrutura de Endereços define o padrão de coordenadas e gera em massa os Storage Bins (endereços físicos exatos onde os produtos ficam armazenados, de até 18 caracteres) dentro de um armazém. |       |
D7:L0372 | | Storage Bin Type | Tipo de posição de Deposito classifica as posições (storage bins) com base em suas características físicas e de capacidade, como dimensões e limites de carga. |       |
D7:L0373 | | Handling Unit (HU) | Unidade de Manuseio é uma unidade física formada pela combinação de material de embalagem (como palete, caixa ou contêiner) e os produtos armazenados ou transportados nela.
D7:L0374 | Ela recebe um número de identificação único (como EAN 128 ou SSCC) para rastrear o conjunto inteiro durante os processos do armazém. |       |
D7:L0375 | | Outbound Delivery | Remessa de Saída gerencia a separação, embalagem, carregamento e saída de mercadorias do armazém — geralmente a partir de uma ordem de venda ou transferência. Documento: DELIVERY. |       |
D7:L0376 | | Inbound Delivery | Entrada de Mercadoria representa a previsão ou chegada física de mercadorias ao armazém, vinda de fornecedores ou transferências, e serve como o documento base para disparar as atividades internas de recebimento e armazenagem. Documento: DELIVERY. |       |
D7:L0377 | | Packaging Specification | Ou *PackSpec* é um dado mestre que define as regras de embalagem de um produto: níveis de embalagem (ex.: caixa, palete), quantidades alvo, materiais de embalagem e etapas de trabalho para os operadores do armazém.
D7:L0378 | Funciona como uma "receita" para criar **Handling Units (HUs)** de forma automática e padronizada. |       |
D7:L0379 | | Post Processing Framework | O **Post Processing Framework (PPF)** no **SAP EWM (Extended Warehouse Management)** é o mecanismo padrão que gera, agenda e executa ações automáticas ou manuais com base em condições de documentos logísticos.
D7:L0380 | Ele atua como sucessor do controle de mensagens clássico, oferecendo mais flexibilidade na automação de saídas e etapas subsequentes dentro do armazém. | SIGA? |
D7:L0381 | | Put-away | Armazenagem é o processo de mover as mercadorias da área de recebimento (ou zona de GR/desconsolidação) até o local físico de armazenagem no depósito, criando e confirmando *Warehouse Tasks* (WTs) para manter o estoque organizado e preciso. |       |
D7:L0382 | | Warehouse Task | É o documento que instrui e executa movimentações de mercadorias (físicas ou lógicas) e alterações de estoque dentro do armazém, como *putaway* (armazenagem), *picking* (separação), movimentações internas e transferências. |       |
D7:L0383 | | GR - Goods Receipt | Recebimento de Mercadoria |       |
D7:L0384 | | GI - Goods Issue | Saída de Mercadoria |       |
D7:L0385 | | STO | Stock Transfer Order - Ordem de Transferencia de Mercadoria entre Centros (ou SCPs Internas) |       |
D7:L0386 | | OV | Ordem de Venda - Documento de Venda para SPEs (Ou SCPs Externas) |       |
D7:L0387 | | Etiquetas SSCC | (*Serial Shipping Container Code*) identificam unidades logísticas (como pallets ou caixas) com um código único de 18 dígitos no padrão GS1-128 (EAN128), permitindo rastreabilidade do recebimento até a expedição. |       |
D7:L0388 | | ASN | ASN (Advanced Shipping Notification) — ou aviso prévio de remessa — representa a Inbound Delivery (remessa entrante) que informa ao armazém o que vai chegar, quando chega e como está embalado antes mesmo de o caminhão encostar. |       |
