# BC-2026-063 · SIGA para o CD

15 de dez. de 2026 @Vinícius Santos Galo Neto

O BC-2026-063 avalia as adaptações do SIGA para operar como WMS do Centro de Distribuição (CD) de São Paulo do Projeto Guanxì e busca comprovar o valor dessa decisão. Investimento, ganhos financeiros e indicadores consolidados estão PENDENTES nesta versão 0.10.

Legenda de classificação: INFORMADO · CALCULADO · ESTIMADO PELO USUÁRIO · PENDENTE. Moeda: R$. Horizonte padrão: 3 anos. Taxa de desconto padrão: 18% a.a.

Fontes: F1 – Imersão SIGA no CD – Visão de contexto inicial (15/12/2026); F2 – BPD GL28 – Centro de Distribuição, versão 1.5; F3 – Estudo CD EWM / SIGA (IM SAP); F4 – Diagnóstico do arquiteto André Marques (dez/2026); F5 – Report PMO e One Page do Projeto Guanxì (11/12 e 14/12/2026); e as respostas do usuário (15/12, 16/12 e 23/12/2026). As fontes F6 a F16 estão na aba Impactos do desenho.

## 4.1 Identificação

| Campo | Registro | Classificação |
| --- | --- | --- |
| ID | BC-2026-063 | INFORMADO – sequencial ao BC-2026-062, último ID da base |
| Nome da demanda/projeto | SIGA para o CD | INFORMADO – usuário |
| Posição na base | Business case próprio e parte do BC-2026-038 Guanxì (Global Sourcing), ligado ao Ecossistema de Produção, fora do JIP. O custo do SIGA no CD fica neste BC e não deve ser contado de novo no BC-2026-038 (usuário, 23/12/2026). Não é atualização do BC-2026-040 SIGA / SIGA-ME, e seus valores não entram no BC-2026-040 | INFORMADO – usuário |
| Área demandante | Diretoria de Suprimentos e Logística | INFORMADO – usuário, 16/12/2026 |
| Sponsor | José Ronaldo | INFORMADO – usuário |
| Responsável pelo business case | Boanerges Gomes | INFORMADO – usuário |
| Data de criação | 15/12/2026 | INFORMADO |
| Versão e data da última atualização | 0.10 – 23/12/2026 | INFORMADO |
| Status | Em análise | INFORMADO – usuário, 23/12/2026 |
| Fase PLC | 1. Descoberta (Product Discovery) | INFORMADO – usuário, 23/12/2026 |

## 4.2 Contexto e problema

### Situação atual

INFORMADO (F5): no SteerCo de 11/12/2026 foi "Validado o direcionamento estratégico do projeto e a data de go-live da Fase 1 (abr/27). Validada a utilização de Lote Classificado para segregar a origem do material e do SIGA para Gestão de Armazém". Report PMO de 07/12/2026: "Definida utilização do SIGA (utilizado no Hub de Formas) para gestão do CD de SP, para possibiltar o go-live em abril/27. Necessário definir plano de migração para o EWM (SAP) nas fases posteriores do projeto."

INFORMADO (F4): "O SIGA atual atende parcialmente algumas operações físicas do Centro de Distribuição, como localização por posições, estoque de peças, recebimento e conferência, separação, romaneios e inventário. Como essas funções foram desenvolvidas para formas e peças, servem como base, mas precisaremos adaptá-las para funcionar de forma genérica."

INFORMADO (usuário, 23/12/2026): “O SIGA precisa operar em 15/04/2027, a princípio. Podemos confirmar com os responsáveis. Há expectativas de armazenar outros materiais que não são de importação também, compras nacionais.”

PENDENTE – confirmação da data de 15/04/2027 com os responsáveis. O SteerCo de dezembro de 2026 (F10) prevê a 1ª carga em jun/27 e a operação do CD com compras nacionais em ago/27 (indicativa).

PENDENTE – volume do CD (recebimentos, entregas, linhas e usuários por dia e na hora de pico), a fornecer por Boanerges Gomes e José Ronaldo, indicados pelo usuário em 23/12/2026.

### Problema ou oportunidade

INFORMADO (F2, seção 14.3): "O SIGA será o WMS descentralizado do CD GL28. Ele será o sistema de execução logística e o proprietário das posições físicas: estrutura de armazém, endereços, posições, ocupação, tarefas, filas, recursos, separação, reabastecimento interno, staging, carregamento e inventário físico por posição."

INFORMADO (F4): os módulos atuais "precisarão ser estendidos para operar materiais SAP, lotes, HU/SSCC, tarefas de armazém e integração com deliveries e movimentos do SAP".

INFORMADO (usuário, 15/12/2026): "Queremos avaliar as adaptações do SIGA para o CD e comprovar o valor".

### Evidências do problema

| Evidência | Fonte | Classificação |
| --- | --- | --- |
| Avanço da frente Sistemas de TI (Sistema ComEx): previsto 51%, realizado 20%, "Atrasado" | F5, One Page de 11/12/2026 | INFORMADO |
| Avanço da frente Centro de Distribuição: previsto 54%, realizado 28%, "Atrasado" | F5, One Page de 11/12/2026 | INFORMADO |
| "Não foi localizada documentação pública oficial verificável do SIGA específico deste projeto que comprove endpoints, autenticação, payloads ou capacidades de integração" | F2, seção 14.3 | INFORMADO |

### Consequência de não fazer nada

INFORMADO (usuário, 23/12/2026): “Não temos essa contingência.” Se nada for feito, o CD entra em operação sem sistema de gestão de armazém e sem contingência definida. O efeito em valor e em operação está PENDENTE.

## 4.3 Objetivos

### Objetivo de negócio

INFORMADO (usuário, 23/12/2026): “O objetivo de negócio é ter a solução de tecnologia para gestão do warehouse ( centro de distribuição) a tempo para o projeto de global souring”. A data que define “a tempo” depende da pendência 16.

PENDENTE – resultado que mostrará, depois do go-live, que a escolha foi certa. Usuário, 23/12/2026: “Vamos identificar isso junto com o negócio”.

INFORMADO (usuário, 15/12/2026): "Queremos avaliar as adaptações do SIGA para o CD e comprovar o valor". INFORMADO (F5): uso do SIGA "para possibiltar o go-live em abril/27".

### Objetivos estratégicos da empresa

INFORMADO (usuário, 23/12/2026): “Os mesmos objetivos do Projeto de Global Sourcing” ([BC-2026-038](https://claude.ai/artifact/2rFbCY6TFgSLo4vUdzBMZs)).

Objetivo de negócio registrado no BC-2026-038: “Transformar o Global Sourcing em uma capacidade corporativa recorrente, conectando demanda, compra internacional, importação, estoque e abastecimento das obras, com redução estrutural de custos e governança ponta a ponta.” Pilares registrados no BC-2026-038: viabilidade econômica; segurança técnica e regulatória; previsibilidade operacional; compliance e governança; resiliência de suprimentos; capacidade organizacional.

PENDENTE – objetivos estratégicos da MRV&CO. O campo também está pendente no BC-2026-038; quando for preenchido lá, vale para este BC.

## 4.4 Escopo

### Incluído no escopo

INFORMADO (usuário, 23/12/2026), itens que entram no go-live:

- Devolução de material da obra ao CD
- Estorno depois da contabilização no SAP
- Separação fracionada, com reabastecimento interno
- Criação de ondas

INFORMADO (usuário, 23/12/2026), fase posterior: “as compras nacionais estão planejadas para depois das compras internacionais”. O SteerCo de dezembro de 2026 (F10) indica ago/27.

PENDENTE – o que o negócio espera das ondas e se o SIGA as entrega no go-live. Ponto levado à imersão do SIGA no CD.

INFORMADO (F4):

| Situação | Itens |
| --- | --- |
| Adaptar como base e estender | Localização, estoque/alocações, inventário, recebimento, separação/romaneios, app mobile |
| Criar | Integração SAP–SIGA; domínio WMS de materiais, lotes e HU; execução de tarefas de armazém; reconciliação SAP × SIGA |

INFORMADO (F2, seções 14.3 e 14.7): GAP-INT-03 (integração SAP ↔ SIGA com lote, origem e características por item/subitem), GAP-INT-04 (integração SAP/SIGA ↔ AWARE), GAP-LOT-02 (identificação operacional, etiqueta e consulta no SIGA), GAP-LOT-03 (saída, picking e PGI com lote), GAP-LOT-04 (transferência, estorno e movimentação interna com saldo SAP × SIGA conciliado).

### Fora do escopo

INFORMADO (F4): "A Organização de Compras de Referência, a LOF, o MRP passivo, as R.C. e o Contrato de Referência devem permanecer no processo SAP/ECOPAM, evitando duplicar a gestão de compras no SIGA." "As Reservas atuais não substituem as Requisições de Compra do PAM nem o MRP."

INFORMADO (usuário): valores do BC-2026-040 SIGA / SIGA-ME (Hub de Formas) não entram neste BC.

INFORMADO (usuário, 23/12/2026): o SIGA deste BC “Atende somente ao centro de distribuição”. A Fábrica de Kits e o Hub de Formas ficam fora.

INFORMADO (usuário, 23/12/2026): “o SIGA do CD e o do Hub de Formas não operam juntos, mas isso será ponto de decisão de arquitetura”.

INFORMADO (usuário, 23/12/2026): não haverá solução híbrida temporária; a migração posterior do SIGA para o EWM fica fora do escopo.

PENDENTE – sistema do frete: AWARE (F2) ou TM do SAP (F3, F8). Define se as interfaces IF-15 e IF-16 entram no escopo.

PENDENTE – demais exclusões.

## 4.5 Alternativas consideradas

INFORMADO (usuário, 23/12/2026): “A diretriz do Reinaldo é que o SIGA seja definitivo. Só temos duas alternativas, o SIGA como solução definitiva ou o EWM ( SAP Puro ) como solução definitiva, não podemos fazer uma solução hibrida temporária.” A linha de base “Não fazer nada” é mantida por regra da base. Custos e benefícios ainda não estão registrados. O usuário informou, em 23/12/2026, que ainda não há estimativa do EWM (projeto e licença); os valores anteriores foram desconsiderados. O time da produção estima as alterações no SIGA e o time SAP estima as integrações com o SAP, ambos com entrega no início de janeiro de 2027. Roberta de Oliveira pode dar a ordem de grandeza do EWM (projeto e licença), para comparar preço.

| Alternativa | Descrição | Custo estimado | Benefícios esperados | Motivo de escolha ou descarte |
| --- | --- | --- | --- | --- |
| Não fazer nada (linha de base) | CD sem sistema de gestão de armazém | PENDENTE | PENDENTE | PENDENTE |
| SAP EWM embedded (standard) como solução definitiva | Customizing descrito em F3: warehouse number, storage types, bins, packaging specification, HU/SSCC, RF Framework, estratégias FEFO/FIFO | PENDENTE | PENDENTE | PENDENTE. O registro de F5 (07/12/2026), que mantinha o EWM para "fases posteriores do projeto", foi superado pela diretriz informada em 23/12/2026 |
| SIGA adaptado como WMS descentralizado e definitivo | Adaptar e estender módulos do SIGA do Hub de Formas e criar integração, domínio WMS, tarefas e reconciliação (F4) | PENDENTE | PENDENTE | F5: escolhido "para possibiltar o go-live em abril/27"; validado no SteerCo de 11/12/2026. INFORMADO (usuário, 23/12/2026, sobre F6): complexidade, prazo, risco e preço (“Por preço também, será muito mais barato.”). A diferença de preço ainda não tem valor: PENDENTE |

INFORMADO (F5, 30/11/2026): "Em avaliação pelo time de TI a adoção do EWM do SAP (standard) ou sistema SIGA (utilizado no Hub de Formas) para gestão de armazém."

## 4.6 Solução recomendada

- Descrição da solução: SIGA como WMS descentralizado do CD GL28, com o SAP S/4HANA como sistema de registro (pedidos, STO, entregas, lote, estoque MM e documentos de material) e o AWARE no transporte (F2, seção 14.3). INFORMADO.
- Justificativa da recomendação: viabilizar o go-live em abril/27 (F5). INFORMADO. Também por complexidade, prazo, risco e preço (usuário, 23/12/2026). INFORMADO. Comprovação econômica frente ao EWM: PENDENTE – estimativas do SIGA, das integrações e do EWM no mesmo escopo.

## 4.7 Investimento

Nenhuma fonte traz valores; o investimento está PENDENTE.

INFORMADO (usuário, 23/12/2026): o custo do SIGA no CD “Entra neste, e este é parte do Gloubal Sourcing”. O BC-2026-038 cita “WMS/TMS e integrações” entre os custos a consolidar; a parte do SIGA não deve ser somada nos dois.

INFORMADO (usuário, 23/12/2026): o investimento terá componentes de CAPEX e de OPEX; entra todo o hardware necessário; a sustentação é do Ecossistema de Produção e é custo novo.

INFORMADO (usuário, 23/12/2026): “Este projeto não estava no orçamento do Ecossistema de Produção, provavelmente estava no Ecossistema de Operações, com a Roberta.” Em seguida: “Temos orçamento para o projeto, não sei precisar a parte do orçamento destinada ao centro de distribuição.” PENDENTE – parcela do orçamento destinada ao CD; o usuário verifica com Roberta.

A lista abaixo foi ampliada, com autorização do usuário, para cobrir a implantação completa. Os itens novos e o tipo indicado como “proposta” precisam de validação; a classificação contábil final é da Contabilidade.

| Item | Tipo | Período | Valor | Classificação |
| --- | --- | --- | --- | --- |
| Adaptação dos módulos do SIGA (localização, estoque/alocações, inventário, recebimento, separação/romaneios, app mobile) | PENDENTE | PENDENTE | PENDENTE | PENDENTE |
| Criação da integração SAP–SIGA, domínio WMS, tarefas de armazém e reconciliação | PENDENTE | PENDENTE | PENDENTE | PENDENTE |
| Hardware: coletores RF (F3: "coletor industrial Android, como Zebra ou Honeywell"), impressoras de etiqueta, leitores, estações de trabalho, rede sem fio do galpão e equipamentos de reserva | PENDENTE | PENDENTE | PENDENTE | PENDENTE |
| Recursos internos (time do SIGA, Sistemas de TI do CD, arquitetura) | PENDENTE | PENDENTE | PENDENTE | PENDENTE |
| Imersão, desenho de solução, arquitetura e UX/UI | CAPEX (proposta) | PENDENTE | PENDENTE | PENDENTE |
| Gestão do projeto e gestão de mudança | PENDENTE | PENDENTE | PENDENTE | PENDENTE |
| Middleware, ambientes de desenvolvimento, homologação e produção, segurança e perfis de acesso | PENDENTE | PENDENTE | PENDENTE | PENDENTE |
| Dados mestres: peso, dimensão e embalagem por material, cadastro e etiquetagem das posições, carga inicial | PENDENTE | PENDENTE | PENDENTE | PENDENTE |
| Testes integrados, de volume, de coletor e impressão, e homologação com usuários | CAPEX (proposta) | PENDENTE | PENDENTE | PENDENTE |
| Treinamento da equipe do CD e procedimentos operacionais, inclusive o de contingência | OPEX (proposta) | PENDENTE | PENDENTE | PENDENTE |
| Virada, go-live e operação assistida | PENDENTE | PENDENTE | PENDENTE | PENDENTE |
| Contingência do projeto | PENDENTE | PENDENTE | PENDENTE | PENDENTE |
| Licenças: acesso digital da SAP, gestão dos dispositivos móveis e softwares de terceiros | OPEX (proposta) | PENDENTE | PENDENTE | PENDENTE |
| Sustentação e evolução pelo Ecossistema de Produção (custo novo) | OPEX (proposta) | Após o go-live, até o fim dos 3 anos | PENDENTE | PENDENTE |
| Infraestrutura recorrente, conectividade, manutenção do hardware e insumos de etiqueta | OPEX (proposta) | Após o go-live, até o fim dos 3 anos | PENDENTE | PENDENTE |
| Custo total no horizonte de 3 anos | – | 3 anos | PENDENTE | PENDENTE |

INFORMADO (F2, seção 14.7.4): "Prioridades e estimativas serão definidas pela governança do projeto".

## 4.8 Retornos esperados

### 4.8.1 Financeiros

Nenhuma fonte quantifica o ganho financeiro da decisão pelo SIGA. ROI, VPL (18% a.a., 3 anos), TIR e payback simples e descontado ficam PENDENTES.

INFORMADO (usuário, 23/12/2026), sobre o efeito de um atraso do SIGA: “atrasando aqui, inviabilizamos o saving do BC-2026-038”. O saving registrado lá é de 71,3 MR$ em 2027 e 91,9 MR$ em 2028. Esses valores são referência do que está em risco e não são somados neste BC.

PENDENTE – parcela do saving que depende do CD. O BC-2026-038 registra R$ 6 milhões de saving já realizados em 2026, antes de o CD operar.

PENDENTE – ganhos financeiros a considerar (custo evitado frente ao EWM e ganhos na operação do CD), a levantar com o negócio.

| Tipo | Descrição | Valor por período | Premissa de cálculo | Fonte | Classificação |
| --- | --- | --- | --- | --- | --- |
| Custo evitado | Diferença de custo entre adaptar o SIGA e implantar o SAP EWM no go-live da Fase 1 | PENDENTE | PENDENTE | – | PENDENTE |
| Outro | Proteção do saving do BC-2026-038, ao viabilizar o go-live em abr/27 (referência, sem somar neste BC) | PENDENTE | PENDENTE | F5; usuário, 23/12/2026; BC-2026-038 | PENDENTE |

### 4.8.2 Operacionais

PENDENTE – os quatro indicadores abaixo são candidatos. A lista final e a linha de base serão validadas com o negócio (usuário, 23/12/2026).

| Indicador | Linha de base atual | Meta | Prazo | Forma de medição | Fonte do dado | Responsável |
| --- | --- | --- | --- | --- | --- | --- |
| Divergência de saldo SAP × SIGA por centro, depósito, material, lote e tipo de estoque | PENDENTE | PENDENTE (F2: "o saldo total do SIGA ... deve coincidir com o saldo do SAP") | PENDENTE | PENDENTE | PENDENTE | PENDENTE |
| Expedição com lote diferente do determinado pelo SAP | PENDENTE | PENDENTE (F3: "Um lote diferente do da tarefa é recusado na hora, antes de chegar à obra") | PENDENTE | PENDENTE | PENDENTE | PENDENTE |
| Movimentos no CD feitos por leitura, sem digitação | PENDENTE | PENDENTE (F3: "Depois dela, todo movimento no CD é feito por leitura, não por digitação") | PENDENTE | PENDENTE | PENDENTE | PENDENTE |
| NF-e sem diferença de quantidade ou lote | PENDENTE | PENDENTE (F3, critério de aceite: "NF-e emitida sem diferença de quantidade ou lote") | PENDENTE | PENDENTE | PENDENTE | PENDENTE |

### 4.8.3 Estratégicos e qualitativos

| Benefício | Objetivo estratégico vinculado | Como será evidenciado | Responsável | Fonte |
| --- | --- | --- | --- | --- |
| Viabilizar o go-live da Fase 1 do Guanxì em abril/27 | PENDENTE | PENDENTE | PENDENTE | F5 |
| Reaproveitar módulos do SIGA já usados no Hub de Formas como base | PENDENTE | PENDENTE | PENDENTE | F4 |
| Rastreabilidade lote → posição → entrega, com o SAP como dono do lote e da quantidade | PENDENTE | PENDENTE | PENDENTE | F2, F3 |

## 4.9 Cronograma de captura de benefícios

INFORMADO (F5), marcos do Guanxì que balizam o uso do SIGA no CD. O ritmo de captura de cada benefício está PENDENTE.

| Data | Marco |
| --- | --- |
| 31/01/2027 | Layouts e fluxos de abastecimento HUB, CD e Kits; modelo operacional; cronograma e faseamento da operação do CD |
| mar/27 | Equipe do CD contratada |
| 15/04/2027 | Go-live da Fase 1 |
| jun/27 | 1ª importação no CD: teste assistido com material importado |
| ago/27 (indicativa) | Go-live da Fase 2: operação do CD, compras nacionais e internacionais, integração física CD + HUB + FKit |

## 4.10 Premissas

- O SAP decide o lote e o SIGA obedece; o SIGA não troca o lote por conta própria (F3). INFORMADO.
- Movimentações entre posições no mesmo depósito MM ficam no SIGA e não geram documento de material; alteração de quantidade, lote, tipo de estoque, centro ou depósito MM exige contabilização no SAP (F2, 14.3). INFORMADO.
- O SIGA não emite documento fiscal; NF-e de entrada e saída ficam no SAP (F3). INFORMADO.
- Compras, LOF, MRP passivo, R.C. e Contrato de Referência permanecem no SAP / ECOPAM (F4). INFORMADO.
- A solução escolhida, SIGA ou SAP EWM, é definitiva; não há fase temporária nem migração prevista (usuário, 23/12/2026, diretriz de Reinaldo). INFORMADO. Supera F5 e F10, que previam migração para o EWM.
- Horizonte de 3 anos e taxa de 18% a.a. (regra da base). INFORMADO.

## 4.11 Riscos

Os responsáveis foram confirmados pelo usuário em 23/12/2026. A probabilidade está PENDENTE em todos.

| Risco | Impacto sobre os retornos | Probabilidade | Plano de resposta | Responsável | Fonte |
| --- | --- | --- | --- | --- | --- |
| Contrato de interface do SIGA sem documentação: "devem ser confirmados formalmente com o fornecedor/owner do SIGA antes do build" | PENDENTE | PENDENTE | PENDENTE | Time SAP | F2, 14.3 |
| Falha do SIGA trava a saída: "Se o SIGA falhar, o GI não pode seguir sozinho: precisa de contingência" | PENDENTE | PENDENTE | PENDENTE – contingência a definir na imersão do SIGA no CD | Boanerges Gomes | F3 |
| Dados mestres de armazenagem incompletos: "É a principal causa de projeto EWM travar" | PENDENTE | PENDENTE | PENDENTE | Boanerges Gomes | F3 |
| Funções do SIGA "desenvolvidas para formas e peças" precisam funcionar de forma genérica | PENDENTE | PENDENTE | PENDENTE | Vinícius Santos Galo Neto | F4 |
| NÃO SE APLICA desde 23/12/2026 (SIGA definitivo) – Retrabalho na migração futura do SIGA para o SAP EWM | PENDENTE | PENDENTE | PENDENTE | PENDENTE | F5 |
| Atraso do SIGA em relação ao go-live do CD | Inviabiliza o saving do BC-2026-038 (usuário). Referência: 71,3 MR$ em 2027; parcela dependente do CD PENDENTE | PENDENTE | PENDENTE – contingência a definir na imersão do SIGA no CD | Vinícius Santos Galo Neto | Usuário, 23/12/2026; BC-2026-038 |

## 4.12 Dependências e restrições

| Dependência | Relação | Fonte |
| --- | --- | --- |
| BC-2026-038 Guanxì – Importação, Global Sourcing e CD | Este BC é parte do Guanxì, e o SIGA é o WMS do CD; o go-live da Fase 1 (15/04/2027) é o prazo de referência | F5; usuário |
| BC-2026-040 SIGA / SIGA-ME (Hub de Formas) | Produto de origem dos módulos reaproveitados; valores não se somam | F4; usuário |
| SAP S/4HANA (BPD GL28) | Sistema de registro; integração SAP ↔ SIGA (GAP-INT-03) e lote (GAP-LOT-02 a 04) | F2 |
| AWARE | Transporte e entrega na obra (GAP-INT-04) | F2 |
| ECOPAM | Origem das necessidades; compras e MRP fora do SIGA | F2; F4 |
| Layout do galpão e fluxos de abastecimento HUB, CD e Kits | Prazo 31/01/2027; galpão em contratação | F5 |

Restrições: go-live da Fase 1 em 15/04/2027 (F5). O usuário confirmou, em 23/12/2026, que há outras restrições (equipe, verba ou congelamento de mudanças no SAP), a avaliar com Roberta de Oliveira: PENDENTE.

## 4.13 Pendências

| # | Seção | O que falta | Quem pode fornecer |
| --- | --- | --- | --- |
| 1 | 4.1 | ATENDIDA em 16/12/2026 – Área demandante | José Ronaldo (sponsor) |
| 2 | 4.1 | ATENDIDA em 23/12/2026 – Status e Fase PLC | Boanerges |
| 3 | 4.2 | ATENDIDA em 23/12/2026 – Consequência de não fazer nada (falta o efeito em valor, tratado no item 6) | Boanerges |
| 4 | 4.3 | Objetivos estratégicos da MRV&CO: são os mesmos do BC-2026-038, onde o campo também está pendente | Usuário |
| 5 | 4.4 | Demais exclusões do escopo | Boanerges |
| 6 | 4.5 | Custo e benefício de cada alternativa (Não fazer nada, SAP EWM, SIGA adaptado) | SIGA: time da produção, início de janeiro de 2027. Integrações com o SAP: time SAP, início de janeiro de 2027. EWM (ordem de grandeza de projeto e licença): Roberta de Oliveira, prazo PENDENTE. Nomes nos dois times: PENDENTES |
| 7 | 4.6 | Justificativa econômica do SIGA frente ao EWM | Boanerges |
| 8 | 4.7 | Investimento por item e período, recursos internos e custo total em 3 anos | Time da produção (alterações no SIGA) e time SAP (integrações), início de janeiro de 2027 |
| 9 | 4.8.1 | Benefícios financeiros e indicadores (ROI, VPL, TIR, payback) | Após itens 6 a 8 |
| 10 | 4.8.2 | Linha de base, meta, prazo, medição, fonte e responsável dos quatro indicadores operacionais | Boanerges |
| 11 | 4.8.3 | Objetivo vinculado, evidência e responsável dos benefícios estratégicos | Boanerges |
| 12 | 4.9 | Ritmo de captura de cada benefício | Boanerges |
| 13 | 4.11 | Impacto, probabilidade e plano de resposta dos cinco riscos aplicáveis | Boanerges |
| 14 | 4.12 | Demais restrições: equipe, verba e congelamento de mudanças no SAP | Usuário, com Roberta de Oliveira |
| 15 | Fontes | Fontes padrão do fluxo (repositório GitHub, termos de e-mail, pasta do OneDrive, pastas locais) dispensadas nesta execução; valem F1 a F5 | Usuário, 15/12/2026 |
| 16 | 4.2 | Confirmar se o SIGA precisa operar em 15/04/2027 para as compras internacionais, e a data de início das compras nacionais (F10 indica ago/27) | Boanerges Gomes e José Ronaldo |
| 17 | 4.2 | Volume do CD: recebimentos, entregas, linhas e usuários por dia e na hora de pico | Boanerges Gomes e José Ronaldo |
| 18 | 4.3 | Resultado que mostrará, depois do go-live, que a escolha foi certa | Usuário, junto com o negócio |
| 19 | 4.4 | Ponto de decisão em aberto: frete no AWARE ou no TM do SAP. Falta quem decide e até quando | Usuário |
| 20 | 4.4 | O que o negócio espera das ondas e se o SIGA as entrega no go-live | Imersão do SIGA no CD |
| 21 | 4.7 | Parcela do orçamento do projeto destinada ao CD | Usuário, com Roberta de Oliveira |
| 22 | 4.7 | Confirmar se o imobilizado e o custo anual do CD, no BC-2026-038, já incluem hardware ou sistema do armazém, para não contar duas vezes | José Ronaldo |
| 23 | 4.4 | Decisão de arquitetura: relação entre o SIGA do CD e o do Hub de Formas | Arquitetura, na imersão do SIGA no CD |
| 24 | 4.8.1 | Parcela do saving do BC-2026-038 que depende do CD em operação | José Ronaldo |
| 25 | 4.11 | Plano de contingência se o SIGA não ficar pronto a tempo ou falhar em operação | Imersão do SIGA no CD; Boanerges Gomes |

A coluna "Quem pode fornecer" é indicação feita na abertura e precisa de confirmação.

## 4.14 Histórico de versões

| Data | Versão | O que mudou | Motivo |
| --- | --- | --- | --- |
| 15/12/2026 | 0.1 | Abertura do BC-2026-063 com a estrutura 4.1 a 4.14 a partir de F1 a F5; sponsor José Ronaldo e responsável Boanerges; posição ao lado do BC-2026-038, sem somar valores ao BC-2026-040 | Usuário: "Com este documento de imersão, abra um novo business case, ao lado do projeto de Global Sourcing, para esclarecermos os ganhos envolvidos com essa decisão."; "Queremos avaliar as adaptações do SIGA para o CD e comprovar o valor" |
| 23/12/2026 | 0.2 | Bloco 4.1 confirmado: área demandante Diretoria de Suprimentos e Logística, responsável Boanerges Gomes, status Em análise e fase PLC 1. Descoberta; pendências 1 e 2 atendidas (13 em aberto); aba Impactos do desenho (proposta) incluída a partir de F6 a F13; Anexo de requisitos do SAP EWM standard criado | Usuário, 16/12/2026: “Área demandante: Diretoria de Suprimentos e Logística”; 23/12/2026: “1. Sim 2. Sim”; “Este documento será um anexo ano business case.”; “tudo que possa impactar precisa ser considerado” |
| 23/12/2026 | 0.3 | Bloco 4.2 registrado, a confirmar: data do SIGA, compras nacionais, ausência de contingência e donos do volume. SIGA ou EWM como solução definitiva, sem fase temporária: ajustes em 4.4, 4.5, 4.10 e 4.11. Pendência 3 atendida; pendências 16 e 17 criadas (14 em aberto). Aba Impactos atualizada com F14 a F16; Anexo ampliado com os documentos SAP da MRV | Usuário, 23/12/2026: respostas 1 a 4 do bloco 4.2 e pedido de verificação da pasta Documentações SAP EWM |
| 23/12/2026 | 0.4 | Bloco 4.2 confirmado. Bloco 4.3 registrado: objetivo de negócio informado e objetivos vinculados aos do BC-2026-038. Pendência 18 criada (15 em aberto) | Respostas do usuário ao bloco 4.3 em 23/12/2026 |
| 23/12/2026 | 0.5 | Bloco 4.3 aceito. Bloco 4.4 registrado: cinco itens incluídos no go-live; Fábrica de Kits e Hub de Formas fora do escopo. Pendência 19 criada (16 em aberto). Aba Impactos atualizada | Respostas do usuário ao bloco 4.4 em 23/12/2026 |
| 23/12/2026 | 0.6 | 4.4 corrigido: compras nacionais em fase posterior às internacionais. 4.5 e 4.6: motivos da escolha registrados, estimativas do EWM desconsideradas e responsáveis pelas estimativas definidos. Pendência 20 (ondas) criada e levada à imersão (17 em aberto) | Respostas do usuário ao bloco 4.5 em 23/12/2026 |
| 23/12/2026 | 0.7 | Posição na base: este BC é parte do BC-2026-038, e o custo do SIGA no CD fica aqui. Prazo das estimativas do SIGA e das integrações: início de janeiro de 2027. Roberta de Oliveira indicada para a ordem de grandeza do EWM. Frete mantido como ponto de decisão (17 pendências em aberto) | Respostas do usuário aos blocos 4.5 a 4.7 em 23/12/2026 |
| 23/12/2026 | 0.8 | Bloco 4.7: lista de investimento ampliada para a implantação completa, sem valores; hardware incluído; sustentação pelo Ecossistema de Produção como custo novo. Pendências 21 a 23 criadas (20 em aberto) | Respostas do usuário ao bloco 4.7 em 23/12/2026 |
| 23/12/2026 | 0.9 | Orçamento: existe para o projeto, com a parcela do CD a verificar. Bloco 4.8: efeito do atraso sobre o saving do BC-2026-038 registrado, sem somar valores; ganhos e indicadores a validar com o negócio. Risco de atraso incluído em 4.11. Pendência 24 criada (21 em aberto) | Respostas do usuário ao bloco 4.8 em 23/12/2026 |
| 23/12/2026 | 0.10 | Bloco 4.8 confirmado. Blocos 4.11 e 4.12: responsáveis pelos riscos definidos, contingência levada à imersão e demais restrições a avaliar com Roberta de Oliveira. Pendência 25 criada (22 em aberto) | Respostas do usuário aos blocos 4.9 a 4.12 em 23/12/2026 |
