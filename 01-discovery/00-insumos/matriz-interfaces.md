# Matriz de interfaces SAP x SIGA

> **Origem:** `originais/documentos/matriz-interfaces.xlsx` · **Tipo:** Documento convertido · **Método:** openpyxl (valores) · **Validação:** Pendente

**Limites desta conversão:** Formatação condicional, comentários e fórmulas não convertidos.

---

## Aba Interfaces (visible, B2:L24)

| | ID | Interface | Fluxo | Processo | Gatilho | Mecanismo técnico | Objeto / documento | Modo | Monitoramento | Erro típico e tratamento | Responsável |
| | IF-01 | Produto (m+L4+C3:F4+L+C3:I4 | SAP → SIGA | Dados mestres | Criação ou alteração do material (MM01/MM02) e carga inicial | IDoc MATMAS ou API de material, via middleware | Material com UM, peso, volume, EAN e dados de embalagem | Assíncrono (evento + middleware) | Monitor do middleware, SLG1, log do SIGA | Material rejeitado pelo SIGA por UM ou peso ausente: completar no SAP e reenviar | Consultor SD/MM e Basis |
| | IF-02 | Centro e depósito | SAP → SIGA | Dados mestres | Carga inicial e mudança de estrutura do CD | De-para mantido no middleware, sem interface contínua | Centro e depósito do IM identificados no SIGA por um código de depósito | Carga única, depois sob demanda | Monitor do middleware | Depósito sem correspondência no SIGA: a remessa é rejeitada; ajustar o de-para e reenviar | Basis e MM |
| | IF-03 | Lote | SAP → SIGA | Dados mestres | Criação do lote no SAP (na remessa de entrada ou manual) | IDoc BATMAS ou API de lote, via middleware | Lote, validade e origem (importado ou nacional) | Assíncrono (evento + middleware) | Monitor do middleware, SLG1 | Lote não chegou antes da remessa: reenviar o lote e garantir a ordem de envio (lote antes da remessa) | Basis e MM |
| | IF-04 | Parceiros de negócio | SAP → SIGA | Dados mestres | Criação ou alteração de fornecedor, obra/SPE e transportadora | IDoc DEBMAS/CREMAS ou API de parceiro de negócio, via middleware | Obra/SPE, fornecedor e transportadora com endereço e CNPJ | Assíncrono (evento + middleware) | Monitor do middleware, SLG1 | Remessa com destinatário desconhecido no SIGA: replicar o parceiro e reprocessar | SD/MM |
| | IF-05 | Remessa de entrada | SAP → SIGA | Entrada | Criação da inbound delivery (VL31N, ASN ou a partir da NF-e de entrada) | Evento de remessa criada → middleware → API do SIGA (alternativa: IDoc DELVRY03 com WHSORD) | Inbound delivery enviada como aviso de recebimento ao SIGA | Assíncrono, com ID único por mensagem | Monitor do middleware, SLG1 | Remessa não chegou ao SIGA: reenvio pelo middleware; o ID único evita duplicar o aviso | Basis |
| | IF-06 | Divergência de recebimento | SIGA → SAP | Entrada | Conferência com quantidade diferente da prevista | API do SIGA → middleware → API de remessa do SAP (alternativa: IDoc de confirmação) | Quantidade recebida e lote gravados na remessa do SAP | Assíncrono, com ID único por mensagem | Monitor do middleware, SLG1 | Divergência com NF-e já lançada: tratar no fiscal (devolução ou NF complementar), não só no estoque | MM |
| | IF-07 | Confirmação de entrada (GR) | SIGA → SAP | Entrada | Fim da conferência ou do put-away (momento definido no blueprint) | API do SIGA → middleware → API de remessa de entrada do SAP (lançamento da entrada de mercadoria) | Movimento 101 no depósito; saldo do IM aumenta | Assíncrono, com ID único por mensagem | Monitor do middleware, SLG1, MB51 | SAP rejeita (período fechado ou lote bloqueado): mensagem vai para a fila de erros com dono; conferir no MB51 se o 101 já saiu antes de reenviar | SD/MM e Basis |
| | IF-08 | Alteração ou cancelamento da remessa de entrada | SAP → SIGA | Entrada | Alteração ou eliminação da remessa antes da conferência | Evento de alteração → middleware → API do SIGA | Aviso de recebimento alterado ou cancelado | Assíncrono, com ID único por mensagem | Monitor do middleware, log do SIGA | Recebimento já iniciado no SIGA: o SIGA recusa e devolve erro; bloquear a alteração no SAP depois do início | Basis |
| | IF-09 | Remessa de saída | SAP → SIGA | Saída | Criação da outbound delivery (VL01N/VL10) a partir da OV ou da STO | Evento de remessa criada → middleware → API do SIGA (alternativa: IDoc DELVRY03 com SHPORD) | Outbound delivery enviada como ordem de separação, com lote, quantidade e data planejada | Assíncrono, com ID único por mensagem | Monitor do middleware, SLG1, log do SIGA | Lote ou destinatário não replicado, ou bloqueio na OV: corrigir e reenviar | SD/MM e Basis |
| | IF-10 | Alteração da remessa de saída | SAP → SIGA | Saída | Ajuste da OV antes do picking (por exemplo, split por lote importado e nacional) | Evento de alteração → middleware → API do SIGA | Ordem de separação alterada | Assíncrono, com ID único por mensagem | Monitor do middleware, SLG1 | Alteração depois que a separação começou é recusada pelo SIGA: cancelar a separação no SIGA e reenviar a alteração | SD/MM e Basis |
| | IF-11 | Picking e packing | SIGA → SAP | Saída | Confirmação da separação e fechamento da HU de expedição | API do SIGA → middleware → API de remessa do SAP (alternativa: IDoc de confirmação) | Quantidade e lote efetivos por item; HU com SSCC | Assíncrono, com ID único por mensagem | Monitor do middleware, SLG1 | Lote separado diferente do previsto: o SAP precisa aceitar o split de lote na remessa; validar a regra | SD/MM e Basis |
| | IF-12 | Saída de mercadoria (GI) | SIGA → SAP | Saída | Confirmação da carga (loading) | API do SIGA → middleware → API de remessa de saída do SAP (lançamento da saída de mercadoria) | Movimento 601 (venda) ou 641 (STO); baixa do saldo no IM | Assíncrono, com ID único por mensagem | Monitor do middleware, SLG1, MB51, VL06O | GI rejeitado no SAP depois da carga (período, lote ou crédito): seguir o procedimento de contingência; conferir no MB51 antes de reenviar | SD/MM |
| | IF-13 | Liberação do faturamento e NF-e | Interno SAP | Saída | GI concluído na remessa | Faturamento SD (VF04/VF06 em job) e NF-e (J_1B) | Fatura e NF-e; o SIGA não participa | Job periódico | VF04, SLG1, monitor da NF-e | NF-e rejeitada pela SEFAZ: tratar no SAP; o SIGA não é afetado | SD/MM |
| | IF-14 | Volumes e peso para a NF-e | SIGA → SAP | Saída | Fechamento do packing no SIGA | Enviados junto com a confirmação de picking (IF-11) | Quantidade de volumes, espécie, peso bruto e líquido | Assíncrono, com ID único por mensagem | Monitor do middleware, SLG1 | Peso zerado na NF-e: revisar dados de embalagem no SIGA e no material; decidir se volumes vêm do SIGA ou de regra no SAP | SD/MM e Basis |
| | IF-15 | Ordem de frete e carga | SAP ↔ SIGA | Frete | Planejamento do transporte (TM Basic) e chegada do veículo | API entre SAP e SIGA, via middleware | Ordem de frete, veículo e motorista associados às remessas da carga | Assíncrono, com ID único por mensagem | Monitor do middleware, SLG1 | Carga no SIGA sem ordem de frete correspondente: conferir a atribuição de remessas à ordem antes da carga | TM e Basis |
| | IF-16 | Confirmação de carga e saída do veículo | SIGA → SAP | Frete | Fechamento da carga e saída do veículo | API do SIGA → middleware → API do SAP | Status de execução da ordem de frete; libera CT-e e liquidação | Assíncrono, com ID único por mensagem | Monitor do middleware, SLG1 | Veículo saiu sem GI das remessas: bloquear a saída no SIGA até concluir o GI | TM e Basis |
| | IF-17 | Bloqueio ou liberação de qualidade | SIGA → SAP | Estoque | Mudança de status do estoque no SIGA | API do SIGA → middleware → API de lançamento de movimento de material do SAP | Movimentos de bloqueio e liberação (343/344) no IM | Assíncrono, com ID único por mensagem | Monitor do middleware, SLG1, MB51 | Estoque bloqueado no SAP e livre no SIGA: rodar a reconciliação e corrigir pelo SIGA | Basis |
| | IF-18 | Ajuste de inventário | SIGA → SAP | Estoque | Contagem concluída com diferença | API do SIGA → middleware → API de lançamento de movimento de material do SAP | Movimentos 701/702 no IM | Assíncrono, com ID único por mensagem | Monitor do middleware, SLG1, MB51 | Diferença acima da tolerância: exigir aprovação no SIGA antes de enviar ao SAP | SD/MM |
| | IF-19 | Transferência entre depósitos | SAP ↔ SIGA | Estoque | Transferência de estoque entre depósitos ou centros | Remessa de transferência (STO) pelas interfaces de entrada e de saída | Saída em um depósito e entrada no outro, com lote e HU | Assíncrono, com ID único por mensagem | Monitor do middleware, SLG1, MB51 | Mudança de endereço dentro do SIGA não deve ir ao SAP: enviar só o que muda o depósito no IM | SD/MM e Basis |
| | IF-20 | Reconciliação de estoque SAP × SIGA | SAP ↔ SIGA | Estoque | Job diário na madrugada | SIGA envia o saldo por material, lote e depósito; o middleware ou um relatório no SAP compara com o IM | Diferenças por material, lote e depósito | Job periódico | Monitor do middleware, spool do job | Diferença persistente: abrir ocorrência, identificar a mensagem perdida ou duplicada e corrigir na origem | SD/MM e Basis |
| | IF-21 | Etiqueta SSCC | SIGA → impressora | Periféricos | Criação da HU no recebimento ou no packing | Impressão nativa do SIGA em impressora de etiqueta (ZPL), sem passar pelo SAP | Etiqueta GS1-128 com SSCC, lote e validade | Online | Log de impressão do SIGA | Impressora fora do ar: reimprimir pela HU, sem recontar a mercadoria | Analista do SIGA e Basis |
| | IF-22 | Coletores RF | SIGA ↔ dispositivo | Periféricos | Operação diária de recebimento, put-away, picking e carga | Aplicativo de coletor do próprio SIGA | Telas por operação; leitura de código de barras | Online | Log do SIGA e da rede | Queda de Wi-Fi com tarefa aberta: retomar a tarefa sem duplicar a confirmação | Analista do SIGA e Basis |

## Aba Campos da remessa (visible, B2:E17)

| | Campo no SAP (S/4HANA) | Campo ou objeto no SIGA | Sentido | Regra e observação |
| | Número da remessa (LIKP-VBELN) | Referência da remessa no pedido do SIGA | SAP → SIGA | Chave de correlação entre as duas pontas; nunca alterar depois de enviada |
| | Tipo de remessa (LIKP-LFART) | Tipo de operação do SIGA | SAP → SIGA | Mapear cada tipo de remessa a um tipo de documento do EWM no customizing |
| | Centro e depósito (LIPS-WERKS, LIPS-LGORT) | Código do depósito do SIGA | SAP → SIGA | Sem mapeamento de depósito, a remessa não é enviada |
| | Material (LIPS-MATNR) | Produto | SAP → SIGA | O produto precisa ter sido replicado antes (IF-01) |
| | Quantidade e UM (LIPS-LFIMG, LIPS-VRKME) | Quantidade e unidade do item | SAP → SIGA | Conversão de UM conforme o cadastro do produto no EWM |
| | Lote (LIPS-CHARG) | Lote do item | SAP → SIGA | O lote precisa existir no EWM (IF-03); FEFO decide o lote quando a remessa vai sem lote |
| | Recebedor da obra ou SPE (LIKP-KUNNR) | Destinatário | SAP → SIGA | Parceiro replicado antes (IF-04) |
| | Data de saída planejada (LIKP-WADAT) | Data planejada de expedição | SAP → SIGA | Base para priorizar o picking e a carga |
| | Rota (LIKP-ROUTE) | Rota ou roteiro de entrega | SAP → SIGA | Usada para agrupar o picking e a carga por destino |
| | Quantidade separada (LIPS-PIKMG) | Quantidade separada confirmada | SIGA → SAP | Atualiza o item da remessa; diferenças seguem o IF-06 ou o IF-11 |
| | Lote efetivo do item (LIPS-CHARG) | Lote retirado do endereço | SIGA → SAP | Pode gerar split de lote no item da remessa |
| | Número externo da HU (VEKP-EXIDV) | SSCC da HU | SIGA → SAP | Mesmo código da etiqueta GS1-128; usado na conferência da carga |
| | Peso e volume da HU (VEKP-BRGEW, VEKP-VOLUM) | Peso e volume da HU | SIGA → SAP | Base para volumes e pesos da NF-e (IF-14) |
| | Status de movimento de mercadoria (LIKP-WBSTK) | Status de saída concluída | SIGA → SAP | Quando fica completo, libera o faturamento (IF-13) |
| | Documento de material (MATDOC) | Referência da confirmação de GR ou GI | Gerado no SAP | Prova do lançamento no IM; usar na reconciliação |

## Aba Monitoramento (visible, B2:F13)

| | Controle | Onde olhar | O que verificar | Frequência | Responsável |
| | Monitor de mensagens do middleware | SAP Integration Suite (ou PI/PO) | Mensagens com erro, atrasadas ou em reenvio | A cada hora, com alerta | Analista de integração |
| | Fila de erros do middleware | Fila de mensagens com erro definitivo | Mensagens que esgotaram os reenvios | Diário | Analista de integração |
| | Log de aplicação no SAP | SLG1 | Erros ao criar ou alterar remessa e movimento | Diário | Consultor SD/MM |
| | Log das APIs expostas pelo SAP | /IWFND/ERROR_LOG | Chamadas do SIGA rejeitadas pelo Gateway | Diário | Analista Basis |
| | Log do SIGA | Console do SIGA | Mensagens recusadas e tarefas sem confirmação | Diário, no início do turno | Líder do CD |
| | Remessas de saída sem GI | VL06O | Remessas carregadas sem confirmação de GI no SAP | Diário, no fim do turno | Key user logística CD |
| | Faturamento pendente | VF04 | Remessas com GI e sem fatura ou NF-e | Diário | Key user fiscal MRV |
| | Documentos de material | MB51 | Movimentos 101 e 601 sem confirmação correspondente no SIGA | Semanal e sob demanda | Consultor SD/MM |
| | Reconciliação de estoque | Job de comparação SAP × SIGA | Diferenças por material, lote e depósito | Diário, na madrugada | Líder funcional |
| | Validade de certificados e credenciais das APIs | Gestão de certificados e credenciais técnicas | Vencimento de certificado, token ou senha técnica | Mensal | Analista Basis |
| | Erros técnicos | ST22 | Dumps no SAP | Diário | Analista Basis |

## Aba Opções da lista suspensa (hidden, A1:B4)

| A especificar | Núcleo |
| Em desenvolvimento | Opcional |
| Em teste | |
| Pronto | |
