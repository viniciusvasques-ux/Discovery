# D9 — levantamento.md

D9:L0001 | # Levantamento 2025.12.29
D9:L0002 | > **Origem:** `originais/documentos/levantamento.xlsx` · **Tipo:** Documento convertido · **Método:** openpyxl (valores) · **Validação:** Pendente
D9:L0003 | **Limites desta conversão:** Formatação condicional, comentários e fórmulas não convertidos. Abas auxiliares de calendário omitidas (aux, Auxiliar).
D9:L0004 | ---
D9:L0005 | ## Aba Planilha1 (visible, A1:F47)
D9:L0006 | | Assunto Macro | Assunto Micro | Atividade | Já tem | Não tem | Observação |
D9:L0007 | | MRP | Cadastro de Produtos e Materiais | Estrutura de produtos (BOM – Bill of Materials) | x | | O Orçamento Executivo gravado no SAP deveria ter todos os materiais necesssario para ser fazer a obra - Problemas: Premissas orçamentarias (exemplo: orça toda argamassa branca porque tem mesmo preço que a cinza mesmo tendo necessidade de execultar a cinza em alguns pontos) / Kits exclusivita não são orçados / Alteraração de itens por necessidade de suprimentos não são alterados no SAP (exemplo torneiras da Docol) |
D9:L0008 | | MRP | Cadastro de Produtos e Materiais | Unidades de medida | x | | A empresa já tém a cultura de comprar itens cadastrados no SAP com a respectiva unidade de medida, mas existe variação de unidade no descritivo do material (exemplo unidade é Lata (LT) mas no descritivo informa se é 18 ou 25 litros |
D9:L0009 | | MRP | Cadastro de Produtos e Materiais | Conversão de medida | | x | O SAP tem essa função mas os sistemas legados (MRV Obras, MRVPAG) não atendem a função |
D9:L0010 | | MRP | Cadastro de Produtos e Materiais | Lead time de fornecedores | x | | Temos em documentos de contrato SAP a informação do prazo de entrega de cada contrato e o incoterm (CIF/FOB), sendo o prazo de entrega no CIF já na obra e no FOB a liberação para coleta pela MRV |
D9:L0011 | | MRP | Cadastro de Produtos e Materiais | Lead time de produção | | x | Não temos sistemicamente mapeado o tempo de execução das atividades unitarias (assentamento de piso laminado, demao de pintura, reboco de parede por m²) , temos apenas a data de inicio e fim (no MS Project) das atividades previstas na EAP (SAP). |
D9:L0012 | | MRP | Cadastro de Fornecedores | Dados fiscais e comerciais | x | | Todos os fornecedores tem registro e governancia dentro do SAP |
D9:L0013 | | MRP | Gestão de Demandas - Integração com PCP | Previsão de produção | x | | Temos um forcast mas no curto prazo (3 meses) o desvio do realizado e planejado supera 40%. |
D9:L0014 | | MRP | Gestão de Demandas - Integração com PCP | Ordens de produção | x | | No obras360 temos o conceito de ordem de produção, sendo todas criadas manualmente |
D9:L0015 | | MRP | Gestão de Demandas - Integração com PCP | Ordem e sequenciamente de execução das atividades | | x | Temos as data de inicio, fim e dependencia das atividades previstas no MS Projetc no entanto em um nivel superior ao da execução, mais com uma visão de custos (exemplo: existe a atividade piso Apto com inicio e fim, mas não tem separado quando será o piso laminado e o piso ceramico) |
D9:L0016 | | MRP | Gestão de Demandas - Integração com PCP | Sincronização entre o planejamento de materiais e o cronograma de produção. | | x | Não temos um PCP centralizado, cada obra faz suas compras e planeja sua produção de forma independente |
D9:L0017 | | MRP | Parâmetros de Planejamento | Estoque mínimo/máximo | | x | Não temos nada registrado em sistema |
D9:L0018 | | MRP | Parâmetros de Planejamento | Lote econômico de compra/produção | | x | Existe um minimo de compra por contrato mas não por item |
D9:L0019 | | MRP | Geração e Controle de Ordens | Ordens de compra | x | | Todas as compras de obra ocorrem via ordens de compra registradas no SAP |
D9:L0020 | | MRP | Geração e Controle de Ordens | Ordens de transferência | | x | Existe uma transferencia via chamado mas ocorre apenas no financeiro pois temos baixa automatica de todos os materiais de obra ao final do mês |
D9:L0021 | | MRP | Monitoramento de Estoques | Disponibilidade de materiais em tempo real | | x | Com a baixa automatica no SAP ao final do mês não temos nenhuma gestão de estoque no SAP, mesmo as funções standard são comprometidas com a baixa automatica |
D9:L0022 | | MRP | Gestão de Restrições | Consideração de restrições de capacidade, recursos e gargalos produtivos. | | x | NADA. / Não temos a diponibilidade das restrições de produção dos fornecedores, visando o plano de atendimento e capacidade produtiva |
D9:L0023 | | MRP | Histórico de Consumo | Registro do consumo real versus planejado para análise de acuracidade. | | x | Temos hoje 73% dos itens comprados nas obras diferente do orçado |
D9:L0024 | | MRP | Relatórios e Alertas | Necessidades de compra | x | | O PAM (ZPS103) informa a data de necessidade de compra com base no previsto no processo do ECO |
D9:L0025 | | MRP | Relatórios e Alertas | Atrasos e rupturas | | x | Existe relatorios de monitoramento de pedidos (Base FUP), mas não cruza esse dado com planejamento de execução da obra e o estoque para prever ruptura, o item atrasado pode não ser o causado da ruptura e o item no prazo ser o causador |
D9:L0026 | | MRP | CD | Centralização de demandas de diversos centros | | x | Hoje a visibilidade da necessiade é por centro logistico |
D9:L0027 | | Gerenciamento de Estoque | Controle de Entradas e Saídas | Lançamento de movimentações (entrada, saída, transferência, ajuste) | | x | Existe entrada de estoque ocorre via SAP (MIGO) e todo final de mês os itens estocaveis são baixados automaticamente / Como os itens são baixados ao final do mês não existe fluxo de saida ou transferecia desses itens baixados, qualquer transferecia atualmente é financeira e nao fisica |
D9:L0028 | | Gerenciamento de Estoque | Controle de Entradas e Saídas | Controle de Devoluções | | x | Para fazer devolução a obra precisa abrir chamado para Accenture emitir a nota fiscal mas isso não altera o estoque da obra ou libera saldo no pedido |
D9:L0029 | | Gerenciamento de Estoque | Controle de Entradas e Saídas | Integração com notas fiscais | | x | Nada |
D9:L0030 | | Gerenciamento de Estoque | Rastreamento de Lotes e Validades | Controle por lote, série e validade (quando aplicável) | | x | Nada |
D9:L0031 | | Gerenciamento de Estoque | Inventário | Inventário rotativo e geral | | x | Nada |
D9:L0032 | | Gerenciamento de Estoque | Inventário | Ajustes de estoque | | x | Nada |
D9:L0033 | | Gerenciamento de Estoque | Inventário | Gestão de Sucata e Perdas | | x | Nada |
D9:L0034 | | Gerenciamento de Estoque | Auditoria | Registro detalhado de todas as operações para rastreabilidade e compliance | | x | Todos estoque SAP e baixado e movimentações gereciais no MRV Obras não são auditados |
D9:L0035 | | Gerenciamento de Estoque | Controle Fisico | Dados de peso, dimensões e embalagens dos materiais | | x | Nada |
D9:L0036 | | Gerenciamento de Estoque | Relatórios Gerenciais | Saldos de estoque | | x | Temos um relatorio gerencia de estoque no MRV Obras mas comletamente independete ao estoque do SAP |
D9:L0037 | | Gerenciamento de Estoque | Relatórios Gerenciais | Giro de estoque | | x | Nada |
D9:L0038 | | Gerenciamento de Estoque | Relatórios Gerenciais | Produtos obsoletos ou vencidos | | x | Nada |
D9:L0039 | | Gerenciamento de Estoque | Integração com MRP e Financeiro | Atualização automática de saldos | | x | Nada |
D9:L0040 | | Gerenciamento de Estoque | Integração com MRP e Financeiro | Integração com custos e contabilidade | | x | Nada |
D9:L0041 | | Entrada e Saída de Notas Fiscais | Recebimento de Notas Fiscais de Entrada | Recepção Automática de NF-e | x | | Existe um processo de coleta dos xmls pelo sistema auxilio Nfe que envia esses xmls para o email nfe-eletronica@mrv.com.br e fica salvo dentro do UCM mas sem manifestação do destinatario |
D9:L0042 | | Entrada e Saída de Notas Fiscais | Recebimento de Notas Fiscais de Entrada | Validação fiscal (SEFAZ, CFOP, CST, etc.) | | x | Só existe validação fiscal após o lançamento manual (ZMM180) |
D9:L0043 | | Entrada e Saída de Notas Fiscais | Recebimento de Notas Fiscais de Entrada | Controle de Documentos Pendentes | | x | Todo lançamento de nota é manual via protocolo GED (MRV Obras ou MRV Pag), existe uma automação para um pre-lançamento do GED em obras, mas é necessario um atividade manual da obra |
D9:L0044 | | Entrada e Saída de Notas Fiscais | Recebimento de Notas Fiscais de Entrada | Lançamento automático de estoque e financeiro | x | | Existe para notas de material lançadas na obra e com xml coletado no UCM um processo de MIGO e MIRO automatica (ZMM104) |
D9:L0045 | | Entrada e Saída de Notas Fiscais | Recebimento de Notas Fiscais de Entrada | Integração com Transportadoras | | x | Não coletamos e validamos xml de DACTE, o DACTE e tratado manualmente |
D9:L0046 | | Entrada e Saída de Notas Fiscais | Emissão de Notas Fiscais de Saída | Geração de NF-e conforme pedido de venda ou ordem de saída | | x | Geração de NF é manual no SAP pelo time da terceiro da Accenture - qualquer area da MRV que precisa de uma nota abre um chamado para Accenture fazer emissão. |
D9:L0047 | | Entrada e Saída de Notas Fiscais | Emissão de Notas Fiscais de Saída | Integração com estoque (baixa automática) | | x | Não existe nada parecido com isso no sistema |
D9:L0048 | | Entrada e Saída de Notas Fiscais | Emissão de Notas Fiscais de Saída | Validação fiscal e transmissão à SEFAZ | | x | Nada |
D9:L0049 | | Entrada e Saída de Notas Fiscais | Controle de Cancelamento e Carta de Correção | Processos para cancelamento de NF-e e envio de carta de correção eletrônica | | x | Nada |
D9:L0050 | | Entrada e Saída de Notas Fiscais | Relatórios Fiscais | Livro de entradas e saídas | | x | Nada |
D9:L0051 | | Entrada e Saída de Notas Fiscais | Relatórios Fiscais | Apuração de impostos (ICMS, IPI, PIS, COFINS, etc.) | | x | Nada |
D9:L0052 | | Entrada e Saída de Notas Fiscais | Integração com Contabilidade | Lançamentos automáticos para escrituração fiscal e contábil | x | | Existe escrituração no SAP de forma automatica, mas como a MRV é consumidor final as exisgencias fiscais são mais simples (pode alterar com reforma fiscal) |
D9:L0053 | ## Aba Sheet1 (hidden, C2:E113)
D9:L0054 | | | | S1 | 2025-10-12 00:00:00 | 1 |
D9:L0055 | | | | S1 | 2025-10-13 00:00:00 | 2 |
D9:L0056 | | | | S1 | 2025-10-14 00:00:00 | 3 |
D9:L0057 | | | | S1 | 2025-10-15 00:00:00 | 4 |
D9:L0058 | | | | S1 | 2025-10-16 00:00:00 | 5 |
D9:L0059 | | | | S1 | 2025-10-17 00:00:00 | 6 |
D9:L0060 | | | | S1 | 2025-10-18 00:00:00 | 7 |
D9:L0061 | | | | S2 | 2025-10-19 00:00:00 | 1 |
D9:L0062 | | | | S2 | 2025-10-20 00:00:00 | 2 |
D9:L0063 | | | | S2 | 2025-10-21 00:00:00 | 3 |
D9:L0064 | | | | S2 | 2025-10-22 00:00:00 | 4 |
D9:L0065 | | | | S2 | 2025-10-23 00:00:00 | 5 |
D9:L0066 | | | | S2 | 2025-10-24 00:00:00 | 6 |
D9:L0067 | | | | S2 | 2025-10-25 00:00:00 | 7 |
D9:L0068 | | | | S3 | 2025-10-26 00:00:00 | 1 |
D9:L0069 | | | | S3 | 2025-10-27 00:00:00 | 2 |
D9:L0070 | | | | S3 | 2025-10-28 00:00:00 | 3 |
D9:L0071 | | | | S3 | 2025-10-29 00:00:00 | 4 |
D9:L0072 | | | | S3 | 2025-10-30 00:00:00 | 5 |
D9:L0073 | | | | S3 | 2025-10-31 00:00:00 | 6 |
D9:L0074 | | | | S3 | 2025-11-01 00:00:00 | 7 |
D9:L0075 | | | | S4 | 2025-11-02 00:00:00 | 1 |
D9:L0076 | | | | S4 | 2025-11-03 00:00:00 | 2 |
D9:L0077 | | | | S4 | 2025-11-04 00:00:00 | 3 |
D9:L0078 | | | | S4 | 2025-11-05 00:00:00 | 4 |
D9:L0079 | | | | S4 | 2025-11-06 00:00:00 | 5 |
D9:L0080 | | | | S4 | 2025-11-07 00:00:00 | 6 |
D9:L0081 | | | | S4 | 2025-11-08 00:00:00 | 7 |
D9:L0082 | | | | S5 | 2025-11-09 00:00:00 | 1 |
D9:L0083 | | | | S5 | 2025-11-10 00:00:00 | 2 |
D9:L0084 | | | | S5 | 2025-11-11 00:00:00 | 3 |
D9:L0085 | | | | S5 | 2025-11-12 00:00:00 | 4 |
D9:L0086 | | | | S5 | 2025-11-13 00:00:00 | 5 |
D9:L0087 | | | | S5 | 2025-11-14 00:00:00 | 6 |
D9:L0088 | | | | S5 | 2025-11-15 00:00:00 | 7 |
D9:L0089 | | | | S6 | 2025-11-16 00:00:00 | 1 |
D9:L0090 | | | | S6 | 2025-11-17 00:00:00 | 2 |
D9:L0091 | | | | S6 | 2025-11-18 00:00:00 | 3 |
D9:L0092 | | | | S6 | 2025-11-19 00:00:00 | 4 |
D9:L0093 | | | | S6 | 2025-11-20 00:00:00 | 5 |
D9:L0094 | | | | S6 | 2025-11-21 00:00:00 | 6 |
D9:L0095 | | | | S6 | 2025-11-22 00:00:00 | 7 |
D9:L0096 | | | | S7 | 2025-11-23 00:00:00 | 1 |
D9:L0097 | | | | S7 | 2025-11-24 00:00:00 | 2 |
D9:L0098 | | | | S7 | 2025-11-25 00:00:00 | 3 |
D9:L0099 | | | | S7 | 2025-11-26 00:00:00 | 4 |
D9:L0100 | | | | S7 | 2025-11-27 00:00:00 | 5 |
D9:L0101 | | | | S7 | 2025-11-28 00:00:00 | 6 |
D9:L0102 | | | | S7 | 2025-11-29 00:00:00 | 7 |
D9:L0103 | | | | S8 | 2025-11-30 00:00:00 | 1 |
D9:L0104 | | | | S8 | 2025-12-01 00:00:00 | 2 |
D9:L0105 | | | | S8 | 2025-12-02 00:00:00 | 3 |
D9:L0106 | | | | S8 | 2025-12-03 00:00:00 | 4 |
D9:L0107 | | | | S8 | 2025-12-04 00:00:00 | 5 |
D9:L0108 | | | | S8 | 2025-12-05 00:00:00 | 6 |
D9:L0109 | | | | S8 | 2025-12-06 00:00:00 | 7 |
D9:L0110 | | | | S9 | 2025-12-07 00:00:00 | 1 |
D9:L0111 | | | | S9 | 2025-12-08 00:00:00 | 2 |
D9:L0112 | | | | S9 | 2025-12-09 00:00:00 | 3 |
D9:L0113 | | | | S9 | 2025-12-10 00:00:00 | 4 |
D9:L0114 | | | | S9 | 2025-12-11 00:00:00 | 5 |
D9:L0115 | | | | S9 | 2025-12-12 00:00:00 | 6 |
D9:L0116 | | | | S9 | 2025-12-13 00:00:00 | 7 |
D9:L0117 | | | | S10 | 2025-12-14 00:00:00 | 1 |
D9:L0118 | | | | S10 | 2025-12-15 00:00:00 | 2 |
D9:L0119 | | | | S10 | 2025-12-16 00:00:00 | 3 |
D9:L0120 | | | | S10 | 2025-12-17 00:00:00 | 4 |
D9:L0121 | | | | S10 | 2025-12-18 00:00:00 | 5 |
D9:L0122 | | | | S10 | 2025-12-19 00:00:00 | 6 |
D9:L0123 | | | | S10 | 2025-12-20 00:00:00 | 7 |
D9:L0124 | | | | S11 | 2025-12-21 00:00:00 | 1 |
D9:L0125 | | | | S11 | 2025-12-22 00:00:00 | 2 |
D9:L0126 | | | | S11 | 2025-12-23 00:00:00 | 3 |
D9:L0127 | | | | S11 | 2025-12-24 00:00:00 | 4 |
D9:L0128 | | | | S11 | 2025-12-25 00:00:00 | 5 |
D9:L0129 | | | | S11 | 2025-12-26 00:00:00 | 6 |
D9:L0130 | | | | S11 | 2025-12-27 00:00:00 | 7 |
D9:L0131 | | | | S12 | 2025-12-28 00:00:00 | 1 |
D9:L0132 | | | | S12 | 2025-12-29 00:00:00 | 2 |
D9:L0133 | | | | S12 | 2025-12-30 00:00:00 | 3 |
D9:L0134 | | | | S12 | 2025-12-31 00:00:00 | 4 |
D9:L0135 | | | | S12 | 2026-01-01 00:00:00 | 5 |
D9:L0136 | | | | S12 | 2026-01-02 00:00:00 | 6 |
D9:L0137 | | | | S12 | 2026-01-03 00:00:00 | 7 |
D9:L0138 | | | | S13 | 2026-01-04 00:00:00 | 1 |
D9:L0139 | | | | S13 | 2026-01-05 00:00:00 | 2 |
D9:L0140 | | | | S13 | 2026-01-06 00:00:00 | 3 |
D9:L0141 | | | | S13 | 2026-01-07 00:00:00 | 4 |
D9:L0142 | | | | S13 | 2026-01-08 00:00:00 | 5 |
D9:L0143 | | | | S13 | 2026-01-09 00:00:00 | 6 |
D9:L0144 | | | | S13 | 2026-01-10 00:00:00 | 7 |
D9:L0145 | | | | S14 | 2026-01-11 00:00:00 | 1 |
D9:L0146 | | | | S14 | 2026-01-12 00:00:00 | 2 |
D9:L0147 | | | | S14 | 2026-01-13 00:00:00 | 3 |
D9:L0148 | | | | S14 | 2026-01-14 00:00:00 | 4 |
D9:L0149 | | | | S14 | 2026-01-15 00:00:00 | 5 |
D9:L0150 | | | | S14 | 2026-01-16 00:00:00 | 6 |
D9:L0151 | | | | S14 | 2026-01-17 00:00:00 | 7 |
D9:L0152 | | | | S15 | 2026-01-18 00:00:00 | 1 |
D9:L0153 | | | | S15 | 2026-01-19 00:00:00 | 2 |
D9:L0154 | | | | S15 | 2026-01-20 00:00:00 | 3 |
D9:L0155 | | | | S15 | 2026-01-21 00:00:00 | 4 |
D9:L0156 | | | | S15 | 2026-01-22 00:00:00 | 5 |
D9:L0157 | | | | S15 | 2026-01-23 00:00:00 | 6 |
D9:L0158 | | | | S15 | 2026-01-24 00:00:00 | 7 |
D9:L0159 | | | | S16 | 2026-01-25 00:00:00 | 1 |
D9:L0160 | | | | S16 | 2026-01-26 00:00:00 | 2 |
D9:L0161 | | | | S16 | 2026-01-27 00:00:00 | 3 |
D9:L0162 | | | | S16 | 2026-01-28 00:00:00 | 4 |
D9:L0163 | | | | S16 | 2026-01-29 00:00:00 | 5 |
D9:L0164 | | | | S16 | 2026-01-30 00:00:00 | 6 |
D9:L0165 | | | | S16 | 2026-01-31 00:00:00 | 7 |
D9:L0166 | ## Aba Proximos passos (hidden, A2:I35)
D9:L0167 | | | | | | Próximos passos | | | | |
D9:L0168 | | | # | Data de Inclusão | Drivers | Descrição | Status | Prioridade | Comentários | |
D9:L0169 | | | 1 | 2025-11-17 00:00:00 | Logística | Avaliações da estrutura de distribuição, incluindo opções de verticalização ou terceirização e modal de transporte | | | | |
D9:L0170 | | | 2 | | | | | | | |
D9:L0171 | | | 3 | | | | | | | |
D9:L0172 | | | 4 | | | | | | | |
D9:L0173 | | | 5 | | | | | | | |
D9:L0174 | | | 6 | | | | | | | |
D9:L0175 | | | 7 | | | | | | | |
D9:L0176 | | | 8 | | | | | | | |
D9:L0177 | | | 9 | | | | | | | |
D9:L0178 | | | 10 | | | | | | | |
D9:L0179 | | | 11 | | | | | | | |
D9:L0180 | | | 12 | | | | | | | |
D9:L0181 | | | 13 | | | | | | | |
D9:L0182 | | | 14 | | | | | | | |
D9:L0183 | | | 15 | | | | | | | |
D9:L0184 | | | 16 | | | | | | | |
D9:L0185 | | | 17 | | | | | | | |
D9:L0186 | | | 18 | | | | | | | |
D9:L0187 | | | 19 | | | | | | | |
D9:L0188 | | | 20 | | | | | | | |
D9:L0189 | | | 21 | | | | | | | |
D9:L0190 | | | 22 | | | | | | | |
D9:L0191 | | | 23 | | | | | | | |
D9:L0192 | | | 24 | | | | | | | |
D9:L0193 | | | 25 | | | | | | | |
D9:L0194 | | | 26 | | | | | | | |
D9:L0195 | | | 27 | | | | | | | |
D9:L0196 | | | 28 | | | | | | | |
D9:L0197 | | | 29 | | | | | | | |
D9:L0198 | ## Aba Riscos e Oportunidades (hidden, A2:I35)
D9:L0199 | | | | | | Riscos e Oportunidades | | | | |
D9:L0200 | | | # | Data de Inclusão | Drivers | Descrição | Status | Prioridade | Comentários | |
D9:L0201 | | | 1 | 2025-11-18 00:00:00 | Risco | Falha produtiva de materiais que são percebidos somente durante aplicação em obra. Ex: cerâmicas manchadas após aplicação devido a falha de na produção | | | | |
D9:L0202 | | | 2 | | | | | | | |
D9:L0203 | | | 3 | | | | | | | |
D9:L0204 | | | 4 | | | | | | | |
D9:L0205 | | | 5 | | | | | | | |
D9:L0206 | | | 6 | | | | | | | |
D9:L0207 | | | 7 | | | | | | | |
D9:L0208 | | | 8 | | | | | | | |
D9:L0209 | | | 9 | | | | | | | |
D9:L0210 | | | 10 | | | | | | | |
D9:L0211 | | | 11 | | | | | | | |
D9:L0212 | | | 12 | | | | | | | |
D9:L0213 | | | 13 | | | | | | | |
D9:L0214 | | | 14 | | | | | | | |
D9:L0215 | | | 15 | | | | | | | |
D9:L0216 | | | 16 | | | | | | | |
D9:L0217 | | | 17 | | | | | | | |
D9:L0218 | | | 18 | | | | | | | |
D9:L0219 | | | 19 | | | | | | | |
D9:L0220 | | | 20 | | | | | | | |
D9:L0221 | | | 21 | | | | | | | |
D9:L0222 | | | 22 | | | | | | | |
D9:L0223 | | | 23 | | | | | | | |
D9:L0224 | | | 24 | | | | | | | |
D9:L0225 | | | 25 | | | | | | | |
D9:L0226 | | | 26 | | | | | | | |
D9:L0227 | | | 27 | | | | | | | |
D9:L0228 | | | 28 | | | | | | | |
D9:L0229 | | | 29 | | | | | | | |
D9:L0230 | ## Aba Solicitações (hidden, B2:AB72)
D9:L0231 | | | Geral | | | | | | | | | | | | | | | | | | | | | | | 3 | 3 | | |
D9:L0232 | | | | | | | | | | | | | | | | | | | | | | | | | | 2 | 2 | | |
D9:L0233 | | | Forecast | Quantidade de UH por Estado e por ano até 2033 | | | | | | | | | | | | | | | | | | | | | | 1 | 1 | | |
D9:L0234 | | | Logística | Custo logístico Porto a Porto China - MG/ES/PE/SP/SC | | | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0235 | | | Solicitações do modelo | | | | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0236 | | | | Suprimentos | | | | | Logística | | | | | | | | | | | | Tributário | | | | | | | | |
D9:L0237 | | | Categoria | Quantidade por UH - Forecast | Spend por UH - Forecast | Matriz de Priorização Preenchida | Preço de LOF das compras nacionais | Preço dos insumos importados | Quantidade Forecast | Unidade de medida comercial | Unidade de medida logística | De/Para unidade de medida | Origem | Destino - Forecast | Capacidade de transporte Truck | Capacidade de transporte Carreta | Capacidade de transporte Rodotrem | Custo unitário logístico Truck | Custo unitário logístico Carreta | Custo unitário logístico Rodotrem | Base de impostos - IPI | Base de impostos - ICMS | PIS/COFINS | | | | | | |
D9:L0238 | | | AÇO - TELA | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 1 | | | | | | |
D9:L0239 | | | AÇO VERG. | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0240 | | | FORMA AL. | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0241 | | | ARAME | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0242 | | | ARDÓSIA | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | | | | | | |
D9:L0243 | | | ARGAMASSA | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0244 | | | CABO AL. | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0245 | | | CERÂMICA | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | | | | | | |
D9:L0246 | | | CIMENTO | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0247 | | | CX. D'ÁGUA | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0248 | | | CX. PASSAGEM | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0249 | | | DESMOLDANTE | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0250 | | | DISJUNTORES | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0251 | | | DRYWALL (Gesso ensacado) | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0252 | | | DRYWALL (Placas de Gesso) | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0253 | | | DRYWALL (Perfis) | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0254 | | | ELETRODUTO | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0255 | | | ELEVADOR | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0256 | | | EPI / EPC | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0257 | | | ESPAÇADOR | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0258 | | | ESQUADRIAS AL. PVC | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | | | | | | |
D9:L0259 | | | FECHADURAS | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0260 | | | FERRAMENTAS | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0261 | | | FIOS E CABOS | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0262 | | | GRANITOS | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0263 | | | IMPERMEABILIZAÇÃO | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0264 | | | INFRA - PVC | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0265 | | | INST. GÁS | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0266 | | | INST. HIDR. FERR. | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0267 | | | INST. PEAD | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0268 | | | LOUÇAS | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0269 | | | MADEIRA (Pontalete) | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0270 | | | MADEIRA (Chapa) | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0271 | | | MÁRMORE SINT. | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0272 | | | METAIS | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0273 | | | PISO LAMINADO | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | | | | | | |
D9:L0274 | | | PORCELANATO | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | | | | | | |
D9:L0275 | | | PREDIAL - PVC | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0276 | | | PREDIAL- PEX | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0277 | | | PT. CORTA FOGO | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0278 | | | QD. MEDIDOR | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0279 | | | REGULAR. PAREDE | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0280 | | | TELHA FIBROCIMENTO | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0281 | | | TEXTURA | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | | | | | | |
D9:L0282 | | | TINTAS | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
D9:L0283 | | | ADTV. US. CONC. | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0284 | | | ART. CONC. | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0285 | | | BLOCO CONC. | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0286 | | | EPS | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0287 | | | INST. CONCRETO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0288 | | | LAZER | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0289 | | | MOBILIÁRIO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0290 | | | PAVIMENTAÇÃO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0291 | | | PISO CONCRETO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0292 | | | PÓRTICO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0293 | | | POSTE | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0294 | | | REDE ELÉTRICA | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0295 | | | SERRALHERIA | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0296 | | | TAMPA CONCRETO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0297 | | | TELHADO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0298 | | | TUBO CONC. | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
D9:L0299 | | | VIDRO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
