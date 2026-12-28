# D6 — estudo-interfaces.md

D6:L0001 | # Estudo de interfaces SAP x SIGA
D6:L0002 | > **Origem:** `originais/documentos/estudo-interfaces.docx` · **Tipo:** Documento convertido · **Método:** pandoc (docx para Markdown) · **Validação:** Pendente
D6:L0003 | **Limites desta conversão:** Imagens não descritas, salvo indicação.
D6:L0004 | ---
D6:L0005 | **INTERFACE SAP x SIGA**
D6:L0006 | **1. Responsabilidades**
D6:L0007 | | Tema | SAP | SIGA |
D6:L0008 | |---|---|---|
D6:L0009 | | Pedido, remessa, NF-e/CT-e, faturamento, fiscal | Dono | Não participa |
D6:L0010 | | Saldo contábil por centro/depósito e lote | Dono (MATDOC) | Espelho |
D6:L0011 | | Endereço (seção/rua/prateleira), HU/SSCC, tarefas, RF | Não conhece | Dono |
D6:L0012 | | Movimento físico (recebimento, picking, carga) | Recebe confirmação | Executa e confirma |
D6:L0013 | A **remessa (delivery)** é o documento de integração: o SAP cria, o SIGA executa, e o SIGA devolve a confirmação.
D6:L0014 | Por isso o depósito do CD precisa ser mapeado como **gerenciado pelo EWM**.
D6:L0015 | No SAP, o depósito é atribuído a um número de depósito SIGA, e o IM passa a bloquear movimentos manuais nele.
D6:L0016 | **2. Interfaces de dados mestres (SAP → SIGA)**
D6:L0017 | Fluxo assíncrono (Ver mecanismos no fim do documento)
D6:L0018 | - **Material, centro e lote:** o material chega com UM, peso, volume e dados de embalagem. O lote vem com a data de validade e as características de classe, pois o SIGA precisa delas para FEFO.
D6:L0019 | - **Parceiros:** fornecedor, obra/SPE e transportadora, para o ship-to e o carrier da remessa.
D6:L0020 | - **Estrutura de depósito:** não é interface. É criada direto no SIGA (tipos de depósito, seções, bins).
D6:L0021 | **2. Entrada (compra ou transferência)**
D6:L0022 | Exemplo: 500 sacos de cimento CP-II, lote L2412A, pedido 4500012345.
D6:L0023 | 1. **SAP:** o pedido existe e a NF-e de entrada é registrada (MIGO/DRC). Cria-se a **inbound delivery** no SAP (VL31N ou automática por ASN).
D6:L0024 | 2. **Interface 1, SAP → SIGA:** a remessa vira uma **Inbound Delivery Request (IDR)**. O SIGA cria a **IDN** (notificação) com material, quantidade e lote.
D6:L0025 | 3. **SIGA:** o veículo é descarregado e o conferente lê a NF no RF. O SIGA gera a **HU** e imprime a **etiqueta SSCC** (GS1-128) com lote e validade.
D6:L0026 | 4. **SIGA:** a conferência compara a quantidade física com a prevista. Diferenças geram divergência.
D6:L0027 | 5. **SIGA:** o **put-away** cria a WT (warehouse task) e o operador confirma no endereço, por exemplo A-03-02 (rua A, prateleira 03, nível 02).
D6:L0028 | 6. **Interface 2, SIGA → SAP:** o SIGA envia a confirmação do recebimento (**Goods Receipt**). O SAP posta o movimento **101** no depósito, e o saldo do IM sobe.
D6:L0029 | O ponto de decisão é quando postar o 101: na conferência (mais rápido) ou após o put-away (mais rigoroso). A escolha é configurável e deve ser definida no blueprint.
D6:L0030 | **3. Saída (obra ou SPE) com o seu fluxo de faturamento**
D6:L0031 | Exemplo: 300 sacos para a obra X, com frete contratado pela MRV.
D6:L0032 | 1. **SAP:** a OV ou STO gera a **outbound delivery** (VL01N). Nesta etapa acontece o ajuste de lote por origem (importado × nacional) já desenhado.
D6:L0033 | 2. **Interface 3 - SAP → SIGA:** a remessa vira **ODR** e depois **ODO** (pedido de saída), com lote, quantidade e janela.
D6:L0034 | 3. **SIGA:** o **warehouse order** é criado. O FEFO e o *picking* por RF consomem as HUs, e as WTs são confirmadas.
D6:L0035 | 4. **SIGA:** a **conferência** e o *packing* geram HUs de expedição (SSCC), com peso e volume. A **carga** é confirmada, vinculada ao **TU** quando há TM Basic.
D6:L0036 | 5. **Interface 4 - SIGA → SAP:** o SIGA faz o *post goods issue* e atualiza a remessa no SAP com quantidades reais, lotes efetivos e HUs. O SAP posta o movimento **601**, e o saldo do IM baixa.
D6:L0037 | 6. **SAP:** o GI libera o faturamento (VF04/VF06), que gera a NF-e. Se o frete é da MRV, ela sai com modFrete = 0 e o CT-e/valores de frete seguem o processo de TM Basic.
D6:L0038 | A conferência SIGA → SAP é o que sustenta a assertividade. Quantidade, lote e HUs retornam à remessa **antes** da NF-e, então a NF-e emitida reflete o que foi realmente carregado.
D6:L0039 | **4. Interfaces de estoque e reconciliação**
D6:L0040 | | Evento | Origem | Interface | Efeito no SAP |
D6:L0041 | |---|---|---|---|
D6:L0042 | | Ajuste de inventário | SIGA | Posting de diferença | 701/702 (inventário) |
D6:L0043 | | Transferência entre depósitos | SIGA/SAP | Documento de movimento | 311/301 |
D6:L0044 | | Bloqueio ou liberação de qualidade | SIGA | *Posting change* | 343/344 |
D6:L0045 | | Divergência de recebimento | SIGA | Atualização da remessa | Quantidade ajustada |
D6:L0046 | Há também uma **reconciliação periódica**: um relatório de comparação de estoque entre SAP e SIGA por material/lote, rodado diariamente em job, com diferenças tratadas em fila de análise.
D6:L0047 | **5. Tratamento de erros e monitoramento**
D6:L0048 | - **Filas qRFC(?) parados** são a principal causa de "remessa não chegou no SIGA". Monitore SMQ1/SMQ2 e o *application log* (SLG1).
D6:L0049 | - **Mensagens com erro funcional**, por exemplo lote inexistente no SIGA ou material sem dado de armazenagem. Devem ir para fila de tratamento com responsável definido (key user do CD).
D6:L0050 | - **Execução periódica de rotinas :** reenviar uma confirmação não pode duplicar o 101 ou o 601. A tratativa é padrão no delivery interface, mas valide em testes.
D6:L0051 | - **Cenário crítico:** o SIGA confirma o GI e o SAP rejeita (por exemplo, período fechado, ou lote bloqueado por erro de OV). A carga já saiu. Defina o procedimento antes do go-live.
D6:L0052 | **6. Customizing essencial**
D6:L0053 | - SAP: número de depósito SIGA, mapeamento de centro/depósito, tipos de remessa e o controle que bloqueia movimento manual no depósito gerenciado.
D6:L0054 | - SAP e SIGA: **tipos de remessa** compatíveis entre sistemas (intercompany e intercompany STO inclusos).
D6:L0055 | - SIGA: tipos de documento (IDR/IDN, ODR/ODO), *process-oriented storage control*, perfis de impressão e etiqueta, e o framework RF.
D6:L0056 | - Entrada de dados do SAP: lote e classificação precisam estar completos antes do envio.
D6:L0057 | **8. Pontos de atenção**
D6:L0058 | 1. **Qual evento posta o 101** (conferência ou put-away).
D6:L0059 | 2. **Onde nasce a HU para o NF-e:** volumes/peso vêm do SIGA por remessa ou por cálculo no SAP.
D6:L0060 | 3. **Latência:** o SIGA decentralizado é assíncrono. Defina tolerância entre a confirmação física e a baixa fiscal.
D6:L0061 | 4. **Custo e complexidade:** instância extra, Basis, monitoramento duplicado. É o custo da independência do SAP.
D6:L0062 | 5. **Fiscal ao lado do SIGA:** NF-e e CT-e ficam 100% no SAP, sem exceção.
D6:L0063 | **
D6:L0064 | **
D6:L0065 | **Fluxo do Processo**
D6:L0066 | [imagem: image1.png, não processada]
D6:L0067 | **
D6:L0068 | **
D6:L0069 | **Considerações sobre mecanismo de Interface**
D6:L0070 | **A qRFC e API são conceitos de camadas diferentes, e por isso não competem diretamente. O qRFC é uma forma de executar uma chamada. A API é o contrato que expõe o que pode ser chamado.**
D6:L0071 | **O que cada é:**
D6:L0072 | **API (Application Programming Interface)** é a definição do que um sistema oferece: quais operações existem, quais dados entram e saem, e quais erros podem voltar.
D6:L0073 | Ela não diz *como* a chamada trafega.
D6:L0074 | No SAP, uma API pode ser um BAPI, uma função RFC, um serviço OData, um serviço SOAP ou REST, ou um IDoc.
D6:L0075 | **qRFC (queued RFC)** é um mecanismo de transporte e execução, proprietário da SAP. Ele chama uma função remota de forma **assíncrona e em fila**, com duas garantias:
D6:L0076 | - **Exatamente uma vez**: a mensagem não se perde nem duplica, mesmo com queda de rede.
D6:L0077 | - **Ordem preservada** dentro de uma mesma fila.
D6:L0078 | O qRFC evolui do tRFC (transacional) e usa as filas que você vê em SMQ1 (saída) e SMQ2 (entrada).
D6:L0079 | **Como se relacionam:**
D6:L0080 | O qRFC *usa* uma API. A função chamada, por exemplo um módulo de função habilitado para RFC, é a API. O qRFC apenas decide **como** a chamada é entregue (fila, ordem, reprocesso).
D6:L0081 | Exemplo no fluxo de saída: a remessa criada no SAP gera a mensagem da interface IF-09. Se o SIGA estiver fora do ar às 14h, a mensagem fica na fila.
D6:L0082 | Quando o SIGA volta, as mensagens são entregues na ordem original: criação da remessa, depois a alteração de lote, depois o cancelamento.
D6:L0083 | Sem fila, a alteração poderia chegar antes da criação.
D6:L0084 | **Principais diferenças**
D6:L0085 | | Aspecto | qRFC | API moderna (OData/REST/SOAP) |
D6:L0086 | |---|---|---|
D6:L0087 | | Natureza | Mecanismo de transporte | Contrato de interface |
D6:L0088 | | Quem entende | Só sistemas SAP (ou conectores SAP, como JCo/NCo) | Qualquer sistema que fale HTTP |
D6:L0089 | | Garantia de entrega | Nativa: fila, ordem, exatamente uma vez | Depende de quem desenha (reenvio, fila de mensagens) |
D6:L0090 | | Ordem das mensagens | Garantida por fila | Não garantida; precisa ser tratada |
D6:L0091 | | Monitoramento | SMQ1/SMQ2, SLG1 | Logs do gateway, middleware ou API management |
D6:L0092 | | Segurança | Autenticação SAP (usuário RFC, SNC) | OAuth, certificado, API key |
D6:L0093 | | Evolução | Estável, mas fechada | Padrão aberto, versionável |
D6:L0094 | **Atenção na Arquitetura:**
D6:L0095 | O uso de qRFC ao descrever o EWM decentralizado é porque entre dois sistemas SAP ele é o padrão.
D6:L0096 | Como **SIGA é WMS de terceiros, o qRFC deixa de ser a escolha natural**, porque o SIGA não fala RFC. Nesse caso a interface deve ser:
D6:L0097 | - **SAP → SIGA:** o SAP publica o evento (remessa criada) e um middleware, como o SAP Integration Suite (CPI) ou o PI/PO, entrega ao SIGA por REST ou SOAP. Alternativas são IDoc ou arquivo.
D6:L0098 | - **SIGA → SAP:** o SIGA chama uma API do SAP, normalmente um serviço OData ou SOAP de remessa (o CPI faz a ponte).
D6:L0099 | Conferir no SAP API Business Hub quais serviços de remessa e de movimento de mercadoria existem no release MRV.
D6:L0100 | Você perde a garantia nativa do qRFC e precisa recriá-la na camada de integração:
D6:L0101 | 1. **Controle de Serviço:** cada mensagem leva um ID único, para que reenviar a confirmação de GI não duplique o 601.
D6:L0102 | 2. **Ordem:** a criação, a alteração e o cancelamento da mesma remessa precisam chegar em sequência (fila por documento no middleware).
D6:L0103 | 3. **Reprocesso:** uma fila de erros com dono definido, equivalente ao SMQ1/SMQ2.
D6:L0104 | 4. **Monitoramento:** um painel único, pois o SAP e o SIGA não enxergam mais as filas um do outro.
D6:L0105 | **Resumo prático**
D6:L0106 | - Entre SAP e SAP (EWM decentralizado): qRFC. Menos código, garantia nativa.
D6:L0107 | - Entre SAP e WMS externo: API (OData/REST/SOAP) com middleware. Mais flexível, mas você constrói a confiabilidade.
D6:L0108 | - Os dois podem coexistir. O middleware pode receber via API e entregar ao SAP por qRFC ou IDoc, quando fizer sentido.
