# Estudo de interfaces SAP x SIGA

> **Origem:** `originais/documentos/estudo-interfaces.docx` · **Tipo:** Documento convertido · **Método:** pandoc (docx para Markdown) · **Validação:** Pendente

**Limites desta conversão:** Imagens não descritas, salvo indicação.

---

**INTERFACE SAP x SIGA**

**1. Responsabilidades**

| Tema | SAP | SIGA |
|---|---|---|
| Pedido, remessa, NF-e/CT-e, faturamento, fiscal | Dono | Não participa |
| Saldo contábil por centro/depósito e lote | Dono (MATDOC) | Espelho |
| Endereço (seção/rua/prateleira), HU/SSCC, tarefas, RF | Não conhece | Dono |
| Movimento físico (recebimento, picking, carga) | Recebe confirmação | Executa e confirma |

A **remessa (delivery)** é o documento de integração: o SAP cria, o SIGA executa, e o SIGA devolve a confirmação.
Por isso o depósito do CD precisa ser mapeado como **gerenciado pelo EWM**.
No SAP, o depósito é atribuído a um número de depósito SIGA, e o IM passa a bloquear movimentos manuais nele.

**2. Interfaces de dados mestres (SAP → SIGA)**

Fluxo assíncrono (Ver mecanismos no fim do documento)

- **Material, centro e lote:** o material chega com UM, peso, volume e dados de embalagem. O lote vem com a data de validade e as características de classe, pois o SIGA precisa delas para FEFO.

- **Parceiros:** fornecedor, obra/SPE e transportadora, para o ship-to e o carrier da remessa.

- **Estrutura de depósito:** não é interface. É criada direto no SIGA (tipos de depósito, seções, bins).

**2. Entrada (compra ou transferência)**

Exemplo: 500 sacos de cimento CP-II, lote L2412A, pedido 4500012345.

1. **SAP:** o pedido existe e a NF-e de entrada é registrada (MIGO/DRC). Cria-se a **inbound delivery** no SAP (VL31N ou automática por ASN).

2. **Interface 1, SAP → SIGA:** a remessa vira uma **Inbound Delivery Request (IDR)**. O SIGA cria a **IDN** (notificação) com material, quantidade e lote.

3. **SIGA:** o veículo é descarregado e o conferente lê a NF no RF. O SIGA gera a **HU** e imprime a **etiqueta SSCC** (GS1-128) com lote e validade.

4. **SIGA:** a conferência compara a quantidade física com a prevista. Diferenças geram divergência.

5. **SIGA:** o **put-away** cria a WT (warehouse task) e o operador confirma no endereço, por exemplo A-03-02 (rua A, prateleira 03, nível 02).

6. **Interface 2, SIGA → SAP:** o SIGA envia a confirmação do recebimento (**Goods Receipt**). O SAP posta o movimento **101** no depósito, e o saldo do IM sobe.

O ponto de decisão é quando postar o 101: na conferência (mais rápido) ou após o put-away (mais rigoroso). A escolha é configurável e deve ser definida no blueprint.

**3. Saída (obra ou SPE) com o seu fluxo de faturamento**

Exemplo: 300 sacos para a obra X, com frete contratado pela MRV.

1. **SAP:** a OV ou STO gera a **outbound delivery** (VL01N). Nesta etapa acontece o ajuste de lote por origem (importado × nacional) já desenhado.

2. **Interface 3 - SAP → SIGA:** a remessa vira **ODR** e depois **ODO** (pedido de saída), com lote, quantidade e janela.

3. **SIGA:** o **warehouse order** é criado. O FEFO e o *picking* por RF consomem as HUs, e as WTs são confirmadas.

4. **SIGA:** a **conferência** e o *packing* geram HUs de expedição (SSCC), com peso e volume. A **carga** é confirmada, vinculada ao **TU** quando há TM Basic.

5. **Interface 4 - SIGA → SAP:** o SIGA faz o *post goods issue* e atualiza a remessa no SAP com quantidades reais, lotes efetivos e HUs. O SAP posta o movimento **601**, e o saldo do IM baixa.

6. **SAP:** o GI libera o faturamento (VF04/VF06), que gera a NF-e. Se o frete é da MRV, ela sai com modFrete = 0 e o CT-e/valores de frete seguem o processo de TM Basic.

A conferência SIGA → SAP é o que sustenta a assertividade. Quantidade, lote e HUs retornam à remessa **antes** da NF-e, então a NF-e emitida reflete o que foi realmente carregado.

**4. Interfaces de estoque e reconciliação**

| Evento | Origem | Interface | Efeito no SAP |
|---|---|---|---|
| Ajuste de inventário | SIGA | Posting de diferença | 701/702 (inventário) |
| Transferência entre depósitos | SIGA/SAP | Documento de movimento | 311/301 |
| Bloqueio ou liberação de qualidade | SIGA | *Posting change* | 343/344 |
| Divergência de recebimento | SIGA | Atualização da remessa | Quantidade ajustada |

Há também uma **reconciliação periódica**: um relatório de comparação de estoque entre SAP e SIGA por material/lote, rodado diariamente em job, com diferenças tratadas em fila de análise.

**5. Tratamento de erros e monitoramento**

- **Filas qRFC(?) parados** são a principal causa de "remessa não chegou no SIGA". Monitore SMQ1/SMQ2 e o *application log* (SLG1).

- **Mensagens com erro funcional**, por exemplo lote inexistente no SIGA ou material sem dado de armazenagem. Devem ir para fila de tratamento com responsável definido (key user do CD).

- **Execução periódica de rotinas :** reenviar uma confirmação não pode duplicar o 101 ou o 601. A tratativa é padrão no delivery interface, mas valide em testes.

- **Cenário crítico:** o SIGA confirma o GI e o SAP rejeita (por exemplo, período fechado, ou lote bloqueado por erro de OV). A carga já saiu. Defina o procedimento antes do go-live.

**6. Customizing essencial**

- SAP: número de depósito SIGA, mapeamento de centro/depósito, tipos de remessa e o controle que bloqueia movimento manual no depósito gerenciado.

- SAP e SIGA: **tipos de remessa** compatíveis entre sistemas (intercompany e intercompany STO inclusos).

- SIGA: tipos de documento (IDR/IDN, ODR/ODO), *process-oriented storage control*, perfis de impressão e etiqueta, e o framework RF.

- Entrada de dados do SAP: lote e classificação precisam estar completos antes do envio.

**8. Pontos de atenção**

1. **Qual evento posta o 101** (conferência ou put-away).

2. **Onde nasce a HU para o NF-e:** volumes/peso vêm do SIGA por remessa ou por cálculo no SAP.

3. **Latência:** o SIGA decentralizado é assíncrono. Defina tolerância entre a confirmação física e a baixa fiscal.

4. **Custo e complexidade:** instância extra, Basis, monitoramento duplicado. É o custo da independência do SAP.

5. **Fiscal ao lado do SIGA:** NF-e e CT-e ficam 100% no SAP, sem exceção.

**
**

**Fluxo do Processo**

[imagem: image1.png, não processada]

**
**

**Considerações sobre mecanismo de Interface**

**A qRFC e API são conceitos de camadas diferentes, e por isso não competem diretamente. O qRFC é uma forma de executar uma chamada. A API é o contrato que expõe o que pode ser chamado.**

**O que cada é:**

**API (Application Programming Interface)** é a definição do que um sistema oferece: quais operações existem, quais dados entram e saem, e quais erros podem voltar.
Ela não diz *como* a chamada trafega.
No SAP, uma API pode ser um BAPI, uma função RFC, um serviço OData, um serviço SOAP ou REST, ou um IDoc.

**qRFC (queued RFC)** é um mecanismo de transporte e execução, proprietário da SAP. Ele chama uma função remota de forma **assíncrona e em fila**, com duas garantias:

- **Exatamente uma vez**: a mensagem não se perde nem duplica, mesmo com queda de rede.

- **Ordem preservada** dentro de uma mesma fila.

O qRFC evolui do tRFC (transacional) e usa as filas que você vê em SMQ1 (saída) e SMQ2 (entrada).

**Como se relacionam:**

O qRFC *usa* uma API. A função chamada, por exemplo um módulo de função habilitado para RFC, é a API. O qRFC apenas decide **como** a chamada é entregue (fila, ordem, reprocesso).

Exemplo no fluxo de saída: a remessa criada no SAP gera a mensagem da interface IF-09. Se o SIGA estiver fora do ar às 14h, a mensagem fica na fila.
Quando o SIGA volta, as mensagens são entregues na ordem original: criação da remessa, depois a alteração de lote, depois o cancelamento.
Sem fila, a alteração poderia chegar antes da criação.

**Principais diferenças**

| Aspecto | qRFC | API moderna (OData/REST/SOAP) |
|---|---|---|
| Natureza | Mecanismo de transporte | Contrato de interface |
| Quem entende | Só sistemas SAP (ou conectores SAP, como JCo/NCo) | Qualquer sistema que fale HTTP |
| Garantia de entrega | Nativa: fila, ordem, exatamente uma vez | Depende de quem desenha (reenvio, fila de mensagens) |
| Ordem das mensagens | Garantida por fila | Não garantida; precisa ser tratada |
| Monitoramento | SMQ1/SMQ2, SLG1 | Logs do gateway, middleware ou API management |
| Segurança | Autenticação SAP (usuário RFC, SNC) | OAuth, certificado, API key |
| Evolução | Estável, mas fechada | Padrão aberto, versionável |

**Atenção na Arquitetura:**

O uso de qRFC ao descrever o EWM decentralizado é porque entre dois sistemas SAP ele é o padrão.
Como **SIGA é WMS de terceiros, o qRFC deixa de ser a escolha natural**, porque o SIGA não fala RFC. Nesse caso a interface deve ser:

- **SAP → SIGA:** o SAP publica o evento (remessa criada) e um middleware, como o SAP Integration Suite (CPI) ou o PI/PO, entrega ao SIGA por REST ou SOAP. Alternativas são IDoc ou arquivo.

- **SIGA → SAP:** o SIGA chama uma API do SAP, normalmente um serviço OData ou SOAP de remessa (o CPI faz a ponte).
Conferir no SAP API Business Hub quais serviços de remessa e de movimento de mercadoria existem no release MRV.

Você perde a garantia nativa do qRFC e precisa recriá-la na camada de integração:

1. **Controle de Serviço:** cada mensagem leva um ID único, para que reenviar a confirmação de GI não duplique o 601.

2. **Ordem:** a criação, a alteração e o cancelamento da mesma remessa precisam chegar em sequência (fila por documento no middleware).

3. **Reprocesso:** uma fila de erros com dono definido, equivalente ao SMQ1/SMQ2.

4. **Monitoramento:** um painel único, pois o SAP e o SIGA não enxergam mais as filas um do outro.

**Resumo prático**

- Entre SAP e SAP (EWM decentralizado): qRFC. Menos código, garantia nativa.

- Entre SAP e WMS externo: API (OData/REST/SOAP) com middleware. Mais flexível, mas você constrói a confiabilidade.

- Os dois podem coexistir. O middleware pode receber via API e entregar ao SAP por qRFC ou IDoc, quando fizer sentido.
