# Levantamento 2025.12.29

> **Origem:** `originais/documentos/levantamento.xlsx` · **Tipo:** Documento convertido · **Método:** openpyxl (valores) · **Validação:** Pendente

**Limites desta conversão:** Formatação condicional, comentários e fórmulas não convertidos. Abas auxiliares de calendário omitidas (aux, Auxiliar).

---

## Aba Planilha1 (visible, A1:F47)

| Assunto Macro | Assunto Micro | Atividade | Já tem | Não tem | Observação |
| MRP | Cadastro de Produtos e Materiais | Estrutura de produtos (BOM – Bill of Materials) | x | | O Orçamento Executivo gravado no SAP deveria ter todos os materiais necesssario para ser fazer a obra - Problemas: Premissas orçamentarias (exemplo: orça toda argamassa branca porque tem mesmo preço que a cinza mesmo tendo necessidade de execultar a cinza em alguns pontos) / Kits exclusivita não são orçados / Alteraração de itens por necessidade de suprimentos não são alterados no SAP (exemplo torneiras da Docol) |
| MRP | Cadastro de Produtos e Materiais | Unidades de medida | x | | A empresa já tém a cultura de comprar itens cadastrados no SAP com a respectiva unidade de medida, mas existe variação de unidade no descritivo do material (exemplo unidade é Lata (LT) mas no descritivo informa se é 18 ou 25 litros |
| MRP | Cadastro de Produtos e Materiais | Conversão de medida | | x | O SAP tem essa função mas os sistemas legados (MRV Obras, MRVPAG) não atendem a função |
| MRP | Cadastro de Produtos e Materiais | Lead time de fornecedores | x | | Temos em documentos de contrato SAP a informação do prazo de entrega de cada contrato e o incoterm (CIF/FOB), sendo o prazo de entrega no CIF já na obra e no FOB a liberação para coleta pela MRV |
| MRP | Cadastro de Produtos e Materiais | Lead time de produção | | x | Não temos sistemicamente mapeado o tempo de execução das atividades unitarias (assentamento de piso laminado, demao de pintura, reboco de parede por m²) , temos apenas a data de inicio e fim (no MS Project) das atividades previstas na EAP (SAP). |
| MRP | Cadastro de Fornecedores | Dados fiscais e comerciais | x | | Todos os fornecedores tem registro e governancia dentro do SAP |
| MRP | Gestão de Demandas - Integração com PCP | Previsão de produção | x | | Temos um forcast mas no curto prazo (3 meses) o desvio do realizado e planejado supera 40%. |
| MRP | Gestão de Demandas - Integração com PCP | Ordens de produção | x | | No obras360 temos o conceito de ordem de produção, sendo todas criadas manualmente |
| MRP | Gestão de Demandas - Integração com PCP | Ordem e sequenciamente de execução das atividades | | x | Temos as data de inicio, fim e dependencia das atividades previstas no MS Projetc no entanto em um nivel superior ao da execução, mais com uma visão de custos (exemplo: existe a atividade piso Apto com inicio e fim, mas não tem separado quando será o piso laminado e o piso ceramico) |
| MRP | Gestão de Demandas - Integração com PCP | Sincronização entre o planejamento de materiais e o cronograma de produção. | | x | Não temos um PCP centralizado, cada obra faz suas compras e planeja sua produção de forma independente |
| MRP | Parâmetros de Planejamento | Estoque mínimo/máximo | | x | Não temos nada registrado em sistema |
| MRP | Parâmetros de Planejamento | Lote econômico de compra/produção | | x | Existe um minimo de compra por contrato mas não por item |
| MRP | Geração e Controle de Ordens | Ordens de compra | x | | Todas as compras de obra ocorrem via ordens de compra registradas no SAP |
| MRP | Geração e Controle de Ordens | Ordens de transferência | | x | Existe uma transferencia via chamado mas ocorre apenas no financeiro pois temos baixa automatica de todos os materiais de obra ao final do mês |
| MRP | Monitoramento de Estoques | Disponibilidade de materiais em tempo real | | x | Com a baixa automatica no SAP ao final do mês não temos nenhuma gestão de estoque no SAP, mesmo as funções standard são comprometidas com a baixa automatica |
| MRP | Gestão de Restrições | Consideração de restrições de capacidade, recursos e gargalos produtivos. | | x | NADA. / Não temos a diponibilidade das restrições de produção dos fornecedores, visando o plano de atendimento e capacidade produtiva |
| MRP | Histórico de Consumo | Registro do consumo real versus planejado para análise de acuracidade. | | x | Temos hoje 73% dos itens comprados nas obras diferente do orçado |
| MRP | Relatórios e Alertas | Necessidades de compra | x | | O PAM (ZPS103) informa a data de necessidade de compra com base no previsto no processo do ECO |
| MRP | Relatórios e Alertas | Atrasos e rupturas | | x | Existe relatorios de monitoramento de pedidos (Base FUP), mas não cruza esse dado com planejamento de execução da obra e o estoque para prever ruptura, o item atrasado pode não ser o causado da ruptura e o item no prazo ser o causador |
| MRP | CD | Centralização de demandas de diversos centros | | x | Hoje a visibilidade da necessiade é por centro logistico |
| Gerenciamento de Estoque | Controle de Entradas e Saídas | Lançamento de movimentações (entrada, saída, transferência, ajuste) | | x | Existe entrada de estoque ocorre via SAP (MIGO) e todo final de mês os itens estocaveis são baixados automaticamente / Como os itens são baixados ao final do mês não existe fluxo de saida ou transferecia desses itens baixados, qualquer transferecia atualmente é financeira e nao fisica |
| Gerenciamento de Estoque | Controle de Entradas e Saídas | Controle de Devoluções | | x | Para fazer devolução a obra precisa abrir chamado para Accenture emitir a nota fiscal mas isso não altera o estoque da obra ou libera saldo no pedido |
| Gerenciamento de Estoque | Controle de Entradas e Saídas | Integração com notas fiscais | | x | Nada |
| Gerenciamento de Estoque | Rastreamento de Lotes e Validades | Controle por lote, série e validade (quando aplicável) | | x | Nada |
| Gerenciamento de Estoque | Inventário | Inventário rotativo e geral | | x | Nada |
| Gerenciamento de Estoque | Inventário | Ajustes de estoque | | x | Nada |
| Gerenciamento de Estoque | Inventário | Gestão de Sucata e Perdas | | x | Nada |
| Gerenciamento de Estoque | Auditoria | Registro detalhado de todas as operações para rastreabilidade e compliance | | x | Todos estoque SAP e baixado e movimentações gereciais no MRV Obras não são auditados |
| Gerenciamento de Estoque | Controle Fisico | Dados de peso, dimensões e embalagens dos materiais | | x | Nada |
| Gerenciamento de Estoque | Relatórios Gerenciais | Saldos de estoque | | x | Temos um relatorio gerencia de estoque no MRV Obras mas comletamente independete ao estoque do SAP |
| Gerenciamento de Estoque | Relatórios Gerenciais | Giro de estoque | | x | Nada |
| Gerenciamento de Estoque | Relatórios Gerenciais | Produtos obsoletos ou vencidos | | x | Nada |
| Gerenciamento de Estoque | Integração com MRP e Financeiro | Atualização automática de saldos | | x | Nada |
| Gerenciamento de Estoque | Integração com MRP e Financeiro | Integração com custos e contabilidade | | x | Nada |
| Entrada e Saída de Notas Fiscais | Recebimento de Notas Fiscais de Entrada | Recepção Automática de NF-e | x | | Existe um processo de coleta dos xmls pelo sistema auxilio Nfe que envia esses xmls para o email nfe-eletronica@mrv.com.br e fica salvo dentro do UCM mas sem manifestação do destinatario |
| Entrada e Saída de Notas Fiscais | Recebimento de Notas Fiscais de Entrada | Validação fiscal (SEFAZ, CFOP, CST, etc.) | | x | Só existe validação fiscal após o lançamento manual (ZMM180) |
| Entrada e Saída de Notas Fiscais | Recebimento de Notas Fiscais de Entrada | Controle de Documentos Pendentes | | x | Todo lançamento de nota é manual via protocolo GED (MRV Obras ou MRV Pag), existe uma automação para um pre-lançamento do GED em obras, mas é necessario um atividade manual da obra |
| Entrada e Saída de Notas Fiscais | Recebimento de Notas Fiscais de Entrada | Lançamento automático de estoque e financeiro | x | | Existe para notas de material lançadas na obra e com xml coletado no UCM um processo de MIGO e MIRO automatica (ZMM104) |
| Entrada e Saída de Notas Fiscais | Recebimento de Notas Fiscais de Entrada | Integração com Transportadoras | | x | Não coletamos e validamos xml de DACTE, o DACTE e tratado manualmente |
| Entrada e Saída de Notas Fiscais | Emissão de Notas Fiscais de Saída | Geração de NF-e conforme pedido de venda ou ordem de saída | | x | Geração de NF é manual no SAP pelo time da terceiro da Accenture - qualquer area da MRV que precisa de uma nota abre um chamado para Accenture fazer emissão. |
| Entrada e Saída de Notas Fiscais | Emissão de Notas Fiscais de Saída | Integração com estoque (baixa automática) | | x | Não existe nada parecido com isso no sistema |
| Entrada e Saída de Notas Fiscais | Emissão de Notas Fiscais de Saída | Validação fiscal e transmissão à SEFAZ | | x | Nada |
| Entrada e Saída de Notas Fiscais | Controle de Cancelamento e Carta de Correção | Processos para cancelamento de NF-e e envio de carta de correção eletrônica | | x | Nada |
| Entrada e Saída de Notas Fiscais | Relatórios Fiscais | Livro de entradas e saídas | | x | Nada |
| Entrada e Saída de Notas Fiscais | Relatórios Fiscais | Apuração de impostos (ICMS, IPI, PIS, COFINS, etc.) | | x | Nada |
| Entrada e Saída de Notas Fiscais | Integração com Contabilidade | Lançamentos automáticos para escrituração fiscal e contábil | x | | Existe escrituração no SAP de forma automatica, mas como a MRV é consumidor final as exisgencias fiscais são mais simples (pode alterar com reforma fiscal) |

## Aba Sheet1 (hidden, C2:E113)

| | | S1 | 2025-10-12 00:00:00 | 1 |
| | | S1 | 2025-10-13 00:00:00 | 2 |
| | | S1 | 2025-10-14 00:00:00 | 3 |
| | | S1 | 2025-10-15 00:00:00 | 4 |
| | | S1 | 2025-10-16 00:00:00 | 5 |
| | | S1 | 2025-10-17 00:00:00 | 6 |
| | | S1 | 2025-10-18 00:00:00 | 7 |
| | | S2 | 2025-10-19 00:00:00 | 1 |
| | | S2 | 2025-10-20 00:00:00 | 2 |
| | | S2 | 2025-10-21 00:00:00 | 3 |
| | | S2 | 2025-10-22 00:00:00 | 4 |
| | | S2 | 2025-10-23 00:00:00 | 5 |
| | | S2 | 2025-10-24 00:00:00 | 6 |
| | | S2 | 2025-10-25 00:00:00 | 7 |
| | | S3 | 2025-10-26 00:00:00 | 1 |
| | | S3 | 2025-10-27 00:00:00 | 2 |
| | | S3 | 2025-10-28 00:00:00 | 3 |
| | | S3 | 2025-10-29 00:00:00 | 4 |
| | | S3 | 2025-10-30 00:00:00 | 5 |
| | | S3 | 2025-10-31 00:00:00 | 6 |
| | | S3 | 2025-11-01 00:00:00 | 7 |
| | | S4 | 2025-11-02 00:00:00 | 1 |
| | | S4 | 2025-11-03 00:00:00 | 2 |
| | | S4 | 2025-11-04 00:00:00 | 3 |
| | | S4 | 2025-11-05 00:00:00 | 4 |
| | | S4 | 2025-11-06 00:00:00 | 5 |
| | | S4 | 2025-11-07 00:00:00 | 6 |
| | | S4 | 2025-11-08 00:00:00 | 7 |
| | | S5 | 2025-11-09 00:00:00 | 1 |
| | | S5 | 2025-11-10 00:00:00 | 2 |
| | | S5 | 2025-11-11 00:00:00 | 3 |
| | | S5 | 2025-11-12 00:00:00 | 4 |
| | | S5 | 2025-11-13 00:00:00 | 5 |
| | | S5 | 2025-11-14 00:00:00 | 6 |
| | | S5 | 2025-11-15 00:00:00 | 7 |
| | | S6 | 2025-11-16 00:00:00 | 1 |
| | | S6 | 2025-11-17 00:00:00 | 2 |
| | | S6 | 2025-11-18 00:00:00 | 3 |
| | | S6 | 2025-11-19 00:00:00 | 4 |
| | | S6 | 2025-11-20 00:00:00 | 5 |
| | | S6 | 2025-11-21 00:00:00 | 6 |
| | | S6 | 2025-11-22 00:00:00 | 7 |
| | | S7 | 2025-11-23 00:00:00 | 1 |
| | | S7 | 2025-11-24 00:00:00 | 2 |
| | | S7 | 2025-11-25 00:00:00 | 3 |
| | | S7 | 2025-11-26 00:00:00 | 4 |
| | | S7 | 2025-11-27 00:00:00 | 5 |
| | | S7 | 2025-11-28 00:00:00 | 6 |
| | | S7 | 2025-11-29 00:00:00 | 7 |
| | | S8 | 2025-11-30 00:00:00 | 1 |
| | | S8 | 2025-12-01 00:00:00 | 2 |
| | | S8 | 2025-12-02 00:00:00 | 3 |
| | | S8 | 2025-12-03 00:00:00 | 4 |
| | | S8 | 2025-12-04 00:00:00 | 5 |
| | | S8 | 2025-12-05 00:00:00 | 6 |
| | | S8 | 2025-12-06 00:00:00 | 7 |
| | | S9 | 2025-12-07 00:00:00 | 1 |
| | | S9 | 2025-12-08 00:00:00 | 2 |
| | | S9 | 2025-12-09 00:00:00 | 3 |
| | | S9 | 2025-12-10 00:00:00 | 4 |
| | | S9 | 2025-12-11 00:00:00 | 5 |
| | | S9 | 2025-12-12 00:00:00 | 6 |
| | | S9 | 2025-12-13 00:00:00 | 7 |
| | | S10 | 2025-12-14 00:00:00 | 1 |
| | | S10 | 2025-12-15 00:00:00 | 2 |
| | | S10 | 2025-12-16 00:00:00 | 3 |
| | | S10 | 2025-12-17 00:00:00 | 4 |
| | | S10 | 2025-12-18 00:00:00 | 5 |
| | | S10 | 2025-12-19 00:00:00 | 6 |
| | | S10 | 2025-12-20 00:00:00 | 7 |
| | | S11 | 2025-12-21 00:00:00 | 1 |
| | | S11 | 2025-12-22 00:00:00 | 2 |
| | | S11 | 2025-12-23 00:00:00 | 3 |
| | | S11 | 2025-12-24 00:00:00 | 4 |
| | | S11 | 2025-12-25 00:00:00 | 5 |
| | | S11 | 2025-12-26 00:00:00 | 6 |
| | | S11 | 2025-12-27 00:00:00 | 7 |
| | | S12 | 2025-12-28 00:00:00 | 1 |
| | | S12 | 2025-12-29 00:00:00 | 2 |
| | | S12 | 2025-12-30 00:00:00 | 3 |
| | | S12 | 2025-12-31 00:00:00 | 4 |
| | | S12 | 2026-01-01 00:00:00 | 5 |
| | | S12 | 2026-01-02 00:00:00 | 6 |
| | | S12 | 2026-01-03 00:00:00 | 7 |
| | | S13 | 2026-01-04 00:00:00 | 1 |
| | | S13 | 2026-01-05 00:00:00 | 2 |
| | | S13 | 2026-01-06 00:00:00 | 3 |
| | | S13 | 2026-01-07 00:00:00 | 4 |
| | | S13 | 2026-01-08 00:00:00 | 5 |
| | | S13 | 2026-01-09 00:00:00 | 6 |
| | | S13 | 2026-01-10 00:00:00 | 7 |
| | | S14 | 2026-01-11 00:00:00 | 1 |
| | | S14 | 2026-01-12 00:00:00 | 2 |
| | | S14 | 2026-01-13 00:00:00 | 3 |
| | | S14 | 2026-01-14 00:00:00 | 4 |
| | | S14 | 2026-01-15 00:00:00 | 5 |
| | | S14 | 2026-01-16 00:00:00 | 6 |
| | | S14 | 2026-01-17 00:00:00 | 7 |
| | | S15 | 2026-01-18 00:00:00 | 1 |
| | | S15 | 2026-01-19 00:00:00 | 2 |
| | | S15 | 2026-01-20 00:00:00 | 3 |
| | | S15 | 2026-01-21 00:00:00 | 4 |
| | | S15 | 2026-01-22 00:00:00 | 5 |
| | | S15 | 2026-01-23 00:00:00 | 6 |
| | | S15 | 2026-01-24 00:00:00 | 7 |
| | | S16 | 2026-01-25 00:00:00 | 1 |
| | | S16 | 2026-01-26 00:00:00 | 2 |
| | | S16 | 2026-01-27 00:00:00 | 3 |
| | | S16 | 2026-01-28 00:00:00 | 4 |
| | | S16 | 2026-01-29 00:00:00 | 5 |
| | | S16 | 2026-01-30 00:00:00 | 6 |
| | | S16 | 2026-01-31 00:00:00 | 7 |

## Aba Proximos passos (hidden, A2:I35)

| | | | | Próximos passos | | | | |
| | # | Data de Inclusão | Drivers | Descrição | Status | Prioridade | Comentários | |
| | 1 | 2025-11-17 00:00:00 | Logística | Avaliações da estrutura de distribuição, incluindo opções de verticalização ou terceirização e modal de transporte | | | | |
| | 2 | | | | | | | |
| | 3 | | | | | | | |
| | 4 | | | | | | | |
| | 5 | | | | | | | |
| | 6 | | | | | | | |
| | 7 | | | | | | | |
| | 8 | | | | | | | |
| | 9 | | | | | | | |
| | 10 | | | | | | | |
| | 11 | | | | | | | |
| | 12 | | | | | | | |
| | 13 | | | | | | | |
| | 14 | | | | | | | |
| | 15 | | | | | | | |
| | 16 | | | | | | | |
| | 17 | | | | | | | |
| | 18 | | | | | | | |
| | 19 | | | | | | | |
| | 20 | | | | | | | |
| | 21 | | | | | | | |
| | 22 | | | | | | | |
| | 23 | | | | | | | |
| | 24 | | | | | | | |
| | 25 | | | | | | | |
| | 26 | | | | | | | |
| | 27 | | | | | | | |
| | 28 | | | | | | | |
| | 29 | | | | | | | |

## Aba Riscos e Oportunidades (hidden, A2:I35)

| | | | | Riscos e Oportunidades | | | | |
| | # | Data de Inclusão | Drivers | Descrição | Status | Prioridade | Comentários | |
| | 1 | 2025-11-18 00:00:00 | Risco | Falha produtiva de materiais que são percebidos somente durante aplicação em obra. Ex: cerâmicas manchadas após aplicação devido a falha de na produção | | | | |
| | 2 | | | | | | | |
| | 3 | | | | | | | |
| | 4 | | | | | | | |
| | 5 | | | | | | | |
| | 6 | | | | | | | |
| | 7 | | | | | | | |
| | 8 | | | | | | | |
| | 9 | | | | | | | |
| | 10 | | | | | | | |
| | 11 | | | | | | | |
| | 12 | | | | | | | |
| | 13 | | | | | | | |
| | 14 | | | | | | | |
| | 15 | | | | | | | |
| | 16 | | | | | | | |
| | 17 | | | | | | | |
| | 18 | | | | | | | |
| | 19 | | | | | | | |
| | 20 | | | | | | | |
| | 21 | | | | | | | |
| | 22 | | | | | | | |
| | 23 | | | | | | | |
| | 24 | | | | | | | |
| | 25 | | | | | | | |
| | 26 | | | | | | | |
| | 27 | | | | | | | |
| | 28 | | | | | | | |
| | 29 | | | | | | | |

## Aba Solicitações (hidden, B2:AB72)

| | Geral | | | | | | | | | | | | | | | | | | | | | | | 3 | 3 | | |
| | | | | | | | | | | | | | | | | | | | | | | | | 2 | 2 | | |
| | Forecast | Quantidade de UH por Estado e por ano até 2033 | | | | | | | | | | | | | | | | | | | | | | 1 | 1 | | |
| | Logística | Custo logístico Porto a Porto China - MG/ES/PE/SP/SC | | | | | | | | | | | | | | | | | | | | | | | | | |
| | Solicitações do modelo | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | Suprimentos | | | | | Logística | | | | | | | | | | | | Tributário | | | | | | | | |
| | Categoria | Quantidade por UH - Forecast | Spend por UH - Forecast | Matriz de Priorização Preenchida | Preço de LOF das compras nacionais | Preço dos insumos importados | Quantidade Forecast | Unidade de medida comercial | Unidade de medida logística | De/Para unidade de medida | Origem | Destino - Forecast | Capacidade de transporte Truck | Capacidade de transporte Carreta | Capacidade de transporte Rodotrem | Custo unitário logístico Truck | Custo unitário logístico Carreta | Custo unitário logístico Rodotrem | Base de impostos - IPI | Base de impostos - ICMS | PIS/COFINS | | | | | | |
| | AÇO - TELA | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 1 | | | | | | |
| | AÇO VERG. | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | FORMA AL. | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | ARAME | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | ARDÓSIA | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | | | | | | |
| | ARGAMASSA | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | CABO AL. | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | CERÂMICA | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | | | | | | |
| | CIMENTO | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | CX. D'ÁGUA | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | CX. PASSAGEM | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | DESMOLDANTE | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | DISJUNTORES | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | DRYWALL (Gesso ensacado) | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | DRYWALL (Placas de Gesso) | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | DRYWALL (Perfis) | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | ELETRODUTO | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | ELEVADOR | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | EPI / EPC | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | ESPAÇADOR | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | ESQUADRIAS AL. PVC | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | | | | | | |
| | FECHADURAS | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | FERRAMENTAS | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | FIOS E CABOS | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | GRANITOS | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | IMPERMEABILIZAÇÃO | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | INFRA - PVC | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | INST. GÁS | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | INST. HIDR. FERR. | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | INST. PEAD | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | LOUÇAS | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | MADEIRA (Pontalete) | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | MADEIRA (Chapa) | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | MÁRMORE SINT. | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | METAIS | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | PISO LAMINADO | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | | | | | | |
| | PORCELANATO | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | | | | | | |
| | PREDIAL - PVC | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | PREDIAL- PEX | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | PT. CORTA FOGO | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | QD. MEDIDOR | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | REGULAR. PAREDE | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | TELHA FIBROCIMENTO | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | TEXTURA | 3 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | | | | | | |
| | TINTAS | 3 | 3 | 3 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | | | | | | |
| | ADTV. US. CONC. | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | ART. CONC. | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | BLOCO CONC. | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | EPS | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | INST. CONCRETO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | LAZER | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | MOBILIÁRIO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | PAVIMENTAÇÃO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | PISO CONCRETO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | PÓRTICO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | POSTE | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | REDE ELÉTRICA | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | SERRALHERIA | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | TAMPA CONCRETO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | TELHADO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | TUBO CONC. | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
| | VIDRO | | | 3 | | | | | | | | | | | | | | | | | | | | | | | |
