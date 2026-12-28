# Base de Evidências: SIGA no Centro de Distribuição GL28

> Fatos e declarações extraídos dos insumos, cada um com a linha de origem. É a única fonte que os módulos seguintes consultam: o material bruto em `00-insumos/` não é relido depois do Módulo 1.

**Insumos processados:** 32 documentos (D1 a D32), listados em `00-insumos/numerados/INDICE.md`.

**Peso das evidências:** D5, D16 a D19 e D21 a D31 são texto nativo. Os demais foram convertidos de PDF, DOCX, PPTX ou XLSX, e nenhuma conversão foi validada por uma pessoa. Enquanto isso não ocorrer, essas evidências sustentam Suposições, não Certezas. O tipo indica a natureza do conteúdo, não a sua validação.

**Autoria no BC-2026-063 (D18, D19):** o documento atribui as decisões de 23/12/2026 a um "usuário" sem nome e traz Vinícius Santos Galo Neto no cabeçalho. A autoria não foi tratada como sendo do facilitador.

**Estudos de arquitetura (D20 a D23):** declaram-se proposta de 24/12/2026, pendente de formalização. Citam a transcrição da reunião de 23/12 e outras análises que não foram recebidas.

**Documentação do SIGA (D25 a D30):** resulta de leitura do código e de documentos, sem teste, homologação nem acesso à produção. "Não encontrado" não prova ausência em outro ambiente. As análises citam a reunião de 23/12, cuja transcrição não foi recebida.

**Numeração:** esta base substitui a E001–E048 citada nas prévias, que não estava entre os arquivos recebidos. Os códigos não correspondem.

## Prazo, marcos e escopo de fase

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E001 | O facilitador informou "15 de abril" como a data em que o SIGA precisa operar. | Restrição | Vinicius, facilitador, 28/12/2026 | D16:L0005 |
| E002 | O SteerCo de 11/12/2026 validou o SIGA para a gestão de armazém do CD de São Paulo, com o go-live da Fase 1 em 15/04/2027 como referência de prazo. | Decisão | Contexto Inicial da Imersão, 15/12/2026 | D8:L0009-L0012 |
| E003 | O report do PMO registra a validação, no SteerCo, do go-live da Fase 1 (abr/27), do Lote Classificado e do SIGA para gestão de armazém. | Decisão | E-mails de report do PMO | D4:L0032 |
| E004 | A Fase 1 cobre compras internacionais via sistema e BPO Fiscal em operação. | Decisão | Contexto Inicial da Imersão, 15/12/2026 | D8:L0105-L0106 |
| E005 | O slide do SteerCo descreve, na Fase 1, "CD ativo, com inbound e outbound sistêmicos para compras internacionais". | Decisão | SteerCo dez/2026 | D14:L0091-L0093 |
| E006 | A primeira importação chega ao CD em jun/27, em teste assistido com material importado. | Dado | Contexto Inicial da Imersão, 15/12/2026 | D8:L0107-L0108 |
| E007 | A Fase 2 (ago/27, data indicativa) corresponde à operação do CD com compras nacionais e internacionais e à integração física CD + HUB + Fábrica de Kits. | Dado | Contexto Inicial da Imersão, 15/12/2026 | D8:L0111-L0113 |
| E008 | A aprovação da documentação administrativa do CD está prevista para mai/27, e o início dos trâmites (CNPJ, alvarás e licenças) para jan/27. | Dado | SteerCo dez/2026 | D14:L0113-L0119 |
| E009 | A equipe do CD tem contratação prevista para mar/27; hoje não existe, e falta confirmar quem representa a operação. | Dado | Contexto Inicial da Imersão, 15/12/2026 | D8:L0071-L0074 |
| E010 | O contexto da imersão prevê galpão e equipamentos contratados em jan/27. | Dado | Contexto Inicial da Imersão, 15/12/2026 | D8:L0098-L0099 |
| E011 | O slide de cronograma do SteerCo lista, entre as premissas, galpão e equipamentos contratados em mar/27. | Dado | SteerCo dez/2026 | D14:L0101-L0103 |
| E012 | O prazo do modelo operacional, dos layouts e fluxos de abastecimento e do escopo do MRP é 31/01/2027. | Restrição | Contexto Inicial da Imersão, 15/12/2026 | D8:L0100-L0103 |
| E013 | O PMO registrou como prioridade aprofundar o estudo de antecipar compras nacionais via sistema para o go-live da Fase 1. | Declaração | E-mails de report do PMO | D4:L0050 |

## Decisões de arquitetura e fronteiras entre sistemas

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E014 | O SAP S/4HANA é o sistema de registro; o SIGA é o WMS descentralizado, dono das posições físicas, das tarefas e da execução; o AWARE cuida do transporte e da entrega na obra. | Decisão | Contexto Inicial da Imersão, 15/12/2026 | D8:L0091-L0093 |
| E015 | As necessidades nascem no ECOPAM; o SAP gera STO quando há saldo no CD e pedido de compra quando não há. | Decisão | Contexto Inicial da Imersão, 15/12/2026 | D8:L0094-L0095 |
| E016 | Compras, requisições, LOF, MRP passivo e Contrato de Referência permanecem no SAP/ECOPAM, fora do SIGA. | Decisão | Contexto Inicial da Imersão, 15/12/2026 | D8:L0206-L0208 |
| E017 | A especificação de escopo define o CD como nó de custódia e movimentação, sem decidir compra, negociação, engenharia de kits ou dosagem. | Pedido | Especificação de escopo do CD | D5:L0003 |
| E018 | O SteerCo classifica o SIGA como sistema temporário de gestão de armazém, com plano de migração para o EWM ainda sem prazo. | Decisão | SteerCo dez/2026 | D14:L0092-L0096 |
| E019 | O resumo da decisão do SIGA trata o EWM como opção futura, a reavaliar se ocorrer um de quatro gatilhos. | Decisão | Resumo SIGA como WMS | D13:L0008, D13:L0043-L0048 |
| E020 | A Diretoria de TI informou que o plano de migração para o EWM só será discutido depois do go-live e que os times estão focados em entregar o primeiro MVP. | Decisão | E-mails de report do PMO | D4:L0009-L0011 |
| E021 | O SteerCo registra que Lote Classificado e SIGA são decisões da TI sem consenso com a área de negócio, com status de ponto crítico. | Dado | SteerCo dez/2026 | D14:L0178-L0184 |
| E022 | O SIGA foi escolhido por ser o caminho que viabiliza o go-live em abril de 2027. | Decisão | Contexto Inicial da Imersão, 15/12/2026 | D8:L0077-L0079 |

## Capacidade atual do SIGA

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E023 | O diagnóstico do arquiteto conclui que o SIGA atende parcialmente algumas operações físicas do CD e que as funções, feitas para formas e peças, precisam ser adaptadas para uso genérico. | Declaração | Contexto Inicial da Imersão, 15/12/2026 | D8:L0196-L0199 |
| E024 | Podem servir de base os módulos de localização, estoque/alocações, inventário, recebimento, separação/romaneios e o app mobile, estendidos para materiais SAP, lotes, HU/SSCC, tarefas e deliveries. | Declaração | Contexto Inicial da Imersão, 15/12/2026 | D8:L0200-L0203 |
| E025 | Precisam ser criados a integração SAP–SIGA, o domínio WMS de materiais/lotes/HU, a execução de tarefas de armazém e a reconciliação SAP x SIGA. | Declaração | Contexto Inicial da Imersão, 15/12/2026 | D8:L0205-L0206 |
| E026 | Não foi localizada documentação que comprove endpoints, autenticação, payloads ou capacidade de integração do SIGA; o contrato deve ser confirmado com o owner antes do build. | Restrição | BPD GL28 v1.5 | D3:L0405-L0406 |
| E027 | O SIGA não fala RFC; a integração depende de middleware com REST, SOAP, IDoc ou arquivo. | Restrição | Estudo de interfaces | D6:L0096-L0098 |
| E028 | O custo da integração SAP–SIGA (22 interfaces, middleware e testes) não foi estimado. | Dado | Resumo SIGA como WMS | D13:L0041 |

## Operação física do armazém

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E029 | A jornada física do pátio à doca e a definição de quem executa cada passo estão entre as perguntas a responder na imersão. | Pedido | Contexto Inicial da Imersão, 15/12/2026 | D8:L0122-L0123 |
| E030 | O modelo físico proposto tem 14.219 m², dos quais 6.314 m² do CD; 16 docas, 7 delas no CD; e cerca de 7.225 posições palete, cerca de 4.725 no CD. | Dado | SteerCo dez/2026 | D14:L0121-L0132 |
| E031 | O galpão ainda está em contratação e a área de picking fracionado, citada como inevitável, não consta da lista de áreas. | Declaração | Contexto Inicial da Imersão, 15/12/2026 | D8:L0165-L0172 |
| E032 | O SteerCo aponta baixa oferta de galpões de cerca de 14.000 m² em Campinas/Sumaré, o que pode atrasar a contratação ou exigir alterar a estratégia. | Declaração | SteerCo dez/2026 | D14:L0121-L0129 |
| E033 | A especificação prevê sete personas internas (portaria, conferente de recebimento, empilhadeira, separador, conferente de expedição, inventariante, supervisor) e atores externos por integração. | Pedido | Especificação de escopo do CD | D5:L0009-L0016 |
| E034 | A especificação pede conferência cega: o conferente conta sem ver a quantidade declarada na NF. | Pedido | Especificação de escopo do CD | D5:L0024 |
| E035 | A especificação pede que falta, sobra, avaria ou divergência de lote coloque o saldo em quarentena, com notificação ao gestor externo. | Pedido | Especificação de escopo do CD | D5:L0026 |
| E036 | A especificação pede operação offline em coletores, com fila de sincronização e reconciliação posterior. | Pedido | Especificação de escopo do CD | D5:L0044, D5:L0059 |
| E037 | A matriz de interfaces prevê coletores com operação online e trata a queda de Wi-Fi como erro típico. | Dado | Matriz de interfaces | D10:L0028 |
| E038 | A especificação separa três regimes de material: ativos retornáveis, lotes ou kits por destino e insumos consumíveis. | Pedido | Especificação de escopo do CD | D5:L0047-L0051 |
| E039 | A especificação pede múltiplos fatores de conversão de unidade para o mesmo SKU. | Pedido | Especificação de escopo do CD | D5:L0055 |
| E040 | Sem peso, dimensões e especificação de embalagem no cadastro, o put-away e o controle de capacidade não funcionam. | Declaração | Estudo Detalhado SIGA + IM SAP | D7:L0291 |
| E041 | Se o fornecedor não enviar SSCC, o CD gera a HU na entrada; etiqueta padronizada de fornecedor exige ASN e acordo GS1. | Declaração | Estudo Detalhado SIGA + IM SAP | D7:L0068 |
| E042 | A especificação pede agendamento de janela de doca, check-in de veículo e motorista e senha de atracação. | Pedido | Especificação de escopo do CD | D5:L0009, D5:L0021-L0022 |

## Lote, origem e fiscal

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E043 | O material tem código único, lote sem valoração com origem nacional ou importado e um lote por recebimento. | Decisão | Contexto Inicial da Imersão, 15/12/2026 | D8:L0088-L0089 |
| E044 | O sistema não aceita a entrada sem a origem do lote preenchida. | Decisão | Resumo Lote Classificado | D12:L0024 |
| E045 | Um item por origem: pedido atendido com lotes das duas origens é ajustado para que cada documento fiscal tenha um único perfil tributário. | Decisão | Resumo Lote Classificado | D12:L0026 |
| E046 | O estudo detalhado define que o SAP determina o lote e o SIGA separa só aquele lote, bloqueando leitura de lote diferente. | Decisão | Estudo Detalhado SIGA + IM SAP | D7:L0141 |
| E047 | A matriz de interfaces prevê que FEFO decide o lote quando a remessa vai sem lote. | Dado | Matriz de interfaces | D10:L0036 |
| E048 | A regra de baixa do lote está pendente entre FIFO e determinação por DI/FCI. | Dado | BPD GL28 v1.5 | D3:L0040 |
| E049 | A especificação exige FEFO para materiais com validade crítica e amarração de lote e tonalidade para revestimentos e pisos. | Pedido | Especificação de escopo do CD | D5:L0053 |
| E050 | A NF-e fica 100% no SAP e só é emitida após a saída de mercadoria confirmada. | Decisão | Resumo SIGA como WMS | D13:L0035 |

## Integração, consistência e contingência

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E051 | Foram mapeadas 22 interfaces entre SAP, SIGA e periféricos. | Dado | Matriz de interfaces | D10:L0007-L0028 |
| E052 | O estudo de interfaces adota a remessa (delivery) como documento de integração: o SAP cria, o SIGA executa e devolve a confirmação. | Decisão | Estudo de interfaces | D6:L0013 |
| E053 | O BPD prevê que os eventos que alteram saldo solicitem a contabilização pela API de documentos de material e que o SIGA só encerre o evento após confirmação positiva do SAP. | Decisão | BPD GL28 v1.5 | D3:L0412-L0413 |
| E054 | O momento de lançar a entrada (101) está em aberto: na conferência, mais rápido, ou após o put-away, mais rigoroso. | Dado | Estudo de interfaces | D6:L0029 |
| E055 | O caso em que o SIGA confirma a saída e o SAP rejeita, com a carga já expedida, exige procedimento definido antes do go-live. | Declaração | Estudo de interfaces | D6:L0051 |
| E056 | O saldo do SIGA por centro, depósito, material, lote e tipo de estoque deve coincidir com o do SAP; diferença bloqueia novos movimentos da chave afetada. | Decisão | BPD GL28 v1.5 | D3:L0444 |
| E057 | Volumetria, picos, frequência, SLA e responsáveis por erro e reconciliação constam como decisões pendentes do BPD. | Dado | BPD GL28 v1.5 | D3:L1048-L1050 |

## Demanda e MRP

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E058 | O SteerCo registra que o MRP do CD será standard do SAP, com plano de implantação em definição. | Dado | SteerCo dez/2026 | D14:L0209-L0214 |
| E059 | O BPD v1.5 registra que não haverá planejamento automático de necessidades. | Decisão | BPD GL28 v1.5 | D3:L0290 |
| E060 | As obras atualizam o ECO só na hora de comprar, e o fluxo de abastecimento entre CD e Fábrica de Kits não foi definido. | Declaração | E-mails de report do PMO | D4:L0234 |
| E061 | As requisições via PAM estavam em 35,4% no acumulado do ano, contra meta de 20%. | Dado | E-mails de report do PMO | D4:L0227 |
| E062 | A especificação indica o Obra 360 como sistema que puxa a demanda e confirma chegada ou rejeição. | Pedido | Especificação de escopo do CD | D5:L0016 |

## Processo atual das obras (levantamento de 29/12/2025)

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E063 | O material estocável é baixado automaticamente no SAP ao fim do mês, e por isso não há gestão de estoque no SAP nem disponibilidade em tempo real. | Declaração | Levantamento MRP/CD, 29/12/2025 | D9:L0021, D9:L0027 |
| E064 | O relatório de estoque do MRV Obras é independente do estoque do SAP. | Declaração | Levantamento MRP/CD, 29/12/2025 | D9:L0036 |
| E065 | Transferência entre obras é feita por chamado e ocorre só no financeiro. | Declaração | Levantamento MRP/CD, 29/12/2025 | D9:L0020 |
| E066 | Não há controle de lote ou validade, inventário, ajuste de estoque nem gestão de perdas. | Declaração | Levantamento MRP/CD, 29/12/2025 | D9:L0030-L0033 |
| E067 | Não há dados de peso, dimensões e embalagem dos materiais. | Declaração | Levantamento MRP/CD, 29/12/2025 | D9:L0035 |
| E068 | O planejado e o realizado divergem mais de 40% no horizonte de três meses. | Dado | Levantamento MRP/CD, 29/12/2025 | D9:L0013 |
| E069 | 73% dos itens comprados nas obras são diferentes dos orçados. | Dado | Levantamento MRP/CD, 29/12/2025 | D9:L0023 |
| E070 | Há relatório de pedidos em atraso, mas ele não cruza com o planejamento da obra e o estoque para prever ruptura. | Declaração | Levantamento MRP/CD, 29/12/2025 | D9:L0025 |
| E071 | A nota de entrada é lançada manualmente e a de saída é emitida por terceiro mediante chamado, sem baixa automática de estoque. | Declaração | Levantamento MRP/CD, 29/12/2025 | D9:L0043, D9:L0046-L0047 |
| E072 | A devolução não altera o estoque da obra nem libera saldo no pedido. | Declaração | Levantamento MRP/CD, 29/12/2025 | D9:L0028 |
| E073 | O CD precisa etiquetar na entrada, ler com coletor, organizar o estoque por endereço e controlar por lote para atender obras e SPEs. | Declaração | Resumo SIGA como WMS | D13:L0010 |

## Pessoas, governança e dados pessoais

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E074 | O sponsor da imersão não está confirmado: há dois nomes possíveis, o sponsor registrado do SIGA e o responsável pelo business case. | Dado | Contexto Inicial da Imersão, 15/12/2026 | D8:L0278-L0279 |
| E075 | Falta confirmar a responsável pelo produto SIGA e os nomes do time do SIGA. | Dado | Contexto Inicial da Imersão, 15/12/2026 | D8:L0280-L0281 |
| E076 | A disponibilidade de todos os grupos de participantes da imersão está pendente. | Dado | Contexto Inicial da Imersão, 15/12/2026 | D8:L0266-L0273 |
| E077 | O recurso de Gestão de Mudança não tem endereçamento, e a equipe pós go-live não foi quantificada. | Dado | SteerCo dez/2026 | D14:L0187-L0189 |
| E078 | A migração do HUB de Formas e da Fábrica de Kits pode causar perda de equipe experiente. | Declaração | SteerCo dez/2026 | D14:L0130-L0138 |
| E079 | A especificação prevê registrar placa, motorista e documento no check-in, assinatura na prova de entrega e a identidade de quem fez cada movimento. | Pedido | Especificação de escopo do CD | D5:L0022, D5:L0041, D5:L0061 |
| E080 | O BPD exige mascaramento de dados sensíveis e autorizações mínimas por serviço; a retenção de payloads e logs está pendente. | Restrição | BPD GL28 v1.5 | D3:L0452, D3:L1049 |

## Business case BC-2026-063 (23/12/2026)

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E081 | O usuário do BC informou que o SIGA precisa operar em 15/04/2027 "a princípio"; a confirmação com os responsáveis está pendente. | Declaração | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0027-L0028 |
| E082 | Entram no go-live a devolução de material da obra ao CD, o estorno depois da contabilização no SAP, a separação fracionada com reabastecimento interno e a criação de ondas. | Decisão | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0055-L0058 |
| E083 | As compras nacionais estão planejadas para depois das compras internacionais. | Decisão | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0059 |
| E084 | O SIGA deste projeto atende somente ao CD; a Fábrica de Kits e o Hub de Formas ficam fora do escopo. | Decisão | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0070 |
| E085 | O SIGA do CD e o do Hub de Formas não operam juntos, mas a relação entre eles ainda será ponto de decisão de arquitetura. | Declaração | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0071, D18:L0200 |
| E086 | A solução escolhida, SIGA ou EWM, é definitiva: não há fase híbrida ou temporária nem migração prevista no escopo. | Decisão | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0072, D18:L0153 |
| E087 | A diretriz da TI é que o SIGA seja definitivo; o BC ainda compara SIGA e EWM, com custos e benefícios pendentes e status "Em análise". | Dado | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0019, D18:L0076, D18:L0082-L0084 |
| E088 | O sponsor do business case é José Ronaldo, e o responsável é Boanerges Gomes. | Dado | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0015-L0016 |
| E089 | Não existe contingência se o SIGA não ficar pronto; o plano foi levado à imersão, com Boanerges Gomes. | Declaração | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0042, D18:L0202 |
| E090 | O que o negócio espera das ondas e se o SIGA as entrega no go-live está pendente e foi levado à imersão. | Dado | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0060, D18:L0197 |
| E091 | No EWM, ondas são função avançada, com licença adicional. | Declaração | BC-2026-063, Impactos do desenho, 23/12/2026 | D19:L0054, D17:L0003 |
| E092 | A matriz de 22 interfaces não tem interface dedicada para estorno após a contabilização nem para devolução da obra e precisa ser ampliada. | Dado | BC-2026-063, Impactos do desenho, 23/12/2026 | D19:L0037 |
| E093 | O volume do CD (recebimentos, entregas, linhas e usuários por dia e no pico) está pendente, a fornecer por Boanerges Gomes e José Ronaldo. | Dado | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0029, D18:L0194 |
| E094 | As estimativas do SIGA (time da produção) e das integrações (time SAP) estão previstas para o início de janeiro de 2027. | Dado | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0076, D18:L0183 |
| E095 | O sistema do frete, AWARE ou TM do SAP, está em aberto, sem decisor nem prazo, e define se IF-15 e IF-16 entram no escopo. | Dado | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0073, D18:L0196 |
| E096 | O usuário do BC informou que o atraso do SIGA inviabiliza o saving do projeto Guanxì; a parcela que depende do CD não foi calculada. | Declaração | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0118-L0119 |
| E097 | Quatro indicadores operacionais são candidatos, sem linha de base nem meta, e o resultado que provará a escolha será definido com o negócio. | Dado | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0046, D18:L0126-L0133 |
| E098 | O estudo da TI propõe oito práticas do EWM básico como régua para o SIGA; as respostas do time do SIGA estão pendentes. | Dado | Anexo do BC-2026-063 (requisitos do EWM) | D17:L1961-L1971 |
| E099 | No padrão SAP, o EWM recebe lote fixo ou só os critérios de seleção; o anexo sugere avaliar o envio do critério, para evitar retorno ao SAP quando a posição está inacessível. | Declaração | Anexo do BC-2026-063 (requisitos do EWM) | D17:L0056 |
| E100 | No padrão SAP, o armazém é a referência na conciliação e o ERP é ajustado; no desenho do CD, o SAP tem o saldo oficial e a diferença bloqueia o material. | Declaração | Anexo do BC-2026-063 (requisitos do EWM) | D17:L0057 |
| E101 | A origem no lote tem dois valores (NACIONAL e IMPORTADO), e a NF-e usa códigos de 0 a 8; falta validar com o Fiscal. | Dado | BC-2026-063, Impactos do desenho, 23/12/2026 | D19:L0036 |
| E102 | O anexo registra que o agendamento de doca está previsto no AWARE. | Declaração | Anexo do BC-2026-063 (requisitos do EWM) | D17:L0050 |
| E103 | O documento que chega ao SIGA na saída para SPE varia entre as fontes: STO intercompany ou pedido de compra e ordem de venda. | Dado | BC-2026-063, Impactos do desenho, 23/12/2026 | D19:L0041 |
| E104 | Há outras restrições de equipe, verba ou congelamento de mudanças no SAP, ainda não detalhadas. | Declaração | BC-2026-063, versão 0.10, 23/12/2026 | D18:L0174 |

## Cenários em decisão (facilitador, 28/12/2026)

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E105 | O facilitador informou que há divergência de visões sobre a solução do CD e pediu o mapa de prós, contras e expectativas de cada cenário. | Declaração | Vinicius, facilitador, 28/12/2026 | D16:L0008 |
| E106 | Cenário 1: SIGA + APASSOS como solução definitiva, sendo o único sistema usado no CD. | Declaração | Vinicius, facilitador, 28/12/2026 | D16:L0009 |
| E107 | Cenário 2: SIGA provisório, substituído depois pelo EWM, com APASSOS como solução definitiva para importação. | Declaração | Vinicius, facilitador, 28/12/2026 | D16:L0010 |
| E108 | Cenário 3: EWM + APASSOS como soluções definitivas. | Declaração | Vinicius, facilitador, 28/12/2026 | D16:L0011 |
| E109 | O cenário decidido definirá as premissas consideradas ao longo da imersão. | Declaração | Vinicius, facilitador, 28/12/2026 | D16:L0012 |
| E110 | O BPD atribui ao APASSOS os eventos e documentos de comércio exterior, integrados ao SAP. | Dado | BPD GL28 v1.5 | D3:L0092 |
| E111 | O BPD trata o APASSOS como sistema satélite integrado ao SAP; o modelo das interfaces (API, IDoc, middleware ou arquivo) está a confirmar. | Dado | BPD GL28 v1.5 | D3:L0036, D3:L0583-L0584 |
| E112 | O relatório do PMO identifica o APS Import como projeto da APASSOS. | Dado | E-mails de report do PMO | D4:L0550 |
| E113 | O facilitador definiu que o EWM não é escopo, revendo o pedido anterior de comparar três cenários. | Decisão | Vinicius, facilitador, 28/12/2026 | D16:L0013 |
| E114 | O facilitador esclareceu que a implementação do EWM não será discutida na imersão, mas que há referências do EWM para o que será construído dentro do SIGA. | Decisão | Vinicius, facilitador, 28/12/2026 | D16:L0014 |
| E115 | O anexo do BC propõe o EWM básico como linha de corte para o SIGA na primeira importação e traz um catálogo de 716 itens codificados. | Declaração | Anexo do BC-2026-063 (requisitos do EWM) | D17:L0003-L0006 |

## Estudos de arquitetura (24/12/2026)

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E116 | O facilitador informou que os estudos de arquitetura observam o SIGA e criam uma nova solução para o CD, que leva à operação do SIGA, do APASSOS e do SAP standard; ele os associa ao "cenário 2". | Declaração | Vinicius, facilitador, 28/12/2026 | D16:L0015 |
| E117 | O desenho se declara proposta arquitetural baseada no direcionamento de 23/12, pendente de formalização e blueprint. | Dado | Arquitetura: desenho da solução, 24/12/2026 | D21:L0003 |
| E118 | O desenho propõe um WMS do CD independente, com frontend, app, API, banco e releases próprios, usando o SIGA só como referência de implementação ("opção 3"). | Pedido | Arquitetura: desenho da solução, 24/12/2026 | D21:L0010-L0011 |
| E119 | Na proposta, o CD não chama o SIGA, não acessa o banco dele e não sincroniza estoques com ele. | Pedido | Arquitetura: desenho da solução, 24/12/2026 | D21:L0012, D20:L0013 |
| E120 | O desenho aponta como custo da independência a sustentação própria e a possível duplicação inicial de código, sem dispensar análise, testes e estimativa do CD. | Declaração | Arquitetura: desenho da solução, 24/12/2026 | D21:L0016 |
| E121 | O desenho trata o EWM como benchmark funcional e fonte de cenários de teste, não como tecnologia a reproduzir. | Declaração | Arquitetura: desenho da solução, 24/12/2026 | D21:L0019 |
| E122 | O desenho pede ratificar se a solução é definitiva, porque o direcionamento não está integralmente confirmado na transcrição da reunião. | Dado | Arquitetura: desenho da solução, 24/12/2026 | D21:L0019-L0020, D21:L0135 |
| E123 | O diagrama C4 representa "SAP S/4HANA + APS Import" como um único sistema externo. | Dado | Arquitetura: C4 de containers | D20:L0010 |
| E124 | A reunião de 23/12 apontou erro como preocupação central: dados de importação incorretos ou faltantes e quantidade de carga incorreta por causa da parte fiscal. | Declaração | Arquitetura: desenho da solução, 24/12/2026 | D21:L0023, D23:L0009-L0010 |
| E125 | Os impactos relatados dos erros são atrasos, custos de armazenagem, multas e perdas de produto; os valores ainda precisam ser levantados. | Declaração | Arquitetura: princípio de redução de erros, 24/12/2026 | D23:L0007 |
| E126 | A meta proposta é que nenhum erro crítico (fiscal, quantidade, lote ou origem) passe sem ser detectado ou contido. | Pedido | Arquitetura: princípio de redução de erros, 24/12/2026 | D23:L0013 |
| E127 | Está em aberto se o operador usa só o sistema do CD ou divide a jornada com o SAP. | Dado | Arquitetura: desenho da solução, 24/12/2026 | D21:L0086, D21:L0137 |
| E128 | Faltam definir dados obrigatórios da importação, tolerâncias, pontos de dupla conferência, critério de interrupção do piloto e dono de cada regra fiscal. | Dado | Arquitetura: desenho da solução, 24/12/2026 | D21:L0145 |
| E129 | A proposta exige que o veículo só saia com liberação fiscal autorizada ou contingência válida, mesmo já carregado. | Pedido | Arquitetura: fluxos operacionais, 24/12/2026 | D22:L0077 |
| E130 | A proposta trata a diferença de saldo como ocorrência com responsável, sem ajuste automático de nenhum dos sistemas. | Pedido | Arquitetura: fluxos operacionais, 24/12/2026 | D22:L0089 |
| E131 | Os fluxos separam devolução física e estorno contábil e confirmam que a matriz de 22 interfaces não cobre os dois ciclos. | Dado | Arquitetura: fluxos operacionais, 24/12/2026 | D22:L0106, D21:L0101 |
| E132 | Os quatro itens de go-live do BC (devolução, estorno, fracionada e ondas) ainda pedem ratificação e detalhamento, segundo o desenho. | Dado | Arquitetura: desenho da solução, 24/12/2026 | D21:L0073-L0074, D21:L0138 |
| E133 | A data de prontidão do WMS precisa de aprovação própria, separada do go-live do APS Import em 15/04/2027. | Declaração | Arquitetura: desenho da solução, 24/12/2026 | D21:L0127, D22:L0135-L0140 |
| E134 | O facilitador definiu a premissa da imersão: sistema novo para o CD, inspirado no SIGA, a adaptar e construir com base nele. | Declaração | Vinicius, facilitador, 28/12/2026 | D16:L0016 |
| E135 | O facilitador aceitou chamar esse sistema de "WMS do CD", em lugar de "cenário 2". | Declaração | Vinicius, facilitador, 28/12/2026 | D16:L0016-L0017 |
| E136 | O facilitador mandou registrar a premissa do WMS do CD e o pedido, ao time técnico, de uma ordem de grandeza de esforço e prazo no dia 30/12, porque ainda não há estimativa para o sistema novo. | Declaração | Vinicius, facilitador, 28/12/2026 | D16:L0018 |

## Compras e estoque de reposição

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E137 | O facilitador pediu discutir na imersão se o CD realizará o processo de compras e se armazenará quantidade acima do planejado, para reposição de peças ou como estoque de lotes de reposição. | Declaração | Vinicius, facilitador, 28/12/2026 | D16:L0019 |
| E138 | Os fluxos propostos registram que o CD ser entidade compradora ou fornecedor interno não significa que o operador do WMS execute a compra; a divisão de responsabilidades entre Suprimentos, administradores do CD e SAP/APS está por definir. | Dado | Arquitetura: fluxos operacionais, 24/12/2026 | D22:L0020 |
| E139 | No fluxo proposto, a reposição do CD é comprada por Suprimentos, no processo SAP. | Pedido | Arquitetura: fluxos operacionais, 24/12/2026 | D22:L0013 |
| E140 | O planejamento de reposição e compras fica em SAP, ECOPAM e Suprimentos, e falta conciliar o MRP passivo com a previsão de demanda (PIR). | Dado | Arquitetura: desenho da solução, 24/12/2026 | D21:L0036 |
| E141 | O levantamento de 2025 registra que não há estoque mínimo ou máximo cadastrado em sistema. | Declaração | Levantamento MRP/CD, 29/12/2025 | D9:L0017 |

## Documentação do SIGA (28/12/2026)

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E142 | A análise do SIGA leu o código dos três repositórios e a documentação; não testou o sistema nem acessou a produção. | Restrição | AS IS do SIGA, 28/12/2026 | D26:L0005, D25:L0004 |
| E143 | Nenhuma funcionalidade de negócio do SIGA foi considerada pronta para o CD sem adaptação, e nenhuma interface SAP da matriz está implementada nele. | Dado | Análise de requisitos do CD x SIGA, 28/12/2026 | D25:L0009 |
| E144 | Nove capacidades existem no SIGA e pedem adaptação: localização, saldo e movimentação, reserva e separação, recebimento, expedição e paletes, inventário, validação de planilha, acesso por estoque, e etiqueta com leitura móvel. | Dado | Análise de requisitos do CD x SIGA, 28/12/2026 | D25:L0025-L0043 |
| E145 | Oito capacidades precisam ser criadas: integração SAP, domínio de material/lote/HU, tarefas de armazém, controles de risco, consistência entre sistemas, devolução e estorno, app de coletor e painéis operacionais. | Dado | Análise de requisitos do CD x SIGA, 28/12/2026 | D25:L0045-L0053 |
| E146 | O SIGA organiza o espaço em Hub, fileira e posição; não há modelo comprovado de zonas, docas, área de preparação ou capacidade por endereço. | Dado | Análise de requisitos do CD x SIGA, 28/12/2026 | D25:L0025-L0027 |
| E147 | O saldo do SIGA é de peças por local, com quantidade em ponto flutuante; não foi comprovado controle por lote, origem fiscal, HU ou conversão de unidade. | Dado | AS IS do SIGA, 28/12/2026 | D26:L0046 |
| E148 | O SigaMe depende de conexão: não foi encontrada fila de sincronização offline, e a implementação dela consta como débito técnico de prioridade alta. | Dado | AS IS do SIGA, 28/12/2026 | D26:L0087, D27:L0487 |
| E149 | No SigaMe, parte das operações de saída e montagem do Hub tem retorno simulado ou não chama a API. | Dado | AS IS do SIGA, 28/12/2026 | D26:L0088 |
| E150 | A leitura por câmera do SigaMe está configurada para QR; não foi encontrada leitura de Code 128/GS1 nem impressão de HU/SSCC. | Dado | AS IS do SIGA, 28/12/2026 | D26:L0085, D25:L0042-L0043 |
| E151 | Não foram identificados no SIGA ondas, filas, tarefas por entrega ou lote, sugestão de endereço nem tarefa de ressuprimento. | Dado | AS IS do SIGA, 28/12/2026 | D26:L0049, D25:L0101 |
| E152 | O inventário do SIGA permite até três contagens e consolida localmente; não foram comprovados aprovação segregada nem ajuste no SAP. | Dado | AS IS do SIGA, 28/12/2026 | D26:L0037, D26:L0052 |
| E153 | O recebimento do SIGA registra divergências; não foram comprovados contagem cega nem foto de avaria. | Dado | Análise de requisitos do CD x SIGA, 28/12/2026 | D25:L0098 |
| E154 | O palete do SIGA agrupa peças em um romaneio; não comprova volume com identidade própria, etiqueta e conteúdo rastreável. | Dado | Análise de requisitos do CD x SIGA, 28/12/2026 | D25:L0100 |
| E155 | Não há evidência de agenda de doca ou controle de pátio no SIGA. | Dado | Análise de requisitos do CD x SIGA, 28/12/2026 | D25:L0097 |
| E156 | A documentação do SIGA não traz alertas, metas de serviço, procedimentos de operação, backup nem recuperação de desastre. | Dado | Documentação geral do SIGA, 28/12/2026 | D27:L0448 |
| E157 | A classificação das capacidades do SIGA não é estimativa de esforço, e a análise desaconselha transformar os modelos de formas em cadastro genérico. | Declaração | Análise de requisitos do CD x SIGA, 28/12/2026 | D25:L0147 |
| E158 | A análise recomenda manter compras, LOF, MRP, importação e regras fiscais em SAP/ECOPAM/APS, sem duplicar no WMS do CD. | Pedido | Análise de requisitos do CD x SIGA, 28/12/2026 | D25:L0167-L0173 |
| E159 | Respostas de negócio de 11/12/2026 dizem que o CD escolhe as obras atendidas e os materiais, e que seus administradores cruzam necessidade, estoque e trânsito para gerir o abastecimento. | Declaração | Análise de requisitos do CD x SIGA, 28/12/2026 | D25:L0061-L0062, D25:L0066 |
| E160 | O MRP foi descrito como passivo, sem gerar ordem de compra automática; outro material propõe planejamento com previsão, e as fontes precisam ser harmonizadas. | Dado | Análise de requisitos do CD x SIGA, 28/12/2026 | D25:L0064 |
| E161 | A regra de compra e reposição e o cálculo de disponibilidade constam como perguntas a fechar antes de implementar. | Dado | Análise do fluxo e da imersão, 24/12/2026 | D24:L0051 |
| E162 | A análise alerta que a PO de formas não deve ser presumida PO do CD e pergunta quem aprova produto, escopo, arquitetura e operação. | Declaração | Análise do fluxo e da imersão, 24/12/2026 | D24:L0049 |
| E163 | Na reunião de 23/12, permaneceu o conflito entre o operador usar só o sistema do CD e dividir a jornada com o SAP. | Dado | Análise do fluxo e da imersão, 24/12/2026 | D24:L0013 |
| E164 | A análise trata abril como marco do APS Import e da primeira compra, e o prazo do WMS em 15/04 como a confirmar. | Declaração | Análise do fluxo e da imersão, 24/12/2026 | D24:L0018 |
| E165 | Na reunião de 23/12, UX confirmou que a especificação de telas do CD nasceu de inferências; deve ser usada como hipótese, não como requisito aprovado. | Dado | Análise do fluxo e da imersão, 24/12/2026 | D24:L0012 |
| E166 | O AS IS descreve o APASSOS como software SAP de compras, pagamentos, workflow e adiantamentos, sem integração identificada com o SIGA. | Dado | AS IS do SIGA, 28/12/2026 | D26:L0113 |
| E167 | As 22 interfaces da matriz não correspondem a 22 APIs: uma é interna ao SAP, outra repete conteúdo e duas são de periféricos. | Dado | Análise de requisitos do CD x SIGA, 28/12/2026 | D25:L0184 |

## Lacunas do SIGA frente ao EWM (28/12/2026)

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E168 | O facilitador indicou a análise de lacunas como o AS IS do SIGA e pediu usá-la para preencher lacunas e dúvidas de todo o material. | Declaração | Vinicius, facilitador, 28/12/2026 | D16:L0021 |
| E169 | A análise compara 24 famílias de funções do EWM com o SIGA: 1 existe no recorte atual, 16 são parciais e 7 não foram comprovadas. | Dado | Lacunas SIGA x EWM, 28/12/2026 | D30:L0029-L0054 |
| E170 | As sete famílias não comprovadas no SIGA são: lote e validade; tarefas e ordens; ressuprimento; ondas, filas e recursos; integração com ERP; cross-docking e otimização de endereço; mão de obra e automação. | Dado | Lacunas SIGA x EWM, 28/12/2026 | D30:L0032, D30:L0036, D30:L0038, D30:L0040, D30:L0046, D30:L0051, D30:L0054 |
| E171 | O acesso por usuário e estoque, com histórico de movimentação, é a única família que existe no recorte atual do SIGA, sem equivalência comprovada com o EWM. | Dado | Lacunas SIGA x EWM, 28/12/2026 | D30:L0048-L0049 |
| E172 | Nomes parecidos não indicam função equivalente: romaneio não é remessa do SAP, palete não comprova HU e reserva não é ordem de armazém. | Declaração | Lacunas SIGA x EWM, 28/12/2026 | D30:L0018 |
| E173 | A devolução e a reversão existem no SIGA só como fluxos locais de formas; faltam retorno por documento original, inspeção e reversão após a contabilização. | Dado | Lacunas SIGA x EWM, 28/12/2026 | D30:L0050 |
| E174 | A base estrutural (modelo logístico, estoque rastreável, HU, tarefas, estratégias, entrada e saída integradas, inventário e exceções) é interdependente e vem antes das otimizações. | Declaração | Lacunas SIGA x EWM, 28/12/2026 | D30:L0058-L0059 |
| E175 | Ondas, otimização de endereço, cross-docking, pátio, kits, mão de obra e automação devem ser escolhidos por processo e volume, segundo a análise. | Declaração | Lacunas SIGA x EWM, 28/12/2026 | D30:L0062 |
| E176 | A análise não dá base para percentual de aderência, prazo ou custo, e não constitui backlog aprovado. | Restrição | Lacunas SIGA x EWM, 28/12/2026 | D30:L0025, D30:L0009 |
| E177 | A edição e a versão do EWM usadas na comparação não foram fixadas, e é preciso fixá-las antes de falar em equivalência. | Restrição | Lacunas SIGA x EWM, 28/12/2026 | D30:L0005, D30:L0063 |
| E178 | APASSOS, MRP, compras, comércio exterior e emissão de NF-e não são funções de armazém a copiar do EWM. | Declaração | Lacunas SIGA x EWM, 28/12/2026 | D30:L0068 |
| E179 | A operação offline não foi comprovada como recurso padrão do EWM e pode ser um requisito próprio do CD. | Dado | Lacunas SIGA x EWM, 28/12/2026 | D30:L0069 |
| E180 | O SIGA registra informações de transporte em romaneios, mas não gere pátio, docas, chegada e partida de veículos. | Dado | Lacunas SIGA x EWM, 28/12/2026 | D30:L0052 |

## Compra nacional e importada (28/12/2026)

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E181 | Por comentário do responsável pelo CD, de 28/12, a linha de base do WMS inclui a trilha de compra nacional desde o início. | Declaração | Comparação de cenários do WMS, 28/12/2026 | D31:L0027 |
| E182 | O mesmo comentário inclui a definição do lote da compra antes da etiqueta e um inventário com contagem cega, alçadas, causa, plano de ação e desdobramento no SAP. | Declaração | Comparação de cenários do WMS, 28/12/2026 | D31:L0027 |
| E183 | O comparativo se declara análise para decisão executiva, com recomendação preliminar, e a linha de base ainda depende de detalhamento e aceite dos donos de processo. | Restrição | Comparação de cenários do WMS, 28/12/2026 | D31:L0003, D31:L0028 |
| E184 | O facilitador mandou registrar como dúvida se a compra nacional entra desde o início ou se os importados vêm primeiro. | Declaração | Vinicius, facilitador, 28/12/2026 | D16:L0022 |
| E185 | O comparativo descreve o APASSOS como solução dentro do SAP para o pedido de compras, e alerta que APS Import/Comex não deve ser confundido com ele. | Declaração | Comparação de cenários do WMS, 28/12/2026 | D31:L0018, D31:L0022 |

## Pontos em aberto dos diagramas (28/12/2026)

| ID | Evidência | Tipo | Fonte | Ref |
| :--- | :--- | :--- | :--- | :--- |
| E186 | O facilitador mandou registrar como dúvidas os pontos em aberto dos diagramas: critério do lote, ordem entre nota fiscal e baixa no estoque, compra nacional, e devolução, estorno e reabastecimento, desenhados como propostas. | Declaração | Vinicius, facilitador, 28/12/2026 | D16:L0023 |
| E187 | O estudo de interfaces prevê a saída de mercadoria antes: ela libera o faturamento, que gera a NF-e. | Dado | Estudo de interfaces | D6:L0037 |
| E188 | Os fluxos propostos deixam em aberto a ordem entre saída de mercadoria, faturamento e NF-e, que depende do cenário SAP/Fiscal. | Dado | Arquitetura: fluxos operacionais, 24/12/2026 | D22:L0077 |
| E189 | A jornada do armazém atribui a Reinaldo, em conversa de 28/12, a posição de que a emissão da nota no despacho dispara a baixa nos dois sistemas. | Declaração | Jornada do armazém (extrato), 28/12/2026 | D32:L0005-L0006 |
| E190 | A mesma jornada propõe lançar a entrada no estoque no OK do recebimento, antes de guardar o material. | Declaração | Jornada do armazém (extrato), 28/12/2026 | D32:L0005, D32:L0007 |

Tipos: **Dado** (número ou registro com fonte documental), **Declaração** (afirmação sem dado de suporte), **Relato** (experiência de quem a viveu; nenhum nesta base), **Restrição**, **Decisão** (definição registrada como tomada) e **Pedido** (funcionalidade solicitada).
