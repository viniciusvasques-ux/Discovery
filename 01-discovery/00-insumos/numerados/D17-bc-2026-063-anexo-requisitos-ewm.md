# D17 — bc-2026-063-anexo-requisitos-ewm.md

D17:L0001 | # Anexo do BC-2026-063 · Requisitos do SAP EWM standard
D17:L0002 | 23/12/2026 · Vinícius Santos Galo Neto
D17:L0003 | O que o CD precisa para a primeira importação (jun/27) cabe quase todo no EWM básico, que serve de linha de corte para o SIGA. Ondas, pátio, cross-docking, slotting, kitting, serviços de valor agregado e mão de obra são do EWM avançado.
D17:L0004 | As ondas entram no go-live do SIGA, por decisão de 23/12/2026; as demais só devem entrar com justificativa própria. As outras seis abas trazem o catálogo completo, com 716 itens codificados e a fonte.
D17:L0005 | ## Como usar este anexo
D17:L0006 | Cada item tem um código estável, para citar em história de usuário, caso de teste e matriz de aderência do SIGA.
D17:L0007 | | Aba | Conteúdo | Prefixos |
D17:L0008 | | --- | --- | --- |
D17:L0009 | | Estrutura, cadastros e entrada | Posições, produto, lote, recebimento, qualidade, armazenagem | EST, DM, ENT, QM, PUT, XD, EXE, ED |
D17:L0010 | | Saída, internos e inventário | Separação, embalagem, carga, ressuprimento, contagem | OUT, MOV, INV, EXS, EDI |
D17:L0011 | | Execução e controle | Coletor, volumes e etiquetas, recursos, monitor, exceções, acessos | RF, HU, IMP, REC, MON, EXC, LM, ACS |
D17:L0012 | | Integração com o SAP | Mensagens, dados mestres, filas, erros, conciliação | INT |
D17:L0013 | | Edições, técnicos e Brasil | Licença, requisitos não funcionais, implantação, NF-e, origem | NFR, BR |
D17:L0014 | | Documentos SAP da MRV | Ambiente QAS, divergências sobre o básico, fluxos padrão como caso de teste, dimensionamento, régua do SIGA | FLX, DIM, CFG |
D17:L0015 | O conteúdo vem de fontes públicas, sobretudo os cursos do SAP Learning, e dos documentos SAP reunidos pela MRV. Três cuidados antes de congelar um requisito:
D17:L0016 | - Itens marcados como \[LEGADO\] ou \[help SCM-EWM\] descrevem versões antigas do EWM; a vigência no release da MRV não foi verificada.
D17:L0017 | - As páginas foram lidas por extração automática. Confira na fonte os códigos, nomes técnicos e valores.
D17:L0018 | - A coluna “Sugestão” abaixo e os blocos “Inferências” são propostas desta análise, não posição da SAP nem decisão do projeto.
D17:L0019 | ## O que é básico e o que é avançado
D17:L0020 | O básico está incluído na licença do S/4HANA e o avançado exige licença de EWM, segundo a [apresentação da SAP à AFSUG, de 2021](https://afsug.com/wp-content/uploads/2021/07/AFSUG-2021-EWM-Ravine_Lala.pdf). A referência oficial por release é a Nota SAP 3376453, que exige login.
D17:L0021 | | Edição | Funções |
D17:L0022 | | --- | --- |
D17:L0023 | | Básico | Estrutura e posições, estoque por posição, volumes (HU) com SSCC, entrada, saída, movimentos internos e ressuprimento, inventário físico, coletor (RF), recursos, qualidade, produção, monitor |
D17:L0024 | | Avançado | Ondas, pátio e agendamento de docas, unidades de transporte, cross-docking, slotting, serviços de valor agregado, kitting, cartonização, mão de obra, faturamento de armazém, automação (MFS) |
D17:L0025 | | Fontes divergem | Integração com TM e desconsolidação aparecem nos dois lados, conforme a fonte. A apresentação L0 da SAP de 2026 nega ou põe em alerta, no básico, funções como carga, qualidade, exceções, indicadores, RF e ressuprimento (ver aba Documentos SAP da MRV) |
D17:L0026 | ## Escopo sugerido para o SIGA no CD
D17:L0027 | As fases usam os marcos do Projeto Guanxì: 1ª importação no CD em jun/27 e operação do CD, com material nacional e importado, em ago/27 (data indicativa).
D17:L0028 | Em 23/12/2026 o usuário informou que o SIGA precisa operar em 15/04/2027, a princípio, e que as compras nacionais vêm depois das internacionais. Se os responsáveis confirmarem a data, os itens de jun/27 passam para abr/27.
D17:L0029 | | Capacidade | O que o padrão EWM exige | Códigos | Sugestão |
D17:L0030 | | --- | --- | --- | --- |
D17:L0031 | | Estrutura e posições | Depósito, tipo, seção e posição; geração em massa por máscara; bloqueio de entrada e de saída | EST-10 a EST-20, EST-24 a EST-27 | Jun/27 |
D17:L0032 | | Regras por tipo de depósito | Mistura de lotes, capacidade, volume obrigatório e regra de armazenagem como parâmetro, não como código | EST-13, EST-14, EST-42 a EST-49 | Jun/27 |
D17:L0033 | | Produto e embalagem | Peso, volume, unidades alternativas e especificação de embalagem por material | DM-02 a DM-11, DM-13 a DM-16 | Jun/27 |
D17:L0034 | | Lote e origem | Lote criado antes da entrada, com características e validade; faixas de numeração sem sobreposição | DM-37 a DM-39, ENT-37 a ENT-40, INT-80 a INT-83 | Jun/27 |
D17:L0035 | | Volume e etiqueta | HU com SSCC, hierarquia, status e impressão por evento | HU-01 a HU-12, IMP-01 a IMP-13 | Jun/27 |
D17:L0036 | | Recebimento | Conferência contra a entrega, falta e sobra com responsável, entrada parcial e estorno | ENT-01, ENT-20 a ENT-26, ENT-31 a ENT-36 | Jun/27 |
D17:L0037 | | Qualidade e avaria | Bloqueio, decisão de uso e destino | QM-01 a QM-04, QM-10 | Jun/27, sem amostragem |
D17:L0038 | | Armazenagem | Busca de posição em cascata; posição fixa, vazia, adição e bloco | PUT-01 a PUT-11, PUT-30 | Jun/27 |
D17:L0039 | | Coletor | Logon por recurso, retomada da tarefa interrompida, validação de cada leitura, GS1-128 | RF-01 a RF-07, RF-24 a RF-29 | Jun/27 |
D17:L0040 | | Separação | Regra de retirada parametrizável, lote respeitado, falta tratada na hora | OUT-13 a OUT-18, OUT-40 a OUT-47, OUT-52 a OUT-61 | Jun/27, com uma regra de retirada |
D17:L0041 | | Conferência, carga e saída | Área de preparação, porta, carga completa, saída contabilizada e estorno | OUT-62 a OUT-65, OUT-73 a OUT-76, OUT-80, OUT-83 a OUT-86 | Jun/27 |
D17:L0042 | | Exceções | Código por etapa que dispara nova tarefa, ajuste, bloqueio ou alerta | EXC-01 a EXC-06, EXC-12, EXS-01 a EXS-05 | Jun/27 |
D17:L0043 | | Integração com o SAP | Replicação de cadastros, entrega como contrato central, aceite ou recusa explícita, filas e conciliação | INT-01 a INT-17, INT-20 a INT-46, INT-101 a INT-107 | Jun/27 |
D17:L0044 | | Monitor | Ver e agir na mesma tela sobre tarefa, volume, posição e mensagem com erro | MON-01 a MON-14 | Jun/27, versão básica |
D17:L0045 | | Acesso e auditoria | Restrição por depósito, usuário nominal, histórico de tarefas e de alterações | ACS-05 a ACS-10 | Jun/27 |
D17:L0046 | | Inventário | Contagem, recontagem, tolerância por usuário e lançamento da diferença | INV-01 a INV-08, INV-14 a INV-29 | Ad hoc em jun/27; cíclico em ago/27 |
D17:L0047 | | Ressuprimento | Mínimo, máximo e quantidade por posição de picking | MOV-01 a MOV-05 | Go-live (decidido em 23/12/2026) |
D17:L0048 | | Agrupamento e filas | Regras de criação de ordem, fila e prioridade | OUT-19 a OUT-26, REC-03 a REC-11 | Ago/27 |
D17:L0049 | | Ondas | Agrupar entregas por horário de corte e rota | OUT-27 a OUT-36 | Go-live (decidido em 23/12/2026). No EWM é função avançada |
D17:L0050 | | Agendamento e veículo | Janela de doca, chegada, vaga e porta | ENT-14 a ENT-17, OUT-77 a OUT-81 | Avaliar: o agendamento está previsto no AWARE |
D17:L0051 | | Cross-docking, kits, slotting, mão de obra | Otimizações de alto volume | XD-01 a XD-04, OUT-90 a OUT-92, PUT-17 a PUT-21, LM-01 a LM-15 | Fora do escopo inicial |
D17:L0052 | ## Onde o padrão SAP difere do desenho atual do CD
D17:L0053 | Estes sete pontos pedem decisão antes do desenvolvimento, porque mudam regra de negócio ou contrato de interface.
D17:L0054 | | Tema | Padrão SAP | Desenho atual do CD | Decisão necessária |
D17:L0055 | | --- | --- | --- | --- |
D17:L0056 | | Quem escolhe o lote | O EWM não determina lote: recebe do ERP um lote fixo ou apenas os critérios de seleção e escolhe o estoque ([SAP Learning](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-batch-managed-products)) | O SAP fixa o lote e o SIGA obedece | Manter lote fixo ou enviar critério (origem e ordem de saída), o que evita retorno ao SAP quando a posição está inacessível |
D17:L0057 | | Quem está certo na conciliação | O armazém é a referência e o ERP é ajustado (INT-101) | O SAP tem o saldo oficial e a diferença bloqueia a chave no SIGA | Definir referência, alçada de ajuste e se o bloqueio para a operação |
D17:L0058 | | Quando lançar a entrada | Por tarefa, na primeira confirmação ou ao concluir (ENT-24 a ENT-26) | Em aberto: na conferência ou após a armazenagem | Escolher entre saldo em tempo real e menos documentos |
D17:L0059 | | Estorno após a contabilização | Mensagens próprias para estornar entrada e saída (INT-23, INT-31, OUT-84) | O estudo cita estorno, mas a matriz de 22 interfaces não traz interface dedicada | Entra no go-live (decidido em 23/12/2026). Falta incluir na matriz |
D17:L0060 | | Devolução da obra | Processo próprio, com inspeção e destino (ENT-42 a ENT-44, INT-72) | Sem interface na matriz | Entra no go-live (decidido em 23/12/2026). Falta definir o documento e incluir na matriz |
D17:L0061 | | Domínio da origem | A NF-e usa os códigos 0 a 8 ([Tabela A](https://www.sefaz.pe.gov.br/Legislacao/Tributaria/Documents/legislacao/14876/Anexos/anexo15.htm)) | A característica do lote tem dois valores: NACIONAL e IMPORTADO | Validar com o Fiscal se dois valores bastam, por exemplo para importado sem similar nacional |
D17:L0062 | | Responsável pela diferença | Códigos distintos para falta do fornecedor (DIFD) e perda do armazém (DIFW) | Só “divergência” | Separar os dois motivos, que têm efeito contábil e de cobrança diferente |
D17:L0063 | ## Princípios de desenho que vale copiar
D17:L0064 | 1. **Regra é parâmetro.** Mistura, capacidade, regra de armazenagem e volume obrigatório ficam no cadastro do tipo de depósito.
D17:L0065 | 2. **Toda movimentação é uma tarefa** com origem, destino, volume, lote, usuário e horário.
D17:L0066 | 3. **A entrega é o contrato com o SAP.** Pedido de alteração sempre recebe aceite ou recusa; silêncio não é resposta.
D17:L0067 | 4. **Exceção é cadastro.** Um código define motivo, reação, quem pode usar e o efeito no SAP.
D17:L0068 | 5. **Reenvio não duplica.** Não foi encontrada garantia de proteção contra duplicidade nas APIs da SAP; o SIGA precisa garanti-la com identificador único.
D17:L0069 | 6. **Verificar o bloqueio também na confirmação.** O padrão antigo só verifica na criação da tarefa (EST-26).
D17:L0070 | 7. **“Carregado” e “liberado para sair” são estados distintos.** O veículo só sai com NF-e autorizada ou contingência válida (BR-01).
D17:L0071 | ## Custos que não desaparecem com o desenvolvimento interno
D17:L0072 | - **Licença de acesso digital.** Documento de material criado no SAP por sistema externo pode ser contabilizado na licença ([SAP, set/2019](https://assets.dm.ux.sap.com/desapusergroupsknowledgetransfer/2019/pdfs/19_09_11_digital_access.pdf)). Depende do contrato da MRV e precisa de consulta formal.
D17:L0073 | - **Sustentação.** Evolução, plantão, adequação fiscal e retenção de conhecimento passam a ser da empresa.
D17:L0074 | - **Dados mestres, testes e treinamento.** São as causas de falha mais citadas em implantações de WMS e existem nos dois cenários.
D17:L0075 | Consultorias estimam de 6 a 12 meses para implantar o EWM em um depósito ([LeverX](https://leverx.com/en-gb/blog/sap-ewm-implementation-guide-uk), [Noel D’Costa](https://noeldcosta.com/sap-enterprise-warehouse-management-sap-ewm-essentials/)). Não é número oficial da SAP nem referência brasileira.
D17:L0076 | ## O que não foi possível confirmar
D17:L0077 | | Ponto | Como resolver |
D17:L0078 | | --- | --- |
D17:L0079 | | Lista oficial básico × avançado no release da MRV | Nota SAP 3376453, Feature Scope Description do S/4HANA 2023 (release observado em QAS) e contrato da edição Private Cloud |
D17:L0080 | | Interface de WMS descentralizado disponível no S/4HANA da MRV após 2025 | Nota SAP 2269324 e contrato |
D17:L0081 | | Ordem entre saída de mercadoria, faturamento e autorização da NF-e | Validar com SD e Fiscal |
D17:L0082 | | Operação do coletor sem rede no EWM padrão | Não encontrada; decidir como requisito próprio |
D17:L0083 | | Impressão ZPL nativa e lista completa de códigos de exceção | Consulta ao sistema SAP ou a consultor EWM |
D17:L0084 | | Metas de tempo de resposta, RTO e RPO | PENDENTE – definição da operação do CD |
D17:L0085 | # SAP EWM standard: estrutura organizacional e de armazém, dados mestres, entrada e armazenagem (putaway)
D17:L0086 | **Como ler.** Cada item é um requisito candidato (“o sistema deve…”), com ID para rastreio. Os termos SAP estão em inglês entre parênteses. Marcadores usados:
D17:L0087 | - **\[S/4\]**: fonte SAP Learning/blog sobre EWM em S/4HANA. Quando a fonte cita release, ele aparece no item; sem release citado, a página não o informa.
D17:L0088 | - **\[LEGADO\]**: SAP Help de EWM 2007/7.0/9.x ou SNC/ERP. Descreve o conceito padrão, mas a vigência em S/4HANA 2021-2025 **não foi verificada**.
D17:L0089 | - **\[SECUNDÁRIO\]**: blog de membro da comunidade, SAP Press ou consultoria.
D17:L0090 | - **\[Emb\]** = só embedded; **\[Dec\]** = só decentralized.
D17:L0091 | **Limite metodológico.** As páginas foram lidas por ferramenta que devolve extração resumida, não o texto literal. Conferir na página os códigos e valores críticos antes de congelar requisito.
D17:L0092 | As páginas atuais do SAP Help Portal para S/4HANA não foram localizadas pela busca; as páginas help.sap.com usadas são de versões anteriores.
D17:L0093 | ## 1. Estrutura organizacional e de armazém
D17:L0094 | ### Síntese
D17:L0095 | O EWM modela o armazém em hierarquia (warehouse number > storage type > storage section > storage bin) com camadas lógicas sobrepostas (activity area, work center, staging area, door, yard). Quase todo o comportamento é parametrizado no storage type; a posição (bin) é a unidade de controle de estoque.
D17:L0096 | ### Requisitos e fatos com fonte
D17:L0097 | **1.1 Número de depósito (warehouse number)**
D17:L0098 | - EST-01. O sistema deve identificar cada armazém ou complexo por código de 4 caracteres e guardar nele as unidades padrão de peso, volume e tempo e os procedimentos de determinação de packaging specification.
D17:L0099 | — [SAP Learning, Defining the Warehouse](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/defining-the-warehouse)
D17:L0100 | - EST-02. O sistema deve mapear o depósito do ERP (3 caracteres) para o depósito do EWM (4 caracteres); no ERP só se marca a relevância para EWM, sem subestrutura.
D17:L0101 | — [SAP Learning, Outlining Warehouse Structures](https://learning.sap.com/courses/exploring-business-processes-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/outlining-warehouse-structures-1)
D17:L0102 | - EST-03. Regra de modelagem: prédios no mesmo local compartilham um depósito; locais distantes exigem depósitos próprios. Movimento que usa via pública não deve ocorrer dentro de um único depósito.
D17:L0103 | — [SAP Learning, Defining the Warehouse](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/defining-the-warehouse)
D17:L0104 | - EST-04. O sistema deve permitir criar um depósito por cópia da parametrização de um modelo ou de um depósito existente. — [SAP Learning, Defining the Warehouse](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/defining-the-warehouse)
D17:L0105 | - EST-05. Cada depósito deve ter uma Supply Chain Unit (SCU) exclusiva, com atributo “INV - Warehouse”, contendo país, região e fuso horário; o fuso rege a exibição de datas e horas.
D17:L0106 | — [SAP Learning, Outlining Warehouse Structures](https://learning.sap.com/courses/exploring-business-processes-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/outlining-warehouse-structures-1)
D17:L0107 | - EST-06. Restrição: a associação SCU x depósito não deve mudar depois que existirem dados de produto ou documentos. — [SAP Learning, Defining the Warehouse](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/defining-the-warehouse)
D17:L0108 | - EST-07. Cada depósito deve ter um custodiante (custodian, business partner), com posse física e sem propriedade; o mesmo custodiante pode atender vários depósitos. — [SAP Learning, Defining the Warehouse](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/defining-the-warehouse)
D17:L0109 | - EST-08. Além da SCU de depósito, é preciso ao menos um shipping office e um goods receipt office; um dos dois é obrigatório no cabeçalho do documento e serve para autorização e técnica de condições.
D17:L0110 | — [SAP Learning, Defining the Warehouse](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/defining-the-warehouse)
D17:L0111 | - EST-09. \[S/4 2023\] Existe mapeamento de shipping point para SCU, voltado ao Advanced Shipping and Receiving, ativado por depósito e opcionalmente por tipo de documento. — [SAP Learning, Defining the Warehouse](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/defining-the-warehouse)
D17:L0112 | **1.2 Tipo de depósito (storage type)**
D17:L0113 | - EST-10. O sistema deve subdividir o depósito em storage types (código de 4 caracteres), caracterizados por tecnologia, espaço, organização ou função, com parâmetros próprios de entrada, armazenagem e saída.
D17:L0114 | — [SAP Learning, Creating Structural Elements](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-structural-elements-in-the-warehouse)
D17:L0115 | - EST-11. Cada storage type deve ter um papel (storage type role).
D17:L0116 | Papéis padrão: Standard; Identification Point; Pick Point; Identification and Pick Point; Staging Area Group; Work Center; Doors; Yard; Automatic Storage Retrieval (material flow control); Work Center in Staging Area Group; Automatic Warehouse (controlled by MFS); Production Supply.
D17:L0117 | — [SAP Learning, Creating Structural Elements](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-structural-elements-in-the-warehouse)
D17:L0118 | - EST-12. Códigos de papel citados: D = Staging Area Group; E = Work Center; B = Pick Point; C = Identification and Pick Point; I = Work Center in Staging Area.
D17:L0119 | — [SAP Learning, Staging Areas and Work Centers](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-staging-areas-and-work-centers). F = Doors.
D17:L0120 | — [SAP Learning, Managing Shipping and Receiving](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/managing-shipping-and-receiving)
D17:L0121 | - EST-13. Parâmetros do storage type que regem a entrada (valores padrão) — [SAP Learning, Applying Putaway Rules](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-putaway-rules):
D17:L0122 | | Parâmetro | Valores citados |
D17:L0123 | | --- | --- |
D17:L0124 | | Storage Behavior | branco = Standard Warehouse; 1 = Pallet Storage; 2 = Bulk Storage; 3 = Flexible Storage |
D17:L0125 | | Putaway Rule | 2 = Addition to Existing Stock/Empty Bin; 3 = Consolidation Group (só work centers de embalagem e transit warehouse); 4 = General Storage Area; 5 = Empty Bin; 6 = Transit Warehouse: Staging Area for Door (só transit warehouse) |
D17:L0126 | | WT Generic | branco = não genérico; 1 = só storage type e section; 2 = só storage type |
D17:L0127 | | Addn. Stock Forbidden | branco = adição permitida; M = decidido pelo Product Putaway Profile |
D17:L0128 | | HU Requirement | inclui “X HU Required” (ver EST-14) |
D17:L0129 | | Outros | Mixed Storage, HU Type Check, Use Fixed Storage Bins, Max. Fixed Bins, SrchRule Empty Bin |
D17:L0130 | - EST-14. Por storage type, o sistema deve definir se a entrada com unidade de manuseio (handling unit, HU) é obrigatória, permitida ou proibida. — [SAP Learning, Maintaining Master Data](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/maintaining-master-data-for-sap-ewm)
D17:L0131 | **1.3 Seção (storage section)**
D17:L0132 | - EST-15. O sistema deve permitir agrupar posições com atributos comuns (pesado, volumoso, perigoso, alto giro, baixo giro) em seções de 4 caracteres, usadas na busca de posição de entrada.
D17:L0133 | — [SAP Learning, Creating Structural Elements](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-structural-elements-in-the-warehouse)
D17:L0134 | - EST-16. A seção é opcional em storage type padrão sem busca por seção e obrigatória no papel Staging Area Group. — [SAP Learning, Creating Structural Elements](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-structural-elements-in-the-warehouse)
D17:L0135 | **1.4 Posição (storage bin)**
D17:L0136 | - EST-17. A posição é a menor unidade espacial. A coordenada tem até 18 caracteres e é única no depósito. — [SAP Learning, Creating Storage Bins](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-storage-bins)
D17:L0137 | - EST-18.
D17:L0138 | Campos do cadastro: depósito, storage type e coordenada (obrigatórios); storage section; storage bin type (tamanho); bin access type (quais recursos acessam); campo de verificação para RF ou voz; geocoordenadas x/y/z; peso máximo, volume máximo e capacidade total; fire containment section (relatório de materiais perigosos).
D17:L0139 | — [SAP Learning, Creating Storage Bins](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-storage-bins)
D17:L0140 | - EST-19. O sistema deve oferecer três formas de criação: individual, geração automática por modelo e carga por arquivo. — [SAP Learning, Creating Storage Bins](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-storage-bins)
D17:L0141 | - EST-20. A geração por modelo deve usar identificadores de corredor (aisle), coluna (stack), nível (level), subdivisão e profundidade, com máscara N (numérico), A (alfabético) e C (constante); espaço conta como constante.
D17:L0142 | — [SAP Learning, Creating Storage Bins](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-storage-bins)
D17:L0143 | - EST-21. Limitação do padrão, oportunidade no desenvolvimento próprio: não há transação de manutenção em massa da coordenada nem dos campos corredor/coluna/nível. — [SAP Learning, Creating Storage Bins](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-storage-bins)
D17:L0144 | - EST-22. A coordenada geográfica é um canto da posição (padrão: inferior esquerdo), com alinhamento que indica a orientação; serve ao cálculo de distância. — [SAP Learning, Creating Storage Bins](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-storage-bins)
D17:L0145 | - EST-23. Deve haver visão gráfica 2D (Graphical Warehouse Layout) com posições, estoque, última posição confirmada dos recursos, status de MFS e posições vazias ou bloqueadas. — [SAP Learning, Creating Storage Bins](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-storage-bins).
D17:L0146 | Só aparecem posições com geocoordenadas X/Y/Z e bin type preenchidos. — [SAP Learning, Outlining Warehouse Structures](https://learning.sap.com/courses/exploring-business-processes-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/outlining-warehouse-structures-1)
D17:L0147 | - EST-24. \[LEGADO\] O sistema deve bloquear posição para entrada (Putaway Block) e para saída (Stock Removal Block), individualmente ou em massa pelo monitor. — [SAP Help, bloqueio de posições](https://help.sap.com/saphelp_ewm2007/helpdata/en/46/d4ef3ff74b1825e10000000a1553f6/content.htm)
D17:L0148 | - EST-25. \[LEGADO\] Bloqueio por interface de sistema externo: IDoc /SCWM/WMBIID01, com indicadores separados para saída (SKZUA), entrada (SKZUE) e estoque atual (SKZSI), motivo opcional (SPGRU) e curinga (ex.: 01\*) para bloquear um corredor. O mesmo IDoc desbloqueia.
D17:L0149 | — [SAP Help, IDoc for Blocking Storage Bins](https://help.sap.com/saphelp_ewm91/helpdata/en/a7/2a73412c315458e10000000a1550b0/content.htm)
D17:L0150 | - EST-26. \[LEGADO\] O bloqueio é verificado na criação da tarefa e não na confirmação. Bloquear depois não afeta tarefa aberta, salvo se houver código de exceção configurado para tratá-la. — [SAP Help, bloqueio de posições](https://help.sap.com/saphelp_ewm2007/helpdata/en/46/d4ef3ff74b1825e10000000a1553f6/content.htm)
D17:L0151 | - EST-27. \[LEGADO\] Tratamentos para tarefa aberta em posição bloqueada: destino bloqueado na entrada (contexto TPT) = CHBD (trocar destino) ou WTCA (cancelar tarefa); origem bloqueada na retirada (TPI) ou no movimento interno (TIM) = BIDF (cancelar e recriar) ou WTCA.
D17:L0152 | — [SAP Help, bloqueio de posições](https://help.sap.com/saphelp_ewm2007/helpdata/en/46/d4ef3ff74b1825e10000000a1553f6/content.htm). Em RF, mensagens podem ser emitidas além dessas ações. — [SAP Help, bloqueio em RF](https://help.sap.com/saphelp_ewm2007/helpdata/en/46/c3410c82641824e10000000a1553f6/content.htm)
D17:L0153 | **1.5 Áreas de atividade e ordenação (activity areas, bin sorting)**
D17:L0154 | - EST-28. O sistema deve agrupar posições em áreas lógicas por atividade; uma área pode cobrir vários storage types, e pode ser gerada 1:1 a partir de um storage type. — [SAP Learning, Creating Storage Bins](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-storage-bins).
D17:L0155 | A mesma posição pode pertencer a várias áreas, conforme a atividade. — [SAP Learning, Outlining Warehouse Structures](https://learning.sap.com/courses/exploring-business-processes-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/outlining-warehouse-structures-1)
D17:L0156 | - EST-29. Toda movimentação deve ter atividade vinculada a uma categoria: Putaway, Stock Removal, Internal Warehouse Movement, Physical Inventory, Posting Change, Cross-Line Stock Putaway.
D17:L0157 | — [SAP Learning, Creating Storage Bins](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-storage-bins)
D17:L0158 | - EST-30. A área de atividade deve influir no tamanho da ordem de depósito (warehouse order), na área de trabalho do recurso e na determinação de fila. É obrigatória apenas para inventário.
D17:L0159 | — [SAP Learning, Creating Storage Bins](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-storage-bins)
D17:L0160 | - EST-31. A sequência de ordenação é definida por área + atividade e gravada na posição; deve ser reprocessada após qualquer mudança em posições ou áreas. — [SAP Learning, Creating Storage Bins](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-storage-bins)
D17:L0161 | **1.6 Áreas de preparação, portas e centros de trabalho**
D17:L0162 | - EST-32. A staging area é uma storage section dentro de storage type de papel D, dividida em uma ou mais posições, e marcada para recebimento, expedição ou ambos.
D17:L0163 | — [SAP Learning, Staging Areas and Work Centers](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-staging-areas-and-work-centers)
D17:L0164 | - EST-33. A porta (door) pertence ao depósito, liga pátio e armazém, tem posição em storage type de papel F e recebe staging areas associadas. — [SAP Learning, Managing Shipping and Receiving](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/managing-shipping-and-receiving)
D17:L0165 | - EST-34. O work center é associado a um storage type e a uma posição. Processos: embalagem, desconsolidação, contagem, inspeção de qualidade e VAS. O layout (Work Center Layout + Transaction Type) define as funções; embalar é possível em qualquer um, qualidade e VAS só com o transaction type correspondente.
D17:L0166 | — [SAP Learning, Staging Areas and Work Centers](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-staging-areas-and-work-centers)
D17:L0167 | - EST-35. O work center pode ter seção de entrada (fila de HUs quando há vários postos equivalentes) e de saída (HUs processadas aguardando transporte). Não há controle de capacidade no posto.
D17:L0168 | — [SAP Learning, Staging Areas and Work Centers](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-staging-areas-and-work-centers)
D17:L0169 | **1.7 Pátio (yard)**
D17:L0170 | - EST-36. O pátio é um storage type de papel Yard ou um depósito separado; relação N:N entre pátios e armazéns. Contém vagas (parking spaces), checkpoints e portas. — [SAP Learning, Managing Shipping and Receiving](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/managing-shipping-and-receiving)
D17:L0171 | - EST-37. Checkpoint: um por posição de pátio, físico ou virtual (eletrônico). — [SAP Learning, Managing Shipping and Receiving](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/managing-shipping-and-receiving)
D17:L0172 | - EST-38. Sem gestão de pátio ativa, registra-se apenas chegada e partida em checkpoint ou porta; com ela, a transportation unit (TU) move-se entre posições por tarefa de depósito criada manualmente, inclusive por RF.
D17:L0173 | — [SAP Learning, Planning Shipping and Receiving](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/planning-the-shipping-and-receiving-of-products)
D17:L0174 | **1.8 Quant e regras de mistura (mixed storage)**
D17:L0175 | - EST-39. O estoque deve ser controlado por quant: estoque de um produto em posição, recurso ou TU, um quant por lote. É criado na primeira entrada, somado por adições e excluído ao zerar.
D17:L0176 | — [SAP Learning, Outlining Warehouse Structures](https://learning.sap.com/courses/exploring-business-processes-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/outlining-warehouse-structures-1)
D17:L0177 | - EST-40. Critérios que separam quants: produto, categoria de estoque, estoque especial, centro/depósito proprietário, lote e HU. — [SAP Learning, Creating Structural Elements](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-structural-elements-in-the-warehouse)
D17:L0178 | - EST-41. O quant tem uma só data de entrada; ao permitir adição, o sistema deve ter regra de qual data prevalece. FIFO estrito exige proibir adição. A mesma limitação vale para data de validade sem lote.
D17:L0179 | — [SAP Learning, Creating Structural Elements](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-structural-elements-in-the-warehouse)
D17:L0180 | - EST-42. \[SECUNDÁRIO\] Quatro níveis de mistura na posição: sem limitação; várias HUs não mistas; várias HUs com lotes diferentes do mesmo produto; uma única HU por posição. Três níveis na HU: proibida; vários lotes do mesmo produto; sem restrição.
D17:L0181 | — [SAP Community, Bulk Storage](https://community.sap.com/t5/supply-chain-management-blog-posts-by-members/bulk-storage-strategy-in-sap-ewm/ba-p/13446925). A opção de vários lotes do mesmo produto é confirmada por KBA da SAP. — [SAP KBA 2409948](https://userapps.support.sap.com/sap/support/knowledge/en/2409948)
D17:L0182 | - EST-43. Atenção: mesmo com vários lotes permitidos por posição e regra “adição/posição vazia”, a KBA relata que a busca automática só propõe a posição existente para o mesmo lote; lote novo vai para posição nova. — [SAP KBA 2409948](https://userapps.support.sap.com/sap/support/knowledge/en/2409948)
D17:L0183 | **1.9 Capacidade e ocupação**
D17:L0184 | - EST-44. Ao criar a tarefa, o sistema deve verificar se a posição comporta a quantidade, por peso, volume ou índice adimensional (capacity key figure). — [SAP Learning, Checking Capacities](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/checking-capacities)
D17:L0185 | - EST-45. Peso e volume são verificados automaticamente quando o máximo está preenchido na posição, sem parametrização. — [SAP Learning, Checking Capacities](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/checking-capacities)
D17:L0186 | - EST-46. Métodos por índice: consumo pelo produto (unidade de medida); pelo material de embalagem da HU; pelos dois. O último é o recomendado para posição com produtos diferentes. A capacidade total fica na posição ou no bin type.
D17:L0187 | — [SAP Learning, Checking Capacities](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/checking-capacities)
D17:L0188 | - EST-47. O sistema deve permitir desligar a verificação por storage type (código 4), uso típico em work centers e staging. — [SAP Learning, Checking Capacities](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/checking-capacities)
D17:L0189 | - EST-48. Alternativa sem cálculo: HU Type Check + tipos de HU permitidos por storage type + sequência de bin types por tipo de HU, ou bin type fixo no produto. — [SAP Learning, Checking Capacities](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/checking-capacities)
D17:L0190 | - EST-49. Máximos de peso e volume no bin type permitem descartar cedo posições inviáveis e acelerar a busca. — [SAP Learning, Checking Capacities](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/checking-capacities)
D17:L0191 | ### Inferências da pesquisa (não são da SAP)
D17:L0192 | - Para desenvolvimento próprio, o parâmetro mais valioso a replicar é a “ficha de storage type” (EST-13, 14, 42 a 48): ela evita codificar regra por área.
D17:L0193 | - A verificação de bloqueio só na criação da tarefa (EST-26) é risco operacional; vale considerar rechecagem na confirmação.
D17:L0194 | - Se bloqueio aduaneiro, origem ou lote classificado forem critérios de segregação, devem entrar na chave do quant (EST-40) ou na regra de mistura.
D17:L0195 | ### Não verificado
D17:L0196 | - Lista completa de valores de HU Requirement, Addn. Stock Forbidden e confirmação: não verificada.
D17:L0197 | - Relatório padrão de ocupação (utilisation) por área: não verificado em fonte.
D17:L0198 | - Regra de travamento de mudança de bin type com estoque: não verificado.
D17:L0199 | ## 2. Dados mestres e identificação de estoque
D17:L0200 | ### Síntese
D17:L0201 | O produto tem camada global e extensão por depósito + party entitled to dispose. Estoque é sempre qualificado por stock type, owner e party entitled to dispose. Packaging specification, tipos de HU e unidades de medida determinam paletização e escolha de posição.
D17:L0202 | ### Requisitos e fatos com fonte
D17:L0203 | **2.1 Produto (product master / warehouse product)**
D17:L0204 | - DM-01. O dado mestre é mantido no ERP. No embedded não há distribuição; no decentralized S/4HANA ela ocorre por ALE/IDoc ou DRF (nota SAP 3376455, release 2023: DRF para business partner, ALE para os demais).
D17:L0205 | — [SAP Learning, Maintaining Master Data](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/maintaining-master-data-for-sap-ewm)
D17:L0206 | - DM-02. A extensão por depósito tem chave obrigatória depósito + party entitled to dispose e pode ser criada individualmente, em massa pelo monitor ou por slotting.
D17:L0207 | — [SAP Learning, Warehouse Product Master Data](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-warehouse-product-master-data). É tecnicamente opcional, mas necessária para entrada, separação e reposição dependentes do produto.
D17:L0208 | — [SAP Learning, Maintaining Master Data](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/maintaining-master-data-for-sap-ewm)
D17:L0209 | - DM-03. Dados recebidos do ERP devem ser somente leitura no WMS. — [SAP Learning, Warehouse Product Master Data](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-warehouse-product-master-data)
D17:L0210 | - DM-04. Dados globais: descrição, unidades de medida, peso, volume, classificação, grupo de categoria de item, perfil de número de série e dados de embalagem se for material de embalagem.
D17:L0211 | — [SAP Learning, Maintaining Master Data](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/maintaining-master-data-for-sap-ewm)
D17:L0212 | - DM-05. Visões por depósito: Warehouse Data (indicadores de entrada e retirada, seção), Slotting (parâmetros e demanda) e Storage Type Data (reposição e gestão de posições por storage type).
D17:L0213 | — [SAP Learning, Maintaining Master Data](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/maintaining-master-data-for-sap-ewm)
D17:L0214 | - DM-06.
D17:L0215 | Campos-chave de parametrização identificados: putaway control indicator e storage section indicator — [SAP Learning, Configuring Direct Putaway](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-direct-putaway); process type determination indicator — [SAP Learning, Warehouse Process Types](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-warehouse-process-types); bulk storage indicator, número máximo de posições fixas e product putaway profile — [SAP Learning, Applying Putaway Rules](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-putaway-rules); preferred UoM — [SAP Learning, Stock-Specific Units of Measure](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-stock-specific-units-of-measure); Goods Receipt Block (branco/1/2) — [SAP Learning, Controlling Goods Receipt](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/controlling-goods-receipt); Product Group Type e Product Group, no material master desde S/4HANA 2023 — [SAP Learning, Warehouse Product Master Data](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-warehouse-product-master-data)
D17:L0216 | - DM-07. Exemplos de atributos usados em slotting: condição de armazenagem, sujeito a furto, handling code, demanda mensal, linhas de pedido, quantidade recomendada, classe de armazenagem, classe de poluição da água, fator de aninhamento, tipo de embalagem padrão, dimensões e pesos.
D17:L0217 | — [SAP Learning, Performing Slotting](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-slotting)
D17:L0218 | **2.2 Unidades de medida**
D17:L0219 | - DM-08. O sistema deve suportar várias unidades alternativas por produto com fator de conversão (ex.: 1 CAR = 10 PC; 1 PAL = 100 PC). — [SAP Learning, Stock-Specific Units of Measure](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-stock-specific-units-of-measure)
D17:L0220 | - DM-09. O estoque deve guardar a unidade em que está fisicamente embalado (stock-specific UoM) no quant, nas entregas e nas tarefas. — [SAP Learning, Stock-Specific Units of Measure](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-stock-specific-units-of-measure)
D17:L0221 | - DM-10. O sistema deve ter unidade preferida (preferred UoM) global e por depósito, com precedência do depósito; a proposta em entrega vinda do ERP só ocorre se a conversão não deixar resto.
D17:L0222 | — [SAP Learning, Stock-Specific Units of Measure](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-stock-specific-units-of-measure)
D17:L0223 | - DM-11. A unidade alternativa pode mudar antes da entrada, na embalagem, na desconsolidação e na confirmação da entrada; a correção de confirmação ajusta quantidade, não unidade.
D17:L0224 | — [SAP Learning, Stock-Specific Units of Measure](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-stock-specific-units-of-measure)
D17:L0225 | - DM-12. \[S/4 2022\] Tratamento de resíduos de arredondamento de conversão, com nova regra e correção no app Analyze Differences. — [SAP Blogs, EWM 2022 What’s New](https://blogs.sap.com/2022/10/30/sap-extended-warehouse-management-in-sap-s-4hana-2022-whats-new/)
D17:L0226 | **2.3 Packaging specification**
D17:L0227 | - DM-13. Estrutura: cabeçalho (nome, criador, status); conteúdo (produto ou outra especificação); níveis; um grupo de elementos por nível, reutilizável; elemento com material de embalagem e/ou passo de trabalho.
D17:L0228 | — [SAP Learning, Packaging Specifications](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-packaging-specifications)
D17:L0229 | - DM-14. Usos: paletização, embalagem automática no recebimento, embalagem em posto, desconsolidação (inclusive RF), VAS, pick-HU, embalagem na expedição, slotting e cartonização.
D17:L0230 | — [SAP Learning, Packaging Specifications](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-packaging-specifications)
D17:L0231 | - DM-15. Regra de paletização: a quantidade-alvo da especificação divide a entrada em tarefas (ex.: 100 peças com alvo 50 geram duas tarefas). — [SAP Learning, Packaging Specifications](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-packaging-specifications)
D17:L0232 | - DM-16. A especificação aplicável é achada por técnica de condições (procedimento > tipo de condição > sequência de acesso > tabela), só com dados disponíveis naquele momento.
D17:L0233 | — [SAP Learning, Packaging Specifications](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-packaging-specifications)
D17:L0234 | - DM-17. Unified Package Building (UPB) unifica os motores de embalagem de TM, EWM e LO; exige dados mestres no mesmo sistema e não cobre VAS. — [SAP Learning, Packaging Specifications](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-packaging-specifications)
D17:L0235 | **2.4 Handling unit (HU)**
D17:L0236 | - DM-18. A HU deve ter identificação única, por faixa interna ou padrão EAN128/SSCC-18, e carregar dados do conteúdo, como lote. — [SAP Learning, Maintaining Master Data](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/maintaining-master-data-for-sap-ewm)
D17:L0237 | - DM-19. \[S/4 2022\] Suporte a identificador de HU de 22 dígitos (etiqueta VDA 4994). — [SAP Blogs, EWM 2022 What’s New](https://blogs.sap.com/2022/10/30/sap-extended-warehouse-management-in-sap-s-4hana-2022-whats-new/). \[S/4 2021\] Anexos em HU e códigos de barras RF de até 255 caracteres.
D17:L0238 | — [SAP Blogs, EWM 2021 What’s New](https://blogs.sap.com/2021/10/14/sap-extended-warehouse-management-in-sap-s-4hana-2021-whats-new/)
D17:L0239 | **2.5 Estoque: tipo, dono, titular de disposição**
D17:L0240 | - DM-20. O estoque deve estar sempre ligado a dois parceiros: party entitled to dispose (quem pode dispor, em geral o centro) e owner (proprietário). Em consignação, o owner é o fornecedor.
D17:L0241 | — [SAP Learning, Availability Groups](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-availability-groups-for-inventory-management-im)
D17:L0242 | - DM-21. O WMS não guarda centro/depósito do ERP no quant: usa availability group (mapeado de centro + storage location + sistema lógico) + tipo de estoque independente de localização para chegar ao stock type.
D17:L0243 | — [SAP Learning, Availability Groups](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-availability-groups-for-inventory-management-im)
D17:L0244 | - DM-22. O stock type tem papel (Stock Type Role): Normal, Customs Blocked Stock ou Scrapping Stock. — [SAP Learning, Availability Groups](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-availability-groups-for-inventory-management-im)
D17:L0245 | - DM-23. Padrão de dois storage locations: Received on Dock (ROD), em entrada, e Available for Sale (AFS), já na posição final; ao chegar à posição final, dispara-se posting change ROD > AFS. É opcional; com um só, perde-se a distinção no ERP.
D17:L0246 | — [SAP Learning, Availability Groups](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-availability-groups-for-inventory-management-im)
D17:L0247 | - DM-24. Códigos de stock type: F1 = livre em entrada; Q3 = em qualidade em entrada; NST correspondentes FF e QQ. — [SAP Blogs, Stock Type Determination](https://blogs.sap.com/2023/05/16/stock-type-determination-of-inbound-delivery-in-extended-warehouse-management-ewm/). F1 ligado ao grupo 001 (ROD) e F2 ao 002 (AFS).
D17:L0248 | — [SAP Community, Availability Groups](https://community.sap.com/t5/supply-chain-management-blog-posts-by-members/availability-groups-in-sap-ewm-ensuring-accurate-stock-allocation/ba-p/14051862). **Divergência:** a documentação antiga (cenário SPM/APO) lista F1, Q1, B1 (em entrada) e F2, Q2, B2 (no armazém).
D17:L0249 | — [SAP Help, Management of Stock](https://help.sap.com/erp2005_ehp_07/helpdata/en/1f/7ec1536ca9b54ce10000000a174cb4/content.htm). Tratar códigos como parametrizáveis.
D17:L0250 | - DM-25. \[LEGADO\] Stock identification: identificador do estoque dentro da HU, útil quando só o número da HU não basta (HU mista). É criado por tarefa conforme o process type (opção A = só se vier de fora; B = criar se não houver), mantido entre depósitos e apagado na posição final.
D17:L0251 | — [SAP Help, Stock Identification](https://help.sap.com/saphelp_ewm2007/helpdata/en/43/8c75c82c767104e10000000a1553f7/content.htm)
D17:L0252 | - DM-26. \[S/4 2022\] Segmentação de estoque (stock segmentation) por atributos como qualidade ou segmento de cliente, na entrada, na saída e em devoluções; e estoque de cliente não avaliado (embedded; decentralized então previsto para FPS01).
D17:L0253 | — [SAP Blogs, EWM 2022 What’s New](https://blogs.sap.com/2022/10/30/sap-extended-warehouse-management-in-sap-s-4hana-2022-whats-new/)
D17:L0254 | **2.6 Recursos (resources)**
D17:L0255 | - DM-27. O recurso é usuário ou equipamento que executa trabalho, em ambiente RF ou não-RF, rastreado no monitor. — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L0256 | - DM-28. Resource type: velocidade horizontal e vertical, gestão de posições de HU no equipamento, categoria, e prioridades por bin access type e HU type group. — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L0257 | - DM-29. Resource group: sequência de filas (queues) permitidas; o recurso só executa ordens de fila do mesmo ambiente operacional. — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L0258 | - DM-30. Limite de recursos simultâneos por área (resource execution constraints), por tipo de recurso, em lógica OR ou AND. — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L0259 | **2.7 Produtos perigosos**
D17:L0260 | - DM-31. Hazard rating 1 e 2 devem ser parâmetros da busca de storage type, e os atributos de perigo também da busca de seção, para separar substâncias de classes diferentes. — [SAP Learning, Configuring Direct Putaway](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-direct-putaway)
D17:L0261 | - DM-32. \[LEGADO\] Cadastro de produtos perigosos com verificações de transporte e impressão de documentos; importação por ALE ou digitação. — [SAP Help, Dangerous Goods Management](https://help.sap.com/saphelp_ewm2007/helpdata/en/64/dc3f4152392004e10000000a155106/content.htm)
D17:L0262 | **2.8 Número de série (serial number)**
D17:L0263 | - DM-33. Produto + número de série é único. Até 30 caracteres no EWM; restringir a 18 para compatibilidade com o ERP. — [SAP Learning, Employing Serial Numbers](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/employing-serial-numbers)
D17:L0264 | - DM-34. Níveis de exigência por perfil: A = item de documento; B = nível de depósito (entradas e saídas); C = todo movimento, por posição; D = sem exigência. — [SAP Learning, Employing Serial Numbers](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/employing-serial-numbers)
D17:L0265 | - DM-35. O perfil pode variar por depósito; busca primeiro o específico, depois o geral. Desde S/4HANA 2020 há perfil harmonizado ERP/EWM. — [SAP Learning, Employing Serial Numbers](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/employing-serial-numbers)
D17:L0266 | - DM-36. \[LEGADO\] O perfil inclui prefixo, faixa numérica e geração automática sequencial. — [SAP Help, Serial Number Profile](https://help.sap.com/saphelp_ewm94/helpdata/en/49/cacb53ad377114e10000000a174cb4/content.htm)
D17:L0267 | **2.9 Lote (batch)**
D17:L0268 | - DM-37. O lote pode ser único por centro+material, por material ou por mandante; os três níveis são suportados. — [SAP Learning, Processing Batches](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-batches)
D17:L0269 | - DM-38. Características do lote ficam no sistema de classificação. No embedded o lote existe uma única vez; no decentralized há troca de dados com o ERP. — [SAP Learning, Processing Batches](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-batches)
D17:L0270 | - DM-39. \[SECUNDÁRIO\] O lote tem status restrito ou não restrito; indicador próprio permite movimentar lote restrito, recomendado para entrada e não para saída. — [SAP Press, Batch Management](https://blog.sap-press.com/batch-management-with-sap-ewm)
D17:L0271 | ### Inferências da pesquisa (não são da SAP)
D17:L0272 | - A combinação owner + party entitled to dispose + stock type + lote já cobre segregação por origem sem criar novo código de material; é ponto a confrontar com a decisão de lote classificado do projeto.
D17:L0273 | - O modelo ROD/AFS define quando o estoque fica disponível para venda/consumo e deve ser decisão explícita no desenho de interface.
D17:L0274 | ### Não verificado
D17:L0275 | - Lista completa de campos de cada aba do warehouse product: a página consultada não a traz. Não verificado.
D17:L0276 | - Códigos S/4HANA para bloqueado em entrada/no armazém (usualmente B5/B6) e qualidade no armazém (Q4): não verificados em fonte.
D17:L0277 | - Catch weight: só há menção de que a unidade fica somente leitura na embalagem de entrada. — [SAP Learning, Stock-Specific Units of Measure](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-stock-specific-units-of-measure)
D17:L0278 | ## 3. Entrada: do aviso ao registro de entrada (goods receipt)
D17:L0279 | ### Síntese
D17:L0280 | A entrega de entrada (inbound delivery) é a “warehouse request” que comanda tudo: dela saem HUs, tarefas, status e ajustes ao ERP. O sistema padrão admite entrada antes, durante ou depois da descarga, com verificações bloqueantes de tolerância e validade.
D17:L0281 | ### Requisitos e fatos com fonte
D17:L0282 | **3.1 Documentos e origem**
D17:L0283 | - ENT-01. A entrega de entrada nasce no ERP a partir do pedido ou do ASN do fornecedor (normalmente EDI). A chave de confirmação do item de pedido torna a entrega obrigatória antes da entrada.
D17:L0284 | — [SAP Learning, Processing Goods Receipt](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-goods-receipt)
D17:L0285 | - ENT-02. \[Dec\] O ERP gera uma inbound delivery notification (IDN/IDR), ativada automaticamente em inbound delivery (PDI); desde EWM 9.5 a notificação pode ser suprimida. A recusa integral da entrega só é possível enquanto a notificação não estiver ativa.
D17:L0286 | — [SAP Learning, Outlining Goods Receipt Processes](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-goods-receipt-processes-in-sap-ewm)
D17:L0287 | - ENT-03. \[Emb\] Não há notificação, GRN nem EGR: a PDI é criada diretamente. — [SAP Learning, Delivery Document Integration](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-delivery-document-integration)
D17:L0288 | - ENT-04. Expected goods receipt (EGR): espelho de pedidos/ordens abertas que serve de modelo para criar entregas no WMS, prever carga de trabalho e receber mesmo com o ERP temporariamente indisponível.
D17:L0289 | — [SAP Learning, Expected Goods Receipts](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/executing-expected-goods-receipts-processes)
D17:L0290 | - ENT-05. \[Emb\] A função do EGR é coberta por GR Preparation: /SCWM/GRPE (compras) e /SCWM/GRPI (produção), com entrega criada direto do pedido ou da ordem. — [SAP Learning, Expected Goods Receipts](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/executing-expected-goods-receipts-processes)
D17:L0291 | - ENT-06. Relatório de carga de recebimento (/SCWM/GRWORK): previsão ao longo do tempo por itens, HUs, peso e volume. — [SAP Learning, Expected Goods Receipts](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/executing-expected-goods-receipts-processes)
D17:L0292 | - ENT-07. Campos de cabeçalho: receiving office, datas programadas, peso e volume totais, ship-from, sold-to e destinatário. Campos de item: produto, quantidade, peso, volume, ponto de recebimento, ponto de descarga, datas e tolerâncias.
D17:L0293 | — [SAP Learning, Delivery Document Integration](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-delivery-document-integration)
D17:L0294 | - ENT-08. Tipos: documentos INB e INBI (produção); categorias IDR e PDI; item IDLV; categorias de item DLV (padrão), PAC (embalagem), RET (devolução), TXT (texto).
D17:L0295 | — [SAP Learning, Delivery Document Integration](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-delivery-document-integration)
D17:L0296 | - ENT-09. O sistema deve poder verificar unicidade do número de ASN por fornecedor e sistema de origem. — [SAP Learning, Delivery Document Integration](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-delivery-document-integration)
D17:L0297 | - ENT-10. Cada tipo de item deve ter perfis configuráveis: ação, status, texto, controle de campo, parceiro, data, incompletude, quantity offsetting, documento de referência e process code.
D17:L0298 | — [SAP Learning, Delivery Document Integration](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-delivery-document-integration)
D17:L0299 | - ENT-11. Alterações de ASN depois da criação devem ser refletidas na entrega; a alterabilidade depende do status de processamento no EWM. — [SAP Learning, Delivery Document Integration](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-delivery-document-integration)
D17:L0300 | **3.2 Tipo de processo (warehouse process type, WPT)**
D17:L0301 | - ENT-12. Todo item de solicitação e toda tarefa devem ter um WPT, que define categoria, atividade, origem/destino ou storage process. — [SAP Learning, Warehouse Process Types](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-warehouse-process-types)
D17:L0302 | - ENT-13. Determinação por tipo de documento + tipo de item + prioridade + indicador do produto, da combinação mais específica para a mais genérica (12 acessos, para na primeira). O tipo de item pesa mais que o documento; a prioridade pesa mais que o indicador.
D17:L0303 | — [SAP Learning, Warehouse Process Types](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-warehouse-process-types)
D17:L0304 | **3.3 Veículo, TU, pátio e porta**
D17:L0305 | - ENT-14. Transportation unit (TU) = menor unidade carregável; vehicle = um ou mais TUs, opcional. Criação manual, automática pela entrega do ERP ou vinda de SAP TM/LE-TRA. Entregas são atribuídas à TU manual ou automaticamente.
D17:L0306 | — [SAP Learning, Planning Shipping and Receiving](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/planning-the-shipping-and-receiving-of-products)
D17:L0307 | - ENT-15. Sequência típica no pátio: chegada no checkpoint > vaga > porta > checkpoint > saída. O status de chegada é pré-requisito dos movimentos. — [SAP Learning, Managing Shipping and Receiving](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/managing-shipping-and-receiving)
D17:L0308 | - ENT-16. \[LEGADO\] Status do item “Assign Transportation Unit”: Not relevant, Not started, Completed; consolidado no cabeçalho. Com atribuição em processamento ou concluída, a entrega trava para mudança direta de TU.
D17:L0309 | — [SAP Help, Yard e entregas](https://help.sap.com/saphelp_ewm91/helpdata/en/bb/9f2442974f5133e10000000a155106/content.htm)
D17:L0310 | - ENT-17. Agendamento de docas (Dock Appointment Scheduling): janelas com capacidade em número de veículos, período de replanejamento restrito, antecedência de chegada, autoatendimento da transportadora e duração calculada (pacotes x tempo por pacote + tempo fixo). Pode ser independente ou integrado.
D17:L0311 | — [SAP Learning, Managing Shipping and Receiving](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/managing-shipping-and-receiving)
D17:L0312 | - ENT-18. \[S/4 2023\] Possível cancelar partida de checkpoint lançada por engano, com reflexo em TM. — [SAP Community, EWM 2023](https://blogs.sap.com/t5/supply-chain-management-blogs-by-members/practical-insights-into-new-features-of-sap-ewm-in-s-4hana-2023/ba-p/13662040).
D17:L0313 | Advanced Shipping and Receiving dispensa a TU na integração com TM; no decentralized, desde S/4HANA 2023. — [SAP Learning, Planning Shipping and Receiving](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/planning-the-shipping-and-receiving-of-products)
D17:L0314 | - ENT-19. \[LEGADO\] Regime de trânsito aduaneiro: a entrega fica bloqueada até liberação da autoridade; descarga e entrada só com status “Not Relevant” ou “Released”. — [SAP Help, Transit Procedure](https://help.sap.com/saphelp_ewm93/helpdata/en/58/cecb53ad377114e10000000a174cb4/content.htm)
D17:L0315 | **3.4 HUs e descarga**
D17:L0316 | - ENT-20. A HU pode vir do ASN, ser criada no ERP, ou ser criada no EWM automaticamente pela packaging specification; o sistema verifica se o tipo de HU é permitido no depósito. — [SAP Learning, Processing Goods Receipt](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-goods-receipt)
D17:L0317 | - ENT-21. \[S/4 2022\] Embalagem automática por UPB em Change Inbound Deliveries e nas transações RF de descarga e recebimento de HU. — [SAP Blogs, EWM 2022 What’s New](https://blogs.sap.com/2022/10/30/sap-extended-warehouse-management-in-sap-s-4hana-2022-whats-new/)
D17:L0318 | - ENT-22. \[LEGADO\] Descarga simples: só muda status da entrega/HU. Descarga complexa: tarefas de HU da porta para staging, desconsolidação ou inspeção. A entrada pode ser lançada antes do fim da descarga.
D17:L0319 | — [SAP Help, Loading and Unloading](https://help.sap.com/saphelp_ewm700_ehp02/helpdata/en/14/c8cb53ad377114e10000000a174cb4/content.htm)
D17:L0320 | - ENT-23. \[LEGADO\] Status atualizados pelas tarefas: **Unloading** (confirmação porta/TU > staging), **Putaway Planning** (criação de tarefa para o interior) e **Putaway** (confirmação no storage type final). Cancelar ou devolver à área de recebimento reverte Unloading e Putaway Planning.
D17:L0321 | — [SAP Help, Updating the Inbound Delivery](https://help.sap.com/saphelp_ewm900/helpdata/en/4f/4143e5dd89535be10000000a421937/content.htm)
D17:L0322 | **3.5 Registro de entrada (goods receipt posting)**
D17:L0323 | - ENT-24. Entrada explícita: por entrega; por transação física (busca por pedido, porta etc., com troca de quantidade, embalagem, série e lote); ou pela TU inteira no pátio.
D17:L0324 | — [SAP Learning, Outlining Goods Receipt Processes](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-goods-receipt-processes-in-sap-ewm)
D17:L0325 | - ENT-25. Entrada implícita: a confirmação da primeira tarefa lança a entrada no EWM e no ERP. — [SAP Learning, Outlining Goods Receipt Processes](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-goods-receipt-processes-in-sap-ewm)
D17:L0326 | - ENT-26. A comunicação ao ERP pode ser por tarefa ou só ao concluir a entrada/armazenagem. A segunda opção reduz documentos, mas cria diferença temporária de saldo entre sistemas; com ROD/AFS, a primeira quase dobra os documentos.
D17:L0327 | — [SAP Learning, Outlining Goods Receipt Processes](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-goods-receipt-processes-in-sap-ewm)
D17:L0328 | - ENT-27. \[S/4 1909+\] Opção de proibir criação de tarefa antes da entrada, por tipo de documento. — [SAP Learning, Outlining Goods Receipt Processes](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-goods-receipt-processes-in-sap-ewm)
D17:L0329 | - ENT-28. \[Emb, S/4 2020 FPS01+\] Entrada síncrona sem entrega de entrada, lançada no Inventory Management, com criação automática da tarefa de armazenagem.
D17:L0330 | — [SAP Learning, Outlining Goods Receipt Processes](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-goods-receipt-processes-in-sap-ewm)
D17:L0331 | - ENT-29. \[Emb\] Restrições da entrada síncrona em compras: sem devolução usando as HUs do documento original, sem numeração externa de HU, sem embalar item serializado ou com avaliação separada (valuation units) no app Post Goods Movement.
D17:L0332 | — [SAP Learning, Posting GR for Embedded EWM](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/posting-goods-receipt-for-embedded-ewm)
D17:L0333 | - ENT-30. \[S/4 2023\] Estorno da entrada de HUs de produção mesmo após armazenagem final. — [SAP Community, EWM 2023](https://blogs.sap.com/t5/supply-chain-management-blogs-by-members/practical-insights-into-new-features-of-sap-ewm-in-s-4hana-2023/ba-p/13662040)
D17:L0334 | **3.6 Diferenças, tolerância e entrega parcial**
D17:L0335 | - ENT-31. \[LEGADO\] Tolerâncias de falta e de sobra em percentual, herdadas do documento de referência e não alteráveis na entrega; reverificadas a cada mudança de quantidade, com aviso; indicador de sobra ilimitada.
D17:L0336 | — [SAP Help, Tolerance Check](https://help.sap.com/saphelp_ewm91/helpdata/en/47/4c844de8b51dcfe10000000a42189b/content.htm)
D17:L0337 | - ENT-32. \[LEGADO\] Verificação bloqueante de sobra contra pedido (status DTL): resultado negativo impede a entrada; usuário autorizado pode aprovar, rechecar ou redefinir. — [SAP Help, Overdelivery Tolerance](https://help.sap.com/saphelp_ewm2007/helpdata/en/46/d73744ec491515e10000000a114a6b/content.htm).
D17:L0338 | \[SECUNDÁRIO\] Não vem ativa por padrão: exige ativar o status DTL e os papéis de quantidade PQTOT/PPQTOT; status 8 = Not OK, 6 = OK. — [SAP Community, Tolerance Check](https://community.sap.com/t5/supply-chain-management-blog-posts-by-members/setting-up-tolerance-check-in-ewm/ba-p/13416334)
D17:L0339 | - ENT-33. \[LEGADO\] Process codes de ajuste: sem ajuste (só registra motivo); ajusta a quantidade da entrega; ajusta entrega e quantidade transferida, com divisão (split) da entrega. Exemplo: 100 avisadas, 90 recebidas, 10 passam a nova entrega.
D17:L0340 | — [SAP Help, Delivery Quantity Adjustment](https://help.sap.com/saphelp_ewm2007/helpdata/en/f9/f2644205d86255e10000000a155106/content.htm)
D17:L0341 | - ENT-34. \[LEGADO\] A diferença é atribuída a um parceiro responsável e enviada ao ERP; ajuste só com status Completion “Not Started” ou “Partially Completed”. Aumento pode exigir autorização especial.
D17:L0342 | — [SAP Help, Delivery Quantity Adjustment](https://help.sap.com/saphelp_ewm2007/helpdata/en/f9/f2644205d86255e10000000a155106/content.htm)
D17:L0343 | - ENT-35. Sobra na embalagem de entrada exige código de exceção (process code DIFF, contexto PPT, passo A0); falta pode permanecer na HU original ou ser lançada como diferença.
D17:L0344 | — [SAP Learning, Stock-Specific Units of Measure](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-stock-specific-units-of-measure)
D17:L0345 | - ENT-36. Contagem implícita: diferença informada com exceção na confirmação da tarefa. Contagem explícita: em work center, com documento de inspeção. Efeito esperado: entrega ajustada no EWM e no ERP, e entrada já lançada corrigida.
D17:L0346 | — [SAP Learning, Counting](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/counting-as-quality-management-process)
D17:L0347 | **3.7 Lote, validade e série na entrada**
D17:L0348 | - ENT-37. O lote deve existir antes do registro de entrada; pode vir do ERP ou ser criado na entrega. Na entrega só se mantêm data de produção, validade (SLED) e país de origem; as demais características, no cadastro do lote.
D17:L0349 | — [SAP Learning, Processing Batches](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-batches)
D17:L0350 | - ENT-38. Características podem ser alteradas durante a inspeção de qualidade. — [SAP Learning, Processing Batches](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-batches)
D17:L0351 | - ENT-39. \[SECUNDÁRIO\] Criação de lote configurável: manual, sem criação, ou em segundo plano com número externo (do fornecedor) ou interno. — [SAP Press, Batch Management](https://blog.sap-press.com/batch-management-with-sap-ewm)
D17:L0352 | - ENT-40. \[LEGADO\] Validade: compara a data com a vida útil mínima restante; negativa bloqueia a entrada (status “DSL Ck Remaining Shelf”), com aprovação manual possível. — [SAP Help, BBD/Expiration Date](https://help.sap.com/saphelp_snc70/helpdata/EN/46/d7dfbeb94e1d21e10000000a1553f6/content.htm).
D17:L0353 | \[SECUNDÁRIO\] Opções: não verificar; bloquear com liberação manual; bloquear sem liberação. — [SAP Press, Batch Management](https://blog.sap-press.com/batch-management-with-sap-ewm)
D17:L0354 | - ENT-41. Séries vindas do ERP são copiadas e editáveis até a entrada; se faltarem, são exigidas conforme o perfil. Séries provisórias (iniciadas por $) devem ser trocadas na desconsolidação e não atualizam o ERP.
D17:L0355 | — [SAP Learning, Employing Serial Numbers](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/employing-serial-numbers)
D17:L0356 | **3.8 Devoluções**
D17:L0357 | - ENT-42. \[LEGADO\] Entrega de devolução com categoria de item RET, status próprios, inspeção criada automaticamente e desdobramentos: recusa na inspeção visual, armazenagem, sucata, transferência, remanufatura ou devolução.
D17:L0358 | — [SAP Help, Returns Type](https://help.sap.com/saphelp_ewm93/helpdata/en/b3/cdcb53ad377114e10000000a174cb4/content.htm)
D17:L0359 | - ENT-43. \[Emb, SECUNDÁRIO\] Desde S/4HANA 1709, devolução de cliente passa por Advanced Returns Management (ARM); no decentralized não é obrigatório (nota 2938308). Exemplo: estoque passa de R7 para R2 após a decisão.
D17:L0360 | — [SAP Blogs, ARM e embedded EWM](https://blogs.sap.com/2021/07/08/advanced-return-management-integration-to-sap-s-4-hana-embedded-ewm-2020/)
D17:L0361 | - ENT-44. \[S/4 2022\] Devolução de cliente em Advanced Shipping and Receiving, com sucata, armazenagem, devolução a fornecedor/outro centro/cliente e passagem de não avaliado a avaliado.
D17:L0362 | — [SAP Blogs, EWM 2022 What’s New](https://blogs.sap.com/2022/10/30/sap-extended-warehouse-management-in-sap-s-4hana-2022-whats-new/)
D17:L0363 | ### Inferências da pesquisa (não são da SAP)
D17:L0364 | - Para importados, ENT-19 (trava aduaneira), ENT-37 (país de origem) e DM-22 (Customs Blocked Stock) formam o conjunto mínimo a prever no desenvolvimento.
D17:L0365 | - ENT-26 é o trade-off central da interface com o SAP: granularidade em tempo real contra volume de documentos.
D17:L0366 | ### Não verificado
D17:L0367 | - Tabela completa de status da entrega (ex.: valores de Goods Receipt, Completion, Blocked) em S/4HANA: não verificada.
D17:L0368 | - Bloqueio por qualidade: ver seção 4. Conferência cega (blind receipt): não verificada em fonte.
D17:L0369 | ## 4. Qualidade na entrada
D17:L0370 | ### Síntese
D17:L0371 | O embedded usa diretamente o QM do S/4HANA; o decentralized usa o Quality Inspection Engine (QIE), integrável ao QM do ERP. A decisão de uso dispara ação logística e define o destino.
D17:L0372 | ### Requisitos e fatos com fonte
D17:L0373 | - QM-01. Tipos de objeto de inspeção (inspection object type, IOT) — [SAP Learning, Using QM in SAP EWM](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/using-quality-management-in-sap-ewm):
D17:L0374 | | IOT | Objeto | Disponibilidade |
D17:L0375 | | --- | --- | --- |
D17:L0376 | | 1 | Inspeção preliminar da entrega | só EWM em SCM, até 9.5 |
D17:L0377 | | 2 | Contagem da entrada (sempre 100%) | decentralized |
D17:L0378 | | 3 | Devolução | ambos; embedded com ARM |
D17:L0379 | | 4 | Produto/lote na entrada | ambos |
D17:L0380 | | 5 | Produto/lote interno ao armazém | ambos |
D17:L0381 | | 6 | Inspeção preliminar de HU (boa/ruim, manual por RF) | decentralized |
D17:L0382 | | 7 | Defeitos no armazém | embedded desde 2020; decentralized desde 2023 |
D17:L0383 | - QM-02. Regra de inspeção: propriedades (material, grupo de qualidade, fornecedor), tipo (amostra, 100% ou nenhuma), decisões, constatações e ações. Obrigatória no decentralized; dispensada no embedded desde 1909.
D17:L0384 | — [SAP Learning, Using QM in SAP EWM](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/using-quality-management-in-sap-ewm)
D17:L0385 | - QM-03. Ações após a decisão: armazenar, sucatear, transferir ou devolver ao fornecedor, gerando documentos e tarefas. — [SAP Learning, Using QM in SAP EWM](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/using-quality-management-in-sap-ewm). Também inspeção adicional.
D17:L0386 | — [SAP Learning, Mapping Quality Inspection](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/mapping-quality-inspection-processes)
D17:L0387 | - QM-04. Amostragem: sem 100%, só a amostra é inspecionada e o restante pode ser armazenado antes da decisão. — [SAP Learning, Ensuring Product Quality](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/ensuring-product-quality)
D17:L0388 | - QM-05. Modificação dinâmica: histórico define nível de qualidade e estágio, que ajustam severidade e probabilidade da próxima inspeção. — [SAP Learning, Ensuring Product Quality](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/ensuring-product-quality)
D17:L0389 | - QM-06. Agrupamento de estoques em um lote de inspeção por produto/lote ou produto/lote/documento de referência; se o agrupamento for por produto/lote/documento de referência e o lote já estiver aceito, o novo item vai direto a estoque livre; se rejeitado, abre-se nova inspeção.
D17:L0390 | — [SAP Learning, Ensuring Product Quality](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/ensuring-product-quality)
D17:L0391 | - QM-07. Decisão parcial: por HU ou por parte do lote; o estoque deve estar em posição de work center. — [SAP Learning, Integrating ERP QM and QIE](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/integrating-erp-qm-and-qie)
D17:L0392 | - QM-08. Divisão física da amostra: não dividir (padrão), só na criação, ou na criação e na mudança de tamanho. Origem do lote 17 e tipo de amostra 10 na integração externa. — [SAP Learning, Integrating ERP QM and QIE](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/integrating-erp-qm-and-qie)
D17:L0393 | - QM-09. Bloqueio de recebimento por fornecedor, por produto ou por combinação (quality info record), com efeito de ignorar, avisar ou impedir. — [SAP Learning, Controlling Goods Receipt](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/controlling-goods-receipt)
D17:L0394 | - QM-10. Acceptance sampling: inspeção antes da entrada, que fica travada até a decisão; resultado livre, com restrição (ex.: vai para estoque bloqueado) ou proibido. — [SAP Learning, Controlling Goods Receipt](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/controlling-goods-receipt)
D17:L0395 | - QM-11. Presampling em produção interna: decisão antes da entrada, que define o tipo de estoque, sem impedir totalmente a entrada. — [SAP Learning, Controlling Goods Receipt](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/controlling-goods-receipt)
D17:L0396 | - QM-12. Inspeção recorrente: próxima data (LOBM\_QNDAT) = data de produção, ou de criação do lote, + intervalo; rotina move para qualidade os lotes com data de inspeção ultrapassada; aceito recalcula, rejeitado dispara ação.
D17:L0397 | — [SAP Learning, Recurring Inspections](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/creating-internal-and-recurring-inspections)
D17:L0398 | - QM-13. \[S/4 2022\] Certificado de qualidade na entrega, com decisão de uso travada até a chegada; pular inspeção (novo no decentralized); lote de inspeção por item (embedded). — [SAP Blogs, EWM 2022 What’s New](https://blogs.sap.com/2022/10/30/sap-extended-warehouse-management-in-sap-s-4hana-2022-whats-new/)
D17:L0399 | - QM-14. \[S/4 2021\] Divisão da amostra e cálculo do tamanho da amostra. — [SAP Blogs, EWM 2021 What’s New](https://blogs.sap.com/2021/10/14/sap-extended-warehouse-management-in-sap-s-4hana-2021-whats-new/)
D17:L0400 | ### Inferências da pesquisa (não são da SAP)
D17:L0401 | - Para produto importado, QM-10 (inspeção antes da entrada) e QM-13 (certificado) atendem controle documental de fornecedor; exigem dono definido na área de qualidade.
D17:L0402 | ### Não verificado
D17:L0403 | - Catálogo padrão de códigos de decisão: não verificado; a fonte indica que são configuráveis. — [SAP Learning, Using QM in SAP EWM](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/using-quality-management-in-sap-ewm)
D17:L0404 | ## 5. Armazenagem (putaway), slotting e controle de fluxo
D17:L0405 | ### Síntese
D17:L0406 | A posição é achada em cascata configurável (storage type > seção > bin type > regra de armazenagem > capacidade). O fluxo em várias etapas é resolvido por controle orientado a processo (POSC) e ajustado pelo layout físico (LOSC), ambos somente com HU.
D17:L0407 | ### Requisitos e fatos com fonte
D17:L0408 | **5.1 Determinação do destino**
D17:L0409 | - PUT-01. Sequência na criação da tarefa: quantidade (HU ou paletização) > sequência de storage types > seção (opcional) > bin type (opcional) > regra de armazenagem > capacidade (opcional).
D17:L0410 | — [SAP Learning, Configuring Direct Putaway](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-direct-putaway)
D17:L0411 | - PUT-02. Parâmetros da busca de storage type: depósito (único obrigatório), putaway control indicator, WPT, classificação de quantidade, stock type, tipo de estoque (normal/ordem/projeto), uso (consignação/subcontratado), party entitled to dispose, hazard rating 1 e 2.
D17:L0412 | — [SAP Learning, Configuring Direct Putaway](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-direct-putaway)
D17:L0413 | - PUT-03. Busca primeiro a entrada totalmente preenchida; depois segue uma access strategy definida pelo cliente. — [SAP Learning, Configuring Direct Putaway](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-direct-putaway)
D17:L0414 | - PUT-04. Ativada a verificação de seção, trocar o destino para seção não permitida gera erro. — [SAP Learning, Configuring Direct Putaway](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-direct-putaway)
D17:L0415 | - PUT-05. Sem posição adequada, segue para a próxima combinação. Prioridades (padrão: storage type alta, seção média, bin type baixa) ou pontos de avaliação (EvlWhseItem) alteram a ordem.
D17:L0416 | — [SAP Learning, Configuring Direct Putaway](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-direct-putaway)
D17:L0417 | **5.2 Estratégias padrão** — [SAP Learning, Applying Putaway Rules](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-putaway-rules)
D17:L0418 | | ID | Estratégia | Regra |
D17:L0419 | | --- | --- | --- |
D17:L0420 | | PUT-06 | Manual entry | Sistema não determina posição; usuário informa na criação ou confirmação |
D17:L0421 | | PUT-07 | Fixed storage bin | Posições pré-atribuídas ao produto; várias permitidas; máximo por storage type ou produto (produto prevalece); atribuição e remoção automáticas possíveis |
D17:L0422 | | PUT-08 | General storage | Uma posição por seção, quants misturados |
D17:L0423 | | PUT-09 | Addition to existing stock | Prefere posição com o mesmo produto e capacidade; senão, próxima vazia; contraria FIFO |
D17:L0424 | | PUT-10 | Empty bin | Próxima posição vazia; indicado para porta-paletes e estantes |
D17:L0425 | | PUT-11 | Bulk storage | Bloco dividido em fileiras; máximo por pilhas x altura, conforme bin type + tipo de HU + indicador do produto; HU obrigatória |
D17:L0426 | | PUT-12 | Pallet storage | Posição seccionada dinamicamente por tipo de HU; seções somem ao esvaziar |
D17:L0427 | | PUT-13 | Near fixed picking bin | Reserva próxima à posição fixa; padrão busca só no mesmo corredor (extensível) |
D17:L0428 | | PUT-14 | Flexible storage | Posições criadas sob demanda em área livre e apagadas ao esvaziar |
D17:L0429 | - PUT-15. Bulk: bloqueio de novas entradas após a primeira retirada e/ou após N dias da primeira entrada, liberado quando a fileira esvazia. — [SAP Learning, Applying Putaway Rules](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-putaway-rules)
D17:L0430 | - PUT-16. As estratégias devem ser extensíveis por ponto de saída (BAdIs de /SCWM/ES\_CORE\_PTS). — [SAP Learning, Applying Putaway Rules](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-putaway-rules)
D17:L0431 | **5.3 Slotting e rearranjo**
D17:L0432 | - PUT-17. Slotting calcula, a partir de dados de produto, embalagem e demanda: putaway control indicator (sempre), quantidade máxima no storage type, seção e bin types (opcionais). — [SAP Learning, Performing Slotting](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-slotting)
D17:L0433 | - PUT-18. Três modos de gravação: simular; gravar como planejado; gravar e ativar. Só valores ativos afetam a operação. — [SAP Learning, Performing Slotting](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-slotting)
D17:L0434 | - PUT-19. Classificação ABC por tarefas confirmadas; e slotting por machine learning, que aprende com os cadastros existentes (só indicadores de entrada, retirada e seção). — [SAP Learning, Performing Slotting](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-slotting)
D17:L0435 | - PUT-20. \[LEGADO\] Regras de bin type: peso máximo, fator de capacidade, volume, dimensão simples, dimensão com rotação no eixo Z (2 orientações), com rotação e tombamento (6 orientações), e combinações com peso.
D17:L0436 | — [SAP Help, Bin Type Determination Rules](https://help.sap.com/saphelp_ewm2007/helpdata/en/43/9558ae97053b5be10000000a422035/content.htm)
D17:L0437 | - PUT-21. \[LEGADO\] Rearrangement: compara posição atual e ideal por índice, propõe destino só se melhorar, e cria tarefa, onda ou execução em segundo plano. — [SAP Help, Rearrangement](https://help.sap.com/saphelp_snc70/helpdata/EN/9c/872041c877f623e10000000a155106/content.htm)
D17:L0438 | **5.4 Controle orientado a processo (process-oriented storage control, POSC)**
D17:L0439 | - PUT-22. Etapas de entrada, em ordem fixa: descarregar > contar > desconsolidar > inspecionar > VAS > armazenar. Só com HU. — [SAP Learning, Process-Oriented Storage Control](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-process-oriented-storage-control)
D17:L0440 | - PUT-23. Etapas externas são livres para o cliente, ligadas a etapas internas fixas; cada etapa define criação automática da próxima tarefa, criação da tarefa de produto, tempo, destino e WPT.
D17:L0441 | — [SAP Learning, Process-Oriented Storage Control](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-process-oriented-storage-control)
D17:L0442 | - PUT-24. Na entrada, o storage process vem do WPT da entrega. — [SAP Learning, Process-Oriented Storage Control](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-process-oriented-storage-control)
D17:L0443 | **5.5 Desconsolidação (deconsolidation)**
D17:L0444 | - PUT-25. HU mista vai a desconsolidação quando os destinos têm grupos diferentes; HU de um só produto segue direto. — [SAP Learning, Process-Oriented Storage Control](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-process-oriented-storage-control)
D17:L0445 | - PUT-26. \[LEGADO\] Gatilhos: áreas de atividade diferentes; mesma área com consolidation groups diferentes; ou número máximo de tarefas por HU excedido (ex.: limite 10 na HU recebida e 5 na HU de armazenagem). Atingido o limite, o sistema propõe fechar a HU.
D17:L0446 | — [SAP Help, Deconsolidation](https://help.sap.com/saphelp_ewm900/helpdata/en/a5/38da4023a28631e10000000a1550b0/content.htm)
D17:L0447 | **5.6 Controle orientado a layout (layout-oriented storage control, LOSC)**
D17:L0448 | - PUT-27. Quando o caminho direto não é possível, a tarefa original fica em espera e o sistema cria tarefas intermediárias, atualizando a origem até o destino ficar acessível. Só com HU.
D17:L0449 | — [SAP Learning, Layout-Oriented Storage Control](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/understanding-layout-oriented-storage-control)
D17:L0450 | - PUT-28. Chaves: storage types de origem/destino, HU inteira/vazia/parcial, grupo de tipo de HU; resultado: storage type, seção e posição intermediários e WPT.
D17:L0451 | — [SAP Learning, Layout-Oriented Storage Control](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/understanding-layout-oriented-storage-control)
D17:L0452 | - PUT-29. Precedência: POSC é determinado antes; LOSC valida e insere passos. — [SAP Learning, Layout-Oriented Storage Control](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/understanding-layout-oriented-storage-control)
D17:L0453 | **5.7 Confirmação**
D17:L0454 | - PUT-30. Tarefa de armazenagem exige confirmação de quantidade e destino, com obrigatoriedade parametrizada por storage type ou automática por WPT; diferença exige código de exceção e reduz a entrega ou vira perda.
D17:L0455 | — [SAP Learning, Processing Goods Receipt](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-goods-receipt)
D17:L0456 | - PUT-31. Tarefas são agrupadas em warehouse orders por regras com filtros, limites e ordenação, com regra padrão para o que sobrar. — [SAP Learning, Processing Goods Receipt](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-goods-receipt)
D17:L0457 | ### Inferências da pesquisa (não são da SAP)
D17:L0458 | - Mínimo viável para um CD de paletes: PUT-01 a 05, PUT-07, 09, 10, 11 e POSC simplificado (descarga > conferência > armazenagem). Slotting, LOSC e flexible storage podem ser fases posteriores; decisão depende do perfil do CD, não disponível nesta pesquisa.
D17:L0459 | ### Não verificado
D17:L0460 | - Limite de vagas de busca (search width) e regras completas de “Near to Fixed Bin”: não verificados.
D17:L0461 | ## 6. Cross-docking
D17:L0462 | ### Síntese
D17:L0463 | Há variantes planejadas (decididas antes da chegada) e oportunistas (decididas no recebimento ou na liberação da saída); várias dependem de sistemas externos.
D17:L0464 | ### Requisitos e fatos com fonte
D17:L0465 | - XD-01. Planejado: transportation cross-docking (por rota, gera duas entregas e mantém a propriedade do centro emissor até a saída final); supplier cross-docking (exige BAdI); merchandise distribution (cross-docking direto ou flow-through com reembalagem, orientado a recebedor ou a produto).
D17:L0466 | — [SAP Learning, Applying Cross-Docking](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-cross-docking)
D17:L0467 | - XD-02. Oportunista pelo EWM: ao criar a tarefa de armazenagem, procura saída com mesmo produto, lote e quantidade, desvia direto para a expedição e armazena o excedente; funciona também no sentido inverso. Depende de product group/type e de dois BAdIs.
D17:L0468 | — [SAP Learning, Applying Cross-Docking](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-cross-docking)
D17:L0469 | - XD-03. Pick from goods receipt e push deployment: espera configurável antes de armazenar (putaway delay); exigem ERP + APO + CRM + EWM. — [SAP Learning, Applying Cross-Docking](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-cross-docking)
D17:L0470 | - XD-04. \[LEGADO\] Exceção em cross-docking pode ajustar entrada e saída ao mesmo tempo, conforme process code por tipo de item. — [SAP Help, Exception Handling in CD](https://help.sap.com/saphelp_ewm900/helpdata/en/47/da66a138793c85e10000000a42189c/content.htm)
D17:L0471 | ### Inferências da pesquisa (não são da SAP)
D17:L0472 | - XD-02 é a variante replicável sem dependência de planejamento externo.
D17:L0473 | ### Não verificado
D17:L0474 | - Disponibilidade de cada variante por release S/4HANA: a fonte não informa. Não verificado.
D17:L0475 | ## 7. Exceções e correções na entrada
D17:L0476 | ### Síntese
D17:L0477 | Toda exceção é um código configurável por contexto e etapa, que registra motivo e dispara ação automática.
D17:L0478 | ### Requisitos e fatos com fonte
D17:L0479 | - EXE-01. O código deve ser vinculado a contexto de negócio (business context) e etapa de execução (desktop/RF, origem/destino), limitando a lista oferecida ao operador. — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L0480 | - EXE-02. Ações possíveis: ajustar entrega, criar inventário, bloquear posição ou HU, gerar alerta, disparar workflow, buscar nova posição, disparar reposição. — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L0481 | - EXE-03. Código interno (acionado pelo sistema) deve apontar para código externo, onde ficam as ações. — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L0482 | - EXE-04. Códigos relevantes à entrada:
D17:L0483 | | Código | Uso | Fonte |
D17:L0484 | | --- | --- | --- |
D17:L0485 | | DIFD | Diferença imputada à entrega de entrada; corrige entrega e registro de entrada | [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling) |
D17:L0486 | | DIFW | Perda imputada ao armazém; vai para conta de diferenças | [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling) |
D17:L0487 | | CHBD | Trocar posição de destino (process code) \[LEGADO\] | [SAP Help, bloqueio de posições](https://help.sap.com/saphelp_ewm2007/helpdata/en/46/d4ef3ff74b1825e10000000a1553f6/content.htm) |
D17:L0488 | | WTCA | Cancelar tarefa (process code) \[LEGADO\] | [SAP Help, bloqueio de posições](https://help.sap.com/saphelp_ewm2007/helpdata/en/46/d4ef3ff74b1825e10000000a1553f6/content.htm) |
D17:L0489 | | MCAP | Gargalo de capacidade em MFS; suspende novas tarefas | [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling) |
D17:L0490 | - EXE-05. BIDP e BIDF (falta parcial/total na posição) são de retirada, mas recriam tarefa e podem bloquear posição e gerar inventário. — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L0491 | - EXE-06. \[LEGADO\] Aprovação manual e redefinição de violação de tolerância ou de validade em dois pontos: manutenção da entrega e entrada física.
D17:L0492 | — [SAP Help, Overdelivery Tolerance](https://help.sap.com/saphelp_ewm2007/helpdata/en/46/d73744ec491515e10000000a114a6b/content.htm), [SAP Help, BBD/Expiration Date](https://help.sap.com/saphelp_snc70/helpdata/EN/46/d7dfbeb94e1d21e10000000a1553f6/content.htm)
D17:L0493 | ### Inferências da pesquisa (não são da SAP)
D17:L0494 | - A distinção DIFD/DIFW (culpa do fornecedor x perda interna) é requisito de negócio, não só técnico: define cobrança e conta contábil.
D17:L0495 | ### Não verificado
D17:L0496 | - Perfil de usuário para códigos de exceção e lista completa entregue pela SAP: não verificados.
D17:L0497 | ## 8. Edições e releases (transversal)
D17:L0498 | ### Síntese
D17:L0499 | A SAP separa Basic e Extended (Advanced) por depósito e por licença, mas a lista oficial item a item não foi obtida nesta pesquisa.
D17:L0500 | ### Requisitos e fatos com fonte
D17:L0501 | - ED-01. \[SECUNDÁRIO\] Embedded tem versões Basic (incluída na licença S/4HANA) e Extended (licença EWM), definidas por warehouse number e alteráveis. — [SAP Blogs, Embedded EWM Overview](https://blogs.sap.com/2020/01/19/s-4hana-embedded-extended-warehouse-management-ewm-overview/)
D17:L0502 | - ED-02. \[SECUNDÁRIO, consultoria\] Basic: entrada, saída, estoque, inventário, movimentos internos, produção, qualidade. Extended acrescenta: ondas, pátio, VAS, kitting, JIT, cross-docking, gestão de mão de obra, slotting, faturamento e MFS completo. Decentralized sempre com funcionalidade completa.
D17:L0503 | — [LeverX, Basic vs. Advanced](https://leverx.com/en-us/blog/sap-ewm-basic-vs-advanced)
D17:L0504 | - ED-03. Embedded existe desde S/4HANA 1610. EWM em SCM termina na 9.5, com manutenção até 31/12/2025. — [SAP Learning, Differentiating WM Solutions](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/differentiating-the-sap-solutions-for-warehouse-management)
D17:L0505 | - ED-04. LE-WM clássico tinha direito de uso até o fim de 2025; o sucessor Stock Room Management não cobre pátio, cross-docking, VAS, ondas nem gestão de tarefas e recursos.
D17:L0506 | — [SAP Learning, Differentiating WM Solutions](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/differentiating-the-sap-solutions-for-warehouse-management)
D17:L0507 | - ED-05. Restrições por release: notas SAP 1606493, 3376453 e 3376455. — [SAP Learning, Differentiating WM Solutions](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/differentiating-the-sap-solutions-for-warehouse-management)
D17:L0508 | ### Inferências da pesquisa (não são da SAP)
D17:L0509 | - Pela lista ED-02, itens deste catálogo que tendem a ser Extended: pátio (EST-36 a 38, ENT-15), slotting (PUT-17 a 21) e cross-docking (XD). Confirmar na Feature Scope Description do release.
D17:L0510 | ### Não verificado
D17:L0511 | - Feature Scope Description oficial (2021 a 2025) não consultada; classificação Basic/Extended de POSC, LOSC e desconsolidação: não verificada.
D17:L0512 | - Novidades de EWM no S/4HANA 2025 para entrada: não verificadas; a busca só localizou roteiro de demonstração.
D17:L0513 | # SAP EWM standard: processos de saída, processos internos, inventário físico e tratamento de exceções
D17:L0514 | **Como ler estas notas**
D17:L0515 | - Cada item é um comportamento funcional do padrão SAP escrito para virar requisito. IDs: OUT (saída), INT (interno), INV (inventário), EXC (exceções), EDI (edição/licença).
D17:L0516 | - Procedência da versão: páginas `learning.sap.com` são dos cursos de EWM em S/4HANA (a página não informa a release exata, salvo quando indicado). Páginas `help.sap.com/saphelp_ewm…` são do EWM em plataforma SCM (versões 7.0 a 9.4, e “2007”), antecessor funcional; estão marcadas como **\[help SCM-EWM\]**.
D17:L0517 | Que o comportamento seja idêntico no S/4HANA 2021-2025 é **não verificado** nesses itens.
D17:L0518 | - As páginas foram lidas por ferramenta que devolve extrato, não o HTML bruto. Nomes técnicos (transações, códigos) devem ser reconferidos antes de citação formal.
D17:L0519 | - “WT” = tarefa de depósito (warehouse task); “WO” = ordem de depósito (warehouse order); “ODO” = ordem de entrega de saída (outbound delivery order); “HU” = unidade de manuseio (handling unit); “TU” = unidade de transporte (transportation unit); “PI” = inventário físico (physical inventory).
D17:L0520 | ## 1. Processos de saída (outbound)
D17:L0521 | ### Síntese
D17:L0522 | A saída no EWM é orientada por documento: entrega do ERP → ODO → onda (opcional) → WT → WO → embalagem/staging/carga → saída de mercadoria → entrega final devolvida ao ERP.
D17:L0523 | O que diferencia um WMS desse porte são os motores configuráveis (estratégia de retirada, regra de criação de WO, modelo de onda, cartonização, determinação de rota/porta) e a sincronização de quantidade com o ERP quando algo falta.
D17:L0524 | ### Requisitos e fatos com fonte
D17:L0525 | #### 1.1 Documentos, status e fluxo
D17:L0526 | - OUT-01. O sistema deve receber a entrega de saída (outbound delivery) do ERP quando o depósito é gerido pelo WMS. No EWM embutido (embedded) a ODO nasce diretamente; não existe a solicitação de entrega de saída (outbound delivery request, ODR). No descentralizado a ODR é opcional desde a versão 9.5.
D17:L0527 | — [SAP Learning, Goods Issue Process](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-the-goods-issue-process-in-sap-ewm)
D17:L0528 | - OUT-02. A ODO é a solicitação de depósito (warehouse request) e a base da carga de trabalho.
D17:L0529 | Ao ser criada/salva, deve: mapear dados do ERP, enriquecê-los com a configuração, determinar o tipo de processo de depósito (warehouse process type) por item, atribuir onda e, opcionalmente, determinar posição aproximada de origem (rough bin determination), porta, área de staging e rota.
D17:L0530 | — [SAP Learning, Processing Goods for Shipping](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-goods-for-shipping)
D17:L0531 | - OUT-03. O tipo de processo por item é obrigatório para picking (categoria 2, retirada, com atividade como PICK); o perfil de integridade da ODO pode bloquear item sem tipo de processo.
D17:L0532 | — [SAP Learning, Goods Issue Process](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-the-goods-issue-process-in-sap-ewm)
D17:L0533 | - OUT-04. A entrega final (outbound delivery) é um terceiro documento, criado no fim do processo; leva a baixa ao ERP, que gera documento de estoque e contábil. — [SAP Learning, Processing Goods for Shipping](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-goods-for-shipping)
D17:L0534 | - OUT-05. A ODO deve evoluir de status com a execução **\[help SCM-EWM 9.4\]**: primeira WT de produto criada = Picking Planning; primeira WT de picking confirmada = Picking; WT de carga confirmada = Loading. Para estoque não embalado levado direto a posição de porta ou TU, a página traz o status “Unloading” (sic).
D17:L0535 | — [SAP Help 9.4, Updating the ODO](https://help.sap.com/doc/saphelp_ewm94/9.4/en-US/63/c9cb53ad377114e10000000a174cb4/content.htm)
D17:L0536 | - OUT-06. O progresso da entrega deve ser exibido por etapa (Pick, Pack, Stage, Load, Goods Issue) e o da TU por marco (Arrival, At Door, Loading Started, Loading Completed, Departure), em semáforo. Deve mostrar também HUs totais/carregadas/a carregar/a embalar e WTs de picking abertas/confirmadas.
D17:L0537 | WT de picking aberta força “parcialmente concluído” mesmo que o status do documento diga concluído **\[help SCM-EWM 9.4\]**. — [SAP Help 9.4, Progress Monitoring](https://help.sap.com/saphelp_ewm94/helpdata/en/ca/5f1f52cf1dbd64e10000000a423f68/content.htm)
D17:L0538 | - OUT-07. Bloqueio por planejamento de transporte: status “Blocked (Transp. Plan)” em cabeçalho e item impede execução enquanto não chega o resultado do planejamento; a configuração pode permitir liberação manual **\[help SCM-EWM 9.1\]**.
D17:L0539 | — [SAP Help 9.1, Transportation Integration](https://help.sap.com/saphelp_ewm91/helpdata/en/0a/03c175481e4b08ac605c586bc7bc68/content.htm)
D17:L0540 | - OUT-08. Entrega não verificada (unchecked) deve ser recebida só para visualização, sem processamento; ao virar verificada (checked), o ERP exclui a anterior e envia nova **\[help SCM-EWM 9.1\]**.
D17:L0541 | — [SAP Help 9.1, Outbound Deliveries EWM-ERP](https://help.sap.com/saphelp_ewm91/helpdata/en/3a/c90441e2c7ee6fe10000000a1550b0/content.htm)
D17:L0542 | - OUT-09. Pedido de alteração de quantidade vindo do ERP deve ser aceito se o processamento não começou e rejeitado, com retorno da rejeição, se já começou **\[help SCM-EWM 9.1\]**.
D17:L0543 | — [SAP Help 9.1, Outbound Deliveries EWM-ERP](https://help.sap.com/saphelp_ewm91/helpdata/en/3a/c90441e2c7ee6fe10000000a1550b0/content.htm)
D17:L0544 | - OUT-10. Entrega direta de saída (direct outbound delivery order), criada no WMS e replicada ao ERP: cenários de venda balcão, consumo por centro de custo/ordem/elemento PEP, sucateamento, entregas imediatas e montagem de kits. Usa verificação de disponibilidade própria (no ERP, APO ou EWM).
D17:L0545 | Restrições: sem divisão, sem gestão de crédito, sem kit-to-order, sem mensagens de retorno do ERP para o EWM. — [SAP Learning, Direct Outbound Deliveries](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/creating-direct-outbound-deliveries)
D17:L0546 | - OUT-11. Confirmação de disponibilidade parcial deve abrir diálogo com quantidade solicitada, disponível e data, e reduzir a quantidade da entrega ao confirmado. — [SAP Learning, Direct Outbound Deliveries](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/creating-direct-outbound-deliveries)
D17:L0547 | - OUT-12. As faixas de numeração para documentos criados no WMS (inclusive divisões) não podem se sobrepor às do ERP. — [SAP Learning, Direct Outbound Deliveries](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/creating-direct-outbound-deliveries)
D17:L0548 | #### 1.2 Tarefas de depósito (warehouse tasks)
D17:L0549 | - OUT-13. WT cobre picking, putaway, movimento interno, mudança de estoque, entrada e saída; pode ser criada manual ou automaticamente, com ou sem documento de referência, e precisa ser confirmada (quantidade, produto, posição de destino).
D17:L0550 | — [SAP Learning, Processing Goods for Shipping](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-goods-for-shipping)
D17:L0551 | - OUT-14. Dois tipos: WT de produto (product WT) para movimento simples origem-destino e WT de HU (HU WT) para mercadoria embalada e fluxos de várias etapas. — [SAP Learning, Processing Goods for Shipping](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-goods-for-shipping)
D17:L0552 | - OUT-15. Categorias de processo: 1 putaway, 2 retirada, 3 movimento interno, 5 lançamento de entrada, 6 lançamento de saída, 7 mudança de estoque. As categorias 5 a 7 são WTs sem WO, com numeração própria, e servem de documento de material do EWM.
D17:L0553 | — [SAP Learning, Posting Changes and Stock Transfers](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/performing-posting-changes-and-stock-transfers)
D17:L0554 | - OUT-16. Número de série pré-determinado na entrega limita a confirmação àquele número; WT cancelada libera a reserva; série não confirmada em negação de picking fica marcada como inválida e não gera nova WT **\[help SCM-EWM 7.0\]**.
D17:L0555 | — [SAP Help 7.0, Serial Numbers for WT Creation](https://help.sap.com/saphelp_ewm70/helpdata/en/af/c9cb53ad377114e10000000a174cb4/content.htm)
D17:L0556 | #### 1.3 Ordens de depósito e regras de criação (warehouse order creation rule, WOCR)
D17:L0557 | - OUT-17. A WO é o pacote executável para um operador; agrupa WTs ou itens de inventário. — [SAP Learning, Creating Warehouse Orders](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-warehouse-orders)
D17:L0558 | - OUT-18.
D17:L0559 | Algoritmo de criação: (1) disparo por liberação de onda ou criação direta de WT; (2) ordenação; (3) agrupamento por área de atividade; (4) determinação da regra; (5) filtro de item; (6) grupo de consolidação; (7) filtro de subtotal; (8) limites e geração da WO, com HUs de picking; (9) próxima regra até esgotar os itens.
D17:L0560 | — [SAP Learning, Creating Warehouse Orders](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-warehouse-orders)
D17:L0561 | - OUT-19. Categorias de criação: grupo de consolidação, caminho de picking (pick path), pick-pack-pass, carga/descarga, inventário físico. — [SAP Learning, Creating Warehouse Orders](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-warehouse-orders)
D17:L0562 | - OUT-20.
D17:L0563 | Parâmetros da regra: filtro de item (peso, volume, tempo de processamento, rota, mín./máx.), filtro de subtotal, limites, ordenação de entrada, ordenação dentro da WO, perfil de embalagem (packing profile), perfil de embalagem de expedição, tempo de preparação, destino (tipo/seção/posição do centro de trabalho), processo de armazenagem, determinação de centro de trabalho.
D17:L0564 | — [SAP Learning, Creating Warehouse Orders](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-warehouse-orders)
D17:L0565 | - OUT-21. Ordenação com até 15 campos, crescente ou decrescente. — [SAP Learning, Creating Warehouse Orders](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-warehouse-orders)
D17:L0566 | - OUT-22. Limites: ao exceder o máximo, a WO fecha e outra abre; depois verificam-se os mínimos, e WTs que não os atingem seguem para a próxima regra. — [SAP Learning, Creating Warehouse Orders](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-warehouse-orders)
D17:L0567 | - OUT-23. Perfil de embalagem: algoritmo simples, complexo ou BAdI; criar HU ou só propor; dividir WT nunca, só se maior que a maior HU, ou sempre; pular WT que não cabe; checar comprimento/largura/altura.
D17:L0568 | — [SAP Learning, Creating Warehouse Orders](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-warehouse-orders)
D17:L0569 | - OUT-24. A regra é atribuída por área de atividade, por área + atividade (várias, com sequência de busca) ou diretamente no tipo de processo. — [SAP Learning, Creating Warehouse Orders](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-warehouse-orders)
D17:L0570 | - OUT-25. Regras de contingência fixas: UNDE (sobras das regras do cliente), DEF (sem regra atribuída; WTs da mesma WO devem compartilhar área de atividade, fila e solicitação ou grupo de consolidação) e MFS (uma WT por padrão).
D17:L0571 | — [SAP Learning, Creating Warehouse Orders](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-warehouse-orders)
D17:L0572 | - OUT-26. Log de criação de WO ativável por depósito, com filtro de usuário, severidade e prazo de retenção, para diagnosticar por que uma regra foi aplicada. — [SAP Learning, Creating Warehouse Orders](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-warehouse-orders)
D17:L0573 | #### 1.4 Gestão de ondas (wave management)
D17:L0574 | - OUT-27. Onda agrupa itens de solicitações de saída, mudança de estoque ou transferência; itens de entrada não entram em onda. Um item pode ser dividido entre ondas. — [SAP Learning, Combining Items in Waves](https://learning.sap.com/courses/resource-management-in-sap-ewm/combining-items-in-waves)
D17:L0575 | - OUT-28. Modelo de onda (wave template): método de liberação (automático, imediato, manual), tipo de onda (monitoramento), categoria de onda (filtro na WOCR), atribuição permitida após liberação, controle de negação de posição, intervalo de nova tentativa em minutos e configuração de picking em duas etapas.
D17:L0576 | — [SAP Learning, Combining Items in Waves](https://learning.sap.com/courses/resource-management-in-sap-ewm/combining-items-in-waves)
D17:L0577 | - OUT-29. Opções do modelo (uma ou mais): hora de corte, hora de liberação, início/fim de picking, início/fim de embalagem, fim de staging, fim da onda, calendário, grupo/área de staging, atividade especial, modo de priorização e perfil de capacidade.
D17:L0578 | — [SAP Learning, Combining Items in Waves](https://learning.sap.com/courses/resource-management-in-sap-ewm/combining-items-in-waves)
D17:L0579 | - OUT-30. Atribuição automática: exige modelos, condições de determinação, registros de condição e indicador no tipo de processo; é disparada na criação/alteração da solicitação. — [SAP Learning, Combining Items in Waves](https://learning.sap.com/courses/resource-management-in-sap-ewm/combining-items-in-waves)
D17:L0580 | - OUT-31. Regra de escolha: a opção com término mais próximo do término planejado do item, sem ultrapassá-lo, e com horários de bloqueio e liberação no futuro. Se já passaram, usa a próxima opção possível, que pode terminar depois.
D17:L0581 | O término planejado vem da saída planejada do pátio ou, na falta, da data de início da saída de mercadoria. — [SAP Learning, Combining Items in Waves](https://learning.sap.com/courses/resource-management-in-sap-ewm/combining-items-in-waves)
D17:L0582 | - OUT-32. Onda existente compatível recebe o item; se estourar a capacidade, cria-se outra com a mesma opção. O perfil de capacidade também limita ondas paralelas. Onda já liberada não recebe itens, salvo configuração.
D17:L0583 | — [SAP Learning, Combining Items in Waves](https://learning.sap.com/courses/resource-management-in-sap-ewm/combining-items-in-waves)
D17:L0584 | - OUT-33. Status I (inicial) e H (retida/bloqueada); bloqueada não é liberada automaticamente. — [SAP Learning, Combining Items in Waves](https://learning.sap.com/courses/resource-management-in-sap-ewm/combining-items-in-waves)
D17:L0585 | - OUT-34. Ações: bloquear/desbloquear, mesclar (só não liberadas e com mesmo status), atribuir/desatribuir (antes do bloqueio e da liberação), dividir, excluir, simular liberação com visão de carga e liberar a partir da simulação.
D17:L0586 | — [SAP Learning, Combining Items in Waves](https://learning.sap.com/courses/resource-management-in-sap-ewm/combining-items-in-waves)
D17:L0587 | - OUT-35. Liberação pode ser repetida, por exemplo quando faltou estoque na primeira. Pode gerar WOs já bloqueadas e pode enviar a onda a um subsistema. O histórico fica em log de liberação.
D17:L0588 | — [SAP Learning, Combining Items in Waves](https://learning.sap.com/courses/resource-management-in-sap-ewm/combining-items-in-waves)
D17:L0589 | - OUT-36. Outras origens de onda: job com variantes (/SCWM/R\_WAVE\_PLAN\_BACKGROUND, sem registros de condição) e criação por TU. — [SAP Learning, Applying Wave Management](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-wave-management)
D17:L0590 | #### 1.5 Picking em duas etapas (two-step picking)
D17:L0591 | - OUT-37. Etapa 1 (withdrawal) retira a quantidade total de várias entregas para armazenagem intermediária; etapa 2 (allocation) distribui às entregas. Cada etapa gera WTs próprias. — [SAP Learning, Two-Step Picking](https://learning.sap.com/courses/resource-management-in-sap-ewm/implementing-two-step-picking)
D17:L0592 | - OUT-38. Controle por depósito, por produto, por modelo de onda ou por onda. A distribuição pode ser liberada manualmente, em segunda hora do modelo ou na confirmação da retirada. — [SAP Learning, Two-Step Picking](https://learning.sap.com/courses/resource-management-in-sap-ewm/implementing-two-step-picking)
D17:L0593 | - OUT-39. O sistema pode combinar picking direto e em duas etapas por item da onda conforme o estoque; há ainda confirmação combinada (combined picking) de várias WTs do mesmo material e posição.
D17:L0594 | — [SAP Learning, Two-Step Picking](https://learning.sap.com/courses/resource-management-in-sap-ewm/implementing-two-step-picking)
D17:L0595 | #### 1.6 Estratégias de retirada (stock removal strategies)
D17:L0596 | - OUT-40. Duas decisões separadas: onde procurar (sequência de busca de tipos de depósito) e como ordenar (regra de retirada). — [SAP Learning, Goods Issue Process](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-the-goods-issue-process-in-sap-ewm)
D17:L0597 | - OUT-41. Entradas da busca: depósito (obrigatório), indicador de duas etapas, indicador de controle de retirada do produto, grupo de tipo de processo, tipo de estoque, classificação de quantidade, estoque de venda/projeto, uso do estoque e classes de perigo 1 e 2.
D17:L0598 | Uma estratégia de acesso (access strategy) repete a busca com campos em branco. — [SAP Learning, Goods Issue Process](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-the-goods-issue-process-in-sap-ewm)
D17:L0599 | - OUT-42. Tipos são pesquisados um a um até haver estoque suficiente; num grupo de tipos de depósito, todos os quants são reunidos antes de ordenar. — [SAP Learning, Goods Issue Process](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-the-goods-issue-process-in-sap-ewm)
D17:L0600 | - OUT-43. Regra com até 30 campos de ordenação, crescente ou decrescente. Pode ser fixada no tipo de depósito, prevalecendo sobre a da sequência de busca. — [SAP Learning, Stock Removal Strategies](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-the-stock-removal-strategies)
D17:L0601 | - OUT-44. Campos dinâmicos: posição fixa vazia, itens e quantidade em aberto por posição, itens por corredor (só MFS), pontuação de determinação de estoque, estoque positivo.
D17:L0602 | — [SAP Learning, Stock Removal Strategies](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-the-stock-removal-strategies)
D17:L0603 | - OUT-45. FIFO: data (ou data/hora) de entrada mais antiga. FIFO estrito (stringent FIFO): o mesmo critério sobre um grupo de tipos de depósito. LIFO: data mais recente.
D17:L0604 | — [SAP Learning, Stock Removal Strategies](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-the-stock-removal-strategies)
D17:L0605 | - OUT-46. Validade (SLED, equivalente a FEFO): menor vida útil restante primeiro, por tipo ou grupo de tipos. — [SAP Learning, Stock Removal Strategies](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-the-stock-removal-strategies)
D17:L0606 | - OUT-47. Parciais primeiro (partial quantities first): classifica a quantidade por especificação de embalagem ou unidade alternativa e usa duas regras de ordenação. Objetivo: no máximo um palete aberto por tipo de depósito. Não exige HU.
D17:L0607 | — [SAP Learning, Stock Removal Strategies](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-the-stock-removal-strategies)
D17:L0608 | - OUT-48. Por quantidade (large/small quantities): a classificação direciona para sequências de busca diferentes (pequena para área fracionada, palete cheio para reserva).
D17:L0609 | — [SAP Learning, Stock Removal Strategies](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-the-stock-removal-strategies)
D17:L0610 | - OUT-49. Posição fixa (fixed bin): usa a posição do cadastro do produto; se o tipo aceita disponível negativo, cria WT mesmo sem estoque e depende do ressuprimento. — [SAP Learning, Stock Removal Strategies](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-the-stock-removal-strategies)
D17:L0611 | - OUT-50. Unidade preferencial por último (preferred UoM last): retira antes os quants em unidade diferente da preferencial; exige unidade específica de estoque (stock-specific UoM).
D17:L0612 | — [SAP Learning, Stock Removal Strategies](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-the-stock-removal-strategies)
D17:L0613 | - OUT-51. O padrão **não** otimiza a combinação (ex.: escolher o quant cuja quantidade melhor casa com o pedido); requer BAdI. — [SAP Learning, Stock Removal Strategies](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/applying-the-stock-removal-strategies)
D17:L0614 | #### 1.7 Lotes (batch)
D17:L0615 | - OUT-52. O EWM não tem determinação de lote própria: ou o ERP atribui o lote, ou envia só os critérios e o EWM escolhe o melhor quant que os atenda pela estratégia de retirada (parâmetro BatchDetEW).
D17:L0616 | — [SAP Learning, Batch Managed Products](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-batch-managed-products)
D17:L0617 | - OUT-53. Lote definido no pedido de venda: um só, sem divisão, e o saldo não atendido não é mais suprido. Determinado na entrega: divide em quantos lotes forem necessários e mantém o pedido aberto se faltar.
D17:L0618 | — [SAP Learning, Batch Managed Products](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-batch-managed-products)
D17:L0619 | - OUT-54. O lote deve existir antes do lançamento da entrada; no EWM embutido há um único cadastro de lote, sem replicação. — [SAP Learning, Processing Batches](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-batches)
D17:L0620 | #### 1.8 Falta de estoque no picking (pick denial, bin denial, short pick)
D17:L0621 | - OUT-55. Negação de picking (pick denial): ao criar WT, compara a quantidade solicitada com a da WT; se difere, dispara o tratamento configurado. Causas: negação de posição ou estoque insuficiente. É ativada por depósito e por tipo de processo **\[help SCM-EWM 2007\]**.
D17:L0622 | — [SAP Help 2007, Pick Denial](https://help.sap.com/saphelp_ewm2007/helpdata/en/f4/119b41a934a509e10000000a155106/content.htm)
D17:L0623 | - OUT-56. Resultados possíveis: nenhuma ação, ou ajuste da solicitação à quantidade separada com aviso ao ERP conforme configuração. Interativo: usuário aceita ou troca a ação. Em job: ocorre conforme configuração, com registro no log da onda **\[help SCM-EWM 2007\]**.
D17:L0624 | — [SAP Help 2007, Pick Denial](https://help.sap.com/saphelp_ewm2007/helpdata/en/f4/119b41a934a509e10000000a155106/content.htm)
D17:L0625 | - OUT-57. O aviso ao ERP leva o código de exceção e um indicador de que a mudança veio de negação de picking, permitindo novo suprimento por outro local; a entrega de reposição recebe prioridade de onda **\[help SCM-EWM 9.1\]**.
D17:L0626 | — [SAP Help 9.1, Outbound Deliveries EWM-ERP](https://help.sap.com/saphelp_ewm91/helpdata/en/3a/c90441e2c7ee6fe10000000a1550b0/content.htm)
D17:L0627 | - OUT-58. Controle de negação no modelo de onda: manter o item na onda, removê-lo para reatribuição, ou criar já uma WT com outra posição de origem. — [SAP Learning, Combining Items in Waves](https://learning.sap.com/courses/resource-management-in-sap-ewm/combining-items-in-waves)
D17:L0628 | - OUT-59. Separação a menor (short pick): registrar a quantidade real, confirmar a WT com diferença e então criar nova WT para o saldo ou encerrar; no encerramento a entrega é ajustada à quantidade separada e o picking passa de Partially Completed a Completed **\[help SCM-EWM 2007\]**.
D17:L0629 | — [SAP Help 2007, Handling Differences When Picking](https://help.sap.com/saphelp_ewm2007/helpdata/en/bf/b88041ec77020de10000000a1550b0/content.htm)
D17:L0630 | - OUT-60. Ajuste de quantidade da entrega por código de processo (process code), em três tipos: só registrar; ajustar; ajustar a entrega e também a quantidade transferida, gerando divisão. Na ODO, ajusta-se à maior entre carregada, embalada e em picking planejado.
D17:L0631 | Aumento pode ser proibido ou exigir autorização especial **\[help SCM-EWM 9.1\]**. — [SAP Help 9.1, Delivery Quantity Adjustment](https://help.sap.com/saphelp_ewm91/helpdata/en/4f/5778408e844675e10000000a42189d/content.htm)
D17:L0632 | - OUT-61. Ajuste em massa de itens da ODO para zero ou para o separado, pelo monitor **\[help SCM-EWM 9.1\]**. — [SAP Help 9.1, Delivery Quantity Adjustment](https://help.sap.com/saphelp_ewm91/helpdata/en/4f/5778408e844675e10000000a42189d/content.htm)
D17:L0633 | #### 1.9 Etapas pick, pack, stage, load
D17:L0634 | - OUT-62. Controle de armazenagem orientado a processo (process-oriented storage control): etapas de saída em ordem fixa: retirada, serviço de valor agregado, embalagem, staging, carga. Só funciona com HU.
D17:L0635 | — [SAP Learning, Process-Oriented Storage Control](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-process-oriented-storage-control)
D17:L0636 | - OUT-63. Por etapa configura-se: criação automática da próxima WT, WT de produto ou HU, tempos para planejamento de mão de obra, destino (fixo ou por regra) e tipo de processo. Na saída, o processo vem da WOCR.
D17:L0637 | — [SAP Learning, Process-Oriented Storage Control](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-process-oriented-storage-control)
D17:L0638 | #### 1.10 Centro de trabalho de embalagem (packing work center)
D17:L0639 | - OUT-64. Funções **\[help SCM-EWM 9.4\]**: criar, reembalar, desembalar, desconsolidar, alterar HU; HU dentro de HU; reembalar quantidade parcial; adicionar material de embalagem auxiliar; lançar diferença.
D17:L0640 | — [SAP Help 9.4, Packing in the Work Center](https://help.sap.com/doc/saphelp_ewm94/9.4/en-US/f2/e53a521fea116be10000000a423f68/content.htm)
D17:L0641 | - OUT-65. Ações sobre a HU: pesar, fechar, devolver ao estoque (putback), excluir, esvaziar, agregar. Leitura por scanner, balança conectada, impressão de documentos **\[help SCM-EWM 9.4\]**.
D17:L0642 | — [SAP Help 9.4, Packing in the Work Center](https://help.sap.com/doc/saphelp_ewm94/9.4/en-US/f2/e53a521fea116be10000000a423f68/content.htm)
D17:L0643 | - OUT-66. Lista de trabalho filtrável por posição, HU, entrega; terminal vinculado ao centro de trabalho; padrões configuráveis (posição, código de exceção, propor HU de destino, propor embalagem, numeração externa); abas visíveis por centro **\[help SCM-EWM 9.4\]**.
D17:L0644 | — [SAP Help 9.4, Packing in the Work Center](https://help.sap.com/doc/saphelp_ewm94/9.4/en-US/f2/e53a521fea116be10000000a423f68/content.htm)
D17:L0645 | - OUT-67. Embalagem por RF: a HU de destino é proposta pelo grupo de consolidação; no modo manual o usuário informa a HU, mas o sistema ainda valida o grupo **\[help SCM-EWM 2007\]**. — [SAP Help 2007, RF Packing](https://help.sap.com/saphelp_ewm2007/helpdata/en/cd/8c3d415addf923e10000000a155106/content.htm)
D17:L0646 | #### 1.11 Planejamento de cartonização (cartonization planning)
D17:L0647 | - OUT-68. Gera HUs de expedição planejadas (planned shipping HUs, PSHU), sem existência física, usadas como modelo no picking ou embalagem; aceitam aninhamento e edição manual. — [SAP Learning, Planning Cartonization](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/planning-cartonization)
D17:L0648 | - OUT-69. Momento: por ODO, por onda ou na criação da WO, conforme o perfil de processo. — [SAP Learning, Planning Cartonization](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/planning-cartonization)
D17:L0649 | - OUT-70. Parâmetros do algoritmo: dividir item, checar dimensões, nível máximo de enchimento (%), limite de iterações. — [SAP Learning, Planning Cartonization](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/planning-cartonization)
D17:L0650 | - OUT-71. Algoritmos: SAP1 (heurística que minimiza o número de HUs; não é otimização real), SAP2 (Package Builder, desde o EWM 9.5: paletes cheios de um produto, depois camadas de um produto, depois camadas mistas) ou próprio via BAdI.
D17:L0651 | — [SAP Learning, Planning Cartonization](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/planning-cartonization)
D17:L0652 | - OUT-72. Monitoração de PSHU por documento, onda, parceiro, remessa, rota, com totais de peso e volume; exclusão em massa das obsoletas. — [SAP Learning, Planning Cartonization](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/planning-cartonization)
D17:L0653 | #### 1.12 Rota, staging, porta, TU, veículo e pátio
D17:L0654 | - OUT-73. Rota pode vir do ERP (SD) ou ser determinada no WMS (guia de rotas SCM), com regra de precedência configurável; no EWM embutido só a partir do S/4HANA 2022. Limites por validade, condição de expedição, grupo de transporte, peso, volume, dimensão.
D17:L0655 | — [SAP Learning, Routes, Staging Areas and Doors](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/setting-up-the-determination-of-routes-staging-areas-and-doors)
D17:L0656 | - OUT-74. Staging (grupo, área, baia) e porta são determinados na criação ou alteração da entrega. Critérios de saída: rota, calendário de partida, grupo de determinação, sequência, recebedor; com transporte integrado, também transportadora, meio de transporte e tipo de HU.
D17:L0657 | — [SAP Learning, Routes, Staging Areas and Doors](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/setting-up-the-determination-of-routes-staging-areas-and-doors)
D17:L0658 | - OUT-75. Porta tem direção (entrada, saída, ambas), é ligada a uma posição e a áreas de staging próximas. — [SAP Learning, Routes, Staging Areas and Doors](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/setting-up-the-determination-of-routes-staging-areas-and-doors)
D17:L0659 | - OUT-76. TU é a menor unidade carregável; veículo reúne uma ou mais TUs e seu uso é opcional. Criação manual, automática pela entrega, pelo cockpit de expedição ou pelo sistema de transporte.
D17:L0660 | — [SAP Learning, Shipping and Receiving](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/planning-the-shipping-and-receiving-of-products)
D17:L0661 | - OUT-77. Pátio (yard): pontos de controle, vagas e portas como posições; cada movimento é uma WT; sem gestão de pátio ativa, registram-se só chegada e partida. — [SAP Learning, Shipping and Receiving](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/planning-the-shipping-and-receiving-of-products)
D17:L0662 | - OUT-78. Cockpit de expedição (shipping cockpit): planejamento (criar TU, alocar ODOs por peso, volume e tempo, porta, staging, ondas) e execução, com gráfico de ocupação de peso e volume.
D17:L0663 | — [SAP Learning, Managing Shipping and Receiving](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/managing-shipping-and-receiving)
D17:L0664 | - OUT-79. Ações na TU **\[help SCM-EWM 9.4\]**: alterar transportadora/embalagem só antes da chegada no ponto de controle; atribuir porta; chegada e partida (ponto de controle e porta); iniciar e concluir carga; lacres (número, datas, papel) editáveis até a partida. Marcos têm reversão.
D17:L0665 | — [SAP Help 9.4, Shipping Cockpit Execution](https://help.sap.com/saphelp_ewm94/helpdata/en/8b/5c1f52cf1dbd64e10000000a423f68/content.htm)
D17:L0666 | - OUT-80. “Loading Completed” exige todas as entregas da TU totalmente carregadas; partida do ponto de controle pode lançar partida da porta e saída de mercadoria automaticamente, conforme configuração **\[help SCM-EWM 9.4\]**.
D17:L0667 | — [SAP Help 9.4, Shipping Cockpit Execution](https://help.sap.com/saphelp_ewm94/helpdata/en/8b/5c1f52cf1dbd64e10000000a423f68/content.htm)
D17:L0668 | - OUT-81. Agendamento de docas (Dock Appointment Scheduling): duração = volumes × tempo por volume + tempo fixo do veículo; escolha automática do ponto de carga; transportadora agenda e vê só os próprios horários.
D17:L0669 | — [SAP Learning, Shipping and Receiving](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/planning-the-shipping-and-receiving-of-products)
D17:L0670 | - OUT-82. Expedição avançada (advanced shipping and receiving), sem TU para integração com TM, disponível no descentralizado desde o S/4HANA 2023. — [SAP Learning, Shipping and Receiving](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/planning-the-shipping-and-receiving-of-products)
D17:L0671 | #### 1.13 Carga, saída de mercadoria (goods issue) e estorno
D17:L0672 | - OUT-83. Carga simples (muda status da entrega ou HU) ou complexa (com WT). A saída pode ser lançada com ou sem carga, por entrega, TU ou veículo; o lançamento cria a entrega final, se ainda não existir **\[help SCM-EWM 7.0\]**.
D17:L0673 | — [SAP Help 7.02, Loading and Unloading](https://help.sap.com/saphelp_ewm700_ehp02/helpdata/en/14/c8cb53ad377114e10000000a174cb4/content.htm)
D17:L0674 | - OUT-84. Estorno: a entrega final deve sofrer estorno da saída e ser excluída antes de cancelar o picking. — [SAP Community, Cancel Picking](https://blogs.sap.com/2021/08/23/ewm-cancel-picking-cancel-outbound-process/) (blog de comunidade, S/4HANA 1909 embutido)
D17:L0675 | - OUT-85. Cancelar picking (/SCWM/CANCPICK) solta o estoque da entrega e gera WT de devolução, em segundo plano (estratégia de putaway) ou com destino manual; depois a quantidade do item é zerada e a ODO encerrada. ODO com WT não pode ser excluída.
D17:L0676 | — [SAP Community, Cancel Picking](https://blogs.sap.com/2021/08/23/ewm-cancel-picking-cancel-outbound-process/)
D17:L0677 | - OUT-86. Entrega final só pode ser cancelada se não estiver “In Transit” **\[help SCM-EWM 9.1\]**. — [SAP Help 9.1, Outbound Deliveries EWM-ERP](https://help.sap.com/saphelp_ewm91/helpdata/en/3a/c90441e2c7ee6fe10000000a1550b0/content.htm)
D17:L0678 | - OUT-87. Fatura antes da saída de mercadoria, por rota, impressa no depósito, individual ou por TU **\[help SCM-EWM 9.1\]**.
D17:L0679 | — [SAP Help 9.1, Outbound Deliveries EWM-ERP](https://help.sap.com/saphelp_ewm91/helpdata/en/3a/c90441e2c7ee6fe10000000a1550b0/content.htm); detalhes em S/4HANA: [SAP Learning, Direct Outbound Deliveries](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/creating-direct-outbound-deliveries)
D17:L0680 | #### 1.14 Divisão de entrega (delivery split)
D17:L0681 | - OUT-88. Gatilhos: rotas distintas entre itens ou divisão manual. Só quantidade separada vai ao subitem; se a carga começou, a parcela precisa estar totalmente carregada. Saída de mercadoria por subitem. Desfazer exige excluir antes a entrega final **\[help SCM-EWM 2007\]**.
D17:L0682 | — [SAP Help 2007, Delivery Split](https://help.sap.com/saphelp_ewm2007/helpdata/en/43/9e4a19b0564255e10000000a1553f7/content.htm)
D17:L0683 | - OUT-89. A divisão é comunicada ao ERP e o WMS define a numeração **\[help SCM-EWM 9.1\]**.
D17:L0684 | Na divisão tardia (via código de processo ou exclusão de item), a TU não é herdada pela nova ODO: [SAP Help 9.1, Transportation Integration](https://help.sap.com/saphelp_ewm91/helpdata/en/0a/03c175481e4b08ac605c586bc7bc68/content.htm).
D17:L0685 | — [SAP Help 9.1, Outbound Deliveries EWM-ERP](https://help.sap.com/saphelp_ewm91/helpdata/en/3a/c90441e2c7ee6fe10000000a1550b0/content.htm)
D17:L0686 | #### 1.15 Kits (kitting)
D17:L0687 | - OUT-90. Kit não é dado mestre no EWM: estrutura vem dos itens da entrega, com especificação de embalagem. Regras: entrega sempre completa, mesma data, mesmo depósito, preço no cabeçalho, proporção fixa recalculada quando a quantidade muda.
D17:L0688 | — [SAP Learning, Kitting in EWM](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/kitting-in-ewm). Kits aninhados não são suportados: [SAP Learning, Value-Added Services](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-value-added-services)
D17:L0689 | - OUT-91. Kit sob pedido (kit-to-order), três variantes: no centro de trabalho com ordem VAS, no centro de trabalho sem ordem VAS, ou durante o picking (com item de cabeçalho do kit gerado na HU de picking).
D17:L0690 | — [SAP Learning, Kitting in EWM](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/kitting-in-ewm)
D17:L0691 | - OUT-92. Kit para estoque (kit-to-stock): iniciado por ordem de produção no ERP ou por ordem VAS no EWM, com ou sem lista técnica; gera entrega de entrada do kit e de saída dos componentes. Desmontagem (reverse kitting) só pelo EWM.
D17:L0692 | — [SAP Learning, Kitting in EWM](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/kitting-in-ewm)
D17:L0693 | #### 1.16 Documentos e impressão
D17:L0694 | - OUT-93. Conhecimento/romaneio rodoviário (road waybill, modelos Europa/CMR e EUA/VICS) e lista de carga (loading list), por TU ou veículo; impressão automática (ex.: na saída de mercadoria) ou manual; impressora e formulário por depósito, meio de transporte ou transportadora **\[help SCM-EWM 9.4\]**.
D17:L0695 | — [SAP Help 9.4, Print Forms in Shipping and Receiving](https://help.sap.com/saphelp_ewm94/helpdata/en/4c/cf85aa7b2f404ebc9c6614bf7a1ed3/content.htm)
D17:L0696 | - OUT-94. Documentos de HU: conteúdo com séries, etiqueta de produto perigoso, etiqueta de HU, etiqueta de expedição, WTs da HU, etiqueta de série. Disparo ao salvar HU ou confirmar WT; reimpressão manual; determinação por condição **\[help SCM-EWM 2007\]**.
D17:L0697 | — [SAP Help 2007, Printing HU Documents](https://help.sap.com/saphelp_ewm2007/helpdata/en/35/803d41d19bf623e10000000a155106/content.htm)
D17:L0698 | ### Inferências da pesquisa (não são da SAP)
D17:L0699 | - Para desenvolvimento interno, os motores de maior custo provável são WOCR, ondas e retirada: são tabelas de decisão com sequência de busca, ordenação e limites, não telas. Recomenda-se modelá-los como regras parametrizáveis desde o início.
D17:L0700 | - A consistência com o ERP (ajuste de quantidade, divisão, estorno, numeração) aparece em quase todo desvio; o contrato de integração precisa cobrir essas mensagens, não só o fluxo feliz.
D17:L0701 | - Cartonização e retirada padrão são heurísticas. Uma solução própria não precisa de otimizador matemático para ter paridade funcional nesses dois pontos.
D17:L0702 | - “Unloading” em OUT-05 parece erro de redação da página SAP (esperado seria Loading); não usar como requisito.
D17:L0703 | ### Não verificado
D17:L0704 | - Lista completa dos tipos de status da ODO com códigos (DPI, DGI, DWM etc.) e valores: **não verificado**; as buscas só levaram a notas com prévia.
D17:L0705 | - Tolerância de lote, status de lote, vida útil mínima por cliente na saída: **não verificado**.
D17:L0706 | - Pick-pack-pass em detalhe (passagem entre zonas): só o nome da categoria foi confirmado.
D17:L0707 | - Nota de entrega e lista de picking em papel: não encontrados nas páginas lidas.
D17:L0708 | - Documentos fiscais brasileiros (NF-e, CT-e, MDF-e) não aparecem em nenhuma fonte lida; os conhecimentos padrão são CMR e VICS.
D17:L0709 | ## 2. Processos internos
D17:L0710 | ### Síntese
D17:L0711 | O padrão cobre ressuprimento em quatro métodos gerais mais peças de caixa para produção, movimentos sem documento, reorganização por slotting, mudanças de estoque com ou sem movimento físico, sucateamento e serviços de valor agregado.
D17:L0712 | A lógica de cálculo do ressuprimento está bem documentada e pode ser copiada quase diretamente como regra de negócio.
D17:L0713 | ### Requisitos e fatos com fonte
D17:L0714 | #### 2.1 Ressuprimento (replenishment)
D17:L0715 | - MOV-01. Campos de controle: quantidade mínima, máxima e, opcional, quantidade mínima de ressuprimento, por produto no tipo de depósito ou na posição. Preenchidos manualmente ou por slotting.
D17:L0716 | — [SAP Learning, Replenishment Methods](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-replenishment-methods)
D17:L0717 | - MOV-02. Cada tipo de depósito define quais métodos aceita; a configuração decide se gera WT imediata ou só a solicitação, que pode ser agendada em onda ou à noite.
D17:L0718 | — [SAP Learning, Ad Hoc Movements and Replenishment](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/performing-ad-hoc-movements-and-replenishment)
D17:L0719 | - MOV-03. Quadro comparativo dos métodos — [SAP Learning, Ad Hoc Movements and Replenishment](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/performing-ad-hoc-movements-and-replenishment)
D17:L0720 | | Método | Disparo | Condição | Cálculo | Arredondamento |
D17:L0721 | | --- | --- | --- | --- | --- |
D17:L0722 | | Planejado (planned) | Interativo ou job | Estoque < mínimo | Até o máximo | Para baixo, múltiplo da qtd. mín. de ressuprimento |
D17:L0723 | | Automático (automatic) | Confirmação de WT de picking, em segundo plano | Estoque < mínimo | Até o máximo | Para baixo |
D17:L0724 | | Por ordem (order-related) | Interativo ou job | Estoque < necessidade das solicitações abertas | Necessidade; pode passar do máximo | Para cima |
D17:L0725 | | Direto (direct) | Negação de posição com código de processo interno “Replenishment” | Só posição fixa | Mín./máx., supondo posição zerada | Para baixo |
D17:L0726 | - MOV-04. Ressuprimento por ordem exige nível “Storage Type” e determinação aproximada de posição no tipo de processo; o máximo deve estar cadastrado mesmo podendo ser excedido.
D17:L0727 | — [SAP Learning, Ad Hoc Movements and Replenishment](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/performing-ad-hoc-movements-and-replenishment)
D17:L0728 | - MOV-05. Direto conduzido pelo separador (picker-directed): a WT de ressuprimento aparece como próximo item da WO; só em RF e se houver estoque nos tipos permitidos.
D17:L0729 | — [SAP Learning, Ad Hoc Movements and Replenishment](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/performing-ad-hoc-movements-and-replenishment).
D17:L0730 | A SAP o indica quando a reserva fica perto do picking **\[help SCM-EWM 9.4\]**: [SAP Help 9.4, Replenishment Control](https://help.sap.com/doc/saphelp_ewm94/9.4/en-US/95/cecb53ad377114e10000000a174cb4/content.htm)
D17:L0731 | - MOV-06. Peças de caixa (crate part): usado só para abastecimento de produção — [SAP Learning, Ad Hoc Movements and Replenishment](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/performing-ad-hoc-movements-and-replenishment).
D17:L0732 | Disparo manual (/SCWM/REPL) ou automático quando o estoque da área de suprimento (PSA) cai abaixo do mínimo; gera WT ou transferência **\[help SCM-EWM 9.4\]** — [SAP Help 9.4, Crate Parts](https://help.sap.com/saphelp_ewm94/helpdata/en/a9/7252be7afc4e7cbe151b65afc30463/content.htm)
D17:L0733 | #### 2.2 Movimentos ad hoc
D17:L0734 | - MOV-07. Movimento sem documento de referência, por produto (/SCWM/ADPROD) ou por HU (/SCWM/ADHU), criando WT ou transferência interna; também pelo monitor.
D17:L0735 | — [SAP Learning, Ad Hoc Movements and Replenishment](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/performing-ad-hoc-movements-and-replenishment)
D17:L0736 | #### 2.3 Slotting e reorganização (rearrangement)
D17:L0737 | - MOV-08. Slotting determina: indicador de controle de putaway (sempre) e, opcionalmente, indicador de retirada, quantidade máxima no tipo de depósito, seção e tipo de posição. — [SAP Learning, Performing Slotting](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-slotting)
D17:L0738 | - MOV-09. Entradas: dados do produto, de embalagem e de demanda (quantidade, número de linhas, quantidade recomendada), vindos do APO, digitação ou carga em massa. Regras por técnica de condições. — [SAP Learning, Performing Slotting](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-slotting)
D17:L0739 | - MOV-10. Três modos: não salvar (análise), salvar como valores planejados (sem efeito operacional) e salvar e ativar. — [SAP Learning, Performing Slotting](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-slotting)
D17:L0740 | - MOV-11. Análise ABC baseada em WTs confirmadas, sem registros de condição; há também slotting por aprendizado de máquina, treinado no cadastro existente. — [SAP Learning, Performing Slotting](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-slotting)
D17:L0741 | - MOV-12. Reorganização: compara tipo, seção e tipo de posição atuais com os ótimos, usando índice de slotting (zero = ótimo); só propõe destino com índice menor que o atual. Mostra urgência e posições vazias.
D17:L0742 | Executa por WT (reserva destino) ou solicitação em onda (não reserva), interativo ou em segundo plano **\[help SCM-EWM 7.02\]**. — [SAP Help 7.02, Rearrangement](https://help.sap.com/saphelp_SCM700_ehp02/helpdata/en/19/cdcb53ad377114e10000000a174cb4/content.htm)
D17:L0743 | #### 2.4 Consolidação de estoque (stock consolidation)
D17:L0744 | - MOV-13. Localiza posições de baixa ocupação e destinos com o mesmo material e espaço livre, medindo por peso, volume, capacidade ou número de HUs. Parâmetros: máximo de WTs por posição a esvaziar e percentual residual aceito. O usuário escolhe propostas e gera as WTs.
D17:L0745 | — [SAP Community, Stock Consolidation](https://blogs.sap.com/2021/05/31/ewm-stock-consolidation-for-freeing-up-storage-bins/) (blog, referência à documentação 1909)
D17:L0746 | #### 2.5 Mudanças de estoque (posting changes) e transferências
D17:L0747 | - MOV-14. Muda característica do quant (ex.: livre para qualidade), produto ou lote; em regra sem mover fisicamente. Origem no ERP ou no EWM. — [SAP Learning, Posting Changes and Stock Transfers](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/performing-posting-changes-and-stock-transfers)
D17:L0748 | - MOV-15. Configuração “mudança na posição”: sempre na posição, nunca (exige WT), ou por tipo de depósito; a terceira opção exige WT só se a mudança criasse mistura proibida.
D17:L0749 | — [SAP Learning, Posting Changes and Stock Transfers](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/performing-posting-changes-and-stock-transfers)
D17:L0750 | - MOV-16. Momento do lançamento configurável: antes da WT (na origem, que precisa aceitar mistura) ou no destino. — [SAP Learning, Posting Changes and Stock Transfers](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/performing-posting-changes-and-stock-transfers)
D17:L0751 | - MOV-17. Toda mudança gera documento de material no EWM e no ERP, exceto alteração de referência de documento do estoque. A relação não é sempre 1:1.
D17:L0752 | — [SAP Learning, Posting Changes and Stock Transfers](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/performing-posting-changes-and-stock-transfers)
D17:L0753 | - MOV-18. Transferência entre depósitos do ERP: em uma etapa (movimento 311) ou duas (313/315), ou saída não planejada para depósito não gerido (/SCWM/ADGI). No embutido, alguns cenários são síncronos e dispensam entrega.
D17:L0754 | — [SAP Learning, Posting Changes and Stock Transfers](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/performing-posting-changes-and-stock-transfers)
D17:L0755 | #### 2.6 Sucateamento (scrapping)
D17:L0756 | - MOV-19. Processo completo com aviso de mudança: quantidade total, total menos saldo fixo ou parcial; WT até centro de trabalho de sucata; embalagem em contêiner; entrega de saída sem picking; baixa **\[help SCM-EWM 9.4\]**.
D17:L0757 | — [SAP Help 9.4, Scrapping](https://help.sap.com/doc/saphelp_ewm94/9.4/en-US/7c/cccb53ad377114e10000000a174cb4/content.htm)
D17:L0758 | - MOV-20. Baixa direta sem entrega, da zona de sucata ou de qualquer posição, total ou parcial, por estoque, série ou HU; movimento 551 no ERP; pode rodar em job; aceita verificação adicional por BAdI **\[help SCM-EWM 9.4\]**.
D17:L0759 | — [SAP Help 9.4, Unplanned Goods Issue](https://help.sap.com/doc/saphelp_ewm94/9.4/en-US/d6/f87c227f894ba1b2c0d697189b73c4/content.htm)
D17:L0760 | - MOV-21. No S/4HANA 2020 ou superior, saída não planejada com classificação contábil (centro de custo, ordem, PEP) para consumo, sucata ou amostra. — [SAP Learning, Direct Outbound Deliveries](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/creating-direct-outbound-deliveries)
D17:L0761 | #### 2.7 Serviços de valor agregado (value-added services, VAS)
D17:L0762 | - MOV-22. Ordem VAS vincula item de entrega (entrada ou saída) a uma especificação de embalagem; traz cabeçalho, atividades, itens e produtos auxiliares. — [SAP Learning, Value-Added Services](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-value-added-services)
D17:L0763 | - MOV-23. Três formas: com controle orientado a processo (HU), só com etapa de processo (WT de produto), ou sem processo (impressa e confirmada depois). — [SAP Learning, Setting Up VAS](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/setting-up-value-added-services)
D17:L0764 | - MOV-24. Geração automática por regra de relevância; na entrada pode aguardar o lançamento; sem especificação de embalagem não há ordem; item inconsistente adia a geração **\[help SCM-EWM 9.1\]**.
D17:L0765 | — [SAP Help 9.1, Generation of a VAS Order](https://help.sap.com/saphelp_ewm91/helpdata/en/47/ff96bc689806e3e10000000a42189c/content.htm)
D17:L0766 | - MOV-25. Status refletido no item da solicitação: Not Relevant, Generated [SAP Help 9.1, Generation of a VAS Order](https://help.sap.com/saphelp_ewm91/helpdata/en/47/ff96bc689806e3e10000000a42189c/content.htm); Relevant, In Process, Completed (inclui “Completed with Quantity Variance”) **\[help SCM-EWM 2007/9.1\]**.
D17:L0767 | — [SAP Help 2007, Updating the Request Using the VAS Order](https://help.sap.com/saphelp_ewm2007/helpdata/en/b8/4bad428e6fda11e10000000a155106/content.htm)
D17:L0768 | - MOV-26. Consumo de auxiliares: exige indicador no produto e posição vinculada ao centro de trabalho; movimentos 291/292; quantidade calculada pela especificação e ajustável. — [SAP Learning, Setting Up VAS](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/setting-up-value-added-services)
D17:L0769 | - MOV-27. Limitações do padrão: a ordem VAS não apura custo, não trava o processo físico e não confere se o material usado é o prescrito. — [SAP Learning, Setting Up VAS](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/setting-up-value-added-services)
D17:L0770 | ### Inferências da pesquisa (não são da SAP)
D17:L0771 | - A tabela MOV-03 é candidata direta a regra de negócio e caso de teste.
D17:L0772 | - MOV-27 abre espaço para uma solução própria superar o padrão (travar expedição até concluir o serviço), se o negócio precisar.
D17:L0773 | - Demanda para slotting vinda do APO não se aplica a quem não usa APO; a alternativa é digitação ou carga.
D17:L0774 | ### Não verificado
D17:L0775 | - Valores padrão de tipos de processo de ressuprimento e regras de tolerância: **não verificado**.
D17:L0776 | - Disponibilidade da consolidação de estoque por release e edição: só há a referência 1909 do blog.
D17:L0777 | - Grupos de disponibilidade (availability groups) foram citados no curso, mas a página não foi lida.
D17:L0778 | ## 3. Inventário físico (physical inventory)
D17:L0779 | ### Síntese
D17:L0780 | O padrão combina inventário periódico, contagem cíclica e contagens de oportunidade embutidas no picking e no putaway, com documento próprio, tolerância por usuário em três níveis e uma etapa separada para levar diferenças ao ERP.
D17:L0781 | ### Requisitos e fatos com fonte
D17:L0782 | #### 3.1 Procedimentos
D17:L0783 | - INV-01. Escopo por posição (todos os produtos e HUs) ou por produto (em uma ou mais posições/HUs). — [SAP Learning, Physical Inventory Process](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-the-physical-inventory-process)
D17:L0784 | - INV-02. Periódico/anual: contagem em um dia ou período curto, com possível proibição de movimentos; serve também às posições sem movimento no exercício. — [SAP Learning, Performing a Physical Inventory](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-a-physical-inventory)
D17:L0785 | - INV-03. Ad hoc: a qualquer momento, por posição ou produto. — [SAP Learning, Performing a Physical Inventory](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-a-physical-inventory)
D17:L0786 | - INV-04. No putaway: primeira entrada na posição no exercício; a confirmação da WT vale como contagem. — [SAP Learning, Performing a Physical Inventory](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-a-physical-inventory).
D17:L0787 | Condições: posição vazia, sem mistura, primeira do ano; se a posição não estava vazia, rejeita-se e não há documento **\[help SCM-EWM 7.0\]** — [SAP Help 7.0, Continuous PI Procedures](https://help.sap.com/saphelp_ewm70/helpdata/en/4c/b4e7dc4c1f1921e10000000a15822b/content.htm)
D17:L0788 | - INV-05. Estoque baixo (low stock): na confirmação do picking, quando a posição fica abaixo do limite; documento criado em segundo plano. Estoque zero (zero stock): limite 0.
D17:L0789 | — [SAP Learning, Procedures for Physical Inventory](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-procedures-for-physical-inventory)
D17:L0790 | - INV-06. Condições para o estoque baixo: sem outra WT aberta na posição, tipo sem quantidade negativa e sem mistura; o operador pode informar o saldo ou rejeitar a contagem **\[help SCM-EWM 7.0\]**.
D17:L0791 | — [SAP Help 7.0, Continuous PI Procedures](https://help.sap.com/saphelp_ewm70/helpdata/en/4c/b4e7dc4c1f1921e10000000a15822b/content.htm)
D17:L0792 | - INV-07. Verificação de estoque baixo/zero **sem** documento: mesma lógica, repetível, para segurança de estoque. — [SAP Learning, Procedures for Physical Inventory](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-procedures-for-physical-inventory)
D17:L0793 | - INV-08. Verificação de posição (storage bin check): confirma presença do produto, sem quantidade; não é inventário formal. — [SAP Learning, Procedures for Physical Inventory](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-procedures-for-physical-inventory)
D17:L0794 | - INV-09. Contagem cíclica (cycle counting) por classe ABC. O indicador define intervalo e tempo de tolerância em dias úteis; atribuição manual ou pela análise ABC.
D17:L0795 | — [SAP Community (blog SAP), Cycle Counting](https://answers.sap.com/t5/supply-chain-management-blogs-by-sap/ewm-cycle-counting-physical-inventory-procedure/ba-p/13580869)
D17:L0796 | - INV-10. Inventário externo e por amostragem (sampling): exporta população e posições, importa contagens ou amostra e cria documentos; a determinação da amostra é feita fora do EWM.
D17:L0797 | — [SAP Learning, Procedures for Physical Inventory](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-procedures-for-physical-inventory); [SAP Learning, Performing a Physical Inventory](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-a-physical-inventory)
D17:L0798 | - INV-11. Para fins legais, as WTs devem ser arquivadas de modo a comprovar os movimentos do exercício inteiro **\[help SCM-EWM 7.0\]**. — [SAP Help 7.0, Continuous PI Procedures](https://help.sap.com/saphelp_ewm70/helpdata/en/4c/b4e7dc4c1f1921e10000000a15822b/content.htm)
D17:L0799 | #### 3.2 Configuração por área de inventário
D17:L0800 | - INV-12. Cada área de inventário (PI area) é ligada a uma área de atividade e lista os procedimentos permitidos. — [SAP Learning, Procedures for Physical Inventory](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-procedures-for-physical-inventory)
D17:L0801 | - INV-13. Parâmetros: inventário no putaway, estoque baixo com ou sem documento, limite de quantidade, lançamento simultâneo à contagem, exibir ou propor quantidade contábil, mostrar itens na contagem, sugerir séries, permitir “HU completa”, contagem coletiva de HUs, verificação de completude.
D17:L0802 | Mostrar quantidade contábil só após consultar o auditor. — [SAP Learning, Procedures for Physical Inventory](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-procedures-for-physical-inventory)
D17:L0803 | #### 3.3 Documento e status
D17:L0804 | - INV-14. Status (fluxograma do curso S/4HANA): Inactive, Active, Printed, Counted, Recounted, Posted, Deleted.
D17:L0805 | — [SAP Learning, Outlining Physical Inventory (Core Processes)](https://learning.sap.com/courses/customizing-core-processes-in-sap-s-4hana-ewm/outlining-the-physical-inventory-process_f7d8ae4d-849e-481f-a980-11de2886ba41)
D17:L0806 | - INV-15. Inativo não tem WO nem recurso; ativar é pré-requisito para contar ou imprimir. Exclusão só em Active, Inactive ou Counted **\[help SCM-EWM 7.0\]**. — [SAP Help 7.0, Processing of PI Documents](https://help.sap.com/saphelp_ewm70/helpdata/en/4c/b4e7d94c1f1921e10000000a15822b/content.htm)
D17:L0807 | - INV-16. O motivo (reason) define se nasce ativo ou inativo; na falta, vale o motivo padrão do procedimento.
D17:L0808 | — [SAP Learning, Outlining Physical Inventory (Core Processes)](https://learning.sap.com/courses/customizing-core-processes-in-sap-s-4hana-ewm/outlining-the-physical-inventory-process_f7d8ae4d-849e-481f-a980-11de2886ba41)
D17:L0809 | - INV-17. Parâmetros de criação (exemplo da contagem cíclica): local, produto, proprietário, indicador; máximo de itens, produtos e itens por documento; data; ativo/inativo; congelar saldo contábil (freeze book inventory); bloqueio; motivo; referência; simulação; segundo plano; modo explicação.
D17:L0810 | — [SAP Community (blog SAP), Cycle Counting](https://answers.sap.com/t5/supply-chain-management-blogs-by-sap/ewm-cycle-counting-physical-inventory-procedure/ba-p/13580869)
D17:L0811 | - INV-18. Bloqueio opcional da posição inteira ou do produto na posição — [SAP Community (blog SAP), Cycle Counting](https://answers.sap.com/t5/supply-chain-management-blogs-by-sap/ewm-cycle-counting-physical-inventory-procedure/ba-p/13580869).
D17:L0812 | Recomendado em papel e dispensável em RF — [SAP Help 7.0, Physical Inventory](https://help.sap.com/saphelp_ewm70/helpdata/en/4c/b4e7d54c1f1921e10000000a15822b/content.htm)
D17:L0813 | - INV-19. Todos os tipos de estoque são contados em uma operação, com um item por tipo de estoque **\[help SCM-EWM 7.0\]**. — [SAP Help 7.0, Physical Inventory](https://help.sap.com/saphelp_ewm70/helpdata/en/4c/b4e7d54c1f1921e10000000a15822b/content.htm)
D17:L0814 | - INV-20. Itens de inventário viram WO por regra de criação própria: filtro por prioridade e motivo, limite só por número de itens. A WO fica “D – In Process” depois de contada e só passa a “C – Confirmed” com o inventário lançado.
D17:L0815 | — [SAP Learning, Creating Warehouse Orders](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-warehouse-orders)
D17:L0816 | #### 3.4 Contagem e recontagem
D17:L0817 | - INV-21. Contagem em papel (impressa e digitada), em RF, em lista ou app Fiori. — [SAP Learning, Physical Inventory Process](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-the-physical-inventory-process)
D17:L0818 | - INV-22. Dados: contador, data, quantidade; níveis: posição (vazia), HU (ausente, completa, vazia), produto (quantidade); série obrigatória conforme o perfil; correção de digitação permitida **\[help SCM-EWM 7.0\]**.
D17:L0819 | — [SAP Help 7.0, Processing of PI Documents](https://help.sap.com/saphelp_ewm70/helpdata/en/4c/b4e7d94c1f1921e10000000a15822b/content.htm)
D17:L0820 | - INV-23. Recontagem cria novo documento com referência ao original. — [SAP Learning, Outlining Physical Inventory (Core Processes)](https://learning.sap.com/courses/customizing-core-processes-in-sap-s-4hana-ewm/outlining-the-physical-inventory-process_f7d8ae4d-849e-481f-a980-11de2886ba41)
D17:L0821 | - INV-24. Completude: área completa quando todas as posições foram contadas; depósito, quando todas as áreas; produto, por área e parte autorizada a dispor. Vale até o fim do exercício.
D17:L0822 | — [SAP Learning, Outlining Physical Inventory (Core Processes)](https://learning.sap.com/courses/customizing-core-processes-in-sap-s-4hana-ewm/outlining-the-physical-inventory-process_f7d8ae4d-849e-481f-a980-11de2886ba41)
D17:L0823 | #### 3.5 Tolerâncias
D17:L0824 | - INV-25. Três grupos de tolerância atribuídos a usuário — [SAP Learning, Procedures for Physical Inventory](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-procedures-for-physical-inventory)
D17:L0825 | | Grupo | Critério | Efeito |
D17:L0826 | | --- | --- | --- |
D17:L0827 | | Lançamento de diferença | % de quantidade e valor | Dentro: lança automaticamente, se o lançamento simultâneo estiver ativo. Fora: pode gerar alerta |
D17:L0828 | | Recontagem | Quantidade e valor, avaliados contra o contador | Fora: cria recontagem, com opção de fila separada e contador diferente. Segundo estouro não gera outra |
D17:L0829 | | Difference Analyzer | Só valor, mais prazo de espera em dias | Autoriza levar ao ERP; sem o grupo, o usuário não acessa a visão de diferenças |
D17:L0830 | #### 3.6 Diferenças e conciliação com ERP
D17:L0831 | - INV-26. Lançar o documento corrige o estoque do EWM; o ERP só é corrigido depois, pelo Difference Analyzer **\[help SCM-EWM 7.0\]**. — [SAP Help 7.0, Processing of PI Documents](https://help.sap.com/saphelp_ewm70/helpdata/en/4c/b4e7d94c1f1921e10000000a15822b/content.htm)
D17:L0832 | - INV-27. Difference Analyzer: visão acumulada (por chave de estoque) e individual (por documento); a ideia é compensar sobras e faltas antes de lançar.
D17:L0833 | — [SAP Learning, Procedures for Physical Inventory](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-procedures-for-physical-inventory)
D17:L0834 | - INV-28. Job de lançamento ao ERP (/SCWM/WM\_ADJUST), usando a tolerância do usuário que o executa. — [SAP Learning, Procedures for Physical Inventory](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-procedures-for-physical-inventory)
D17:L0835 | - INV-29. Comparação de estoque com o ERP (/SCWM/ERP\_STOCKCHECK), que assume o EWM como correto; não mostra diferenças lançadas no EWM e ainda não enviadas.
D17:L0836 | — [SAP Learning, Procedures for Physical Inventory](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-procedures-for-physical-inventory)
D17:L0837 | - INV-30. Preço serve apenas ao controle de tolerância; a contabilização usa o valor do ERP. A carga de preços não é necessária no embutido. — [SAP Learning, Procedures for Physical Inventory](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-procedures-for-physical-inventory)
D17:L0838 | - INV-31. API para criar e processar documentos (/SCWM/IF\_API\_PI). — [SAP Learning, Procedures for Physical Inventory](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-procedures-for-physical-inventory)
D17:L0839 | ### Inferências da pesquisa (não são da SAP)
D17:L0840 | - A separação entre corrigir o estoque do depósito e lançar no ERP permite compensar diferenças, mas cria divergência temporária. Uma solução própria precisa de relatório de diferenças pendentes e prazo máximo.
D17:L0841 | - Segregação mínima: contador, recontador diferente e aprovador por alçada de valor.
D17:L0842 | - Contagem oportunista no picking e no putaway reduz a contagem anual sem equipe dedicada; o esforço é de regra, não de tela.
D17:L0843 | ### Não verificado
D17:L0844 | - Conflito entre fontes: o limite de estoque baixo é definido por **tipo de depósito** no help 7.0 ([SAP Help 7.0, Continuous PI Procedures](https://help.sap.com/saphelp_ewm70/helpdata/en/4c/b4e7dc4c1f1921e10000000a15822b/content.htm)) e por **área de inventário** nos cursos S/4HANA ([SAP Learning, Procedures for Physical Inventory](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-procedures-for-physical-inventory)).
D17:L0845 | Adotar a versão S/4HANA.
D17:L0846 | - Lista de prioridades e de códigos de tipo de documento de inventário: só EL e ES (externo por posição e por produto) apareceram; os demais, **não verificado**.
D17:L0847 | - Aderência à legislação fiscal brasileira de inventário não é tratada nas fontes.
D17:L0848 | ## 4. Tratamento de exceções (exception handling)
D17:L0849 | ### Síntese
D17:L0850 | O padrão trata desvio como dado configurável: um código escolhido pelo operador (ou gerado pelo sistema) mapeia para reações técnicas, bloqueio, alerta e workflow, com visibilidade limitada por contexto e etapa.
D17:L0851 | ### Requisitos e fatos com fonte
D17:L0852 | - EXS-01. Código de exceção registra a causa e dispara ação; origem no operador, em sensor ou no próprio sistema. — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L0853 | - EXS-02. O código é atribuído a contexto de negócio (business context, ex.: confirmação de WT, inspeção, mensagem de MFS) e etapa de execução (execution step, ex.: desktop, RF, origem, destino, segundo plano); isso limita a lista mostrada ao usuário.
D17:L0854 | — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L0855 | - EXS-03. Quatro reações possíveis: código de processo interno (nova posição, ressuprimento, ajuste de entrega), workflow, gestão de status (bloquear posição ou HU) e alerta. — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L0856 | - EXS-04. Exceção interna (ex.: job sem estoque suficiente) mapeia para um código externo; as ações são configuradas só no externo. — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L0857 | - EXS-05. Códigos de 4 caracteres, por depósito, desativáveis; perfis restringem quem usa códigos de maior impacto. — [SAP Community, Exception Handling](https://community.sap.com/t5/supply-chain-management-blog-posts-by-members/sap-ewm-exception-handling/ba-p/13576724) (blog de comunidade)
D17:L0858 | - EXS-06. Exemplos citados pela SAP — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L0859 | | Código | Situação | Reação |
D17:L0860 | | --- | --- | --- |
D17:L0861 | | BIDP | Negação parcial de picking | Confirma o encontrado e cria nova WT para o saldo; opcional: avisar, criar inventário, bloquear posição |
D17:L0862 | | BIDF | Negação total (ex.: posição inacessível) | WT de outra posição; mesmas opções |
D17:L0863 | | DIFD | Falta por conta da entrega de entrada | Ajusta a entrega e corrige o recebimento |
D17:L0864 | | DIFW | Perda ou quebra no depósito | Lança na conta de diferenças |
D17:L0865 | | MCAP | Elemento de automação cheio | Suspende novas WTs para o elemento |
D17:L0866 | - EXS-07. A exceção pode atualizar a entrega ligando-se a um código de processo, e indicar o parceiro responsável pela diferença, enviado ao ERP em pedidos de transferência **\[help SCM-EWM 9.1\]**.
D17:L0867 | — [SAP Help 9.1, Delivery Quantity Adjustment](https://help.sap.com/saphelp_ewm91/helpdata/en/4f/5778408e844675e10000000a42189d/content.htm)
D17:L0868 | - EXS-08. Na nuvem pública, códigos de exceção só estão no app avançado de confirmação de WT. — [SAP KBA 3069905](https://userapps.support.sap.com/sap/support/knowledge/en/3069905)
D17:L0869 | ### Inferências da pesquisa (não são da SAP)
D17:L0870 | - Requisito derivado: catálogo único de exceções com causa, contexto, dispositivo, reações, perfil autorizado e efeito no ERP, mantido sem código.
D17:L0871 | - Os quadros de falta de estoque (OUT-55 a OUT-61), ressuprimento direto (MOV-03) e inventário (INV-05) são consequências da mesma exceção e devem ser desenhados juntos.
D17:L0872 | ### Não verificado
D17:L0873 | - Lista completa de códigos padrão, contextos, etapas e códigos de processo interno: **não verificado**; as páginas lidas trazem só exemplos.
D17:L0874 | - Detalhe de configuração de alertas e workflows não coberto.
D17:L0875 | ## 5. Edição: básico (basic) x estendido/avançado (extended/advanced)
D17:L0876 | ### Síntese
D17:L0877 | A SAP confirma que há duas edições no EWM embutido, escolhidas por depósito, mas a lista oficial função a função não pôde ser lida. A divisão detalhada abaixo vem de consultoria e precisa ser confirmada.
D17:L0878 | ### Requisitos e fatos com fonte
D17:L0879 | - EDI-01. O EWM embutido roda como básico ou avançado, por depósito; a SAP cita cross-docking e kitting como exemplos do avançado e remete à Nota 3376453.
D17:L0880 | — [SAP Learning, Positioning Warehouse Management](https://learning.sap.com/courses/exploring-business-processes-for-supply-chain-execution-in-sap-s-4hana-cloud-private-edition/positioning-warehouse-management)
D17:L0881 | - EDI-02. O básico está incluído na licença do S/4HANA e o avançado exige licença EWM adicional; o descentralizado é sempre avançado. — [SAP Community, Warehousing Options](https://blogs.sap.com/2022/11/06/sap-s-4-hana-warehousing-options/) (blog de comunidade, 2022)
D17:L0882 | - EDI-03. Segundo a LeverX (fonte secundária): básico = gestão de estoque, entrada, saída, movimentos internos, inventário físico, relatórios, produção, qualidade e MFS básico.
D17:L0883 | Avançado acrescenta ondas, pátio, mão de obra, VAS, cross-docking, slotting, kitting, automação completa, faturamento de depósito, estratégias de picking avançadas e otimização. — [LeverX, Basic vs. Advanced](https://leverx.com/en-us/blog/sap-ewm-basic-vs-advanced)
D17:L0884 | - EDI-04. A SAP indica as Notas 3376453 e 3376455 para restrições do embutido e do descentralizado no S/4HANA 2023.
D17:L0885 | — [SAP Learning, Introducing S/4HANA EWM](https://learning.sap.com/courses/exploring-business-processes-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/introducing-sap-s4-hana-extended-warehouse-management)
D17:L0886 | - EDI-05. A nuvem pública tem escopo funcional menor que o EWM. — [SAP Learning, Introducing S/4HANA EWM](https://learning.sap.com/courses/exploring-business-processes-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/introducing-sap-s4-hana-extended-warehouse-management)
D17:L0887 | ### Inferências da pesquisa (não são da SAP)
D17:L0888 | - Se a LeverX estiver correta, o escopo “avançado” destas notas inclui: OUT-27 a OUT-39 (ondas; duas etapas depende de onda), OUT-77 (pátio), OUT-90 a OUT-92 (kits), MOV-08 a MOV-12 (slotting; reorganização usa slotting), MOV-22 a MOV-27 (VAS). Isso é dedução, não marcação da SAP.
D17:L0889 | - Para o business case, a comparação justa separa o que o básico já cobriria do que exige licença adicional.
D17:L0890 | ### Não verificado
D17:L0891 | - O Feature Scope Description do S/4HANA 2023 ([PDF](https://help.sap.com/doc/e2048712f0ab45e791e6d15ba5e20c68/2023/en-US/FSD_OP2023_latest.pdf)) e o do EWM 2010 não permitem leitura automatizada (robots).
D17:L0892 | **Ação sugerida:** alguém abrir o PDF no navegador e extrair as seções de Warehouse Management; é a fonte oficial da divisão básico x estendido.
D17:L0893 | - Classificação por edição de cartonização, WOCR, cockpit de expedição e consolidação de estoque: **não verificado**.
D17:L0894 | - Novidades específicas das releases 2021, 2022 e 2025 nesses processos: não pesquisadas; só apareceram as marcações 2020 (ADGI), 2022 (rota no embutido) e 2023 (expedição avançada).
D17:L0895 | # Requisitos do SAP EWM standard: execução e controle (RF, HU, recursos, monitor, exceções, mão de obra, acessos)
D17:L0896 | ## Leitura prévia: critérios destas notas
D17:L0897 | ### Síntese
D17:L0898 | O EWM separa três camadas que valem como princípio de arquitetura: motor de tarefas (WT/WO), distribuição de trabalho (queue/recurso) e apresentação por dispositivo (RF framework). Exceções, monitor e impressão são frameworks configuráveis, não código por tela.
D17:L0899 | ### Requisitos e fatos com fonte
D17:L0900 | - Cada item tem um código (RF, HU, IMP, REC, MON, EXC, LM, ACS) para reuso como requisito. O texto é paráfrase da fonte.
D17:L0901 | - Release: páginas learning.sap.com = S/4HANA EWM atual (curso não informa FPS). URLs `saphelp_ewm2007` = EWM 5.1/2007; `snc70`/`scm700`/`ewm70` = EWM 7.0; `ewm900`/`ewm91`/`ewm94` = EWM 9.x (sistema descentralizado anterior ao S/4HANA).
D17:L0902 | Conceitos podem persistir, mas a validade no S/4HANA 2021-2025 dessas páginas antigas é **não verificado**.
D17:L0903 | - Public Edition (2308, 2508, 2608) é outro produto/escopo; está sinalizada onde aparece.
D17:L0904 | - Básico x estendido: o EWM embarcado roda como básico ou avançado, definido por depósito; a diferença detalhada está na SAP Note 3376453 — [SAP Learning, Positioning](https://learning.sap.com/courses/exploring-business-processes-for-supply-chain-execution-in-sap-s-4hana-cloud-private-edition/positioning-warehouse-management).
D17:L0905 | O curso remete ao Feature Scope Description do release para a lista — [SAP Learning, Differentiating](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/differentiating-the-sap-solutions-for-warehouse-management).
D17:L0906 | - Básico cobre recebimento, putaway, contagem, picking e saída, sem licença adicional; funções avançadas exigem licença EWM — [Blog SAP 2022](https://blogs.sap.com/2022/11/06/sap-s-4-hana-warehousing-options/).
D17:L0907 | - Fonte secundária (consultoria) classifica labor management, slotting e yard management como avançados e MFS limitado no básico — [LeverX](https://leverx.com/en-us/blog/sap-ewm-basic-vs-advanced).
D17:L0908 | ### Inferências da pesquisa (não são da SAP)
D17:L0909 | - Para um desenvolvimento interno, RF, HU, exceções e monitor formam o núcleo; labor management, interleaving e otimização por recurso são camadas posteriores. Isto é avaliação do pesquisador, não classificação da SAP.
D17:L0910 | ### Não verificado
D17:L0911 | - Não foi possível ler o Feature Scope Description 2023 (bloqueado por robots) nem a SAP Note 3376453 (login). A classificação básico x estendido por função fica **não verificado**, exceto o que está acima.
D17:L0912 | ## 1. RF framework e dispositivos móveis
D17:L0913 | ### Síntese
D17:L0914 | O RF framework separa lógica de negócio de apresentação, com logon por recurso, menus e telas personalizáveis por perfil, verificação configurável por leitura e recuperação de trabalho interrompido. É essencialmente online.
D17:L0915 | ### Requisitos e fatos com fonte
D17:L0916 | **Logon, sessão e recuperação**
D17:L0917 | - RF-01. Permitir logon do recurso por transação própria (/SCWM/RFUI), com usuário SAP registrado e recurso padrão associável ao usuário — [SAP Learning, RF Framework](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/outlining-the-radio-frequency-rf-framework)
D17:L0918 | - RF-02. No logon manual, pedir depósito, recurso e dispositivo de apresentação, com preenchimento prévio a partir do cadastro (/SCWM/USER, /SCWM/RSRC, /SCWM/PRDVC) — [SAP Help EWM 9.1, Logon](https://help.sap.com/saphelp_ewm91/helpdata/en/df/fe0e41a346ef6fe10000000a1550b0/content.htm)
D17:L0919 | - RF-03. Suportar logon automático por dispositivo (ex.: identificação por IP) ou por usuário (recurso, depósito e dispositivo padrão) — [SAP Help EWM 9.1](https://help.sap.com/saphelp_ewm91/helpdata/en/df/fe0e41a346ef6fe10000000a1550b0/content.htm)
D17:L0920 | - RF-04. Permitir que um usuário faça logon em vários recursos, exceto quando o indicador Auto Logon estiver ativo — [SAP Help EWM 9.1](https://help.sap.com/saphelp_ewm91/helpdata/en/df/fe0e41a346ef6fe10000000a1550b0/content.htm)
D17:L0921 | - RF-05. Só recurso logado fica ativo para solicitar e executar trabalho; o logon também rastreia estoque sobre o recurso — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0922 | - RF-06. Recuperação (Recovery): no novo logon, verificar se havia WO interrompida e, se for possível bloqueá-la, reabrir na etapa onde parou — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0923 | **Modos de trabalho**
D17:L0924 | - RF-07. Modo guiado pelo sistema (system-guided): o sistema escolhe a WO mais adequada; modo manual: o usuário escolhe (ex.: Pick by HU).
D17:L0925 | Em RF a atribuição pode ser manual ou automática; fora do RF, só manual — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L0926 | - RF-08. Modo guiado por fila (system-guided by queue): o usuário fixa a fila e a sequência do grupo é ignorada, desde que o grupo que contém a fila esteja no recurso — [SAP Learning, Distributing Work](https://learning.sap.com/courses/resource-management-in-sap-ewm/distributing-work-to-resources)
D17:L0927 | - RF-09. Modo semiguiado (semi-system-guided): ativado na fila, para bins com várias HUs.
D17:L0928 | O operador verifica só o bin de origem e lê a próxima HU acessível; o sistema valida que a HU está no bin, tem WT aberta e que o recurso pode processá-la — [SAP Learning, Optimizing](https://learning.sap.com/courses/resource-management-in-sap-ewm/optimizing-the-work-of-resources)
D17:L0929 | - RF-10. Restrições do semiguiado: uma única WT/HU por WO (senão há erro) e WT não bloqueada antecipadamente. Deve haver botão para listar HUs disponíveis — [SAP Learning, Optimizing](https://learning.sap.com/courses/resource-management-in-sap-ewm/optimizing-the-work-of-resources)
D17:L0930 | - RF-11. Transações de execução em RF: picking, putaway, carga, descarga, desconsolidação, embalagem, inventário e reabastecimento — [SAP Learning, RF Framework](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/outlining-the-radio-frequency-rf-framework)
D17:L0931 | - RF-12. Combined picking: consolidar WTs com mesmo bin/HU de origem, mesma pick-HU e mesma chave de estoque em uma confirmação por WO; F3 (UnCom) desfaz — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0932 | - RF-13.
D17:L0933 | Rateio da falta no combined picking: BIDP distribui a quantidade parcial entre as tarefas combinadas (ex.: tarefas de 10, 8 e 5 com 15 em estoque resultam em 10, 5 e 0); BIDU/BIDF negam todas; SPLT divide — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0934 | - RF-14. Pick by Cart: tablet mostra a posição das pick-HUs no carrinho e coleta vários pedidos em uma viagem, dentro do RF framework — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L0935 | **Navegação e telas**
D17:L0936 | - RF-15. Navegar por menu, por número do item ou por caminho numérico direto (ex.: 331 = Inbound > Putaway > Putaway by HU) — [SAP Learning, RF Framework](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/outlining-the-radio-frequency-rf-framework)
D17:L0937 | - RF-16. Teclas padrão com atalho numérico: F5 More (05), F6 Clear (06), F7 Back (07), F8 List (08), F9 Full Message (09). Indicar “>” quando há mais de quatro botões — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0938 | - RF-17. Campo Shortcut para função ou código de exceção. Com “Skip Shortcut” ativo, a confirmação ocorre sozinha quando todos os campos estão preenchidos — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0939 | - RF-18. A leitura do código embute Enter automático, dispensando digitação — [SAP Learning, RF Framework](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/outlining-the-radio-frequency-rf-framework)
D17:L0940 | - RF-19. Display profile por dispositivo: tamanho de tela, número e texto de botões, forma da mensagem. Perfis entregues: 8x40 paisagem; *1 para voz (25x40);* 2 retrato 15x26, desde o S/4HANA 2020 — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0941 | - RF-20. No S/4HANA 2020, todas as 329 telas RF ganharam versão retrato — [Blog SAP EWM 2020](https://blogs.sap.com/2020/10/08/sap-extended-warehouse-management-2020-development-overview-part-1-improved-user-experience/)
D17:L0942 | - RF-21. Presentation device: classificar o dispositivo por perfil de tela, tipo, tipo de entrada, número de teclas e sinais; atribuível ao recurso — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0943 | - RF-22. Personalization profile por usuário define menus e telas; RF Menu Manager cria menus próprios (LTRANS = transação lógica, LMENU = submenu) — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0944 | - RF-23. Assistentes (Ctrl+Shift+F1) para dividir tela (Split Screen) e incluir/remover campos (Modify Screen) — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0945 | **Verificação e códigos de barras**
D17:L0946 | - RF-24. Por padrão toda transação RF verifica todos os campos; verification profiles reduzem a exigência (objetos como bin de origem, pick-HU, quantidade) — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0947 | - RF-25. Determinar o perfil por combinação de depósito, tipo de processo, categoria (putaway, retirada, inventário), atividade e área de atividade, com regra distinta para voz — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0948 | - RF-26. O bin tem campo de verificação próprio (verification field), opcional, usado na leitura RF ou por voz; coordenada do bin até 18 caracteres e única no depósito — [SAP Learning, Storage Bins](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-storage-bins)
D17:L0949 | - RF-27. Position management: validar HU pela posição quando a etiqueta é inacessível (pilhas); parametrizado no resource type — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L0950 | - RF-28. Suporte nativo a GS1-128 (antes EAN 128); outros tipos entram por customização — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0951 | - RF-29. Mapa AI para campo configurável (Mobile Data Entry > Maintain Bar Code Specification). Um AI não entregue, como 422, exige BAdI /SCWM/EX\_RF\_BARC\_INIT; teste por /SCWM/EAN128\_DECODE — [Blog de membro, AI 422, 2021](https://blogs.sap.com/2021/07/12/ean128-gs128-application-identifier-implementation-in-ewm/)
D17:L0952 | - RF-30. Múltiplos prefixos exigem decodificação em tempo de execução (BAdI /SCWM/EX\_BARC\_DECODE); verificação de pick-HU usa outra BAdI (/SCWM/EX\_RF\_HU\_VERIF).
D17:L0953 | A especificação aceita só um tipo de AI por depósito — [Blog de membro, prefixos](https://answers.sap.com/t5/supply-chain-management-blogs-by-members/what-to-do-when-a-business-uses-multiple-barcode-prefixes-and-how-to-handle/ba-p/13644348)
D17:L0954 | **Voz**
D17:L0955 | - RF-31. Pick by Voice (/SCWM/RFUI\_PBV) para picking e movimentos internos, com HTML e tags de fala no navegador do dispositivo e uso combinado de scanner — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0956 | - RF-32. Comandos precedidos de “Command”, “Okay” equivale a Enter, até 16 botões; comandos devem estar visíveis e não podem ser teclas de função — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0957 | **Tecnologia, desempenho e log**
D17:L0958 | - RF-33. Três tipos de cliente: GUI, caractere (SAPConsole em Windows) e navegador (ITSmobile ou SAP GUI for HTML, personalizável com Screen Personas) — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0959 | - RF-34. Confirmação assíncrona da WT de picking: próxima tela aparece antes da gravação. Usar só quando necessário (carga maior; pode falhar com estoque negativo permitido) — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0960 | - RF-35. RF transaction log: registrar logon/logoff, início/fim de transação, menu, mensagens, teclas, validação de campo, exceções e entradas; ajustável pela BAdI /SCWM/EX\_RF\_LOGGING — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L0961 | - RF-36. Nó do monitor para consultar eventos RF, com chave liga/desliga e relatório de expurgo (S/4HANA 2020) — [Blog SAP EWM 2020](https://blogs.sap.com/2020/10/08/sap-extended-warehouse-management-2020-development-overview-part-1-improved-user-experience/)
D17:L0962 | **Dispositivos e apps**
D17:L0963 | - RF-37. Android industrial: Zebra Enterprise Browser trata SAP ITSmobile com teclado próprio, remapeamento de teclas físicas, viewport, empilhamento de elementos para caber na tela e som de sucesso/erro. TTS/ASR vem desligado — [Zebra TechDocs](https://techdocs.zebra.com/enterprise-browser/latest/guide/sapandroid)
D17:L0964 | - RF-38. Honeywell CK65 citado como dispositivo de teste RF — [Blog de membro, prefixos](https://answers.sap.com/t5/supply-chain-management-blogs-by-members/what-to-do-when-a-business-uses-multiple-barcode-prefixes-and-how-to-handle/ba-p/13644348)
D17:L0965 | - RF-39. SAP Warehouse Operator (app iPhone, 2022, v1.0): escolha de recurso, próxima WO, picking e putaway; iPhone 11+, iOS 14+, S/4HANA on-premise 2021 com EWM e SAP Mobile Services.
D17:L0966 | **Sem offline na v1.0** — [Blog SAP, Warehouse Operator](https://blogs.sap.com/2022/02/28/sap-warehouse-operator-a-new-iphone-application-for-the-warehouse/)
D17:L0967 | - RF-40. Fiori Process Warehouse Tasks (S/4HANA 2020): confirma putaway, retirada e reabastecimento, com confirmação em massa, exceções e WT de HU — [Blog SAP EWM 2020](https://blogs.sap.com/2020/10/08/sap-extended-warehouse-management-2020-development-overview-part-1-improved-user-experience/)
D17:L0968 | - RF-41. Fiori Count Physical Inventory (2020): status “partially counted” e “Checked” — [Blog SAP EWM 2020](https://blogs.sap.com/2020/10/08/sap-extended-warehouse-management-2020-development-overview-part-1-improved-user-experience/)
D17:L0969 | - RF-42. Public Edition 2308: carga por RF lendo ordem de entrega, ordem de frete ou doca — [Blog SAP 2308](https://answers.sap.com/t5/enterprise-resource-planning-blogs-by-sap/warehouse-management-in-sap-s-4hana-cloud-public-edition-2308-release-what/ba-p/13579126).
D17:L0970 | Public Edition 2508: Combined Picking e app Compare Stock (estoque do depósito x IM por localização, com lançamento corretivo) — [Blog SAP 2508](https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/warehouse-management-in-sap-s-4hana-cloud-public-edition-2508-release-what/ba-p/14291151)
D17:L0971 | - RF-43. Offline em apps SAPUI5 (genérico, não EWM): fila local com sincronização, ícone online/offline e dados criptografados no aparelho — [Zebra, 2024](https://www.zebra.com/us/en/blog/posts/2024/how-to-enable-offline-workflows-transactions-with-sap-mobile-apps.html)
D17:L0972 | ### Inferências da pesquisa (não são da SAP)
D17:L0973 | - Validação de cada leitura no servidor implica cobertura Wi-Fi contínua; um sistema próprio deve decidir explicitamente entre “online com recovery” e “fila offline”, pois offline exige regra de conflito para WT bloqueada.
D17:L0974 | - As fontes não mostram parsing genérico de 2D GS1; prever tabela AI-campo editável e vários padrões por depósito supera a limitação de RF-30.
D17:L0975 | - RF-35 é um requisito barato e valioso: mede erro de leitura e tempo por etapa sem labor management.
D17:L0976 | ### Não verificado
D17:L0977 | - Comportamento offline do ITSmobile/RFUI: nenhuma fonte primária localizada; “RF padrão não opera offline” é **não verificado** em fonte.
D17:L0978 | - Requisitos mínimos de hardware Android definidos pela SAP: não encontrados. A tabela de versões Android da página Zebra parece antiga (2.3 a 6.0); não usar como requisito.
D17:L0979 | - Novidades de EWM on-premise 2023 e 2025 (blogs SAP): bloqueados por robots. Apps móveis Fiori de 2023-2025: **não verificado**.
D17:L0980 | - Status atual do SAP Warehouse Operator depois da v2.0: **não verificado**.
D17:L0981 | ## 2. Handling units (HU), embalagem e etiquetas
D17:L0982 | ### Síntese
D17:L0983 | HU é objeto de primeira classe: número único, material de embalagem, conteúdo, hierarquia e status. Impressão é disparada por evento e resolvida por registros de condição (impressora, formulário, spool).
D17:L0984 | ### Requisitos e fatos com fonte
D17:L0985 | **Objeto HU**
D17:L0986 | - HU-01. HU = material de embalagem + conteúdo, com cabeçalho (peso, volume, dimensões, dados gerais e de armazenagem) e itens — [SAP Help EWM 9.4, HU](https://help.sap.com/saphelp_ewm94/helpdata/en/7f/c8cb53ad377114e10000000a174cb4/content.htm)
D17:L0987 | - HU-02. Itens podem ser produtos, embalagens auxiliares ou outras HUs; aninhamento permitido e nova HU a partir de várias (nested HU) — [SAP Help EWM 9.4, HU](https://help.sap.com/saphelp_ewm94/helpdata/en/7f/c8cb53ad377114e10000000a174cb4/content.htm)
D17:L0988 | - HU-03. Manter dados de lote e demais dados do item dentro da HU — [SAP Learning, Packing GR](https://learning.sap.com/courses/exploring-business-processes-for-supply-chain-execution-in-sap-s-4hana-cloud-private-edition/packing-during-goods-receipt)
D17:L0989 | - HU-04. Status físicos (planejada, realizada) e atributos (pesada, carregada, bloqueada, saída lançada), com esquema de status do cliente por tipo de material de embalagem — [SAP Help EWM 9.4, HU](https://help.sap.com/saphelp_ewm94/helpdata/en/7f/c8cb53ad377114e10000000a174cb4/content.htm)
D17:L0990 | - HU-05. HU type groups e bin access types com prioridades por resource type determinam qualificação e preferência do recurso — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L0991 | **Numeração e SSCC**
D17:L0992 | - HU-06. Numeração interna ou externa por intervalo atribuído ao tipo de material de embalagem; unicidade no client por number range, e entre sistemas só com SSCC-18 — [SAP Help EWM 2007, HU ID](https://help.sap.com/saphelp_ewm2007/helpdata/en/8f/954841861af323e10000000a155106/content.htm)
D17:L0993 | - HU-07. Gerar SSCC automaticamente na criação da HU, disparado pelo material de embalagem, com intervalo por depósito e número-base (ILN2) configurado.
D17:L0994 | SSCC externo é validado contra intervalo externo — [SAP Help EWM 2007, SSCC](https://help.sap.com/saphelp_ewm2007/helpdata/en/d6/954841861af323e10000000a155106/content.htm)
D17:L0995 | - HU-08. SSCC: 18 dígitos = extensão (0-9) + GS1 Company Prefix + referência serial + dígito verificador; na barra vai com AI (00), 20 dígitos — [GS1 Logistic Label Guideline](https://ref.gs1.org/guidelines/logistic-label/)
D17:L0996 | - HU-09. Dígito verificador calculado sobre os 17 anteriores; reuso permitido só 12 meses após a última alocação — [GS1 UK](https://www.gs1uk.org/knowledge-hub/barcodes/how-do-i-create-ssccs-and-logistics-labels)
D17:L0997 | - HU-10. No Brasil, o SSCC é obtido pelo Cadastro Nacional de Produtos da GS1 Brasil — [GS1 Brasil](https://gs1br.org/sscc)
D17:L0998 | - HU-11. SSCC deve ser atribuído por quem cria a unidade logística e nunca trocado; segmentos da etiqueta podem ser substituídos preservando o SSCC — [GS1 Logistic Label Guideline](https://ref.gs1.org/guidelines/logistic-label/)
D17:L0999 | **Embalagem e estação (work center)**
D17:L1000 | - HU-12. Recebimento: HUs podem vir do aviso de expedição do fornecedor (ASN) ou ser digitadas na conferência — [SAP Learning, Packing GR](https://learning.sap.com/courses/exploring-business-processes-for-supply-chain-execution-in-sap-s-4hana-cloud-private-edition/packing-during-goods-receipt)
D17:L1001 | - HU-13.
D17:L1002 | Packaging specification (dado mestre) em um ou vários níveis, localizada por técnica de condição; usos: paletização, estação de embalagem e pick-HU na confirmação — [SAP Learning, Packing GR](https://learning.sap.com/courses/exploring-business-processes-for-supply-chain-execution-in-sap-s-4hana-cloud-private-edition/packing-during-goods-receipt)
D17:L1003 | - HU-14. Embalagem automática em segundo plano conforme a especificação, sem disparar embalagem física — [SAP Learning, Packing GR](https://learning.sap.com/courses/exploring-business-processes-for-supply-chain-execution-in-sap-s-4hana-cloud-private-edition/packing-during-goods-receipt)
D17:L1004 | - HU-15. Estação: criar, alterar, reembalar, desconsolidar HU e lançar diferenças; por HU: pesar, fechar, devolver (putback), imprimir, excluir, esvaziar e agregar — [SAP Help EWM 7.0, Packing](https://help.sap.com/saphelp_snc70/helpdata/EN/d4/d83d41d19bf623e10000000a155106/content.htm)
D17:L1005 | - HU-16. Entrada por teclado ou scanner, arrastar e soltar, quantidade parcial, balança conectada com captura do peso, filtro por bin, HU ou entrega — [SAP Help EWM 7.0, Packing](https://help.sap.com/saphelp_snc70/helpdata/EN/d4/d83d41d19bf623e10000000a155106/content.htm)
D17:L1006 | - HU-17. Estação configurável: bin padrão, exceção padrão, proposta de HU de destino e de embalagem, numeração externa, abas visíveis; terminal e balança vinculados à estação — [SAP Help EWM 9.4, Work center](https://help.sap.com/doc/saphelp_ewm94/9.4/en-US/f2/e53a521fea116be10000000a423f68/content.htm)
D17:L1007 | - HU-18. Fiori Pack Outbound Deliveries: sem item a embalar e HUs fechadas, o cursor volta ao número de referência (2020) — [Blog SAP EWM 2020](https://blogs.sap.com/2020/10/08/sap-extended-warehouse-management-2020-development-overview-part-1-improved-user-experience/)
D17:L1008 | **Impressão (PPF)**
D17:L1009 | - IMP-01. PPF: ações por documento, executadas imediatamente, ao salvar ou via relatório de seleção; saídas por Smart Forms, comunicação externa (Adobe PDF), método BAdI, alerta e workflow — [SAP Learning, PPF](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-the-ppf)
D17:L1010 | - IMP-02. Registro de condição decide se imprime e define formulário, impressora e spool — [SAP Learning, PPF](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-the-ppf)
D17:L1011 | - IMP-03. Disparo de impressão de HU: ao salvar HU, confirmar WT ou por botão na estação — [SAP Help EWM 9.0, HU Print](https://help.sap.com/saphelp_ewm900/helpdata/en/35/803d41d19bf623e10000000a155106/content.htm)
D17:L1012 | - IMP-04.
D17:L1013 | Documentos de HU entregues: conteúdo com seriais (HU\_CONTENT), etiqueta de HU (HU\_LABEL), carga perigosa (HU\_HAZARD), expedição (HU\_SHPLABEL), WTs da HU (HU\_TO), serial (HU\_SERIAL) e HU\_EXPRESS; vários simultâneos — [SAP Help EWM 9.0](https://help.sap.com/saphelp_ewm900/helpdata/en/35/803d41d19bf623e10000000a155106/content.htm)
D17:L1014 | - IMP-05. Documentos de WO: lista (WO\_MULTIPLE), único (WO\_SINGLE), etiqueta de expedição (WO\_HUSHIP), carga (WO\_LOAD) e descarga (WO\_UNLOAD) — [SAP Help EWM 9.1, WO Print](https://help.sap.com/saphelp_ewm91/helpdata/en/59/8aa340fa432b54e10000000a1550b0/content.htm)
D17:L1015 | - IMP-06. Reimpressão manual pelo monitor ou estação; sem registro de condição, o usuário informa impressora, formulário e spool — [SAP Help EWM 9.0](https://help.sap.com/saphelp_ewm900/helpdata/en/35/803d41d19bf623e10000000a155106/content.htm)
D17:L1016 | - IMP-07. Impressão suprimível por fila (QUEUE\_PRINT) e recurso (RSRC\_PRINT) — [SAP Learning, Mobile Devices](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L1017 | - IMP-08. Log de determinação e processamento de impressão ligável, com expurgo por /SCWM/R\_REORG\_HU\_WO\_PRINT — [SAP Help EWM 9.0](https://help.sap.com/saphelp_ewm900/helpdata/en/35/803d41d19bf623e10000000a155106/content.htm)
D17:L1018 | - IMP-09.
D17:L1019 | Divergência: EWM 9.0/9.1 afirma suportar apenas Smart Forms ([SAP Help 9.1](https://help.sap.com/saphelp_ewm91/helpdata/en/59/8aa340fa432b54e10000000a1550b0/content.htm)); o curso S/4HANA cita também Adobe PDF ([SAP Learning, PPF](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/outlining-the-ppf)).
D17:L1020 | Tratar como evolução provável, a confirmar.
D17:L1021 | **Conteúdo da etiqueta logística (GS1)**
D17:L1022 | - IMP-10. SSCC é o único elemento obrigatório e fica no código de barras mais baixo; três blocos: texto livre (topo), texto com títulos de dados (meio), GS1-128 com leitura humana (base) — [GS1](https://ref.gs1.org/guidelines/logistic-label/)
D17:L1023 | - IMP-11. Tamanhos usuais A6 (105x148 mm) e A5 (148x210 mm); barra com altura mínima 31,75 mm, módulo X 0,495 a 0,94 mm e zona de silêncio de 10X — [GS1](https://ref.gs1.org/guidelines/logistic-label/)
D17:L1024 | - IMP-12. Palete: código entre 400 e 800 mm da base, a pelo menos 50 mm da borda, etiqueta em dois lados — [GS1](https://ref.gs1.org/guidelines/logistic-label/)
D17:L1025 | - IMP-13. AIs opcionais: 01/02 GTIN, 10 lote, 11/15/17 datas, 21 serial, 37 quantidade, 310n peso, 400 pedido. Regras: 01 e 02 nunca juntos; 37 só com 02 (ou 8026); cada AI uma vez — [GS1](https://ref.gs1.org/guidelines/logistic-label/)
D17:L1026 | - IMP-14. 2D (GS1 DataMatrix ou QR) é complementar ao GS1-128 — [GS1](https://ref.gs1.org/guidelines/logistic-label/)
D17:L1027 | ### Inferências da pesquisa (não são da SAP)
D17:L1028 | - Impressoras térmicas: a fonte SAP não trata ZPL; um sistema próprio pode adotar modelo ZPL versionado por tipo de etiqueta, mantendo a lógica evento + condição + impressora.
D17:L1029 | - SSCC só vale se a empresa tiver prefixo GS1; para HU interna basta sequência própria.
D17:L1030 | ### Não verificado
D17:L1031 | - ZPL nativo, drivers Zebra e etiqueta no RF: **não verificado**.
D17:L1032 | - HU type (definição, checagem contra tipo de bin) existe em páginas SAP Help/blogs localizados na busca, mas não lidos: **não verificado** aqui.
D17:L1033 | - Estrutura detalhada na GS1 Brasil: a página lida não descreve composição nem reuso; regra de 12 meses vem da GS1 UK.
D17:L1034 | ## 3. Gestão de recursos (Resource Management) e distribuição de trabalho
D17:L1035 | ### Síntese
D17:L1036 | O trabalho é entregue por fila, conforme sequência do grupo de recursos, e ordenado por data-limite de início e prioridade calculada. Interleaving, limites por área e reagrupamento são extensões.
D17:L1037 | ### Requisitos e fatos com fonte
D17:L1038 | **Cadastros**
D17:L1039 | - REC-01. Recurso = usuário ou equipamento; pertence a exatamente um resource type e um resource group — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L1040 | - REC-02. Resource type: velocidade horizontal e vertical, position management, layout do carrinho, prioridades por bin access type e HU type group — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L1041 | - REC-03. Resource group: sequência de filas permitidas — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L1042 | - REC-04. Fila com ambiente operacional RF ou não RF; o recurso só executa WO de fila do mesmo ambiente — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L1043 | **Filas e seleção**
D17:L1044 | - REC-05. Determinar a fila na criação da WT por área de atividade de origem e destino, bin access type, tipo de processo e atividade; todas as WTs da WO na mesma fila — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L1045 | - REC-06. Seleção: primeiro a fila atribuída ao recurso; senão, as do grupo em sequência. Avança só quando a anterior está vazia ou sem WO atribuível — [SAP Learning, Distributing Work](https://learning.sap.com/courses/resource-management-in-sap-ewm/distributing-work-to-resources)
D17:L1046 | - REC-07. Ordenar WOs por LSD crescente e prioridade de execução decrescente (a fonte não diz qual prevalece) — [SAP Learning, Distributing Work](https://learning.sap.com/courses/resource-management-in-sap-ewm/distributing-work-to-resources)
D17:L1047 | - REC-08. LSD (latest starting date) = vencimento da WO − (duração planejada + tempo de deslocamento planejado); é orientação, não bloqueio — [SAP Learning, Distributing Work](https://learning.sap.com/courses/resource-management-in-sap-ewm/distributing-work-to-resources)
D17:L1048 | - REC-09. Origem do vencimento: conclusão do picking na WT (onda ou duração das etapas); senão, saída de mercadoria planejada; inbound: hora atual + duração planejada — [SAP Learning, Distributing Work](https://learning.sap.com/courses/resource-management-in-sap-ewm/distributing-work-to-resources)
D17:L1049 | - REC-10. Duração sem LM: E = X + q × Y por WT, mais preparação da regra de criação; com LM: padrões de engenharia — [SAP Learning, Distributing Work](https://learning.sap.com/courses/resource-management-in-sap-ewm/distributing-work-to-resources)
D17:L1050 | - REC-11. Prioridade da WT = soma de (peso/100 × prioridade) para bin access type, HU type group e tipo de processo; prioridades 1-10, pesos 1-100 por modo; WO herda a maior — [SAP Learning, Distributing Work](https://learning.sap.com/courses/resource-management-in-sap-ewm/distributing-work-to-resources)
D17:L1051 | - REC-12. Fila expressa: primeira posição em todos os grupos relevantes; restrições do tipo de recurso continuam valendo. Alternativas: atribuir WO a recurso ou mudar LSD — [SAP Learning, Distributing Work](https://learning.sap.com/courses/resource-management-in-sap-ewm/distributing-work-to-resources)
D17:L1052 | - REC-13. Pular WO (SKWO) apenas se nenhuma WT confirmada; o salto é temporário e proibido em pick, pack and pass e voz — [SAP Learning, Distributing Work](https://learning.sap.com/courses/resource-management-in-sap-ewm/distributing-work-to-resources)
D17:L1053 | - REC-14. WO assumível manualmente mesmo de fila não atribuída ao recurso — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L1054 | **Criação da WO**
D17:L1055 | - REC-15. Regras de criação por área de atividade, em sequência, com ordenação, filtros e limites; regra de sobra garante que nenhuma WT fique sem WO — [SAP Help EWM 9.1, WO creation](https://help.sap.com/saphelp_ewm91/helpdata/en/48/890776d2b21b5ae10000000a42189c/content.htm)
D17:L1056 | - REC-16. Sem regra definida, agrupar por área de atividade, fila e entrega; simulação de criação no monitor — [SAP Help EWM 9.1](https://help.sap.com/saphelp_ewm91/helpdata/en/48/890776d2b21b5ae10000000a42189c/content.htm)
D17:L1057 | **Otimização**
D17:L1058 | - REC-17. Task interleaving: ao concluir a WO, propor outra de fila diferente (ex.: retirada após putaway) para evitar retorno vazio.
D17:L1059 | Parametrizado por resource type, com tipo e sequência de fila; só no guiado pelo sistema — [SAP Learning, Optimizing](https://learning.sap.com/courses/resource-management-in-sap-ewm/optimizing-the-work-of-resources)
D17:L1060 | - REC-18. Warehouse zones: escolher a próxima WO mais próxima da zona atual, com bin de referência e distâncias calculadas — [SAP Learning, Optimizing](https://learning.sap.com/courses/resource-management-in-sap-ewm/optimizing-the-work-of-resources)
D17:L1061 | - REC-19. Reagrupar WTs para a capacidade do próximo recurso (BAdI /SCWM/EX\_RSRC\_REBUNDLE) — [SAP Learning, Optimizing](https://learning.sap.com/courses/resource-management-in-sap-ewm/optimizing-the-work-of-resources)
D17:L1062 | - REC-20. Resource execution constraints: limitar recursos simultâneos por grupo de bins (ex.: corredor).
D17:L1063 | OR = um só tipo por vez; AND = vários tipos, cada um com máximo; controle por tempo estimado de saída — [SAP Learning, Managing Resources](https://learning.sap.com/courses/resource-management-in-sap-ewm/managing-resources)
D17:L1064 | ### Inferências da pesquisa (não são da SAP)
D17:L1065 | - Mínimo viável: tipo, grupo, fila, LSD simplificada e prioridade. Interleaving e zonas exigem coordenadas de bin e volume que justifique.
D17:L1066 | - Preservar o bloqueio da WO no início (exceto semiguiado) é indispensável contra execução dupla.
D17:L1067 | ### Não verificado
D17:L1068 | - Precedência LSD x prioridade não declarada na fonte.
D17:L1069 | - Enquadramento de resource management avançado no básico: **não verificado**.
D17:L1070 | ## 4. Warehouse Monitor, indicadores, layout gráfico e analytics
D17:L1071 | ### Síntese
D17:L1072 | O monitor combina visão em árvore, detalhamento e ação direta (métodos). KPIs vêm de measurement services com limiares, exibidos no cockpit e em apps Fiori baseados em CDS.
D17:L1073 | ### Requisitos e fatos com fonte
D17:L1074 | **Estrutura**
D17:L1075 | - MON-01. Transação /SCWM/MON com árvore de nós, dados pai (acima) e filhos (abaixo), lista ALV (ordenar, filtrar, imprimir) e formulário HTML — [SAP Learning, Monitoring](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-monitoring-and-analytical-functions)
D17:L1076 | - MON-02. Nós: documentos (solicitações, WO, WT, inventário), processos (estoque e bin, recursos) e alertas — [SAP Learning, Managing the Warehouse](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/managing-the-warehouse)
D17:L1077 | - MON-03. Estoque físico e disponível em bins, recursos, unidades de transporte no pátio e Difference Analyzer — [SAP Learning, Managing the Warehouse](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/managing-the-warehouse)
D17:L1078 | - MON-04. Hotspots abrem a transação do objeto; monitores próprios, nós variantes com seleção salva e ocultação de nós — [SAP Learning, Monitoring](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-monitoring-and-analytical-functions)
D17:L1079 | - MON-05. Parâmetros de usuário: monitor padrão (/SCWM/MON), mesma sessão (/SCWM/MONNAV), não salvar árvore (/SCWM/MON\_NO\_TREELAY) — [SAP Learning, Monitoring](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-monitoring-and-analytical-functions)
D17:L1080 | **Ações (métodos)** — lista de métodos do EWM 7.0: [SAP Help, Monitor Methods](https://help.sap.com/saphelp_snc70/helpdata/EN/4b/2f87853cc94cb9e10000000a42189b/content.htm)
D17:L1081 | - MON-06. WT: confirmar em primeiro ou segundo plano, cancelar, reimprimir, ver log, ver exceções, mover para nova WO, atribuir/desatribuir WO, simular criação — [SAP Help](https://help.sap.com/saphelp_snc70/helpdata/EN/4b/2f87853cc94cb9e10000000a42189b/content.htm)
D17:L1082 | - MON-07. WO: reter (status Waiting), liberar (Open), unir, cancelar, confirmar, imprimir, atribuir/desatribuir recurso, trocar fila, alterar LSD — [SAP Help](https://help.sap.com/saphelp_snc70/helpdata/EN/4b/2f87853cc94cb9e10000000a42189b/content.htm)
D17:L1083 | - MON-08. Onda: reter, liberar, unir, dividir, excluir, liberar com WO bloqueada, ver log — [SAP Help](https://help.sap.com/saphelp_snc70/helpdata/EN/4b/2f87853cc94cb9e10000000a42189b/content.htm)
D17:L1084 | - MON-09. Bin: bloquear/desbloquear putaway, retirada ou ambos — [SAP Help](https://help.sap.com/saphelp_snc70/helpdata/EN/4b/2f87853cc94cb9e10000000a42189b/content.htm)
D17:L1085 | - MON-10. HU: imprimir, reimprimir, criar WT ad hoc, excluir com desembalagem — [SAP Help](https://help.sap.com/saphelp_snc70/helpdata/EN/4b/2f87853cc94cb9e10000000a42189b/content.htm)
D17:L1086 | - MON-11. Recurso: logon/logoff remoto, trocar fila ou grupo, enviar mensagem ao operador — [SAP Help](https://help.sap.com/saphelp_snc70/helpdata/EN/4b/2f87853cc94cb9e10000000a42189b/content.htm)
D17:L1087 | - MON-12. Inventário: criar, ativar, imprimir, recontar, lançar, mudar prioridade; diferenças por idade (0 a 5 dias, mais de 5) — [SAP Help](https://help.sap.com/saphelp_snc70/helpdata/EN/4b/2f87853cc94cb9e10000000a42189b/content.htm)
D17:L1088 | - MON-13. Integração: ver log, abrir monitor qRFC, executar ou reiniciar fila de mensagens — [SAP Help](https://help.sap.com/saphelp_snc70/helpdata/EN/4b/2f87853cc94cb9e10000000a42189b/content.htm)
D17:L1089 | - MON-14. Solicitações: lançar entrada/saída de mercadoria e criar WT; estoque: movimentar e mudar tipo — [SAP Learning, Using the Monitor](https://learning.sap.com/courses/exploring-business-processes-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/using-the-warehouse-management-monitor)
D17:L1090 | **Alertas**
D17:L1091 | - MON-15. Alertas: ondas vencidas, entregas sem GI/GR no prazo e WTs não concluídas em tempo parametrizado; também no SCM Alert Monitor — [SAP Learning, Managing the Warehouse](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/managing-the-warehouse)
D17:L1092 | **Indicadores**
D17:L1093 | - MON-16. Três níveis: básico (BMS, função entregue), ajustado (TMS = básico + variante + limiares superior/inferior) e calculado (CMS = fórmula) — [SAP Learning, Monitoring](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-monitoring-and-analytical-functions)
D17:L1094 | - MON-17. Exemplos: entregas atrasadas mais de 24 h, inventários abertos há mais de 24 h, HUs em recebimento; execução agendável — [SAP Learning, Managing the Warehouse](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/managing-the-warehouse)
D17:L1095 | - MON-18.
D17:L1096 | Warehouse Cockpit (configuração em /SCWM/EGF\_COCKPIT) com medidores, gráficos e semáforos, atualização automática — [SAP Learning, Managing the Warehouse](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/managing-the-warehouse); [SAP Learning, Monitoring](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-monitoring-and-analytical-functions)
D17:L1097 | - MON-19.
D17:L1098 | Fiori Warehouse KPIs - Operations: cartões como WTs abertas para hoje — [SAP Learning, Monitoring](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-monitoring-and-analytical-functions); detalhamento por ordem de saída, WT e WO desde 2020 — [Blog SAP EWM 2020](https://blogs.sap.com/2020/10/08/sap-extended-warehouse-management-2020-development-overview-part-1-improved-user-experience/)
D17:L1099 | - MON-20. Embedded analytics em CDS views para visão operacional sem replicação; SAP BW para histórico e fontes externas — [SAP Learning, Monitoring](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-monitoring-and-analytical-functions)
D17:L1100 | - MON-21. Custos: FTE médio diário, custo por FTE, custo fixo; saída por FTE e custo por item expedido — [SAP Learning, Monitoring](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-monitoring-and-analytical-functions)
D17:L1101 | **Layout gráfico**
D17:L1102 | - MON-22. Mapa 2D por coordenadas dos bins, com recursos, estado de elementos MFS, bins vazios/bloqueados, frente de rack e objetos livres (paredes, escritórios); filtro por storage type ou nível — [SAP Learning, Storage Bins](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/creating-storage-bins)
D17:L1103 | - MON-23. Transação /SCWM/GWL; coordenadas carregadas por CSV em /SCWM/SBUP; atenção: campo vazio no arquivo apaga o dado existente — [Blog de membro, GWL, S/4HANA 2021](https://groups.community.sap.com/t5/supply-chain-management-blogs-by-members/graphical-warehouse-layout-in-sap-ewm/bc-p/13563953)
D17:L1104 | ### Inferências da pesquisa (não são da SAP)
D17:L1105 | - “Ver e agir na mesma tela” é o requisito central. Todo método deve passar pela mesma regra de negócio e autorização da transação equivalente.
D17:L1106 | - Os métodos vêm de documentação antiga (7.0), mas dão um checklist útil de ações do supervisor.
D17:L1107 | ### Não verificado
D17:L1108 | - Lista de CDS analíticas do EWM e apps Fiori 2023-2025: **não verificado**.
D17:L1109 | ## 5. Framework de exceções e gestão de status
D17:L1110 | ### Síntese
D17:L1111 | A exceção é um código de quatro caracteres válido por contexto e etapa, com efeitos configurados: ajuste da tarefa, status, alerta e workflow.
D17:L1112 | ### Requisitos e fatos com fonte
D17:L1113 | - EXC-01.
D17:L1114 | Cada código é atribuído a business context (processo, ex.: confirmação de WT de putaway, inspeção, MFS) e execution step (ambiente, ex.: desktop, RF, bin de origem ou destino, segundo plano) — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L1115 | - EXC-02. Mostrar ao operador só os códigos válidos no contexto/etapa — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L1116 | - EXC-03. Ações subsequentes: internal process code, workflow, status (bloquear bin ou HU) e alerta — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L1117 | - EXC-04. BIDP (Partial Pick Denial): confirma o possível e tenta nova WT para o restante em outro bin; opcional: workflow, documento de inventário e bloqueio do bin — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L1118 | - EXC-05. BIDF (Full Pick Denial): bin inacessível; nova WT em outro bin, mesmas opções — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L1119 | - EXC-06. DIFD: falta atribuída à entrega de entrada; ajusta a quantidade da entrega e corrige a entrada. DIFW: perda no depósito, lançada na conta de diferenças — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L1120 | - EXC-07. MCAP: gargalo em elemento MFS; interrompe novas WTs até a solução — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L1121 | - EXC-08. Códigos internos disparados pelo sistema (ex.: falta em segundo plano) são mapeados para externos, onde ficam as ações — [SAP Learning, Exception Handling](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/configuring-exception-handling)
D17:L1122 | - EXC-09.
D17:L1123 | Outros códigos: SPLT, NEXT, SKIP, DIFF — [Blog SAP EWM 2020](https://blogs.sap.com/2020/10/08/sap-extended-warehouse-management-2020-development-overview-part-1-improved-user-experience/); SKWO — [SAP Learning, Distributing Work](https://learning.sap.com/courses/resource-management-in-sap-ewm/distributing-work-to-resources)
D17:L1124 | - EXC-10. Código definido por depósito, com 4 caracteres; perfis de exceção vinculados ao usuário limitam quem usa; código pode ser bloqueado — [Blog de membro, Exception Handling](https://community.sap.com/t5/supply-chain-management-blog-posts-by-members/sap-ewm-exception-handling/ba-p/13576724)
D17:L1125 | - EXC-11. Atribuir usuário a exception code profile é atividade do papel de supervisor — [SAP Help EWM 2007, SUPERVISOR](https://help.sap.com/saphelp_ewm2007/helpdata/en/27/8a7842b180c153e10000000a1550b0/content.htm)
D17:L1126 | - EXC-12. Ajuste da entrega por process code: I002/O002 = ajustar à quantidade máxima na entrada/saída; em cross-docking uma exceção (ex.: DTCD) ajusta as duas entregas — [SAP Help EWM 9.0](https://help.sap.com/saphelp_ewm900/helpdata/en/47/da66a138793c85e10000000a42189c/content.htm)
D17:L1127 | - EXC-13. Exceções de automação: leitura falha gera HU nova e move a bin de clarificação; bin ocupado busca novo bin; transelevador com origem vazia cancela e recria WTs — [SAP Help EWM 2007, MFS](https://help.sap.com/saphelp_ewm2007/helpdata/en/46/618458239d0d68e10000000a1553f7/content.htm)
D17:L1128 | ### Inferências da pesquisa (não são da SAP)
D17:L1129 | - Matriz de requisitos sugerida: código x contexto x etapa x perfil x ação x ajuste de entrega x bloqueio x notificação.
D17:L1130 | - Separar DIFD (responsabilidade do fornecedor) de DIFW (perda interna) define a conta contábil e merece decisão da área financeira.
D17:L1131 | ### Não verificado
D17:L1132 | - Lista completa de códigos, process codes e contextos entregues não foi obtida.
D17:L1133 | - Workflow no S/4HANA (tecnologia atual): **não verificado**.
D17:L1134 | ## 6. Labor Management (LM) e turnos
D17:L1135 | ### Síntese
D17:L1136 | O LM compara tempo planejado (padrão de engenharia) com o executado por processador, incluindo mão de obra indireta, e chega a documento de desempenho com aprovação e envio ao RH.
D17:L1137 | ### Requisitos e fatos com fonte
D17:L1138 | - LM-01. Ativar por depósito e internal process step, com exceção por external process step — [SAP Learning, Applying LM](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-labor-management)
D17:L1139 | - LM-02. Com LM ativo, exigir processador, início e fim em WO, inventário, VAS e qualidade. RF captura horários e processador sozinho; no desktop sem início, início = fim e não há comparação — [SAP Learning, Applying LM](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-labor-management)
D17:L1140 | - LM-03.
D17:L1141 | Processador = business partner com papel LM0001, vinculado ao usuário; atributos: depósito, etapas, unidade organizacional, sistema de RH, nível de desempenho — [SAP Learning, Processors](https://learning.sap.com/courses/configuring-labor-management-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/creating-processors)
D17:L1142 | - LM-04. Planned workload criado com o documento e removido na execução; executed workload criado na confirmação com duração planejada, real, processador e horários — [SAP Learning, Applying LM](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-labor-management)
D17:L1143 | - LM-05. Engineered labor standards (ELS): por sequência de passos com fórmulas/condições ou por tabelas BRFplus; recalculado na confirmação com recurso real — [SAP Learning, Applying LM](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-labor-management)
D17:L1144 | - LM-06. Distância por rede de caminhos; sem rede, euclidiana ou Manhattan. Tempo = horizontal/velocidade horizontal + vertical/velocidade vertical — [SAP Learning, Applying LM](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-labor-management)
D17:L1145 | - LM-07.
D17:L1146 | Mão de obra indireta (/SCWM/ILT): limpeza, manutenção, reunião; status In Process e Completed carimbam horários; Completed não altera nem exclui — [SAP Learning, Executed Workload](https://learning.sap.com/courses/configuring-labor-management-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/recording-executed-workload)
D17:L1147 | - LM-08. Ponto (time and attendance): eventos de entrada e saída — [SAP Learning, Executed Workload](https://learning.sap.com/courses/configuring-labor-management-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/recording-executed-workload)
D17:L1148 | - LM-09.
D17:L1149 | Utilização e eficiência agregadas por data, processador, área, etapa e proprietário do estoque; dados do processador podem ser mascarados — [SAP Learning, Workload and Performance](https://learning.sap.com/courses/configuring-labor-management-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/analyzing-workload-and-performance)
D17:L1150 | - LM-10. KPIs: duração total/média/mín./máx., volume, peso, desvio % planejado x real na WO.
D17:L1151 | Este último funciona mesmo sem LM ativo — [SAP Learning, Workload and Performance](https://learning.sap.com/courses/configuring-labor-management-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/analyzing-workload-and-performance)
D17:L1152 | - LM-11.
D17:L1153 | Documento de desempenho por processador e período: Created > For Approval > Approved > Transferred (ou Manually Transferred) > exclusão; etapas anteriores ao envio são reversíveis antes de salvar — [SAP Learning, Employee Performance](https://learning.sap.com/courses/configuring-labor-management-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/evaluating-employee-performance)
D17:L1154 | - LM-12. Valor variável por BAdI ou manual, enviado ao RH como infotipo 579 por /SCWM/EPD\_TRANSFER — [SAP Learning, Employee Performance](https://learning.sap.com/courses/configuring-labor-management-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/evaluating-employee-performance)
D17:L1155 | - LM-13. Planejamento e simulação: fórmulas calculam pessoas necessárias por etapa externa; pré-processamento estima carga a partir de entregas; simulação é descartada ao fechar — [SAP Learning, Applying LM](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-labor-management)
D17:L1156 | - LM-14.
D17:L1157 | Turnos: início, fim, pausas, fator redutor, sequência multi-dia, líder de turno; tolerância antes/depois define a qual turno a atividade pertence — [SAP Learning, Shift Management](https://learning.sap.com/courses/configuring-labor-management-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/configuring-shift-management)
D17:L1158 | - LM-15. Work Schedule por processador com horas extras, ausências e pausas; janela de 30 dias passados a 360 futuros — [SAP Learning, Shift Management](https://learning.sap.com/courses/configuring-labor-management-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/configuring-shift-management)
D17:L1159 | ### Inferências da pesquisa (não são da SAP)
D17:L1160 | - Medição individual e pagamento variável têm implicações trabalhistas e de LGPD no Brasil; submeter a RH e Jurídico antes de incluir no escopo.
D17:L1161 | - MON-16 e LM-10 permitem medir planejado x real sem implantar LM completo.
D17:L1162 | ### Não verificado
D17:L1163 | - Aderência à legislação brasileira: fora das fontes, **não verificado**.
D17:L1164 | ## 7. Usuários, autorizações, auditoria e arquivamento
D17:L1165 | ### Síntese
D17:L1166 | O acesso é por papel (modelo a copiar) com restrição por depósito, e a trilha combina histórico de tarefas confirmadas, documentos de modificação das entregas e logs. Há poucas fontes abertas sobre objetos de autorização.
D17:L1167 | ### Requisitos e fatos com fonte
D17:L1168 | **Papéis**
D17:L1169 | - ACS-01. Papéis-padrão servem de exemplo ou modelo de cópia (busca `*/SCWM*` na PFCG); /SCWM/INFORMATION é somente leitura, para auditores — [SAP Security Guide EWM 7.0](https://help.sap.com/doc/3bbdad3d5e7747db8b321b5135291fa1/7.0/en-US/SAP_Extended_Warehouse_Management_70_Security_GuideE.PDF)
D17:L1170 | - ACS-02. Operador (/SCWM/WORKER): confirma WT, conta inventário, embala, faz logon RF, carga e descarga; monitor só em exibição — [SAP Help EWM 9.0, WORKER](https://help.sap.com/saphelp_ewm900/helpdata/en/8f/037742e042d242e10000000a1550b0/content.htm)
D17:L1171 | - ACS-03. Supervisor (/SCWM/SUPERVISOR): ondas, inventário e lançamento de diferenças, cadastros de recursos, bins e usuários RF, medição e perfis de exceção — [SAP Help EWM 2007, SUPERVISOR](https://help.sap.com/saphelp_ewm2007/helpdata/en/27/8a7842b180c153e10000000a1550b0/content.htm)
D17:L1172 | - ACS-04. A KBA 3571517 informa que os papéis-padrão do EWM estão obsoletos no S/4HANA; usar os itens ACS-02/03 como modelo conceitual, não como entrega atual — [SAP KBA 3571517 (prévia)](https://userapps.support.sap.com/sap/support/knowledge/en/3571517)
D17:L1173 | **Autorização**
D17:L1174 | - ACS-05. Combinar campos por E lógico, até 10 por objeto; consultar objetos em AUTH\_DISPLAY\_OBJECTS — [SAP Security Guide EWM 7.0](https://help.sap.com/doc/3bbdad3d5e7747db8b321b5135291fa1/7.0/en-US/SAP_Extended_Warehouse_Management_70_Security_GuideE.PDF)
D17:L1175 | - ACS-06. Restringir usuário por depósito: acesso negado quando o depósito padrão não é autorizado (Public Edition) — [SAP KBA 3762376](https://userapps.support.sap.com/sap/support/knowledge/en/3762376)
D17:L1176 | - ACS-07. Autorização específica para mão de obra indireta: objeto /SCWM/ILT — [SAP Learning, Executed Workload](https://learning.sap.com/courses/configuring-labor-management-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/recording-executed-workload)
D17:L1177 | - ACS-08. Um usuário nominal por colaborador e uso muito restrito de SAP\_ALL/SAP\_NEW em produção — [SAP Security Guide EWM 7.0](https://help.sap.com/doc/3bbdad3d5e7747db8b321b5135291fa1/7.0/en-US/SAP_Extended_Warehouse_Management_70_Security_GuideE.PDF)
D17:L1178 | **Trilha de auditoria**
D17:L1179 | - ACS-09.
D17:L1180 | Documentos de modificação das entregas: usuário, hora, campo, valor antigo e novo; ativação por tipo (entrada, recebimento previsto, saída, transferência de lançamento, transferência de estoque) — [SAP Security Guide EWM 7.0](https://help.sap.com/doc/3bbdad3d5e7747db8b321b5135291fa1/7.0/en-US/SAP_Extended_Warehouse_Management_70_Security_GuideE.PDF)
D17:L1181 | - ACS-10. Histórico de WT em tabelas próprias: confirmadas (/SCWM/ORDIM\_C), seriais, exceções (/SCWM/ORDIM\_E), movimentos de itens de HU (/SCWM/ORDIM\_H) e log (/SCWM/ORDIM\_L) — [SAP Help EWM 2007, WME\_TO](https://help.sap.com/saphelp_ewm2007/helpdata/en/43/f11947c4c84c60e10000000a155369/content.htm)
D17:L1182 | - ACS-11. Log de ações RF conforme RF-35/36.
D17:L1183 | - ACS-12. Identificar campos com dados pessoais (relatório RSCRDOMA) — [SAP Security Guide EWM 7.0](https://help.sap.com/doc/3bbdad3d5e7747db8b321b5135291fa1/7.0/en-US/SAP_Extended_Warehouse_Management_70_Security_GuideE.PDF)
D17:L1184 | **Arquivamento**
D17:L1185 | - ACS-13. WTs: objeto WME\_TO, com programas de gravação, exclusão e leitura, teste prévio, vários depósitos por execução e consulta posterior no Archive Information System — [SAP Help EWM 2007, WME\_TO](https://help.sap.com/saphelp_ewm2007/helpdata/en/43/f11947c4c84c60e10000000a155369/content.htm)
D17:L1186 | - ACS-14. WOs: WME\_WO, somente depois de arquivadas as WTs correspondentes — [SAP Help EWM 2007, WME\_WO](https://help.sap.com/saphelp_ewm2007/helpdata/en/43/f03ab777a76beee10000000a11466f/content.htm)
D17:L1187 | - ACS-15. Telegramas MFS: WME\_MFS — [SAP Help EWM 2007, WME\_MFS](https://help.sap.com/saphelp_ewm2007/helpdata/en/44/0c75085bfa025de10000000a1553f7/content.htm)
D17:L1188 | - ACS-16. Prazo de residência é parâmetro em dias; as fontes não dão valor padrão — [SAP Help EWM 2007, WME\_WO](https://help.sap.com/saphelp_ewm2007/helpdata/en/43/f03ab777a76beee10000000a11466f/content.htm)
D17:L1189 | ### Inferências da pesquisa (não são da SAP)
D17:L1190 | - Segregação de funções não aparece como matriz pronta no guia. Pares sugeridos pelo pesquisador: contar x lançar diferença; confirmar WT com diferença x aprovar ajuste; cadastrar recurso/usuário x executar; ajustar estoque x autorizar exceção; criar documento de desempenho x aprovar.
D17:L1191 | - No papel de supervisor antigo, contagem, processamento e lançamento de diferenças convivem no mesmo papel ([SAP Help](https://help.sap.com/saphelp_ewm2007/helpdata/en/27/8a7842b180c153e10000000a1550b0/content.htm)); a separação teria de ser desenhada na cópia.
D17:L1192 | ### Não verificado
D17:L1193 | - Lista nominal de objetos de autorização /SCWM/\* e Fiori business roles atuais do EWM: **não verificado** (conteúdo atrás de login). Não citar nomes sem conferir em sistema.
D17:L1194 | - Objeto de arquivamento de HU e retenção exigida pela legislação brasileira: **não verificado**.
D17:L1195 | # Integração do SAP EWM com SAP S/4HANA e sistemas externos: catálogo de requisitos
D17:L1196 | > Convenções. **S→W** = ERP/S/4HANA para o armazém (WMS); **W→S** = armazém para ERP. “Release” indica a versão do documento de origem, não necessariamente a primeira versão em que a função existiu.
D17:L1197 | Muitas páginas foram lidas por extração automática do conteúdo: nomes técnicos (módulos de função, segmentos) devem ser conferidos no sistema antes de congelar contratos.
D17:L1198 | Documentação de R/3 4.6C/4.70 e EWM 7.0–9.4 está marcada como legada; o conceito é útil, mas a disponibilidade em S/4HANA atual é **não verificada** salvo indicação. Os IDs (INT-xx) são destas notas, não da SAP.
D17:L1199 | Colunas de requisito traduzem o comportamento documentado do SAP para o que um WMS próprio precisaria cobrir.
D17:L1200 | ## 1. EWM embarcado (embedded) x descentralizado (decentralized): o que muda na integração?
D17:L1201 | ### Síntese
D17:L1202 | No embarcado, o armazém lê os dados mestre do próprio S/4HANA e pula documentos intermediários. No descentralizado, dados mestre são replicados (ALE/IDoc ou DRF) e entregas trafegam por filas assíncronas serializadas (qRFC).
D17:L1203 | Um WMS próprio externo ao S/4HANA está, por definição, no segundo caso e herda todos esses requisitos.
D17:L1204 | ### Requisitos e fatos com fonte
D17:L1205 | **Comparativo**
D17:L1206 | | Tema | Embarcado | Descentralizado | Fonte |
D17:L1207 | | --- | --- | --- | --- |
D17:L1208 | | Dados mestre | Lê direto parceiro de negócio (BP), material, lote e classificação do lote; não replica | ALE-IDoc ou DRF; CIF não é suportado no descentralizado sobre S/4HANA 2022 | [SAP Community: diferenças embedded x decentralized](https://community.sap.com/t5/supply-chain-management-blogs-by-sap/main-differences-between-sap-extended-warehouse-management-embedded-on-sap/ba-p/13484206) |
D17:L1209 | | Avaliação, centros de custo, WBS, produtos perigosos | Sem replicação | A fonte não detalha (inferência: exige tratamento próprio) | [SAP Community: diferenças embedded x decentralized](https://community.sap.com/t5/supply-chain-management-blogs-by-sap/main-differences-between-sap-extended-warehouse-management-embedded-on-sap/ba-p/13484206) |
D17:L1210 | | Número de ERPs conectados | Um | Vários ERP/S/4HANA | [SAP Community: diferenças embedded x decentralized](https://community.sap.com/t5/supply-chain-management-blogs-by-sap/main-differences-between-sap-extended-warehouse-management-embedded-on-sap/ba-p/13484206) |
D17:L1211 | | Indisponibilidade do ERP | Não mencionado na fonte | Armazém segue operando com documentos já distribuídos; sincroniza via qRFC na volta | [SAP Community: diferenças embedded x decentralized](https://community.sap.com/t5/supply-chain-management-blogs-by-sap/main-differences-between-sap-extended-warehouse-management-embedded-on-sap/ba-p/13484206) |
D17:L1212 | | Lote | Existe uma única vez, sem distribuição | Distribuído por IDoc; alterações do armazém voltam por qRFC | [SAP Learning: Processing Batches](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-batches) |
D17:L1213 | | Documentos de solicitação (IDR, ODR, POR, GRN, EGR) | Não são criados; PDI/PDO/SPC surgem de imediato | Criados por padrão; podem ser pulados (EWM 9.5 ou S/4HANA), com consequências | [SAP Learning: Delivery Document Integration](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-delivery-document-integration) |
D17:L1214 | | Movimento síncrono de mercadorias | Disponível | Não disponível | [SAP Blog: EWM 2020 parte 2](https://blogs.sap.com/2020/10/14/sap-extended-warehouse-management-2020-development-overview-part-2-enhanced-integration/) |
D17:L1215 | | Lançamento de QM e defeitos | Defeitos/notificações integrados só no embarcado (2020) | Conexão QIE ↔ ERP QM | [SAP Blog: EWM 2020 parte 2](https://blogs.sap.com/2020/10/14/sap-extended-warehouse-management-2020-development-overview-part-2-enhanced-integration/); [SAP Learning: ERP QM e QIE](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/integrating-erp-qm-and-qie) |
D17:L1216 | | Uso simultâneo de outras aplicações no mesmo client | Sim (inferência) | Não: PP, SD e MM não devem rodar no client descentralizado para o estoque gerido ali | [SAP Blog: decentralized EWM](https://blogs.sap.com/2020/01/12/decentralized-ewm-on-s-4hana-deployment-transfer-of-master-data-transaction-data-and-functionalities/) |
D17:L1217 | - Na integração embarcada com TM, a remoção da notificação de entrada e do ODR como objetos intermediários é datada do S/4HANA 1610; TM e EWM no mesmo sistema, do 1709 — [SAP Learning: Warehouse Integration (TM)](https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/warehouse-integration)
D17:L1218 | - Um mesmo S/4HANA pode ter um armazém embarcado e outro descentralizado, pois a determinação é pelo depósito (storage location) — [SAP Blog: decentralized EWM](https://blogs.sap.com/2020/01/12/decentralized-ewm-on-s-4hana-deployment-transfer-of-master-data-transaction-data-and-functionalities/)
D17:L1219 | - Compatibilidade do descentralizado sobre S/4HANA 1909+: ERP 6.0 EhP3 ou superior, ou S/4HANA 1610 ou superior — [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf)
D17:L1220 | - A nota SAP 2840129 lista restrições do descentralizado em S/4HANA 1909 — [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf)
D17:L1221 | - Mesmo no embarcado, a transação entre S/4HANA e EWM é descrita como trafegando por qRFC (exceto no modo síncrono) — [SAP Press: data transfers](https://blog.sap-press.com/data-transfers-between-sap-erp-or-sap-s4hana-and-sap-ewm)
D17:L1222 | **Requisitos de dados mestre (S→W)**
D17:L1223 | | ID | Requisito | Detalhe no padrão SAP | Fonte |
D17:L1224 | | --- | --- | --- | --- |
D17:L1225 | | INT-01 | Receber material com só os campos necessários ao armazém | MATMAS reduzido (ZEWMMATMAS): segmentos E1MARAM, E1MARA1, E1MAKTM, E1MARCM, E1MARMM/E1MEANM (dados gerais, textos, centro, unidades de medida e EAN) | [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf) |
D17:L1226 | | INT-02 | Receber clientes e fornecedores | DEBMAS reduzido (E1KNA1M, E1KNA11) e CREMAS reduzido (E1LFA1M, E1LFA1A); alternativa via DRF como BP | [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf) |
D17:L1227 | | INT-03 | Receber características, classes e classificações | CHRMAS, CLSMAS, CLFMAS; tipos de classe 022 e 023 | [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf) |
D17:L1228 | | INT-04 | Receber lotes | BATMAS (BAPI Batch.SaveReplica) | [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf) |
D17:L1229 | | INT-05 | Receber endereços de empresa/organização | ADRMAS (AddressOrg.SaveReplica) | [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf) |
D17:L1230 | | INT-06 | Respeitar a ordem de carga | Características → classes → classificações; classes → materiais e lotes; materiais → lotes; endereços → clientes/fornecedores | [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf) |
D17:L1231 | | INT-07 | Suportar carga inicial e delta | Inicial: BD91, BD92, BD10, BD90, BD12, BD14.
D17:L1232 | Delta: ponteiros de modificação (change pointers) via BD21/RBDMIDOC em job periódico | [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf) |
D17:L1233 | | INT-08 | Filtrar o que é replicado | Por centro, tipo ou grupo de material, depósito, grupo de contas, organização de compras/vendas, tipo de classe | [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf) |
D17:L1234 | | INT-09 | Replicar BP por serviço web, com delta | DRF: objeto 986, modelo de replicação, DRFOUT (inicial e delta), job RDRF\_MESSAGE\_OUT, monitor SRT\_MONI; exige CVI ativo e EhP7 ou S/4HANA 1610+ | [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf) |
D17:L1235 | | INT-10 | Manter material, lote e classe por ALE mesmo com DRF | DRF cobre só clientes, fornecedores/transportadoras e endereços | [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf) |
D17:L1236 | | INT-11 | Mapear chaves entre sistemas | Sistema lógico → sistema de negócio (business system) → grupo (BSG); o BSG separa materiais de mesmo número vindos de sistemas distintos | [SAP Learning: integração ERP–EWM](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-integration-between-sap-erp-and-sap-ewm) |
D17:L1237 | | INT-12 | Tratar vários ERPs | ALE não faz de-para de número de material; BP pode usar mapeamento UKMS via DRF | [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf) |
D17:L1238 | | INT-13 | Mapear armazém | Número de armazém do ERP (3 dígitos) ↔ número do EWM (4 dígitos); obrigatório no embarcado e no descentralizado | [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf); [SAP Learning: integração ERP–EWM](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-integration-between-sap-erp-and-sap-ewm) |
D17:L1239 | | INT-14 | Sincronizar tabelas básicas | Países, unidades de medida, moedas, idiomas (T002, T005, T006, TCURC), Incoterms, condições de expedição, tipos de HU, tipos de material | [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf) |
D17:L1240 | | INT-15 | Obter preço de avaliação para valorar diferenças | Leitura periódica por /SCWM/R\_VALUATION\_SET, sugerida diariamente | [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf) |
D17:L1241 | | INT-16 | Alinhar faixas de numeração | BP/cliente/fornecedor com numeração externa no receptor; numeração interna causa falha de criação | [SAP Blog: decentralized EWM](https://blogs.sap.com/2020/01/12/decentralized-ewm-on-s-4hana-deployment-transfer-of-master-data-transaction-data-and-functionalities/) |
D17:L1242 | | INT-17 | Replicar código ISO de unidade de medida e modelo organizacional | Exigido na conexão do SAP Logistics Management com S/4HANA (produtos, BPs, lotes, listas de códigos) | [SAP Learning: Logistics Management, pré-requisitos](https://learning.sap.com/courses/experiencing-inbound-processes-in-sap-logistics-management/identifying-prerequisites-and-integration-requirements_f2f3e089-2a67-46de-b4e1-9cd66305a993) |
D17:L1243 | - O histórico de interface de WMS externo da SAP recomenda que os dados básicos do material sejam idênticos nos dois lados, com dados específicos de armazém só no WMS (MATMAS\_WMS; doc.
D17:L1244 | legada) — [SAP Help: GR em armazém descentralizado](https://help.sap.com/doc/3e6db6531de6b64ce10000000a174cb4/3.6/en-US/326db6531de6b64ce10000000a174cb4.html)
D17:L1245 | - Na interface descentralizada clássica (R/3 4.6C) não seguiam ao WMS: preços da entrega, dados de exportação/importação, dados de configuração, dados de material perigoso e mensagens de modificação — [SAP Help 4.6C: SAP como ERP](https://help.sap.com/saphelp_46c/helpdata/en/72/a67d56d9b511d185050000e81ddea0/content.htm)
D17:L1246 | **Configuração e canal**
D17:L1247 | - Entre os sistemas: um destino RFC em cada sentido, usuário técnico de RFC no destino, sistemas lógicos e modelo de distribuição — [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf)
D17:L1248 | - A ativação no ERP usa “RFC assíncrono enfileirado e serializado” e gera o modelo de distribuição para entrega de entrada, entrega de saída e requisição de material de produção — [SAP Learning: integração ERP–EWM](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-integration-between-sap-erp-and-sap-ewm)
D17:L1249 | - Parâmetros sugeridos (guia v2.7, 2021): fila de entrada com runtime máx.
D17:L1250 | 60, 30 tentativas e pausa de 300; até 25 repetições automáticas em erro de bloqueio (mensagem /SPE/IF\_SERVICES 023) — [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf)
D17:L1251 | ### Inferências da pesquisa (não são da SAP)
D17:L1252 | - Para um WMS próprio, a lista mínima de cadastros é: material + unidades + EAN, BP (cliente, fornecedor, transportadora), lote + classificação, centro/depósito e tabelas de códigos.
D17:L1253 | - A continuidade operacional durante parada do ERP é um argumento a favor do desenho descentralizado e deveria virar requisito não funcional explícito, com limite de tempo definido pelo negócio.
D17:L1254 | - Características de lote exigem CHRMAS/CLSMAS/CLFMAS além de BATMAS: se a origem do material for característica de lote, esse trio entra no escopo.
D17:L1255 | ### Não verificado
D17:L1256 | - Uso de bgRFC na integração ERP–EWM: **não verificado**; os guias lidos citam só qRFC.
D17:L1257 | - Lista completa de diferenças funcionais (notas 2840129, 3218673, 3216648) exige acesso ao SAP for Me; não lida.
D17:L1258 | - Restrições de release posteriores a S/4HANA 2023 não foram levantadas.
D17:L1259 | ## 2. Integração de entregas: distribuição, confirmação, parcial, divisão, alteração, cancelamento e estorno
D17:L1260 | ### Síntese
D17:L1261 | A entrega é o contrato central. O ERP replica a entrega; o armazém executa e confirma; o ERP contabiliza. O padrão lista dezesseis eventos distintos, incluindo alteração antes da entrada, recusa de alteração, divisão, corte de quantidade e estorno.
D17:L1262 | ### Requisitos e fatos com fonte
D17:L1263 | **Catálogo de mensagens de entrega (doc.
D17:L1264 | EWM 2007 e SCM 7.0 EhP2)** — fontes: [SAP Help EWM 2007: interfaces](https://help.sap.com/saphelp_ewm2007/helpdata/en/ee/8404414dc5f16fe10000000a1550b0/content.htm); [SAP Help SCM 7.0 EhP2: interfaces](https://help.sap.com/saphelp_SCM700_ehp02_hana/helpdata/en/68/cecb53ad377114e10000000a174cb4/content.htm)
D17:L1265 | | ID | Evento | Direção | Interface SAP |
D17:L1266 | | --- | --- | --- | --- |
D17:L1267 | | INT-20 | Criar entrega de entrada no armazém | S→W | /SCWM/INB\_DLV\_SAVEREPLICA |
D17:L1268 | | INT-21 | Criar no ERP entrega de entrada nascida no armazém | W→S | /SPE/INB\_DELIVERY\_SAVEREPLICA |
D17:L1269 | | INT-22 | Confirmar entrada de mercadorias (GR) | W→S | /SPE/INB\_DELIVERY\_CONFIRM\_DECENTRAL |
D17:L1270 | | INT-23 | Corrigir ou estornar GR | W→S | /SPE/INB\_DELIVERY\_CONFIRM\_DECENTRAL |
D17:L1271 | | INT-24 | Enviar alteração antes do GR e confirmar exclusão | W→S | /SPE/INB\_DELIVERY\_REPLACE |
D17:L1272 | | INT-25 | Substituir entrega de entrada alterada | S→W | /SCWM/INB\_DELIVERY\_REPLACE |
D17:L1273 | | INT-26 | Aceitar ou recusar a alteração recebida | W→S | /SPE/INB\_DELIVERY\_RESPONSE |
D17:L1274 | | INT-27 | Informar divisão da entrega de entrada | W→S | /SPE/INB\_DELIVERY\_SPLIT |
D17:L1275 | | INT-28 | Criar entrega de saída (verificada ou não) | S→W | /SCWM/OUTB\_DLV\_SAVEREPLICA |
D17:L1276 | | INT-29 | Pedir alteração de quantidade | S→W | /SCWM/OBDL\_CHNG\_QUAN\_MUL |
D17:L1277 | | INT-30 | Recusar alteração de quantidade | W→S | BAPI\_OUTB\_DELIVERY\_REJECT |
D17:L1278 | | INT-31 | Informar corte de separação (pick denial), alteração ou estorno de saída (GI) | W→S | BAPI\_OUTB\_DELIVERY\_CHANGE |
D17:L1279 | | INT-32 | Confirmar GI ou liberar faturamento antes do GI | W→S | BAPI\_OUTB\_DELIVERY\_CONFIRM\_DECENTRAL |
D17:L1280 | | INT-33 | Informar divisão da entrega de saída | W→S | BAPI\_OUTB\_DELIVERY\_SPLIT\_DECENTRAL |
D17:L1281 | | INT-34 | Criar no ERP ordem de saída nascida no armazém | W→S | /SPE/OUTB\_DELIVERY\_SAVEREPLICA |
D17:L1282 | | INT-35 | Excluir entrega não verificada | S→W | /SCWM/OUTB\_DLV\_CHANGE |
D17:L1283 | **Regras de entrada (doc. EWM 9.1)** — [SAP Help EWM 9.1: inbound](https://help.sap.com/saphelp_ewm91/helpdata/en/97/0f0241bd87ef6fe10000000a1550b0/content.htm)
D17:L1284 | - INT-36: itens com erro de validação no ERP chegam bloqueados; os demais seguem abertos para execução.
D17:L1285 | - INT-37: a alteração vinda do ERP só substitui a entrega se a atividade do armazém estiver “Not Started”; senão, é recusada com resposta.
D17:L1286 | - INT-38: alteração só de cabeçalho envia o cabeçalho; alteração de item envia o documento inteiro. O ERP não sobrescreve campos que o armazém não fornece (tipo de documento, código da empresa).
D17:L1287 | - INT-39: GR parcial ou total, com confirmação por parcial ou pela entrega inteira, e dados de HU opcionais.
D17:L1288 | - INT-40: estorno ou correção gera documento de material no armazém e nova confirmação ao ERP.
D17:L1289 | - INT-41: ao dividir, o armazém atribui os números de documento e item no ERP; as faixas não podem se sobrepor às do ERP.
D17:L1290 | - INT-42: se o ERP rejeitar a confirmação, a mensagem volta à fila de entrada até ser reiniciada.
D17:L1291 | **Regras de saída (doc. EWM 9.1)** — [SAP Help EWM 9.1: outbound](https://help.sap.com/saphelp_ewm91/helpdata/en/3a/c90441e2c7ee6fe10000000a1550b0/content.htm)
D17:L1292 | - INT-43: entrega não verificada (unchecked) serve só para prévia e não pode ser executada; ao ser verificada, chega um par exclusão + criação.
D17:L1293 | - INT-44: corte de separação reduz a quantidade, grava código de exceção e avisa o ERP com indicador de origem, o que pode disparar novo fornecimento.
D17:L1294 | - INT-45: mudança de quantidade do ERP só é aceita se a ordem ainda não estiver em processamento; o resultado (aceite ou recusa) é sempre devolvido.
D17:L1295 | - INT-46: a entrega de saída só pode ser cancelada se não estiver “In Transit”.
D17:L1296 | - INT-47: suportar faturamento antes do GI, por rota.
D17:L1297 | - INT-48: divisão quando a carga não cabe no veículo, com numeração em faixa própria.
D17:L1298 | **Outras regras**
D17:L1299 | - INT-49: distribuição imediata ou retida (“Stop distribution”), com liberação manual (Outbound Delivery Monitor ou VL06D) — [SAP Learning: integração ERP–EWM](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-integration-between-sap-erp-and-sap-ewm)
D17:L1300 | - INT-50: bloqueio de distribuição por regra de negócio antes de gravar: BAdI LE\_SHP\_CHECK\_DISTRIBUTION (S/4HANA Cloud 2111) — [SAP Blog: Logistics Execution Cloud 2111](https://blogs.sap.com/2021/11/17/sap-logistics-execution-in-sap-s-4hana-cloud-2111-development-overview/)
D17:L1301 | - INT-51: “Deliv.Chg” permite ao S/4HANA alterar entrega já em processamento no EWM (só quando o ERP é S/4HANA) — [SAP Learning: integração ERP–EWM](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-integration-between-sap-erp-and-sap-ewm)
D17:L1302 | - INT-52: “GR fr. EWM only” decide se o GR de ordem de produção pode nascer no ERP ou só no armazém — [SAP Learning: integração ERP–EWM](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-integration-between-sap-erp-and-sap-ewm)
D17:L1303 | - INT-53: de-para de tipo de entrega e categoria de item do ERP para tipos do armazém, por sistema de origem — [SAP Learning: Delivery Document Integration](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-delivery-document-integration)
D17:L1304 | - INT-54: tolerâncias de sobre/subentrega no item e códigos de processo para divergência de quantidade — [SAP Learning: Delivery Document Integration](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-delivery-document-integration)
D17:L1305 | - Na interface descentralizada clássica: GR parcial chega ao estoque de imediato e a entrega completa-se com o último parcial; **não havia estorno de GR parcial**, só entrega de saída inversa (doc.
D17:L1306 | legada ECC) — [SAP Help: GR em armazém descentralizado](https://help.sap.com/doc/3e6db6531de6b64ce10000000a174cb4/3.6/en-US/326db6531de6b64ce10000000a174cb4.html).
D17:L1307 | O EWM, ao contrário, reporta estornos pela interface — [SAP Help EWM 9.1: inbound](https://help.sap.com/saphelp_ewm91/helpdata/en/97/0f0241bd87ef6fe10000000a1550b0/content.htm)
D17:L1308 | - Na clássica, o WMS não verificava sobre/subentrega na confirmação de saída (4.6C, legada) — [SAP Help 4.6C: GI em armazém descentralizado](https://help.sap.com/saphelp_46c/helpdata/en/f2/dea339028d095ce10000000a114084/content.htm)
D17:L1309 | - Alteração síncrona da entrega distribuída (R/3 4.70): o ERP pergunta ao WMS se aceita, o WMS aceita ou recusa, e só então a atualização segue assíncrona; exige os dois sistemas no ar — [SAP Help 4.70: alteração de entregas](https://help.sap.com/saphelp_470/helpdata/en/d4/40053c86f9520ce10000000a114084/content.htm)
D17:L1310 | - Campos mantidos em sincronia nesse modelo: peso bruto/líquido, volume, quantidade, porta, exclusão, validade (item), datas e horas, identificação externa, Incoterms, rota, condição de expedição, prioridade, ponto de descarga, bloqueio de entrega — [SAP Help 4.70: alteração de entregas](https://help.sap.com/saphelp_470/helpdata/en/d4/40053c86f9520ce10000000a114084/content.htm)
D17:L1311 | **Estoque: mapeamento e tipos** — [SAP Learning: Availability Groups](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-availability-groups-for-inventory-management-im)
D17:L1312 | - INT-55: centro + depósito + sistema lógico + armazém → grupo de disponibilidade (availability group).
D17:L1313 | - INT-56: grupo de disponibilidade + tipo de estoque independente de local → tipo de estoque do EWM (livre, qualidade, bloqueado, devolução).
D17:L1314 | - INT-57: distinguir recebido na doca (ROD) de disponível (AFS), com lançamento de transferência (posting change) automático ao fim da armazenagem; usar dois depósitos é o padrão, um é opcional.
D17:L1315 | - INT-58: todo estoque leva dois parceiros: proprietário (owner) e parte autorizada a dispor (party entitled to dispose); em consignação, o proprietário é o fornecedor.
D17:L1316 | - Exemplo de tipos padrão do guia: F1–F2, Q3–Q4, B5–B6, S5–S6, R7–R8 — [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf)
D17:L1317 | ### Inferências da pesquisa (não são da SAP)
D17:L1318 | - O WMS próprio precisa de máquina de estados por entrega com pelo menos: recebida, não iniciada, em processo, parcialmente confirmada, concluída, dividida, cancelada e estornada, porque aceite/recusa de alteração depende do estado.
D17:L1319 | - Todo pedido de alteração do ERP precisa de resposta explícita; silêncio não é um resultado previsto no padrão.
D17:L1320 | - Faixas de numeração exclusivas para documentos criados pelo WMS são pré-requisito de divisão e de documento nascido no armazém.
D17:L1321 | ### Não verificado
D17:L1322 | - Conteúdo campo a campo das interfaces /SPE/ e /SCWM/: não lido (exige SE37 no sistema).
D17:L1323 | - Se todas as interfaces acima continuam com a mesma assinatura em S/4HANA 2023+: **não verificado**.
D17:L1324 | ## 3. Movimentos de mercadoria, produção, STO, devoluções e subcontratação
D17:L1325 | ### Síntese
D17:L1326 | Há dois canais: mensagens de entrega (GR, GI, transferência por entrega) e mensagens de movimento sem entrega (diferenças, ajustes, mudança de tipo de estoque). O modo síncrono dispensa entregas, mas só existe no embarcado. STO gera uma cadeia de duas entregas; subcontratação tem restrições sérias com lote.
D17:L1327 | ### Requisitos e fatos com fonte
D17:L1328 | - INT-60: movimentos sem entrega usam /SPE/GOODSMVT\_CREATE (W→S) em: diferenças de inventário, carga inicial de estoque, mudança avulsa de posição e mudança de tipo de estoque (EWM 9.0) — [SAP Help EWM 9.0: goods movements](https://help.sap.com/saphelp_ewm900/helpdata/en/9d/f36e12019b499fa616a2314edf0c1a/content.htm)
D17:L1329 | - INT-61: essa mensagem leva produto, quantidade, lote e número de série, **mas não HU**; HU só trafega na interface de entrega — [SAP Help EWM 9.0: goods movements](https://help.sap.com/saphelp_ewm900/helpdata/en/9d/f36e12019b499fa616a2314edf0c1a/content.htm)
D17:L1330 | - INT-62: mensagens com mais de 499 itens são divididas, para o documento financeiro não passar de 999 itens — [SAP Help EWM 9.0: goods movements](https://help.sap.com/saphelp_ewm900/helpdata/en/9d/f36e12019b499fa616a2314edf0c1a/content.htm)
D17:L1331 | - INT-63: serialização: movimentos ligados à entrega vão na fila da própria entrega; os demais, em fila geral — [SAP Help EWM 9.0: goods movements](https://help.sap.com/saphelp_ewm900/helpdata/en/9d/f36e12019b499fa616a2314edf0c1a/content.htm)
D17:L1332 | - INT-64: transferência entre depósitos em duas etapas gera entrega quando um dos depósitos é gerido por WMS; em uma etapa só é possível se o outro depósito não for gerido (4.6C, legada) — [SAP Help 4.6C: transferências](https://help.sap.com/saphelp_46c/helpdata/en/5d/dba339a28e0554e10000000a114084/content.htm)
D17:L1333 | **Movimento síncrono (só embarcado)**
D17:L1334 | - 1909: manufatura repetitiva (consumo e GR) — [SAP Blog: EWM 1909 parte 2](https://blogs.sap.com/2019/10/09/sap-extended-warehouse-management-1909-development-updates-part-2-enhanced-integration/)
D17:L1335 | - 2020: ordens de produção e processo; BAPI\_GOODSMVT\_CREATE e BAPI\_GOODSMVT\_CANCEL; aba de armazém na MIGO; Kanban; dispensa entregas nos processos cobertos — [SAP Blog: EWM 2020 parte 2](https://blogs.sap.com/2020/10/14/sap-extended-warehouse-management-2020-development-overview-part-2-enhanced-integration/)
D17:L1336 | - 2021: GR de pedido de compra e de ordem de produção para produtos não embalados nos apps de recebimento — [SAP Blog: EWM 2021](https://blogs.sap.com/2021/10/14/sap-extended-warehouse-management-in-sap-s-4hana-2021-whats-new/)
D17:L1337 | - Ativação por armazém: tudo, só transferências, só entradas ou só saídas.
D17:L1338 | Pedido de compra não deve ter chave de controle de confirmação, que geraria entrega (fonte secundária, SAP Press) — [SAP Press: synchronous goods movement](https://blog.sap-press.com/performing-synchronous-goods-movement-posting-in-embedded-ewm-a-complete-guide?hs_amp=true)
D17:L1339 | **Produção**
D17:L1340 | - INT-65: abastecimento por entregas com movimentos 313 (saída) e 315 (entrada), com estoque em transferência entre os passos (EWM 9.4) — [SAP Help EWM 9.4: produção 313/315](https://help.sap.com/saphelp_ewm94/helpdata/en/04/7c982c68214e6fb5c5bd0c87561322/content.htm)
D17:L1341 | - INT-66: receber requisição de material de produção (PMR) como objeto próprio do modelo de distribuição — [SAP Learning: integração ERP–EWM](https://learning.sap.com/courses/basic-customizing-in-sap-s-4hana-ewm/setting-up-the-integration-between-sap-erp-and-sap-ewm)
D17:L1342 | - Integração com ECC EHP5+: ordens de produção seguem ao EWM descentralizado e lançamentos de consumo voltam (2021) — [SAP Blog: EWM 2021](https://blogs.sap.com/2021/10/14/sap-extended-warehouse-management-in-sap-s-4hana-2021-whats-new/)
D17:L1343 | - Ordens de manutenção (PM): materiais separados via entrega de saída com referência a ordem PM e reserva (2021) — [SAP Blog: EWM 2021](https://blogs.sap.com/2021/10/14/sap-extended-warehouse-management-in-sap-s-4hana-2021-whats-new/)
D17:L1344 | **STO**
D17:L1345 | - INT-67: sequência: STO → entrega de saída ao armazém → separação e GI → confirmação ao ERP → estoque em trânsito → criação da entrega de entrada no destino → GR — [SAP Learning: processos internos, 2VL](https://learning.sap.com/courses/implementing-sap-s-4hana-cloud-public-edition-warehouse-management/integrating-sap-s-4hana-private-cloud-sap-ewm-internal-warehouse-processes_aeca3fd9-c4b0-4fca-9645-877ed669e107)
D17:L1346 | - INT-68: a entrega de entrada do destino nasce do GI e copia lote e embalagem da saída; se o destino não for gerido por WMS, o GR é feito no S/4HANA — [SAP Press: 3PL e WMS](https://blog.sap-press.com/integration-options-and-process-flows-for-3pl-with-warehouse-management-systems-in-sap)
D17:L1347 | - INT-69: cobrir três combinações: gerido→gerido, IM→gerido, gerido→IM (escopo 2VL) — [SAP Learning: processos internos, 2VL](https://learning.sap.com/courses/implementing-sap-s-4hana-cloud-public-edition-warehouse-management/integrating-sap-s-4hana-private-cloud-sap-ewm-internal-warehouse-processes_aeca3fd9-c4b0-4fca-9645-877ed669e107)
D17:L1348 | - Exemplo prático: a saída SPED dispara a entrega de entrada após o GI (blog de membro) — [SAP Blog (membro): STO intra-centro](https://blogs.sap.com/t5/supply-chain-management-blogs-by-members/intracompany-sto-with-in-the-plant-between-two-ewm-managed-warehouses/ba-p/13589053)
D17:L1349 | - INT-70: HU não única entre entregas de STO exige configuração de numeração específica — [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf)
D17:L1350 | **Devoluções**
D17:L1351 | - INT-71: devolução a fornecedor: pedido de devolução → entrega de devolução ao WMS → separação e GI → confirmação — [SAP Press: 3PL e WMS](https://blog.sap-press.com/integration-options-and-process-flows-for-3pl-with-warehouse-management-systems-in-sap)
D17:L1352 | - INT-72: devolução de cliente: ordem de devolução → entrega de entrada de devolução → GR no WMS → lançamento automático no S/4HANA — [SAP Press: 3PL e WMS](https://blog.sap-press.com/integration-options-and-process-flows-for-3pl-with-warehouse-management-systems-in-sap)
D17:L1353 | - Inspeção em devolução de cliente no embarcado 1909 só com Advanced Returns Management — [SAP Blog: EWM & QM 1909](https://blogs.sap.com/2019/12/12/ewm-qm-integration-in-sap-s-4hana-1909/)
D17:L1354 | **Subcontratação**
D17:L1355 | - INT-73: entregas de entrada de subcontratação com componentes geridos por lote ou com avaliação separada (split valuation) falham ou determinam componente errado, porque o MM lança componentes em segundo plano; GR parcial e devolução não têm suporte pleno.
D17:L1356 | Vale para Cloud WM, armazém 3PL e EWM descentralizado (S/4HANA Cloud Public Edition) — [SAP KBA 3667644](https://userapps.support.sap.com/sap/support/knowledge/en/3667644)
D17:L1357 | - Contorno SAP: dar entrada em depósito só IM, lançar com componentes exatos e depois transferir — [SAP KBA 3667644](https://userapps.support.sap.com/sap/support/knowledge/en/3667644)
D17:L1358 | ### Inferências da pesquisa (não são da SAP)
D17:L1359 | - Um WMS próprio externo deve ser assíncrono por desenho; o ganho do modo síncrono só é reproduzível chamando API/BAPI do S/4HANA na transação do operador, com o custo de acoplamento de disponibilidade.
D17:L1360 | - O limite de 499 itens deve virar regra de particionamento de mensagens de ajuste.
D17:L1361 | - Se HU não vai na mensagem de movimento, um WMS que precise de HU no ERP deve usar sempre o canal de entrega.
D17:L1362 | ### Não verificado
D17:L1363 | - Fluxo de envio de componentes ao subcontratado (movimento 541) via entrega no EWM: **não verificado**.
D17:L1364 | - Comportamento da restrição de subcontratação em S/4HANA on-premise/Private: a KBA só cita Public Edition.
D17:L1365 | ## 4. Lote, qualidade, número de série, HU/SSCC, diferenças de inventário, comparação de estoque e fechamento
D17:L1366 | ### Síntese
D17:L1367 | O ERP é mestre do lote, mas o armazém precisa criá-lo no recebimento e devolvê-lo ao ERP antes do GR. Na conciliação o padrão SAP toma o armazém como verdade e ajusta o ERP.
D17:L1368 | ### Requisitos e fatos com fonte
D17:L1369 | **Lote**
D17:L1370 | - INT-80: ERP é o sistema mestre; lote pode ser criado antes da entrega, durante a entrega no ERP ou na entrega do armazém (criado no ERP por chamada remota); precisa existir antes do GR — [SAP Learning: Processing Batches](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-batches)
D17:L1371 | - INT-81: na entrega de entrada só se mantêm direto data de produção, validade e **país de origem**; as demais características ficam no mestre do lote — [SAP Learning: Processing Batches](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-batches)
D17:L1372 | - INT-82: níveis de lote: centro, material ou client; todos suportados — [SAP Learning: Processing Batches](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-batches)
D17:L1373 | - INT-83: faixas de numeração de lote do ERP e do armazém não podem se sobrepor; lotes criados no EWM sincronizam de forma assíncrona; características padrão LOBM\_\* devem existir nos dois lados — [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf)
D17:L1374 | - INT-84: criação de lote no EWM descentralizado: a partir do S/4HANA 2020 FPS01 — [SAP Learning: Batch Managed Products](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-batch-managed-products)
D17:L1375 | - INT-85: latência: por IDoc há dependência de change pointers e job; a nota 2881061 trata da transferência imediata — [SAP Learning: Processing Batches](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-batches); [SAP Learning: Batch Managed Products](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-batch-managed-products)
D17:L1376 | - INT-86: o EWM **não** determina lote. O ERP determina, ou envia só os critérios (parâmetro BatchDetEW) e o armazém escolhe o estoque pela estratégia de separação — [SAP Learning: Batch Managed Products](https://learning.sap.com/courses/advanced-customizing-in-sap-s-4hana-ewm/using-batch-managed-products)
D17:L1377 | - INT-87: determinação na ordem de venda não divide lote; na entrega, divide — [SAP Learning: Processing Batches](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/processing-batches)
D17:L1378 | - País de origem: LOBM\_HERKL é a característica padrão; no exemplo, cada GR parcial cria um lote por origem e o estoque fica separado no monitor (blog 2018, EWM sobre SCM) — [SAP Blog: country of origin](https://blogs.sap.com/2018/10/29/how-to-fetch-country-of-origin-field-from-erp-to-ewm-for-stock-separation/)
D17:L1379 | - Avaliação separada + lote: o EWM guarda só o número do lote, não o tipo de avaliação; levar o tipo exige lote no nível de centro (LOBM\_BWTAR, classe 022, EWM 9.4+); com split valuation o lote deve nascer no ERP (mesmo blog) — [SAP Blog: country of origin](https://blogs.sap.com/2018/10/29/how-to-fetch-country-of-origin-field-from-erp-to-ewm-for-stock-separation/)
D17:L1380 | **Qualidade (QM)**
D17:L1381 | - INT-88: ativar documento de inspeção no armazém cria lote de inspeção no ERP QM (origem 17); a decisão de emprego (usage decision) volta ao armazém — [SAP Learning: ERP QM e QIE](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/integrating-erp-qm-and-qie)
D17:L1382 | - INT-89: decisão parcial, por exemplo por HU — [SAP Learning: ERP QM e QIE](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/integrating-erp-qm-and-qie)
D17:L1383 | - INT-90: replicar o setup de inspeção por IDoc MATQM (transação QL11) — [SAP Learning: ERP QM e QIE](https://learning.sap.com/courses/quality-management-in-sap-s-4hana-ewm/integrating-erp-qm-and-qie)
D17:L1384 | - INT-91: ações de sequência: liberar, bloquear, sucatear para centro de custo, consumir amostra, devolver, mover — [SAP Blog: EWM 2020 parte 2](https://blogs.sap.com/2020/10/14/sap-extended-warehouse-management-2020-development-overview-part-2-enhanced-integration/)
D17:L1385 | - INT-92: receber certificado externo de qualidade na entrega e repassá-lo ao lote de inspeção (2022) — [SAP Blog: EWM 2022](https://blogs.sap.com/2022/10/30/sap-extended-warehouse-management-in-sap-s-4hana-2022-whats-new/)
D17:L1386 | - Limitações do 1909 embarcado: com SKIP o tipo de estoque não é atualizado; estoque em lote de inspeção não vai a depósito não-EWM — [SAP Blog: EWM & QM 1909](https://blogs.sap.com/2019/12/12/ewm-qm-integration-in-sap-s-4hana-1909/)
D17:L1387 | **Número de série**
D17:L1388 | - INT-93: copiar séries da entrega do ERP; permitir edição até o GR; se obrigatórias, bloquear o movimento sem elas — [SAP Help EWM 9.1: séries em entregas](https://help.sap.com/saphelp_ewm91/helpdata/en/d6/2ef641e14e6024e10000000a1550b0/content.htm)
D17:L1389 | - INT-94: na saída, série pode vir da tarefa confirmada, da digitação ou do scanner; depois de copiada não se altera; em divisão, seguir a HU que contém a série — [SAP Help EWM 9.1: séries em entregas](https://help.sap.com/saphelp_ewm91/helpdata/en/d6/2ef641e14e6024e10000000a1550b0/content.htm)
D17:L1390 | - 2020: perfil único de série para ERP e EWM — [SAP Blog: EWM 2020 parte 2](https://blogs.sap.com/2020/10/14/sap-extended-warehouse-management-2020-development-overview-part-2-enhanced-integration/)
D17:L1391 | **HU e SSCC**
D17:L1392 | - INT-95: definir faixas internas/externas de HU por sistema e quem cria a HU; o guia recomenda SSCC — [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf)
D17:L1393 | - INT-96: receber HU no aviso de expedição (ASN) e devolvê-la na confirmação — [SAP Help EWM 9.1: inbound](https://help.sap.com/saphelp_ewm91/helpdata/en/97/0f0241bd87ef6fe10000000a1550b0/content.htm)
D17:L1394 | - 2022: leitura de etiqueta VDA 4994 com identificação de HU de 22 dígitos — [SAP Blog: EWM 2022](https://blogs.sap.com/2022/10/30/sap-extended-warehouse-management-in-sap-s-4hana-2022-whats-new/)
D17:L1395 | **Diferenças de inventário e conciliação**
D17:L1396 | - INT-97: diferenças vêm de inventário, tarefas confirmadas e reclamações; devem ser analisadas antes de ir ao ERP (Difference Analyzer) — [SAP Help EWM 7.0: Difference Analyzer](https://help.sap.com/saphelp_ewm70/helpdata/en/4c/b4e7d24c1f1921e10000000a15822b/content.htm)
D17:L1397 | - INT-98: grupo de tolerância por usuário; semáforo vermelho/amarelo/verde; bloqueio com motivo; notas — [SAP Help EWM 7.0: Difference Analyzer](https://help.sap.com/saphelp_ewm70/helpdata/en/4c/b4e7d24c1f1921e10000000a15822b/content.htm)
D17:L1398 | - INT-99: lançar detalhado ou acumulado por chave de estoque, para compensar sobras e faltas e reduzir lançamentos; agendável em job — [SAP Help EWM 7.0: Difference Analyzer](https://help.sap.com/saphelp_ewm70/helpdata/en/4c/b4e7d24c1f1921e10000000a15822b/content.htm)
D17:L1399 | - INT-100: separar soma por unidade alternativa se ela for comunicada ao ERP — [SAP Help EWM 9.1: diferenças por AUoM](https://help.sap.com/saphelp_ewm91/helpdata/en/21/25de2418fc49b191f3b73c3210f3e1/content.htm)
D17:L1400 | - INT-101: comparação de estoque (/SCWM/ERP\_STOCKCHECK): assume que o armazém está certo e ajusta o ERP, no nível de depósito — [SAP Learning: Physical Inventory](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-a-physical-inventory)
D17:L1401 | - INT-102: esse ajuste é lançado de forma síncrona no ERP, sem fila, e não gera movimento no armazém — [SAP Help EWM 9.0: goods movements](https://help.sap.com/saphelp_ewm900/helpdata/en/9d/f36e12019b499fa616a2314edf0c1a/content.htm)
D17:L1402 | - INT-103: antes de corrigir, tratar mensagens presas em fila; o app sinaliza linhas não corrigíveis (S/4HANA Cloud, app a partir de CE2508) — [SAP KBA 3668276](https://userapps.support.sap.com/sap/support/knowledge/en/3668276)
D17:L1403 | - INT-104: a comparação é só de quantidade; divergência de número de série falha com erro M7175 — [SAP KBA 3668276](https://userapps.support.sap.com/sap/support/knowledge/en/3668276)
D17:L1404 | - INT-105: comparar também estoque com status restrito; ele não aparece em certas visões padrão do ERP e simula divergência — [SAP KBA 3666118](https://userapps.support.sap.com/sap/support/knowledge/en/3666118)
D17:L1405 | - INT-106: correção de contagem gera documento de inventário adicional — [SAP Help EWM 7.0: Difference Analyzer](https://help.sap.com/saphelp_ewm70/helpdata/en/4c/b4e7d24c1f1921e10000000a15822b/content.htm)
D17:L1406 | **Fechamento de período**
D17:L1407 | - INT-107: mensagem parada por período contábil fechado é erro de aplicação e precisa de ação humana e reprocesso — [SAP Blog: message queues](https://blogs.sap.com/2023/02/20/message-queues-in-sap-ewm/)
D17:L1408 | - INT-108: inventário periódico anual costuma ocorrer no fim do exercício, com possível proibição de movimentos — [SAP Learning: Physical Inventory](https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-a-physical-inventory)
D17:L1409 | ### Inferências da pesquisa (não são da SAP)
D17:L1410 | - Para separar estoque por origem (nacional x importado), o país de origem no lote é o único dos atributos lidos que tem suporte direto na entrega de entrada; isso favorece lote com LOBM\_HERKL em vez de só tipo de avaliação. Decisão de avaliação contábil é outro assunto e não foi avaliada aqui.
D17:L1411 | - Rotina de conciliação proposta: (1) congelar corte; (2) verificar filas vazias; (3) comparar por material + centro + depósito + lote + tipo de estoque; (4) classificar em trânsito x real; (5) ajustar com aprovação e trilha. Só os passos 2, 3 (parcial) e 5 têm paralelo documentado.
D17:L1412 | - Fechamento mensal deve incluir verificação “filas zeradas” antes de fechar MM/FI.
D17:L1413 | ### Não verificado
D17:L1414 | - Procedimento SAP específico de fechamento de período para EWM: não encontrado em fonte primária.
D17:L1415 | - Granularidade completa do relatório de comparação (lote, estoque especial): não confirmada.
D17:L1416 | - Regra de composição do SSCC (GS1): fora das fontes lidas.
D17:L1417 | ## 5. Interfaces para WMS externo não SAP: IDocs, BAPIs, SOAP/OData, eventos, filas, monitoramento, idempotência
D17:L1418 | ### Síntese
D17:L1419 | Há três rotas documentadas: (a) IDoc/BAPI de armazém descentralizado (SaveReplica/ConfirmDecentral); (b) serviços SOAP para armazém de terceiros, com escopo 1ZQ e cenário SAP\_COM\_0440 na Public Cloud; (c) OData de entrega e de documento de material.
D17:L1420 | Não encontrei garantia padrão de idempotência para essas APIs; o WMS deve assumi-la.
D17:L1421 | ### Requisitos e fatos com fonte
D17:L1422 | **Rota A: IDoc/BAPI**
D17:L1423 | | ID | Mensagem | Direção | Uso | Fonte |
D17:L1424 | | --- | --- | --- | --- | --- |
D17:L1425 | | INT-110 | SHP\_IBDLV\_SAVE\_REPLICA (tipo …02) | S→W | Criar entrega de entrada | [SAP Community: ERP não SAP e EWM por IDoc](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/integration-non-sap-erp-and-sap-s-4hana-ewm-by-idoc/ba-p/13477258); [SAP Press: 3PL e WMS](https://blog.sap-press.com/integration-options-and-process-flows-for-3pl-with-warehouse-management-systems-in-sap) |
D17:L1426 | | INT-111 | SHP\_OBDLV\_SAVE\_REPLICA (tipo …02) | S→W | Criar entrega de saída, inclusive devolução a fornecedor | [SAP Community: ERP não SAP e EWM por IDoc](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/integration-non-sap-erp-and-sap-s-4hana-ewm-by-idoc/ba-p/13477258); [SAP Press: 3PL e WMS](https://blog.sap-press.com/integration-options-and-process-flows-for-3pl-with-warehouse-management-systems-in-sap) |
D17:L1427 | | INT-112 | SHP\_IBDLV\_CONFIRM\_DECENTRAL (tipo …03) | W→S | Confirmar GR | [SAP Community: ERP não SAP e EWM por IDoc](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/integration-non-sap-erp-and-sap-s-4hana-ewm-by-idoc/ba-p/13477258); [SAP Press: 3PL e WMS](https://blog.sap-press.com/integration-options-and-process-flows-for-3pl-with-warehouse-management-systems-in-sap) |
D17:L1428 | | INT-113 | SHP\_OBDLV\_CONFIRM\_DECENTRAL (tipo …03) | W→S | Confirmar separação e GI | [SAP Community: ERP não SAP e EWM por IDoc](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/integration-non-sap-erp-and-sap-s-4hana-ewm-by-idoc/ba-p/13477258); [SAP Press: 3PL e WMS](https://blog.sap-press.com/integration-options-and-process-flows-for-3pl-with-warehouse-management-systems-in-sap) |
D17:L1429 | | INT-114 | SHP\_OBDLV\_SPLIT\_DECENTRAL (tipo …01) | W→S | Informar divisão | [SAP Community: ERP não SAP e EWM por IDoc](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/integration-non-sap-erp-and-sap-s-4hana-ewm-by-idoc/ba-p/13477258) |
D17:L1430 | | INT-115 | SHP\_OBDLV\_CHANGE | — | Marcar entrega original como dividida: SPLIT\_DONE\_FLG = “E” (R/3 4.70) | [SAP Help 4.70: alteração de entregas](https://help.sap.com/saphelp_470/helpdata/en/d4/40053c86f9520ce10000000a114084/content.htm) |
D17:L1431 | | INT-116 | MBGMCR (MBGMCR03) | W→S | Movimentos e diferenças de estoque | [SAP Community: ERP não SAP e EWM por IDoc](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/integration-non-sap-erp-and-sap-s-4hana-ewm-by-idoc/ba-p/13477258) |
D17:L1432 | | INT-117 | MBGMCA (MBGMCA01) | W→S | Cancelar movimento; o autor relata que parecia não funcional no lado EWM | [SAP Community: ERP não SAP e EWM por IDoc](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/integration-non-sap-erp-and-sap-s-4hana-ewm-by-idoc/ba-p/13477258) |
D17:L1433 | - Atenção ao sentido da fonte [SAP Community: ERP não SAP e EWM por IDoc](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/integration-non-sap-erp-and-sap-s-4hana-ewm-by-idoc/ba-p/13477258): ela descreve ERP **não SAP** ligado ao SAP EWM, o inverso do caso de um WMS próprio.
D17:L1434 | As mesmas mensagens aparecem para S/4HANA com WMS de 3PL em [SAP Press: 3PL e WMS](https://blog.sap-press.com/integration-options-and-process-flows-for-3pl-with-warehouse-management-systems-in-sap).
D17:L1435 | - Conflito resolvido na própria fonte: em nov/2020 a SAP dizia que IDoc não era suportado no EWM sobre S/4HANA; em jan/2022 passou a suportado a partir do 2021 FP01 (nota 3140478) — [SAP Community: ERP não SAP e EWM por IDoc](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/integration-non-sap-erp-and-sap-s-4hana-ewm-by-idoc/ba-p/13477258)
D17:L1436 | - A mesma fonte observa que o qRFC cobre mais processos e serializa melhor que IDoc — [SAP Community: ERP não SAP e EWM por IDoc](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/integration-non-sap-erp-and-sap-s-4hana-ewm-by-idoc/ba-p/13477258)
D17:L1437 | - BAPIs equivalentes: InboundDelivery.SaveReplica, OutboundDelivery.SaveReplica, InboundDelivery.ConfirmDecentral, OutboundDelivery.ConfirmDecentral (4.6C) — [SAP Help 4.6C: transferências](https://help.sap.com/saphelp_46c/helpdata/en/5d/dba339a28e0554e10000000a114084/content.htm); OutboundDelivery.SplitDecentral e GoodsMovement.CreateFromData (AFS 6.0) — [SAP Help AFS 6.0: WMS descentralizado](https://help.sap.com/saphelp_afs60/helpdata/en/2e/c7833bfac0b10ee10000000a11402f/content.htm)
D17:L1438 | - Regra AFS útil como precedente: lote nasce no ERP com a entrega de entrada e chega ao WMS por ela — [SAP Help AFS 6.0: WMS descentralizado](https://help.sap.com/saphelp_afs60/helpdata/en/2e/c7833bfac0b10ee10000000a11402f/content.htm)
D17:L1439 | **Campos de entrega no IDoc DELVRY03 (doc. 4.6C)** — [SAP Help 4.6C: Delivery Interface](https://help.sap.com/saphelp_46C/helpdata/EN/e2/654b15a9f411d184ec0000e81ddea0/content.htm)
D17:L1440 | | Segmento | Conteúdo |
D17:L1441 | | --- | --- |
D17:L1442 | | E1EDL20 | Cabeçalho: VBELN (entrega), BTGEW/NTGEW/GEWEI (pesos), VOLUM/VOLEH (volume) |
D17:L1443 | | E1EDL18 | Controle: qualificadores PGI, DEL, PIC, GWT, NWT, VOL |
D17:L1444 | | E1EDT13 | Datas: qualificador 6 = saída de mercadoria, 10 = separação |
D17:L1445 | | E1EDL24 | Item: POSNR, MATNR, CHARG (lote), LFIMG (quantidade), pesos, HIPOS (item superior; uso em divisão de lote não verificado) |
D17:L1446 | | E1EDL37 / E1EDL44 | HU: EXIDV (identificação), material de embalagem, dimensões; conteúdo por entrega/item e quantidade |
D17:L1447 | | E1EDL53 | Prova de entrega: motivo e diferença |
D17:L1448 | | E1EDL54 | Reembalagem: HU origem, destino, quantidade |
D17:L1449 | - A mesma página lista os outputs aviso de expedição, ordem de expedição, confirmação de expedição, ordem de armazém e confirmação de armazém — [SAP Help 4.6C: Delivery Interface](https://help.sap.com/saphelp_46C/helpdata/EN/e2/654b15a9f411d184ec0000e81ddea0/content.htm)
D17:L1450 | **Rota B: SOAP para armazém de terceiros**
D17:L1451 | - INT-118: Public Cloud: SAP\_COM\_0440 (Logistics – Third Party Warehouse Management Integration), escopo 1ZQ; o número do armazém deve constar no acordo de comunicação, senão erro VLBAPI005 e a entrega não é distribuída — [SAP KBA 3677725](https://userapps.support.sap.com/sap/support/knowledge/en/3677725)
D17:L1452 | - INT-119: S→W “Warehouse Shipping Order – Send to Warehouse”, disparado na criação ou alteração do documento — [SAP Blog: WMS de terceiros, parte 2](https://blogs.sap.com/2020/12/22/integrate-sap-s-4hana-cloud-with-third-party-warehouse-management-system-by-sap-cloud-platform-integration-suite-part-2/)
D17:L1453 | - INT-120: W→S “Warehouse Shipping Advice – Receive from Warehouse”: gera GI automático no documento; exige cabeçalho messageId com UUID — [SAP Blog: WMS de terceiros, parte 3](https://blogs.sap.com/2020/12/24/integrate-sap-s-4hana-cloud-with-third-party-warehouse-management-system-wms-by-sap-cloud-platform-integration-suite-part-3/)
D17:L1454 | - INT-121: W→S “Warehouse Shipping Advice Cancel Request”: cancela GI — [SAP KBA 3661452](https://userapps.support.sap.com/sap/support/knowledge/en/3661452)
D17:L1455 | - INT-122: W→S “Warehouse Stock Transfer Receipt Advice” e respectivo “Cancel Request”: confirma ou cancela GR de entrada — [SAP KBA 3661452](https://userapps.support.sap.com/sap/support/knowledge/en/3661452)
D17:L1456 | - INT-123: entrega já distribuída não é editável no ERP; para liberar, o WMS confirma com ActualDeliveryQuantity = 0 em todos os itens (após cancelar GI/GR, se houver) — [SAP KBA 3661452](https://userapps.support.sap.com/sap/support/knowledge/en/3661452); [SAP KBA 3634509](https://userapps.support.sap.com/sap/support/knowledge/en/3634509)
D17:L1457 | - INT-124: atualizações intermediárias de processo da entrega de saída, com mensagem de confirmação de volta ao WMS (2111) — [SAP Blog: Logistics Execution Cloud 2111](https://blogs.sap.com/2021/11/17/sap-logistics-execution-in-sap-s-4hana-cloud-2111-development-overview/)
D17:L1458 | - Aplicável ao S/4HANA com armazém ativado como descentralizado: o SAP Logistics Management (WMS externo da própria SAP) usa serviços SOAP e distribuição imediata — [SAP Learning: Logistics Management, pré-requisitos](https://learning.sap.com/courses/experiencing-inbound-processes-in-sap-logistics-management/identifying-prerequisites-and-integration-requirements_f2f3e089-2a67-46de-b4e1-9cd66305a993)
D17:L1459 | **Rota C: OData** (operações lidas em conectores gerados a partir da especificação, não em api.sap.com)
D17:L1460 | - INT-125: API\_INBOUND\_DELIVERY\_SRV v2 (2.2.0): criar/ler/alterar/excluir entrega, divisão de lote, putaway e confirmação, PostGoodsReceipt, ReverseGoodsReceipt, séries — [Ballerina: API\_INBOUND\_DELIVERY\_SRV](https://central.ballerina.io/osa/api_inbound_delivery_srv_0002/0.1.0)
D17:L1461 | - INT-126: API\_OUTBOUND\_DELIVERY\_SRV v2 (2.1.0): separação por item ou total, divisão de lote, confirmação, PostGoodsIssue, ReverseGoodsIssue, séries, HU, fluxo de documentos — [Ballerina: API\_OUTBOUND\_DELIVERY\_SRV](https://central.ballerina.io/osa/api_outbound_delivery_srv_0002/0.1.0)
D17:L1462 | - INT-127: API\_MATERIAL\_DOCUMENT\_SRV: GoodsMovementCode 01 GR pedido, 02 GR ordem de produção, 03 GI, 04 transferência, 05 outros GR, 06 estorno, 07 ajuste de subcontratação; GoodsMovementRefDocType B, F, L etc. — [SAP KBA 3267640](https://userapps.support.sap.com/sap/support/knowledge/en/3267640)
D17:L1463 | - Combinação errada de código e referência gera tipo de documento contábil/evento errado (WE em vez de WF) ou erro M7469 — [SAP KBA 3333223](https://userapps.support.sap.com/sap/support/knowledge/en/3333223); [SAP KBA 3267640](https://userapps.support.sap.com/sap/support/knowledge/en/3267640)
D17:L1464 | - APIs do próprio EWM: tarefas e ordens de armazém, recursos, ordens de saída, inventário, posições, estoque disponível — [SAP Learning: Cloud WM](https://learning.sap.com/courses/implementing-sap-s-4hana-cloud-public-edition-warehouse-management/understanding-sap-s-4hana-cloud-public-edition-warehouse-management_ff02ecf3-9fe0-499d-b96d-8cc0f7f66900); disponíveis também on-premise com restrições (nota 3093108) — [SAP Blog: EWM 2021](https://blogs.sap.com/2021/10/14/sap-extended-warehouse-management-in-sap-s-4hana-2021-whats-new/)
D17:L1465 | **Eventos**
D17:L1466 | - INT-128: entrega de saída (2111): mudança de status de separação, embalagem, GI e bloqueio, com status anterior e atual — [SAP Blog: Logistics Execution Cloud 2111](https://blogs.sap.com/2021/11/17/sap-logistics-execution-in-sap-s-4hana-cloud-2111-development-overview/)
D17:L1467 | - Formato CloudEvents via SAP Event Mesh; a página lida não define garantia de entrega, ordem ou duplicidade — [SAP CAP: eventos S/4HANA](https://cap.cloud.sap/docs/guides/messaging/s4)
D17:L1468 | **Filas, erros, reprocesso**
D17:L1469 | - INT-129: qRFC garante serialização das mensagens de entrega — [SAP Help EWM 9.1: comunicação com ERP](https://help.sap.com/saphelp_ewm91/helpdata/en/ee/6e9840dfa5a160e10000000a1550b0/content.htm)
D17:L1470 | - INT-130: separar erro de comunicação (repetição automática) de erro de aplicação (ação humana e reprocesso) — [SAP Blog: message queues](https://blogs.sap.com/2023/02/20/message-queues-in-sap-ewm/)
D17:L1471 | - INT-131: IDoc com erro lógico fica em status 51 e gera tarefa na caixa do responsável; causas: customizing, dado incompleto, objeto bloqueado — [SAP Help 4.70: erros lógicos de IDoc](https://help.sap.com/doc/saphelp_470/4.7/en-US/52/16adfc543311d1891c0000e8322f96/content.htm); [SAP Help EWM 2007: erros lógicos de IDoc](https://help.sap.com/saphelp_ewm2007/helpdata/en/c0/2b73412c315458e10000000a1550b0/content.htm)
D17:L1472 | - INT-132: erro de bloqueio reprocessado automaticamente por job periódico RBDMANIN — [SAP Help 4.70: erros lógicos de IDoc](https://help.sap.com/doc/saphelp_470/4.7/en-US/52/16adfc543311d1891c0000e8322f96/content.htm)
D17:L1473 | - INT-133: preferir reenvio pela origem; edição manual do IDoc só em exceção — [SAP Help EWM 2007: erros lógicos de IDoc](https://help.sap.com/saphelp_ewm2007/helpdata/en/c0/2b73412c315458e10000000a1550b0/content.htm)
D17:L1474 | - INT-134: registrar conteúdo recebido e status em monitor único.
D17:L1475 | No padrão: WE02/WE05, BD87, SM58, /SCWM/MON — [SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf); Message Dashboard na nuvem — [SAP Blog: WMS de terceiros, parte 2](https://blogs.sap.com/2020/12/22/integrate-sap-s-4hana-cloud-with-third-party-warehouse-management-system-by-sap-cloud-platform-integration-suite-part-2/); AIF citado para o serviço de prova de entrega — [SAP Blog: Logistics Execution Cloud 2111](https://blogs.sap.com/2021/11/17/sap-logistics-execution-in-sap-s-4hana-cloud-2111-development-overview/)
D17:L1476 | - INT-135: reprocesso parcial: WVINVE03 (contagem de loja) reprocessa só os segmentos com falha e soma contagens múltiplas do mesmo artigo — [SAP Help ERP 2005: WVINVE03](https://help.sap.com/saphelp_erp2005/helpdata/EN/a8/2fed992bc9894fbf16477b2714643d/content.htm)
D17:L1477 | - INT-136: duplicidade: em APIs de fatura a SAP orienta que a aplicação chamadora verifique antes de chamar — [SAP KBA 3687026](https://userapps.support.sap.com/sap/support/knowledge/en/3687026). É caso análogo, não regra de movimento de mercadoria.
D17:L1478 | - Conexão alternativa legada (4.70): Lean WM, ou interfaces por componente com exit MB\_CF001 e BAdI MB\_DOCUMENT\_BADI para capturar movimentos — [SAP Help 4.70: WMS externo](https://help.sap.com/saphelp_470/helpdata/en/52/16ab48543311d1891c0000e8322f96/content.htm)
D17:L1479 | **Licença e ciclo de vida**
D17:L1480 | - LE-WM no S/4HANA vinha por pacote de compatibilidade, com direito de uso até 31/12/2025; Stock Room Management o sucede e **não** suporta interface WCU nem armazém descentralizado — [SAP Learning: Positioning Warehouse Management](https://learning.sap.com/courses/exploring-business-processes-for-supply-chain-execution-in-sap-s-4hana-cloud-private-edition/positioning-warehouse-management)
D17:L1481 | ### Inferências da pesquisa (não são da SAP)
D17:L1482 | - Contrato recomendado para cada mensagem do WMS próprio: ID único (UUID), chave de negócio (entrega + item + sequência da confirmação), número de sequência por entrega, data/hora do evento, usuário, tipo de evento, versão. O receptor deve descartar repetição e devolver o resultado original.
D17:L1483 | - Tratar reenvio após timeout como caso normal: antes de repetir GR/GI, consultar o fluxo de documentos da entrega.
D17:L1484 | - Ordem garantida por entrega (não global) dá paralelismo e reproduz o comportamento de fila por entrega do SAP.
D17:L1485 | - A escolha entre rotas A, B e C depende da edição e release do S/4HANA da empresa; é decisão a fechar com arquitetura antes de detalhar campos.
D17:L1486 | ### Não verificado
D17:L1487 | - **WMMBXY, WHSCON, SHPCON, WHSORD, SHPORD**: função exata e status em S/4HANA **não verificados**. As buscas apontaram documentação legada, sem página lida que os defina.
D17:L1488 | - Componente LE-IDW em S/4HANA on-premise/Private após 2025 (dentro ou fora do escopo de compatibilidade): **não verificado**; confirmar na nota 2269324 e com a SAP. É ponto crítico de viabilidade.
D17:L1489 | - api.sap.com não foi acessado; versões, campos e limites das APIs devem ser conferidos lá.
D17:L1490 | - SMQ1/SMQ2: o blog lido se contradiz sobre qual é entrada e qual é saída ([SAP Blog: message queues](https://blogs.sap.com/2023/02/20/message-queues-in-sap-ewm/)).
D17:L1491 | No guia SAP, SMQS registra destinos de saída e SMQR filas de entrada ([SAP Help: guia ERP x decEWM v2.7](https://help.sap.com/doc/cae0ee080f144ca08e969756db05ae90/2021/en-US/HTG_Integration_SAP_ERP_with_decEWM_on_S41909_V2_7.pdf)).
D17:L1492 | - Idempotência nas APIs de entrega e documento de material: sem fonte que confirme ou negue.
D17:L1493 | ## 6. Transportes (TM), comércio exterior (GTS) e automação (MFS/WCS/PLC)
D17:L1494 | ### Síntese
D17:L1495 | O TM se liga ao armazém por unidade de transporte (TU) ou, no modelo novo (Advanced Shipping and Receiving, ASR), direto pela ordem de frete (freight order). Aduana impõe bloqueios de status no recebimento e na saída. Automação tem duas interfaces: telegrama TCP/IP (MFS) e IDoc (WCU).
D17:L1496 | ### Requisitos e fatos com fonte
D17:L1497 | **TM**
D17:L1498 | - INT-140: integração por ordem (pedido de venda/compra) ou por entrega (saída/entrada) — [SAP Learning: Warehouse Integration (TM)](https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/warehouse-integration)
D17:L1499 | - INT-141: a ordem de saída fica bloqueada no armazém até o planejamento de transporte terminar — [SAP Learning: Warehouse Integration (TM)](https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/warehouse-integration)
D17:L1500 | - INT-142: status “Cargo Ready for Loading” da ordem de frete dispara instrução de carregamento, que cria a TU, vincula ordens e traz a transportadora — [SAP Learning: Warehouse Integration (TM)](https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/warehouse-integration)
D17:L1501 | - INT-143: GI devolve ao TM os eventos de execução, base para o custo de frete — [SAP Learning: Warehouse Integration (TM)](https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/warehouse-integration)
D17:L1502 | - ASR: usa a ordem de frete, sem TU nem veículo do EWM; aceita EWM, Stock Room e Lean WM na mesma viagem, com múltiplas coletas e entregas — [SAP Learning: Advanced Shipping and Receiving](https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/advanced-shipping-and-receiving)
D17:L1503 | - INT-144: cadastrar pontos de carga (localização tipo 1200) que agrupam portas — [SAP Learning: Advanced Shipping and Receiving](https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/advanced-shipping-and-receiving)
D17:L1504 | - INT-145: três fluxos: dirigido pelo armazém (separa antes de planejar), pelo transporte com base em ordem, e pelo transporte com base em entrega — [SAP Learning: Advanced Shipping and Receiving](https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/advanced-shipping-and-receiving)
D17:L1505 | - API de ordem de saída do EWM atualiza transportadora e baia de preparação (Cloud 2005) — [SAP Blog: Cloud WM 2005](https://blogs.sap.com/2020/05/28/sap-warehouse-management-in-sap-s-4hana-cloud-2005-development-overview/)
D17:L1506 | **GTS e aduana (EWM 7.0–9.1)**
D17:L1507 | - Quatro conexões: trânsito, custódia (safekeeping), entreposto aduaneiro e checagens — [SAP Help EWM 7.0: funções GTS](https://help.sap.com/doc/saphelp_ewm70/7.0/en-US/44/cdcb53ad377114e10000000a174cb4/content.htm)
D17:L1508 | - INT-146: checagem de conformidade (embargo, licença) e de carta de crédito na criação da ordem de saída, na mudança de endereço, parceiro ou quantidade, e antes do GI — [SAP Help EWM 9.1: checagens GTS](https://help.sap.com/saphelp_ewm91/helpdata/en/e3/d2524234803830e10000000a155106/content.htm)
D17:L1509 | - INT-147: falha na checagem impede criar a entrega de saída ou lançar o GI — [SAP Help EWM 9.1: checagens GTS](https://help.sap.com/saphelp_ewm91/helpdata/en/e3/d2524234803830e10000000a155106/content.htm)
D17:L1510 | - INT-148: na entrada sob trânsito, descarga e GR só com status “Not Relevant” ou “Released”; a chegada ao pátio dispara o aviso ao GTS — [SAP Help EWM 9.1: trânsito](https://help.sap.com/saphelp_ewm91/helpdata/en/eb/83104202795a33e10000000a155106/content.htm)
D17:L1511 | - INT-149: número e tipo do documento anterior definem se o estoque entra bloqueado por aduana; não mudam após o primeiro GR ou tarefa — [SAP Help EWM 9.1: safekeeping](https://help.sap.com/saphelp_ewm91/helpdata/en/02/0780421dbac553e10000000a1550b0/content.htm)
D17:L1512 | - INT-150: material com lote relevante para entreposto exige **país de origem** na entrega antes do GR — [SAP Help EWM 9.1: safekeeping](https://help.sap.com/saphelp_ewm91/helpdata/en/02/0780421dbac553e10000000a1550b0/content.htm)
D17:L1513 | - Armazenagem física é permitida mesmo com bloqueio aduaneiro — [SAP Help EWM 9.1: safekeeping](https://help.sap.com/saphelp_ewm91/helpdata/en/02/0780421dbac553e10000000a1550b0/content.htm)
D17:L1514 | **Automação: telegrama (MFS)** — [SAP Blog: MFS communication](https://blogs.sap.com/2020/11/20/sap-ewm-mfs-communication/)
D17:L1515 | - INT-151: canal = IP + porta, bidirecional; EWM é cliente, o equipamento é servidor.
D17:L1516 | - INT-152: telegrama ASCII de campos fixos, até 4096 bytes (255 até a 9.1); cabeçalho com emissor, receptor, sequência, handshake, erro de protocolo e tipo.
D17:L1517 | - INT-153: um único telegrama sem confirmação por canal; o próximo só sai após o handshake.
D17:L1518 | - INT-154: reenvio com a mesma sequência se não houver handshake (exemplo 2 s, até 7 vezes) e depois reconexão.
D17:L1519 | - INT-155: sequência menor que a esperada é confirmada, mas **não processada** (proteção contra duplicata); sequência 0 reinicia.
D17:L1520 | - INT-156: persistir antes de confirmar, e só processar o conteúdo depois.
D17:L1521 | - INT-157: telegrama LIFE em ociosidade (exemplo 10 s).
D17:L1522 | **Automação: IDoc (WCU)**
D17:L1523 | | ID | Mensagem | Direção | Uso |
D17:L1524 | | --- | --- | --- | --- |
D17:L1525 | | INT-158 | WMTORD | ambas | Criar tarefa/ordem |
D17:L1526 | | INT-159 | WMTOCO | equipamento → EWM | Confirmar tarefa |
D17:L1527 | | INT-160 | WMCATO | ambas | Cancelar ou pedir cancelamento |
D17:L1528 | | INT-161 | WMSUMO | equipamento → EWM | Mover HU |
D17:L1529 | | INT-162 | WMPIHU | ambas | Criar HU de separação |
D17:L1530 | | INT-163 | WMBBIN | equipamento → EWM | Bloquear posição |
D17:L1531 | | INT-164 | WMRREF | EWM → equipamento | Liberar onda |
D17:L1532 | - Fonte da tabela: [SAP Blog: EWM e WCU](https://blogs.sap.com/2020/12/28/integration-sap-s-4hana-ewm-to-warehouse-automation-wcu/); lista original com prefixo /SCWM/ (sem WMPIHU) em [SAP Help EWM 2007: IDocs WCU](https://help.sap.com/saphelp_ewm2007/helpdata/en/f3/216f410eda5658e10000000a1550b0/content.htm)
D17:L1533 | - INT-165: o cancelamento enviado pelo EWM é só um pedido; vale após retorno da automação, e a confirmação direta falha com o subsistema ativo — [SAP Blog: EWM e WCU](https://blogs.sap.com/2020/12/28/integration-sap-s-4hana-ewm-to-warehouse-automation-wcu/)
D17:L1534 | - MFS é a opção preferida para tarefas por HU; WCU serve a pedidos por produto em “caixa-preta” — [SAP Blog: EWM e WCU](https://blogs.sap.com/2020/12/28/integration-sap-s-4hana-ewm-to-warehouse-automation-wcu/)
D17:L1535 | - Robótica: serviço OData /SCWM/WAREHOUSE\_ROBOTICS (2022) — [SAP Blog: EWM 2022](https://blogs.sap.com/2022/10/30/sap-extended-warehouse-management-in-sap-s-4hana-2022-whats-new/)
D17:L1536 | - Public Cloud 2602: envio SOAP de ordens e tarefas a sistemas externos (robôs, AS/RS), com retorno de confirmação/cancelamento pela API de ordem e tarefa — [SAP KBA 3709135](https://userapps.support.sap.com/sap/support/knowledge/en/3709135)
D17:L1537 | ### Inferências da pesquisa (não são da SAP)
D17:L1538 | - O protocolo MFS (persistir, confirmar, só então processar; sequência; repetição) é um bom modelo de idempotência também para a integração WMS–ERP.
D17:L1539 | - Para importação, documento anterior, bloqueio aduaneiro e país de origem devem ser campos do recebimento desde o primeiro desenho, mesmo sem GTS.
D17:L1540 | ### Não verificado
D17:L1541 | - Integração com TMS de terceiros: nenhuma fonte primária lida; **não verificado**.
D17:L1542 | - Aderência de GTS às exigências brasileiras (Siscomex, DI/DUIMP) e NF-e no fluxo de armazém: fora das fontes lidas.
D17:L1543 | - Expedição básica (basic shipping) do TM embarcado e sua licença: não verificado.
D17:L1544 | # SAP EWM no S/4HANA: edições, licenciamento, requisitos não funcionais, implantação e particularidades do Brasil
D17:L1545 | Data da pesquisa: 23/12/2026. Convenções usadas em todo o arquivo:
D17:L1546 | - **\[SAP\]** = página, PDF, curso ou blog corporativo da SAP. **\[SAP Community\]** = blog ou fórum hospedado pela SAP; não é posição contratual. **\[Consultoria/Fornecedor\]** = estimativa ou opinião de terceiro, em geral com interesse comercial. **\[Norma\]** = texto legal ou reprodução dele.
D17:L1547 | - “não verificado” = não encontrado em fonte aberta nesta pesquisa.
D17:L1548 | - Limitações: SAP Notes completas, PAM (Product Availability Matrix) e partes do help.sap.com exigem login ou bloqueiam leitura automática. As páginas foram lidas por ferramenta que extrai e resume o texto; conferir na origem antes de citar literalmente ou usar em contrato.
D17:L1549 | ## 1. Basic x Extended (Advanced): funções, licença, Stock Room Management, fim do WM clássico, nuvem pública e manutenção
D17:L1550 | ### Síntese
D17:L1551 | O gerenciamento básico de depósito (Basic Warehouse Management) vem na licença do S/4HANA e cobre entrada, saída, estoque por posição, HU, inventário, RF, recursos, qualidade e produção.
D17:L1552 | Ondas, cross-docking, VAS, slotting, mão de obra, pátio, kitting, faturamento de armazém e MFS pertencem ao Extended, licenciado à parte por documentos.
D17:L1553 | O direito de uso do WM clássico (LE-WM) em S/4HANA on-premise venceu em 31/12/2025 segundo o curso da SAP; a extensão até o fim de maio de 2026 vale para “a maioria” dos pacotes, sem citar o LE-WM. Há exceções contratuais até 2030.
D17:L1554 | ### Requisitos e fatos com fonte
D17:L1555 | **1.1 Escopo do Basic (lista SAP; release 1709, a mais detalhada que foi possível ler)** — fonte de todas as linhas da tabela: [SAP, Feature Scope Description S/4HANA 1709, seção 2.12.1.5](https://help.sap.com/doc/e2048712f0ab45e791e6d15ba5e20c68/1709/en-US/FSD_OP1709_latest.pdf)
D17:L1556 | | Bloco | O que cobre |
D17:L1557 | | --- | --- |
D17:L1558 | | Estrutura do depósito (Warehouse Structure) | Depósito físico, tipos de depósito (storage types), posições (storage bins) |
D17:L1559 | | Gestão de estoque (Inventory Management) | Quantidade por posição, local intermediário, recurso e HU; lotes, números de série e alguns estoques especiais |
D17:L1560 | | Unidades de manuseio (Handling Units) | Embalagem + mercadoria, aninháveis, com identificação escaneável (SSCC) |
D17:L1561 | | Entrada (Inbound Processing) | Recebimento de fornecedor, produção, outro centro e devolução de cliente; armazenagem em várias etapas e estratégias de putaway |
D17:L1562 | | Saída (Outbound Processing) | Picking e expedição para cliente, produção, fornecedor ou centro de custo; estratégias de retirada; execução por RF |
D17:L1563 | | Movimentos internos | Planejados ou ad hoc, inclusive reabastecimento |
D17:L1564 | | Inventário físico | Anual, ad hoc, contínuo (cycle counting), estoque baixo/zero, na armazenagem e recontagem |
D17:L1565 | | Monitor de depósito (Warehouse Management Monitor) | Visibilidade em tempo real e alertas |
D17:L1566 | | Análises | Carga e execução de saída via CDS views |
D17:L1567 | | Gestão de recursos (Resource Management) | Atribuição de trabalho a usuários ou equipamentos |
D17:L1568 | | Qualidade | Inspeção na entrada e em estoque, integrada a lotes de inspeção |
D17:L1569 | | Produção | Abastecimento e recebimento de acabados/semiacabados, por entrega ou integração avançada |
D17:L1570 | **1.2 O que só existe no Extended/Advanced**
D17:L1571 | - Slotting, desconsolidação na entrada, ondas (waves), pátio com agendamento de docas (dock appointment scheduling), gestão de mão de obra, VAS, kitting, cross-docking, faturamento de armazém (warehouse billing), integração com TM e MFS — [apresentação a grupo de usuários ASUG, fev/2020](https://s3.us-east-1.amazonaws.com/asugv5-assets/archive/events/ASUG-Colorado-2.21.20_S4HANA_Mindset.pdf)
D17:L1572 | - Lista de 2021 acrescenta unidades de transporte (transportation units), planejamento de cartonização, equipamentos de distribuição e JIT — [AFSUG, 2021](https://afsug.com/wp-content/uploads/2021/07/AFSUG-2021-EWM-Ravine_Lala.pdf)
D17:L1573 | - Zonas cinzentas do Basic: liberação conjunta de entregas só manual; picking em duas etapas com limitações por falta de ondas; interleaving é avançado.
D17:L1574 | Os relatórios /SCWM/RP\_COMPLIANCE\_CHECK e /SCWM/RP\_LICENCE\_ANALYSIS são sugeridos para checar o uso — [SAP Community, Q&A](https://community.sap.com/t5/supply-chain-management-q-a/regarding-basic-warehouse-management-embedded-ewm-basic-features/qaq-p/12096926)
D17:L1575 | - **Divergência – TM:** a comparação de 2021 marca integração com TM também no Basic ([SAP Community](https://blogs.sap.com/2021/10/06/stock-room-management-comparison-with-ewm/)), enquanto ASUG 2020 a lista como avançada.
D17:L1576 | - **Divergência – MFS:** um fornecedor cita MFS “básico via IDoc” no Basic ([LeverX, atualizado em 22/11/2026](https://leverx.com/en-us/blog/sap-ewm-basic-vs-advanced)); ASUG e AFSUG colocam MFS só no Advanced.
D17:L1577 | - O Feature Scope Description do release 2023 mantém a seção Basic Warehouse Management (2.12.3.1.1), mas o documento bloqueia leitura automática; só o índice foi confirmado — [SAP, FSD 2023](https://help.sap.com/doc/e2048712f0ab45e791e6d15ba5e20c68/2023/en-US/FSD_OP2023_latest.pdf)
D17:L1578 | - A referência SAP para basic x advanced no release 2023 é a SAP Note 3376453 (login) — [SAP Learning](https://learning.sap.com/courses/exploring-business-processes-for-supply-chain-execution-in-sap-s-4hana-cloud-private-edition/positioning-warehouse-management)
D17:L1579 | **1.3 Comparativo Stock Room x Basic x Advanced x Decentralizado** — [SAP Community, out/2021](https://blogs.sap.com/2021/10/06/stock-room-management-comparison-with-ewm/)
D17:L1580 | | Critério | Stock Room | Basic embarcado | Advanced embarcado | Decentralizado |
D17:L1581 | | --- | --- | --- | --- | --- |
D17:L1582 | | Entrada/saída básica, transferência, inventário, RF, SSCC | Sim | Sim | Sim | Sim |
D17:L1583 | | Número de série | Sim, via HUM | Sim | Sim | Sim |
D17:L1584 | | Controle de armazenagem por processo/layout | Não | Sim | Sim | Sim |
D17:L1585 | | Ondas e cross-docking | Não | Não | Sim | Sim |
D17:L1586 | | MFS | Não | Não | Sim, com restrições | Sim |
D17:L1587 | | Complexidade de depósito suportada | Baixa | Média | Média a alta | Alta a muito alta |
D17:L1588 | **1.4 Licenciamento**
D17:L1589 | - Basic embarcado está na licença S/4HANA Enterprise Management; funções avançadas exigem a licença de EWM; o decentralizado sempre exige, mesmo usando só funções básicas (jan/2020) — [SAP Community](https://blogs.sap.com/2020/01/19/s-4hana-embedded-extended-warehouse-management-ewm-overview/)
D17:L1590 | - **Métrica oficial:** documentos, isto é, registros de recebimento, saída e preparação de componentes para produção, em blocos de 600.000 documentos (uma das variantes: por ano). Preço só sob consulta.
D17:L1591 | Página consultada em 23/12/2026, sem data própria — [SAP, preços EWM](https://www.sap.com/products/scm/extended-warehouse-management/pricing.html)
D17:L1592 | - Terceiros citam métricas diferentes: tarefas/unidades de estoque ([LeverX, nov/2026](https://leverx.com/en-us/blog/sap-ewm-basic-vs-advanced)) e cerca de US$ 300 a 600 por usuário/ano ([Noel D’Costa, consultor](https://noeldcosta.com/sap-enterprise-warehouse-management-sap-ewm-essentials/)).
D17:L1593 | Conflitam com a página da SAP; não usar como oficiais.
D17:L1594 | - **Ponto relevante para WMS próprio – acesso digital (Digital Access):** documento de material (recebimento, saída ou transferência) criado no SAP por sistema externo é um dos tipos contabilizados, por item.
D17:L1595 | Conta-se a criação inicial; leitura, atualização e exclusão não contam, nem documentos subsequentes gerados automaticamente.
D17:L1596 | Multiplicador 0,2 para documento de material (a extração do PDF é ambígua no layout; confirmar) — [SAP, webinar a grupos de usuários, set/2019](https://assets.dm.ux.sap.com/desapusergroupsknowledgetransfer/2019/pdfs/19_09_11_digital_access.pdf)
D17:L1597 | **1.5 Stock Room Management**
D17:L1598 | - Surgiu no S/4HANA 1909, incluído no Enterprise Management, para manter depósitos pequenos e manuais que já usavam LE-WM.
D17:L1599 | Não suporta gestão de tarefas e recursos (WM-TRM), interface de automação (WM-LSR), VAS, pátio, cross-docking, ondas nem WM decentralizado — [SAP Learning](https://learning.sap.com/courses/exploring-business-processes-for-supply-chain-execution-in-sap-s-4hana-cloud-private-edition/positioning-warehouse-management)
D17:L1600 | - Novas funções de depósito vão para o EWM, não para o Stock Room — [ASUG, fev/2020](https://s3.us-east-1.amazonaws.com/asugv5-assets/archive/events/ASUG-Colorado-2.21.20_S4HANA_Mindset.pdf)
D17:L1601 | **1.6 Fim do WM clássico (compatibility scope) – linha do tempo**
D17:L1602 | | Data | Fato | Fonte |
D17:L1603 | | --- | --- | --- |
D17:L1604 | | 31/12/2025 | Prazo original do direito de uso da maioria dos pacotes, LE-WM inclusive | [SAP Learning](https://learning.sap.com/courses/exploring-business-processes-for-supply-chain-execution-in-sap-s-4hana-cloud-private-edition/positioning-warehouse-management); [SAP News, 31/12/2025](https://news.sap.com/2025/12/sap-announced-final-transition-period-for-compatibility-packs-for-sap-s-4hana-on-premise/) |
D17:L1605 | | 31/05/2026 | Transição final para on-premise; já vencida na data desta pesquisa | [SAP News, 31/12/2025](https://news.sap.com/2025/12/sap-announced-final-transition-period-for-compatibility-packs-for-sap-s-4hana-on-premise/); [SAP, 04/02/2026](https://assets.dm.ux.sap.com/sap-user-groups/pdfs/260204_compatibility_packs_extension.pdf) |
D17:L1606 | | 2030 | CS, LE-TRA e PP-PI para todos os sistemas.
D17:L1607 | Demais itens: sistemas em assinatura de nuvem (Private/RISE), ou on-premise de cliente com contrato de nuvem privada que atenda ao critério de 50% do valor de manutenção | [SAP, 18/09/2025](https://assets.dm.ux.sap.com/sap-user-groups/pdfs/250918_sap_gups_sap_compatibility_packs_sap_ecc_roadmap_consigliate.pdf) |
D17:L1608 | - Vencido o prazo, expira o direito de uso, não apenas a manutenção — [SAP, 04/02/2026](https://assets.dm.ux.sap.com/sap-user-groups/pdfs/260204_compatibility_packs_extension.pdf)
D17:L1609 | - No RISE há prazo mais longo para LE-WM, definido na SAP Note 2269324 — [SAP Community, FAQ de EWM](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/the-sap-extended-warehouse-management-faq-series-release-strategy-for/ba-p/14078542)
D17:L1610 | - As transações podem continuar executando depois do prazo: a restrição é contratual — [LeverX, 2026](https://leverx.com/en-us/blog/sap-wm-vs-sap-ewm)
D17:L1611 | **1.7 Nuvem pública (Public Edition)**
D17:L1612 | - O depósito é baseado em EWM, com escopo menor, e não há versão separada (standalone) — [SAP Learning](https://learning.sap.com/courses/exploring-business-processes-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/introducing-sap-s4-hana-extended-warehouse-management)
D17:L1613 | - Scope item confirmado: **3BR – Warehouse Inbound Processing**: recebimento de fornecedor, outro depósito ou centro; área de recebimento S910 e zona de esclarecimento S970; armazenagem em bulk, posição fixa ou padrão; criação/divisão de lotes; HUs e etiquetas; tarefas de armazenagem — [SAP Learning](https://learning.sap.com/learning-journeys/implement-sap-s-4hana-cloud-public-edition-for-warehouse-management/introducing-warehouse-inbound-processing_d7568c4a-91d6-44d7-b0d5-ecbc40afaecf)
D17:L1614 | - A carga de estoque pelo Migration Cockpit serve só para carga inicial; mudança em massa de posições existentes usa o app Mass Edit Storage Bins (/SCWM/LS11) — [SAP KBA 3652182](https://userapps.support.sap.com/sap/support/knowledge/en/3652182)
D17:L1615 | **1.8 Manutenção**
D17:L1616 | | Produto/release | Fim da manutenção principal (mainstream) | Fonte e confiança |
D17:L1617 | | --- | --- | --- |
D17:L1618 | | S/4HANA 2021 | fim de 2026 | [PMRun, posição out/2026](https://pmrun.com.br/en/blog/sap-maintenance-end-dates-by-version) – terceiro; confirmar na PAM |
D17:L1619 | | S/4HANA 2022 | fim de 2027 | idem |
D17:L1620 | | S/4HANA 2023 | 31/12/2030 | idem; coerente com 7 anos a partir do 2023 – [SAP News, set/2022](https://news.sap.com/2022/09/new-sap-s4hana-release-maintenance-strategy/) |
D17:L1621 | | S/4HANA 2025 | fim de 2032 | idem; [Lab0](https://lab0.ai/s4hana-release-upgrade) cita blog SAP de 08/10/2026 |
D17:L1622 | | Compromisso da linha S/4HANA | ao menos um release em manutenção até fim de 2040 | [SAP Support](https://support.sap.com/en/release-upgrade-maintenance/maintenance-information/maintenance-strategy/s4hana-business-suite7.html) |
D17:L1623 | | Business Suite 7 (ECC) | fim de 2027; estendida opcional 2028–2030, com acréscimo de 2 pontos percentuais | [SAP Support](https://support.sap.com/en/release-upgrade-maintenance/maintenance-information/maintenance-strategy/s4hana-business-suite7.html) |
D17:L1624 | | SCM EWM 9.5 | **Conflito:** 2025 x 2027 | Curso SAP: previsto terminar em 2025 – [SAP Learning](https://learning.sap.com/courses/exploring-business-processes-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/introducing-sap-s4-hana-extended-warehouse-management).
D17:L1625 | FAQ SAP: EWM sobre NetWeaver (9.5 e anteriores) sem suporte após 2027 – [SAP Community](https://groups.community.sap.com/t5/supply-chain-management-blogs-by-sap/the-sap-extended-warehouse-management-faq-series-system-architecture/bc-p/13543350).
D17:L1626 | Outro FAQ atribui 2025 ao 9.4 – [SAP Community](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/the-sap-extended-warehouse-management-faq-series-release-strategy-for/ba-p/14078542). Decide a SAP Note 2911449 |
D17:L1627 | - Releases principais a cada dois anos desde o 2023, com três feature packs entre eles — [SAP Community](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/the-sap-extended-warehouse-management-faq-series-release-strategy-for/ba-p/14078542)
D17:L1628 | ### Inferências da pesquisa (não são da SAP)
D17:L1629 | - O Basic serve como linha de corte para o MVP de um sistema próprio; os itens do 1.2 formam a lista de “decidir se é necessário”.
D17:L1630 | - LE-WM não é citado nominalmente nos PDFs de extensão até 2030; seu enquadramento em “demais itens” é inferido e reforçado pelo FAQ sobre RISE. Validar na Note 2269324 e no contrato.
D17:L1631 | - Evitar o EWM não elimina custo de licença SAP: um WMS próprio que cria documentos de material no SAP pode gerar consumo de acesso digital. Depende do contrato (modelo por usuário x por documento) e deve entrar no TCO como pendência a esclarecer com a SAP.
D17:L1632 | ### Não verificado
D17:L1633 | - Feature Scope Description dos releases 2021–2025 não obtida; a tabela 1.1 é do 1709 e pode ter crescido.
D17:L1634 | - Conteúdo das Notes 3376453, 3376455, 1606493, 2269324 e 2911449: não verificado (login).
D17:L1635 | - Demais scope items de nuvem pública (3BS, 3BU, 3BX etc.): códigos e nomes não verificados.
D17:L1636 | - Preço real e regra de contagem do Basic: não verificado.
D17:L1637 | ## 2. Embarcado x decentralizado: critérios, dimensionamento, disponibilidade e infraestrutura
D17:L1638 | ### Síntese
D17:L1639 | A SAP publica critérios qualitativos, não um limite oficial de volume. O decentralizado se justifica por automação, alto giro, vários ERPs ou necessidade de operar com o ERP parado; o embarcado reduz integração e duplicidade de dados.
D17:L1640 | Um WMS próprio fora do ERP herda o perfil do decentralizado: ganha autonomia e assume filas, reconciliação e monitoramento.
D17:L1641 | ### Requisitos e fatos com fonte
D17:L1642 | **2.1 Critérios de escolha**
D17:L1643 | | Critério | Embarcado (embedded) | Decentralizado | Fonte |
D17:L1644 | | --- | --- | --- | --- |
D17:L1645 | | ERPs por depósito | Só o ERP do mesmo sistema/mandante | Vários ERPs | [SAP Community, fev/2024](https://community.sap.com/t5/enterprise-architecture-knowledge-base/sap-ewm-deployment-options-embedded-vs-decentral-warehouse-management/ta-p/13593281) |
D17:L1646 | | Volume/automação | Pequeno e médio, giro não elevado | Alto giro, ASRS/MFS, pick-by-light/voice | idem |
D17:L1647 | | Atualização de versão | Junto com o ERP | Independente do ERP | idem |
D17:L1648 | | ERP parado ou em manutenção | Mesmo sistema do ERP | Depósito pode continuar operando | [SAP Community, FAQ arquitetura](https://groups.community.sap.com/t5/supply-chain-management-blogs-by-sap/the-sap-extended-warehouse-management-faq-series-system-architecture/bc-p/13543350) |
D17:L1649 | | Dados mestres | Uso direto, sem interface CIF; lê diretamente pedidos, ordens, valores e objetos contábeis | Replicação | [SAP Community, 2020](https://blogs.sap.com/2020/01/19/s-4hana-embedded-extended-warehouse-management-ewm-overview/) |
D17:L1650 | | Entregas de entrada/saída | Alguns processos sem entrega, conforme release | Entrega obrigatória | [SAP Learning](https://learning.sap.com/courses/exploring-business-processes-in-sap-ewm-for-sap-s-4hana-cloud-private-edition/introducing-sap-s4-hana-extended-warehouse-management) |
D17:L1651 | | Localização | Próximo ao data center do S/4HANA | Servidor perto do depósito ou no mesmo fuso | [SAP Community, 2022](https://blogs.sap.com/2022/11/06/sap-s-4-hana-warehousing-options/) |
D17:L1652 | - Latência costuma não ser problema, exceto com MFS — [SAP Community, fev/2024](https://community.sap.com/t5/enterprise-architecture-knowledge-base/sap-ewm-deployment-options-embedded-vs-decentral-warehouse-management/ta-p/13593281)
D17:L1653 | - Números publicados por terceiros **\[estimativa, não SAP\]**: cerca de 50 mil entregas/mês em 1–2 depósitos tende a caber no embarcado; decentralizado “mais seguro” acima de 300 usuários RF, com picos fortes ou MFS; exemplo de mais de 1 milhão de tarefas/dia em decentralizado — [SastraGeek](https://www.sastrageek.com/post/ewm-embedded-v-s-decentralized-ewm)
D17:L1654 | **2.2 Dimensionamento e desempenho**
D17:L1655 | - O guia de operações remete ao Quick Sizer e ao Master Guide, sem tabela própria de capacidade — [SAP EWM 9.5 Operations Guide](https://help.sap.com/doc/46c4636259b14bc493e3785b8318c9f7/9.5.0.2/en-US/EWM_950_Operations_Guide.pdf)
D17:L1656 | - Notes de referência: 1896197 (sizing), 1423066 (otimização), 1896480 (alto volume) — [SAP Community, abr/2022](https://blogs.sap.com/2022/04/26/some-ewm-performance-bottlenecks/)
D17:L1657 | - Gargalos observados na prática — [mesma fonte](https://blogs.sap.com/2022/04/26/some-ewm-performance-bottlenecks/):
D17:L1658 | 1. Distribuição em lote de cerca de 100 entregas do ERP inunda filas qRFC e atrasa usuários em diálogo.
D17:L1659 | 2. Cadeia de recebimento (entrada de mercadoria → tarefa → impressão) multiplica chamadas assíncronas e esgota processos.
D17:L1660 | 3. Checagem de capacidade bloqueia o registro da posição quando há execução paralela.
D17:L1661 | 4. Estoque solto (sem HU) em posição com muitos itens gera bloqueio na postagem.
D17:L1662 | 5. Leitura de entregas em tabelas volumosas pode passar de 10 segundos.
D17:L1663 | - Mitigações sugeridas ali: limitar processos por fila, liberar em lotes menores, impressão e pós-processamento em segundo plano, particionar tabelas, alertas proativos.
D17:L1664 | **2.3 Alta disponibilidade, backup e recuperação**
D17:L1665 | - O EWM usa os recursos padrão do NetWeaver para alta disponibilidade e balanceamento; não há procedimento próprio de backup.
D17:L1666 | Mídias de backup devem ficar separadas, e após restauração é preciso checar consistência com o ERP — [EWM 9.5 Operations Guide](https://help.sap.com/doc/46c4636259b14bc493e3785b8318c9f7/9.5.0.2/en-US/EWM_950_Operations_Guide.pdf)
D17:L1667 | - A opção de atualização sem parada (Zero Downtime Option do SUM) se aplica ao add-on EWM 9.5 (Note 2163060 e outras) — [mesma fonte](https://help.sap.com/doc/46c4636259b14bc493e3785b8318c9f7/9.5.0.2/en-US/EWM_950_Operations_Guide.pdf)
D17:L1668 | **2.4 Coletores, rede e impressão**
D17:L1669 | - RF em navegador usa ITSmobile (template HTML por tela); terminais de caractere usam SAPConsole em servidor Windows. Perfis de tela entregues: 8x40 (paisagem), 25x40 (voz) e 15x26 (retrato, desde o S/4HANA 2020) — [SAP Learning](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L1670 | - Verificação por escaneamento (posição, HU, quantidade) é configurável por depósito, processo, atividade e área — [mesma fonte](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L1671 | - **Recuperação de sessão:** no logon o sistema detecta ordem de depósito interrompida e devolve o operador à etapa em que parou — [mesma fonte](https://learning.sap.com/courses/resource-management-in-sap-ewm/using-mobile-devices)
D17:L1672 | - Em campo, recomenda-se navegador industrial (ex.: Ivanti/Wavelink) e MDM para configurar e proteger muitos coletores — [SAP Community, out/2021](https://blogs.sap.com/2021/10/08/rf-guns-and-sap-ewm.-implementation-administration.-a-few-tips/)
D17:L1673 | ### Inferências da pesquisa (não são da SAP)
D17:L1674 | **Requisitos não funcionais sugeridos para o sistema próprio.** Propostas derivadas dos achados; metas numéricas devem ser definidas com a operação, e nenhuma é número oficial SAP.
D17:L1675 | | # | Requisito proposto | Base |
D17:L1676 | | --- | --- | --- |
D17:L1677 | | NFR-01 | Operar com o ERP indisponível: executar tarefas já liberadas e enfileirar confirmações, com reenvio idempotente | 2.1, 2.2 |
D17:L1678 | | NFR-02 | Filas monitoradas por tipo de mensagem, com limite de paralelismo, alerta e reprocessamento | 2.2, 3.2 |
D17:L1679 | | NFR-03 | Reconciliação de estoque WMS x ERP periódica e obrigatória após qualquer restauração | 2.3 |
D17:L1680 | | NFR-04 | Tempo de resposta de RF medido no coletor, com meta por transação e teste em pico; valor-meta PENDENTE | 2.2 |
D17:L1681 | | NFR-05 | Retomar a tarefa no ponto de interrupção após queda de rede, bateria ou troca de coletor | 2.4 |
D17:L1682 | | NFR-06 | Bloqueio curto e granular por posição/HU; nenhuma impressão ou integração dentro da transação do operador | 2.2 |
D17:L1683 | | NFR-07 | RTO e RPO definidos pela operação, com teste periódico de recuperação; valores PENDENTES | 2.3 |
D17:L1684 | | NFR-08 | Procedimento manual de contingência (listas impressas, lançamento posterior, inventário das posições afetadas) | Prática recomendada; sem fonte SAP |
D17:L1685 | | NFR-09 | Tela adaptável a coletor, tablet e desktop; escaneamento como entrada primária; validação por processo | 2.4 |
D17:L1686 | | NFR-10 | Levantamento de cobertura Wi-Fi com roaming, coletores reserva e MDM | MDM em 2.4; restante é prática, não verificado |
D17:L1687 | | NFR-11 | Impressão de etiquetas com fila, reimpressão auditada e impressora alternativa | Inferência |
D17:L1688 | ### Não verificado
D17:L1689 | - Limite oficial SAP de volume para embarcado, SAPS por tarefa e tempo-alvo de RF: não verificado (Notes 1606493 e 1896197 com login).
D17:L1690 | - Requisito oficial de Wi-Fi/latência e modo offline nativo do RF: não verificado.
D17:L1691 | - Procedimento SAP de contingência com WMS parado: não encontrado.
D17:L1692 | ## 3. Segurança, auditoria, retenção, monitoramento, testes, migração e cutover
D17:L1693 | ### Síntese
D17:L1694 | O padrão SAP traz perfis por função, acesso somente leitura para auditor, documentos de modificação, arquivamento por objeto e um monitor operacional central. A migração cobre produto, posição, estoque e pendências de inventário, e o ponto crítico do cutover são documentos em aberto.
D17:L1695 | ### Requisitos e fatos com fonte
D17:L1696 | **3.1 Segurança e auditoria** — [SAP EWM 7.0 Security Guide](https://help.sap.com/doc/3bbdad3d5e7747db8b321b5135291fa1/7.0/en-US/SAP_Extended_Warehouse_Management_70_Security_GuideE.PDF) (versão antiga; princípios úteis, detalhes técnicos podem ter mudado)
D17:L1697 | - Perfis por função (PFCG), papel /SCWM/INFORMATION só de leitura para auditoria, restrição a perfis amplos (SAP\_ALL).
D17:L1698 | - Um usuário de diálogo por pessoa; usuário técnico por destino de integração, com autorização restrita ao caso de uso.
D17:L1699 | - Criptografia dos canais (SNC entre EWM e ERP, SSL na web), segmentação de rede e firewall.
D17:L1700 | - Documentos de modificação por tipo de documento (entrada, saída, mudança de lançamento, transferência): campo, valor antigo e novo, usuário e hora. Precisam ser ativados.
D17:L1701 | - Antivírus em anexos e relatório para localizar campos com dado pessoal.
D17:L1702 | **3.2 Monitoramento e suporte** — [EWM 9.5 Operations Guide](https://help.sap.com/doc/46c4636259b14bc493e3785b8318c9f7/9.5.0.2/en-US/EWM_950_Operations_Guide.pdf)
D17:L1703 | - Monitor central /SCWM/MON, de negócio e técnico, com nó de filas de mensagens.
D17:L1704 | - Relatório /SCWM/R\_QRFC\_QUEUE\_ALERT a cada 30–120 minutos para falhas de fila, com aviso por e-mail/SMS desde o 9.1.
D17:L1705 | - Filas de movimento de mercadoria no ERP devem ser tratadas em até um mês, porque o ERP só aceita postagem no período atual e anterior.
D17:L1706 | - Verificação de consistência (/SCWM/CHM\_PRF) e logs de aplicação (SLG1) por área.
D17:L1707 | **3.3 Arquivamento e limpeza** — [mesma fonte](https://help.sap.com/doc/46c4636259b14bc493e3785b8318c9f7/9.5.0.2/en-US/EWM_950_Operations_Guide.pdf)
D17:L1708 | | Grupo | Objetos (transação SARA) |
D17:L1709 | | --- | --- |
D17:L1710 | | Entregas | DLV\_INB, DLV\_OUT, DLV\_REQ |
D17:L1711 | | Estoque e execução | WME\_HU, WME\_TO, WME\_WO, WME\_WAVE, WME\_MFS, WME\_RSRC, WME\_VAS |
D17:L1712 | | Inventário e log de estoque | LIME\_PI, LIME\_NLOG |
D17:L1713 | | Pátio | WME\_DOOR, WME\_VEH, WME\_TU |
D17:L1714 | | Mão de obra | WME\_ILT, WME\_EWL, WME\_EPD |
D17:L1715 | | Qualidade | QIE\_INSP |
D17:L1716 | - Rotinas periódicas de limpeza: logs, impressões, alertas, estoque zero, dados do PPF. Dados mestres replicados não são arquivados no EWM.
D17:L1717 | **3.4 Migração de dados**
D17:L1718 | - Ferramentas de LE-WM para EWM embarcado — [SAP PRESS](https://blog.sap-press.com/migrating-from-sap-wm-to-embedded-ewm-in-sap-s/4hana):
D17:L1719 | | Objeto | Transação/relatório |
D17:L1720 | | --- | --- |
D17:L1721 | | Produto do depósito, posição fixa e paletização | /SCWM/MIG\_PRODUCT |
D17:L1722 | | Embalagem e unidades de medida | /SCWM/IPU |
D17:L1723 | | Posições e ordenação | /SCWM/MIG\_BIN |
D17:L1724 | | Estoque | /SCWM/MIG\_STOCK |
D17:L1725 | | Completude do inventário físico | /SCWM/MIG\_PI\_COMPL |
D17:L1726 | - Fluxo: extrair em CSV, área de negócio valida, carregar. A carga de estoque pode deixar documentos de inventário em aberto, daí a etapa de completude — [mesma fonte](https://blog.sap-press.com/migrating-from-sap-wm-to-embedded-ewm-in-sap-s/4hana)
D17:L1727 | - Em migração entre EWMs, documentos transacionais não migram; o desafio é o que não dá para encerrar antes do cutover.
D17:L1728 | São 21 itens de dado mestre específico do depósito, incluindo recursos, centros de trabalho, posições fixas, MFS e modelos de onda — [SAP Community, 10 passos](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/10-steps-for-migrating-to-sap-ewm-on-sap-s-4hana-platform/ba-p/13428381)
D17:L1729 | **3.5 Testes e cutover** **\[Consultoria/Fornecedor, experiência dos autores\]**
D17:L1730 | - Ciclo de testes de WMS complexo: 2–3 meses; UAT de 4–6 semanas com 30–50% do tempo dos usuários — [Global Trade Magazine, 15/07/2026](https://www.globaltrademag.com/why-warehouse-software-go-lives-fail-and-what-global-supply-chains-pay-for-it/)
D17:L1731 | - Testar com volume e variedade reais (vários lotes e entregas), “dia na vida” da operação e teste rápido em produção — [EPAM](https://solutionshub.epam.com/blog/post/sap-ewm-implementation)
D17:L1732 | - Caso real: posições cadastradas com hífen e etiquetas impressas com underscore impediram guardar e separar após o go-live — [Global Trade Magazine](https://www.globaltrademag.com/why-warehouse-software-go-lives-fail-and-what-global-supply-chains-pay-for-it/)
D17:L1733 | ### Inferências da pesquisa (não são da SAP)
D17:L1734 | - Requisitos derivados: trilha de auditoria ativa por padrão; perfil de auditor; segregação entre quem conta e quem aprova diferença de inventário; política de retenção por tipo de documento; painel de filas; rotina de carga repetível com conciliação; checklist de cutover com encerramento de entregas, tarefas e inventários; leitura física por amostra das etiquetas de posição antes do go-live.
D17:L1735 | - A regra de período contábil (3.2) vale igualmente para sistema próprio: confirmação atrasada pode ser recusada pelo ERP.
D17:L1736 | ### Não verificado
D17:L1737 | - /SCWM/ISU (carga inicial de estoque) e objetos do Migration Cockpit para depósito no S/4HANA on-premise: não verificados.
D17:L1738 | - Guia de segurança do EWM embarcado (2021–2025) e prazos padrão de retenção (ILM): não verificados.
D17:L1739 | - Requisitos de LGPD para dados de produtividade individual: fora do que foi pesquisado; merecem avaliação jurídica.
D17:L1740 | ## 4. SAP Activate, Best Practices, prazos, esforço e causas de falha
D17:L1741 | ### Síntese
D17:L1742 | O pacote pronto da SAP traz 11 processos e um depósito modelo (1710), úteis como roteiro de escopo e teste. Consultorias estimam 6 a 12 meses para um único depósito; não há número oficial da SAP. As falhas recorrentes são dados mestres, customização excessiva, teste curto e pouco treinamento.
D17:L1743 | ### Requisitos e fatos com fonte
D17:L1744 | **4.1 Scope items do EWM embarcado (on-premise)** — [ASUG, fev/2020](https://s3.us-east-1.amazonaws.com/asugv5-assets/archive/events/ASUG-Colorado-2.21.20_S4HANA_Mindset.pdf); continuam 11 processos no S/4HANA 2022 segundo a [SAP PRESS](https://blog.sap-press.com/sap-best-practices-for-embedded-ewm)
D17:L1745 | | Código | Processo |
D17:L1746 | | --- | --- |
D17:L1747 | | 1FS | Entrada básica de fornecedor |
D17:L1748 | | 1V5 | Entrada de fornecedor com lote |
D17:L1749 | | 1V9 | Entrada de fornecedor com qualidade |
D17:L1750 | | 1FU | Carga inicial de estoque |
D17:L1751 | | 1G2 | Saída básica para cliente |
D17:L1752 | | 1VD | Saída avançada para cliente |
D17:L1753 | | 1V7 | Saída para cliente com lote |
D17:L1754 | | 1FW | Inventário físico |
D17:L1755 | | 1FY | Reabastecimento |
D17:L1756 | | 1G0 | Sucateamento |
D17:L1757 | | 1VB | Integração com produção (consumo e recebimento) |
D17:L1758 | **4.2 Scope items do EWM decentralizado (extra stack)**: 4RO entrada, 4RP saída, 4RQ saída ad hoc, 4RR inventário, 4RS reabastecimento, 4UA integração técnica com ERP — [SAP Learning](https://learning.sap.com/courses/cloud-onboarding-for-sap-ewm-for-sap-s-4hana-cloud-private-edition-extra-stack/accelerating-your-project-with-sap-best-practices-2)
D17:L1759 | **4.3 Depósito modelo 1710** — [SAP PRESS](https://blog.sap-press.com/sap-best-practices-for-embedded-ewm)
D17:L1760 | - Tipos de depósito separados por tamanho de produto; seções por giro (rápido, médio, lento); docas, áreas de preparação e centros de trabalho; áreas próprias para esclarecimento e sucata.
D17:L1761 | - Entrada com recebimento por RF e parcial por HU; saída com ondas, perfis de embalagem, etiquetas, preparação e carregamento controlado; inventário periódico e cíclico; reabastecimento automático.
D17:L1762 | - Pré-requisitos: mapear número de depósito WM–EWM, depósitos contábeis para tipos de estoque (grupos de disponibilidade), filas qRFC. Ativação pelo solution builder (/SMB/BBI).
D17:L1763 | **4.4 Fases (SAP Activate)**
D17:L1764 | - Discover, Prepare, Explore, Realize, Deploy e Run; os scope items servem de base para as sessões do Explore — [SAP Learning](https://learning.sap.com/courses/cloud-onboarding-for-sap-ewm-for-sap-s-4hana-cloud-private-edition-extra-stack/accelerating-your-project-with-sap-best-practices-2)
D17:L1765 | **4.5 Prazo e custo — ESTIMATIVAS DE CONSULTORIA, NÃO SAP**
D17:L1766 | | Escopo | Prazo | Custo de implantação | Fonte |
D17:L1767 | | --- | --- | --- | --- |
D17:L1768 | | Um depósito | 6–9 meses | £ 300–600 mil | [LeverX UK](https://leverx.com/en-gb/blog/sap-ewm-implementation-guide-uk) |
D17:L1769 | | Vários depósitos | 9–18 meses | £ 600 mil–1,5 mi | idem |
D17:L1770 | | Depósito automatizado | 12–24+ meses | £ 1,5–3 mi+ | idem |
D17:L1771 | | Um depósito | 8–12 meses | – | [Noel D’Costa](https://noeldcosta.com/sap-enterprise-warehouse-management-sap-ewm-essentials/) |
D17:L1772 | | CD médio (50–100 usuários) | – | US$ 600 mil–1,2 mi; automação soma 20–40% | idem |
D17:L1773 | - A mesma LeverX publica outra faixa (US$ 50–500 mil de implantação) em [comparativo com a Manhattan](https://leverx.com/blog/sap-ewm-vs-manhattan-associates-wms): a dispersão mostra que os valores só servem de ordem de grandeza, e são de mercados dos EUA e Reino Unido.
D17:L1774 | - Saneamento de dados mestres: começar 3–6 meses antes do go-live; acompanhamento intensivo (hypercare) de 4–8 semanas em todos os turnos — [LeverX UK](https://leverx.com/en-gb/blog/sap-ewm-implementation-guide-uk)
D17:L1775 | **4.6 Causas de falha citadas**
D17:L1776 | | Causa | Fonte |
D17:L1777 | | --- | --- |
D17:L1778 | | Dado mestre ruim (dimensão, peso, capacidade de posição) | [LeverX UK](https://leverx.com/en-gb/blog/sap-ewm-implementation-guide-uk); [EPAM](https://solutionshub.epam.com/blog/post/sap-ewm-implementation) |
D17:L1779 | | Customização excessiva | [LeverX UK](https://leverx.com/en-gb/blog/sap-ewm-implementation-guide-uk); [EPAM](https://solutionshub.epam.com/blog/post/sap-ewm-implementation) |
D17:L1780 | | Teste só do caminho feliz; cerca de 30% das funções não totalmente testadas em um caso | [Global Trade Magazine](https://www.globaltrademag.com/why-warehouse-software-go-lives-fail-and-what-global-supply-chains-pay-for-it/) |
D17:L1781 | | Treinamento tardio e baixa adoção do RF | [LeverX UK](https://leverx.com/en-gb/blog/sap-ewm-implementation-guide-uk) |
D17:L1782 | | Estoque físico não conciliado no cutover | [LeverX UK](https://leverx.com/en-gb/blog/sap-ewm-implementation-guide-uk) |
D17:L1783 | | Tentar implantar tudo de uma vez | [Noel D’Costa](https://noeldcosta.com/sap-enterprise-warehouse-management-sap-ewm-essentials/) |
D17:L1784 | - Caso público Haribo (S/4HANA, 2018; não é específico de EWM): interrupção de produção e entregas e queda de 25% nas vendas até o fim de 2018, atribuída a planejamento e testes insuficientes; várias causas são hipótese do autor — [Panorama Consulting, 06/01/2021](https://www.panorama-consulting.com/?p=243884)
D17:L1785 | ### Inferências da pesquisa (não são da SAP)
D17:L1786 | - Os 11 scope items formam uma boa espinha dorsal de roteiros de teste para o sistema próprio.
D17:L1787 | - Os riscos do 4.6 não dependem de comprar ou construir: dados mestres, testes e treinamento precisam de orçamento nos dois cenários.
D17:L1788 | ### Não verificado
D17:L1789 | - Esforço em homens-dia, referências brasileiras e estatística independente de sucesso: não encontrados.
D17:L1790 | - Lista vigente de scope items nos releases 2023/2025: não verificada.
D17:L1791 | ## 5. Limites do EWM e risco de construir um WMS próprio
D17:L1792 | ### Síntese
D17:L1793 | As críticas ao EWM são complexidade, dependência de especialistas e lacunas em pátio avançado, mão de obra e liberação contínua de pedidos. Construir dá aderência e velocidade de mudança, mas transfere à empresa manutenção, disponibilidade e retenção de conhecimento.
D17:L1794 | As fontes sobre isso são fracas ou têm interesse comercial.
D17:L1795 | ### Requisitos e fatos com fonte
D17:L1796 | - Limites do EWM segundo parceiro SAP: integração com TM complexa, operação sem RF pouco prática, customização para necessidades específicas, pátio nativo básico (recurso avançado é o SAP Yard Logistics, à parte), sem liberação contínua de pedidos (order streaming) nem gamificação — [LeverX](https://leverx.com/blog/sap-ewm-vs-manhattan-associates-wms)
D17:L1797 | - Restrições históricas do embarcado frente ao decentralizado (S/4HANA 1809): sem registro de decisão de inspeção por RF e sem processamento de devolução sem Advanced Returns Management.
D17:L1798 | Podem ter sido resolvidas — [SAP Community, jun/2019](https://blogs.sap.com/2019/06/19/overview-of-functional-differences-between-the-different-sap-ewm-products-and-deployment-options/)
D17:L1799 | - A favor de construir: mudanças em cerca de duas semanas, sem taxa de upgrade; fluxo que obriga o operador a cumprir cada etapa (Bodybuilding.com e RevZilla) — [Multichannel Merchant](https://multichannelmerchant.com/operations/benefits-challenges-homegrown-wms)
D17:L1800 | - Contra: pode ficar defasado em seis meses sem evolução constante; exige capacidade de TI e escala para 2–3 anos à frente (consultor da The Progress Group) — [mesma fonte](https://multichannelmerchant.com/operations/benefits-challenges-homegrown-wms)
D17:L1801 | - Estimativas de um **vendedor de WMS** (viés pró-compra): demonstração em uma semana representa cerca de 1% do produto; versão de produção em 9–12 meses no mínimo, com outros trechos falando em 12–18 e 18–36 meses; 8 ou mais papéis permanentes — [Increff](https://www.increff.com/blog/building-it-in-house-what-the-decision-really-involves)
D17:L1802 | - Riscos citados ali: conhecimento concentrado em uma ou duas pessoas, saída dos melhores engenheiros, equipe consumida por sustentação, plantão contínuo — [Increff](https://www.increff.com/blog/building-it-in-house-what-the-decision-really-involves)
D17:L1803 | ### Inferências da pesquisa (não são da SAP)
D17:L1804 | | Risco de construir | Mitigação sugerida |
D17:L1805 | | --- | --- |
D17:L1806 | | Escopo cresce em direção ao Extended | Congelar MVP no nível do Basic; cada função avançada com dono e justificativa |
D17:L1807 | | Concentração de conhecimento | Documentação viva, testes automatizados, no mínimo duas pessoas por módulo |
D17:L1808 | | Custo recorrente subestimado | Incluir sustentação, plantão, infraestrutura, segurança e adequação fiscal no TCO |
D17:L1809 | | Integração frágil com SAP | Contrato de interface versionado, idempotência, conciliação diária |
D17:L1810 | | Licença indireta SAP | Consulta formal sobre acesso digital antes da aprovação |
D17:L1811 | | Mudança legal contínua | Manter documento fiscal no ERP; WMS só fornece dados e respeita status |
D17:L1812 | ### Não verificado
D17:L1813 | - Nenhum estudo independente de TCO construir x comprar para WMS foi encontrado. Conteúdo Gartner é pago e não foi lido.
D17:L1814 | ## 6. Brasil: documentos fiscais, origem da mercadoria, FCI e reforma tributária
D17:L1815 | ### Síntese
D17:L1816 | A mercadoria não pode circular sem NF-e autorizada, então “carregado” e “liberado para sair” precisam ser estados distintos no WMS. O estoque precisa ser segregável por origem fiscal (0 a 8) e rastreável até a FCI e a nota de entrada.
D17:L1817 | A reforma tributária já criou nota de débito para perda de estoque e regras para recusa parcial na entrega.
D17:L1818 | ### Requisitos e fatos com fonte
D17:L1819 | **6.1 NF-e e DANFE** — [Ajuste SINIEF 07/05, texto compilado com alterações até o Ajuste 05/24](https://www.normaslegais.com.br/legislacao/tributario/convenios/ajustesinief7_2005.htm) \[Norma; reprodução; o site do CONFAZ não pôde ser lido; conferir versão vigente\]
D17:L1820 | | Regra | Cláusula | Efeito no depósito |
D17:L1821 | | --- | --- | --- |
D17:L1822 | | Arquivo só vale como documento fiscal após transmissão e autorização | 4ª | Bloquear saída física sem autorização |
D17:L1823 | | DANFE só acompanha a mercadoria após a autorização | 9ª, § 1º | Impressão/entrega do DANFE condicionada ao status |
D17:L1824 | | Contingência: SVC, EPEC ou formulário de segurança (FS-DA); transmitir em até 168 h após cessar o problema (SVC e EPEC) | 11ª, § 7º | Estado “saída em contingência” com pendência controlada |
D17:L1825 | | Cancelamento em até 24 h da autorização e sem circulação | 12ª | WMS precisa informar se houve saída física |
D17:L1826 | | Eventos do destinatário: confirmação, operação não realizada, desconhecimento, ciência | 15ª-B e 15ª-C | Conferência de recebimento alimenta a manifestação |
D17:L1827 | | Guarda do arquivo digital pelo prazo da legislação tributária | 10ª | Vincular chave da NF-e ao documento do depósito |
D17:L1828 | - As 24 horas são confirmadas pela [SEF/MG](https://portalsped.fazenda.mg.gov.br/spedmg/nfe/Cancelamento-Extemporaneo/), que admite cancelamento extemporâneo entre 24 e 168 h conforme manual e, depois disso, com penalidade. **Atenção:** reproduções do texto original de 2005 ainda mostram 12 horas; estão superadas.
D17:L1829 | **6.2 MDF-e e CT-e** — [Ajuste SINIEF 21/10](https://www.normasbrasil.com.br/norma/ajuste-21-2010_240.html)
D17:L1830 | - Emite MDF-e quem emite CT-e e também o emitente de NF-e que transporta em veículo próprio, arrendado ou com transportador autônomo.
D17:L1831 | - Um MDF-e por UF de descarregamento; encerramento ao fim do percurso ou em transbordo, troca de veículo etc.; DAMDFE acompanha a carga após a autorização.
D17:L1832 | - Se o destinatário for o responsável pelo transporte e emitir NF-e, a obrigação é dele.
D17:L1833 | - A SAP tem suporte a documentos de CT-e de saída no SAP Document Compliance (título de blog de out/2021; conteúdo não lido) — [SAP Community](https://blogs.sap.com/2021/10/05/sap-document-compliance-suporte-a-documentos-de-ct-e-de-saida/)
D17:L1834 | **6.3 NF-e no SAP e relação com o EWM**
D17:L1835 | - Transferência entre centros da mesma empresa: pedido de transferência (ME21N), remessa (VL10B), saída com movimento **862** (VL02N) e entrada com **861** (MIGO); os movimentos precisam estar marcados como relevantes para nota fiscal — [SAP Community, out/2015](https://blogs.sap.com/2015/10/20/sto-transferencia-na-localizacao-brasil)
D17:L1836 | - **Estorno é ponto sensível:** estorno de movimento no EWM pode travar a fila no ERP com o erro 8B264 (número de nota não é único para o parceiro).
D17:L1837 | O BAdI /SCWM/EX\_DLV\_GM verifica antes se o estorno é possível e o impede no EWM; vale para EWM e S/4HANA em todas as versões — [SAP KBA 3354709](https://userapps.support.sap.com/sap/support/knowledge/en/3354709)
D17:L1838 | **6.4 Origem da mercadoria (Tabela A, códigos 0 a 8)** — [SEFAZ/PE, Anexo 15, com base nos Ajustes SINIEF](https://www.sefaz.pe.gov.br/Legislacao/Tributaria/Documents/legislacao/14876/Anexos/anexo15.htm)
D17:L1839 | | Código | Origem |
D17:L1840 | | --- | --- |
D17:L1841 | | 0 | Nacional, exceto 3, 4, 5 e 8 |
D17:L1842 | | 1 | Estrangeira, importação direta, exceto 6 |
D17:L1843 | | 2 | Estrangeira, adquirida no mercado interno, exceto 7 |
D17:L1844 | | 3 | Nacional, conteúdo de importação acima de 40% e até 70% |
D17:L1845 | | 4 | Nacional, conforme processo produtivo básico |
D17:L1846 | | 5 | Nacional, conteúdo de importação até 40% |
D17:L1847 | | 6 | Estrangeira, importação direta, sem similar nacional (lista CAMEX), e gás natural |
D17:L1848 | | 7 | Estrangeira, mercado interno, sem similar nacional (lista CAMEX), e gás natural |
D17:L1849 | | 8 | Nacional, conteúdo de importação acima de 70% |
D17:L1850 | **6.5 Conteúdo de importação e FCI** — [Convênio ICMS 38/2013](https://www.normasbrasil.com.br/norma/convenio-38-2013_254622.html) (conferir versão consolidada)
D17:L1851 | - Alíquota interestadual de 4% para importado sem industrialização ou com conteúdo de importação acima de 40% após industrialização, com exceções (sem similar, PPB, gás).
D17:L1852 | - O industrializador preenche a FCI por produto; o número vai na NF-e, e quem revende sem industrializar repete o número da operação anterior (cláusula 7ª).
D17:L1853 | - **Cláusula 9ª:** na revenda sem industrialização, se não for possível identificar a origem na saída, o código deve ser definido por PEPS (primeiro que entra, primeiro que sai).
D17:L1854 | Para São Paulo, a SEFAZ confirma o critério com base no artigo 11 da Portaria CAT 64/2013 — [Resposta à Consulta 16064/2017](https://legislacao.fazenda.sp.gov.br/Paginas/RC16064_2017.aspx)
D17:L1855 | - Documentos comprobatórios guardados pelo prazo decadencial (cláusula 8ª).
D17:L1856 | **6.6 Reforma tributária (IBS/CBS) no que toca ao depósito**
D17:L1857 | - NF-e, CT-e e MDF-e passaram a exigir os campos de IBS/CBS em 03/08/2026; em 2026 aplicam-se alíquotas de teste (0,9% CBS e 0,1% IBS), dedutíveis — [O Povo, 03/08/2026](https://www.opovo.com.br/noticias/economia/2026/08/03/emissao-de-notas-fiscais-com-cbs-e-ibs-comeca-nesta-segunda-feira.html)
D17:L1858 | - **Conflito sobre rejeição:** fornecedor afirma que NF-e do regime normal sem o grupo pode ser rejeitada desde 03/08/2026 ([Sovos](https://sovos.com/pt-br/blog/tributos/nf-e-nfc-e-sem-ibs-cbs-rejeitadas/)); trecho lido da nota técnica indica exigência legal, mas sem regra de validação em produção ([NT 2025.002 v1.61, dez/2026](https://www.cgibs.gov.br/upload/arquivos/202612/18063654-acesse-a-nt-2025-002-v1-61-rtc-nf-e-ibs-cbs-is-atc-16-cgibs-e-rfb-1.pdf)).
D17:L1859 | Validar com a área fiscal.
D17:L1860 | - Tipos novos com impacto direto — [NT 2025.002 v1.61](https://www.cgibs.gov.br/upload/arquivos/202612/18063654-acesse-a-nt-2025-002-v1-61-rtc-nf-e-ibs-cbs-is-atc-16-cgibs-e-rfb-1.pdf):
D17:L1861 | | Situação física | Documento |
D17:L1862 | | --- | --- |
D17:L1863 | | Perda, perecimento, furto ou roubo em estoque | Nota de débito tipo 07, com referência aos documentos |
D17:L1864 | | Recusa parcial na entrega | Nota de débito tipo 09 (emitida pelo destinatário) ou nota de crédito tipo 06 |
D17:L1865 | | Recusa total ou destinatário não localizado | Nota de crédito tipo 03 |
D17:L1866 | | Redução de valor ou quantidade | Nota de crédito tipo 04 |
D17:L1867 | - A partir de 01/01/2027, nota de crédito para recusa total e redução seria obrigatória, e o cancelamento após o prazo ou o fato gerador passaria a ter multa específica — [Beevix, fornecedor de ERP](https://beevix.com.br/blog/cancelamento-de-nfe-2027); a própria página recomenda conferir nos textos oficiais.
D17:L1868 | ### Inferências da pesquisa (não são da SAP)
D17:L1869 | **Requisitos brasileiros sugeridos para o sistema próprio**
D17:L1870 | | # | Requisito | Base |
D17:L1871 | | --- | --- | --- |
D17:L1872 | | BR-01 | Separar os eventos “separado”, “carregado”, “saída contabilizada”, “NF-e autorizada” e “veículo liberado”; portaria só libera com NF-e autorizada ou contingência válida | 6.1 |
D17:L1873 | | BR-02 | Receber do ERP o status da NF-e (autorizada, rejeitada, cancelada, contingência) e a chave de acesso | 6.1 |
D17:L1874 | | BR-03 | Bloquear alteração de quantidade, lote ou origem após autorização; exigir cancelamento ou nota de ajuste | 6.1 |
D17:L1875 | | BR-04 | Registrar data e hora da saída física, para decidir se o cancelamento é possível | 6.1 |
D17:L1876 | | BR-05 | Conferir recebimento contra a NF-e e devolver divergência para a manifestação do destinatário | 6.1 |
D17:L1877 | | BR-06 | Origem 0–8 como atributo do estoque (não só do material), com nº da FCI e NF-e de entrada; impedir mistura de origens na mesma posição/HU conforme regra | 6.4, 6.5 |
D17:L1878 | | BR-07 | Reserva e separação por origem; PEPS como regra de reserva fiscal quando a origem não for identificável | 6.5 |
D17:L1879 | | BR-08 | Montagem de carga por veículo e UF de descarregamento, com dados para MDF-e | 6.2 |
D17:L1880 | | BR-09 | Estorno validado previamente no ERP antes de alterar o estoque no WMS | 6.3 |
D17:L1881 | | BR-10 | Motivo estruturado de perda, avaria, furto e recusa, ligado aos documentos de origem | 6.6 |
D17:L1882 | - PEPS aqui é regra supletiva de classificação fiscal. Quem segrega por origem consegue identificá-la na saída e, em princípio, não depende dela. Confirmar com o fiscal.
D17:L1883 | - Emissão de documento fiscal fica melhor no ERP/mensageria: o WMS consome status e fornece dados físicos.
D17:L1884 | ### Não verificado
D17:L1885 | - Sequência padrão SAP entre saída no EWM, faturamento e autorização da NF-e: não verificada. As páginas da SAP Community sobre o tema e o guia do SAP NF-e bloquearam leitura; a frase “saída contábil antes ou depois da autorização” não deve ser atribuída à SAP. Validar com o time fiscal/SD.
D17:L1886 | - Remessa e retorno de armazém geral ou depósito fechado, e regras de ICMS em transferência entre estabelecimentos do mesmo titular: não pesquisados.
D17:L1887 | - Prazo expresso de emissão do MDF-e antes do início da viagem não apareceu na leitura do Ajuste 21/10: não verificado. O Ajuste SINIEF 27/2025 surgiu na busca e não foi lido.
D17:L1888 | - Como o EWM transporta origem e FCI (via lote classificado, avaliação separada ou outro meio): não verificado em fonte SAP aberta.
D17:L1889 | # Documentos SAP reunidos pela MRV
D17:L1890 | 23/12/2026 · Leitura dos 21 arquivos da pasta Documentações SAP EWM e do estudo do Reinaldo Sima sobre o EWM básico.
D17:L1891 | Três pontos mudam a avaliação. O S/4HANA de QAS já traz o EWM instalado, mas sem nenhum depósito configurado. As fontes da própria SAP discordam sobre o que é básico. E os fluxos padrão da SAP dão um roteiro pronto de casos de teste para o SIGA.
D17:L1892 | Esta aba acrescenta 24 itens codificados: FLX (fluxos), DIM (dimensionamento) e CFG (configuração).
D17:L1893 | ## Ambiente SAP da MRV
D17:L1894 | | Ponto | Constatação | Fonte |
D17:L1895 | | --- | --- | --- |
D17:L1896 | | Release | SAP S/4HANA 2023, observado em QAS, mandante 400. O Feature Pack não foi informado | Documentação SAP EWM, p. 27 |
D17:L1897 | | Edição | S/4HANA Cloud Private Edition. O enquadramento contratual do EWM precisa ser confirmado com a SAP | Estudo do Reinaldo, p. 11 |
D17:L1898 | | Modelo do EWM | Embarcado: o código está dentro do S/4HANA | Documentação SAP EWM, p. 27 |
D17:L1899 | | Configuração existente | Nenhuma: zero registro em números de depósito, tipos, posições, mapeamento e tarefas | Documentação SAP EWM, p. 27 |
D17:L1900 | | Acesso | O usuário da coleta não tem autorização para o monitor nem para a configuração do EWM | Documentação SAP EWM, p. 28 |
D17:L1901 | A consulta foi feita só em QAS; produção não foi verificada. Uma implantação do EWM partiria de configuração nova, sem reaproveitamento no mandante consultado.
D17:L1902 | ## Onde as fontes da SAP discordam sobre o básico
D17:L1903 | A apresentação L0 de 2026 é mais restritiva que os demais materiais da SAP. Ela marca como ausentes ou com alerta funções que os fluxos oficiais do EWM básico executam. Os alertas não têm legenda no arquivo.
D17:L1904 | | Função | L0 2026, p. 6 e 7 | Outro material |
D17:L1905 | | --- | --- | --- |
D17:L1906 | | Indicadores e relatórios | Não | A p. 5 do próprio L0 lista “Reporting / KPIs” no básico |
D17:L1907 | | Carga e descarga | Não | O fluxo básico 1G2 inclui o carregamento |
D17:L1908 | | Inspeção de qualidade integrada | Não | O fluxo 1V9 é do EWM básico (Overview Private Edition, p. 16) |
D17:L1909 | | Uso de Fiori | Não | A comparação da SAP de 2023 põe a separação por carrinho em Fiori no básico (p. 36) |
D17:L1910 | | Integração com transporte (TM) | Não | A p. 5 do L0 põe o ASR no básico. Os roteiros 7GP e 7GQ citam licença básica de TM e licença de EWM |
D17:L1911 | | Coletor RF | Alerta | O fluxo básico 1FW prevê contagem por RF |
D17:L1912 | | Ressuprimento | Alerta | O fluxo 1FY é do EWM básico (Overview, p. 16) |
D17:L1913 | | Exceções e alertas | Não | O estudo do Reinaldo descreve códigos de exceção na operação (p. 6) |
D17:L1914 | | Rearranjo de estoque | Não | A documentação interna põe no básico (p. 4); o estudo do Reinaldo, no avançado (p. 2) |
D17:L1915 | | Ondas, pátio, cross-docking e serviços de valor agregado | Ondas, pátio, cross-docking e VAS com alerta | A p. 5 do L0 e a comparação de 2023 (p. 36) põem no avançado |
D17:L1916 | **Consequência para o business case:** se a leitura do L0 valer no contrato, carga, qualidade, exceções e indicadores pediriam licença adicional. A alternativa EWM deixaria de ter licença zero. A confirmação depende da SAP, por três caminhos:
D17:L1917 | - Feature Scope Description do release 2023 e Nota SAP 3376453.
D17:L1918 | - Contrato do S/4HANA Cloud Private Edition da MRV.
D17:L1919 | - Relatórios `/SCWM/RP_COMPLIANCE_CHECK` e `/SCWM/RP_LICENCE_ANALYSIS`, da KBA 3699217. Eles apontam se um depósito usa função fora do básico.
D17:L1920 | Em dois pontos os arquivos lidos concordam: a desconsolidação está no avançado (comparação de 2023, p. 36; documentação interna, p. 4) e o EWM descentralizado sempre exige licença, mesmo com uso só do básico.
D17:L1921 | ## Fluxos padrão que servem de caso de teste
D17:L1922 | Os itens abaixo resumem os fluxogramas e roteiros de teste do SAP Best Practices. Cada um pode virar cenário de aceite do SIGA.
D17:L1923 | | Código | Fluxo SAP | Sequência padrão | O que o SIGA deve demonstrar |
D17:L1924 | | --- | --- | --- | --- |
D17:L1925 | | FLX-01 | 1FS, entrada básica | Pedido, entrega de entrada, entrada de mercadoria, tarefas de armazenagem por área, verificação da entrega, fatura do fornecedor | A entrega é encerrada só depois da armazenagem, e a fatura vem em seguida |
D17:L1926 | | FLX-02 | 1FS, zona de esclarecimento | Produto desviado para a zona, reembalado, com novas tarefas até a posição final | Existe área e tarefa para o item que não pode ir direto à posição |
D17:L1927 | | FLX-03 | 1V5, entrada com lote | Lote criado ou atribuído ao criar a entrega, antes da entrada de mercadoria | Nenhuma entrada sem lote definido |
D17:L1928 | | FLX-04 | 1V9, entrada com qualidade | Na entrada, a regra gera o lote de inspeção; o volume vai ao centro de inspeção; resultado; decisão de uso. Aceito vai à posição final, rejeitado vai à área bloqueada | A decisão move o estoque e muda o status, até fatura ou sucata |
D17:L1929 | | FLX-05 | 1G2, saída básica | Entrega, criação de tarefas, separação, montagem e fechamento do volume, área de preparação, carga, saída de mercadoria | A saída é contabilizada depois da carga |
D17:L1930 | | FLX-06 | 1V7, saída com lote | Critério de seleção do lote no pedido; simulação opcional da determinação antes da separação | O critério de lote chega na demanda e pode ser simulado |
D17:L1931 | | FLX-07 | 1FW, inventário | Documento, contagem por RF ou papel, tolerância. Violada: recontagem automática. Respeitada: lançamento e análise das diferenças | A recontagem nasce do sistema, e o lançamento da diferença é etapa própria |
D17:L1932 | | FLX-08 | 1FY, ressuprimento | Início automático ou manual, tarefas por área, com pontos de transferência entre corredores e mezanino | A mudança de equipamento no trajeto divide a tarefa |
D17:L1933 | | FLX-09 | 1FU, carga inicial | Carga do estoque, atualização do saldo, conferência dos documentos de material | Se o CD abrir com estoque, há carga com conferência no SAP |
D17:L1934 | | FLX-10 | 7GP, veículo na entrada | Chegada, check-in, liberação para o armazém, porta, descarga, entrada de mercadoria, armazenagem, saída da porta, check-out | Definir quais status ficam no AWARE e quais no SIGA |
D17:L1935 | | FLX-11 | 7GQ, veículo na saída | Ordem de frete, separação, pronto para expedir, chegada e check-in, porta, itens carregados, carga concluída, saída de mercadoria, saída da porta, check-out | “Itens carregados” e “carga concluída” são estados distintos |
D17:L1936 | Os fluxos separam papéis: comprador, especialista de recebimento, assistente de armazém, operador, técnico de qualidade e engenheiro de qualidade. No 1V9, quem registra o resultado não é quem toma a decisão de uso.
D17:L1937 | Os fluxos 1VB (integração com produção) e 7VD (kanban) só interessam se o CD abastecer a Fábrica de Kits.
D17:L1938 | ## Dimensionamento e desempenho
D17:L1939 | A SAP dimensiona o EWM por hora de pico, não por média diária. As páginas são do material Sizing of SAP EWM.
D17:L1940 | | Código | Requisito derivado | Página |
D17:L1941 | | --- | --- | --- |
D17:L1942 | | DIM-01 | Informar a média em uma janela de cerca de 10 horas e o pico em 1 hora, com mais de um pico se houver | 77 |
D17:L1943 | | DIM-02 | Para a saída, levantar: tarefas de separação, percentual por RF, volumes criados na embalagem, itens por volume, tarefas de preparação e de carga, entregas e itens por entrega | 30 |
D17:L1944 | | DIM-03 | O operador não pode esperar o sistema: garantir baixa latência e impedir que outras cargas do servidor afetem a separação | 58 |
D17:L1945 | | DIM-04 | Definir retenção curta para o histórico de tarefas, com arquivamento, conciliada com a exigência fiscal e de auditoria | 60 |
D17:L1946 | | DIM-05 | Coletar volume e tempo de resposta já no desenho, junto com os requisitos funcionais, e testar volume antes do go-live | 71 |
D17:L1947 | | DIM-06 | Testar cedo a impressão de documentos de expedição, problema recorrente em projetos de EWM | 73 |
D17:L1948 | | DIM-07 | Exigir filtros mínimos nas consultas do monitor e limitar a atualização automática de listas grandes | 73 |
D17:L1949 | | DIM-08 | Analisar a saída de mercadoria de cargas grandes, com processamento paralelo ou assíncrono, e medir o tempo de ponta a ponta com impressão e integração | 73 |
D17:L1950 | DIM-01 e DIM-02 são o roteiro da coleta de volume com Boanerges Gomes e José Ronaldo.
D17:L1951 | ## Regras de configuração a reproduzir
D17:L1952 | As páginas são da Documentação SAP EWM.
D17:L1953 | | Código | Regra no EWM | Página |
D17:L1954 | | --- | --- | --- |
D17:L1955 | | CFG-01 | Implantar em ordem: integração, depósito, mapeamento com o ERP, estrutura, dados mestres, tipos de processo, estratégias, ordens, processos internos, impressão e coletor, carga e testes. Cada etapa depende da anterior | 16 |
D17:L1956 | | CFG-02 | Criar um depósito novo copiando um modelo com todos os parâmetros, em vez de configurar do zero | 17 |
D17:L1957 | | CFG-03 | Escolher o tipo de processo do mais específico para o mais genérico, por tipo de documento, item, prioridade e produto, até a primeira combinação válida | 19 |
D17:L1958 | | CFG-04 | Definir a regra de retirada como ordenação de campos do estoque (até 30, crescente ou decrescente), o que cobre FIFO, FEFO, LIFO e quantidade parcial primeiro | 20 |
D17:L1959 | | CFG-05 | Tratar grupo de disponibilidade como ligação entre o tipo de estoque do armazém e o status no ERP, atualizado a cada movimento | 18 |
D17:L1960 | ## Régua de aderência do SIGA
D17:L1961 | O estudo do Reinaldo propõe oito práticas para comparar qualquer WMS com o EWM básico (p. 11 e 12). A coluna de códigos liga cada pergunta ao catálogo. As respostas dependem do time do SIGA.
D17:L1962 | | Prática | Pergunta para o SIGA | Códigos | Resposta |
D17:L1963 | | --- | --- | --- | --- |
D17:L1964 | | Estoque por posição | O saldo tem endereço, lote, validade, status e dono, e concilia com o S/4HANA? | EST-39, INT-101 a INT-107 | PENDENTE – time do SIGA |
D17:L1965 | | Movimento como tarefa | Há movimento sem tarefa ou confirmação depois do fato? | RF-01 a RF-07 | PENDENTE – time do SIGA |
D17:L1966 | | Regras configuráveis | As regras são parâmetro ou código? Quem altera? | PUT-01 a PUT-11, CFG-04 | PENDENTE – time do SIGA |
D17:L1967 | | Agrupamento em ordens | O sistema monta o trabalho ou entrega tarefas soltas? | OUT-19 a OUT-26 | PENDENTE – time do SIGA |
D17:L1968 | | Filas e recursos | O coletor entrega a próxima tarefa por prioridade e equipamento? | REC-03 a REC-11 | PENDENTE – time do SIGA |
D17:L1969 | | Leitura e exceção | Falta, avaria e posição bloqueada são registradas no ato, com ação automática? | RF-24 a RF-29, EXC-01 a EXC-06 | PENDENTE – time do SIGA |
D17:L1970 | | Volume rastreável | Palete e volume têm identidade única da entrada à expedição? | HU-01 a HU-12 | PENDENTE – time do SIGA |
D17:L1971 | | Inventário | A contagem aproveita a visita à posição e separa o ajuste físico da aprovação financeira? | INV-14 a INV-29, FLX-07 | PENDENTE – time do SIGA |
D17:L1972 | O estudo registra ainda que, em um WMS próprio, cada remessa, entrada, saída e ajuste é uma interface a construir, monitorar e conciliar.
D17:L1973 | ## O que não foi aproveitado
D17:L1974 | - **Migração do EWM descentralizado:** trata de quem já opera EWM em outro sistema SAP. Não se aplica ao CD.
D17:L1975 | - **Transações e tabelas da SAP:** ficam na documentação interna; não são requisito para o SIGA.
D17:L1976 | - **Resultados de clientes citados no L0** (15%, 40% e 48%): são material comercial da SAP, sem base da MRV. Não devem entrar como benefício no business case.
D17:L1977 | Parte dos arquivos é marcada pela SAP como “INTERNAL – SAP and Customers Only”. O conteúdo aqui foi reescrito, mas convém verificar a restrição antes de enviar este anexo a fornecedores.
D17:L1978 | ## Arquivos lidos
D17:L1979 | Leitura parcial em cinco arquivos: nos roteiros de teste 7GP, 7GQ e 7VD, a visão geral e os passos, sem as telas; no SUP\_ELE\_7350 e no material de migração, as partes ligadas ao tema do CD.
D17:L1980 | | Grupo | Arquivos |
D17:L1981 | | --- | --- |
D17:L1982 | | Documentação interna | Documentacao\_EWM (23/12/2026, 32 páginas); Estudo: funcionamento do SAP EWM básico (Reinaldo Sima, 22/12/2026, 12 páginas) |
D17:L1983 | | Apresentações da SAP | SAP EWM L0 2026; Overview and Comparison of Warehouse Management Solutions (2023); SAP EWM for S/4HANA Cloud Private Edition (mar/2025); Sizing of SAP EWM; Migrating decentralized SAP EWM; SUP\_ELE\_7350 |
D17:L1984 | | Fluxogramas | 1FS, 1FU, 1FW, 1FY, 1G2, 1V5, 1V7, 1V9, 1VB, 7GP, 7GQ |
D17:L1985 | | Roteiros de teste | 7GP (S/4HANA 2023 FPS02), 7GQ e 7VD (S/4HANA 2025) |
