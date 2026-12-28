# Módulo 1 — Discovery: SIGA no Centro de Distribuição GL28

**Entrada:** `evidencias.md` (E001 a E190, de 32 documentos).

**Situação:** rascunho para aprovação, atualizado em 28/12/2026 com o BC-2026-063 (versão 0.10, de 23/12/2026), com as decisões do facilitador sobre o EWM (só referência) e sobre o WMS do CD (sistema novo, com base no SIGA), com os estudos de arquitetura de 24/12/2026, que ainda são proposta, e com a documentação do SIGA recebida no mesmo dia. Resultado: 6 certezas, 16 suposições em aberto, 32 dúvidas em aberto e nenhuma dor validada. Documento convertido e ainda não conferido por uma pessoa sustenta apenas Suposição. As decisões do BC sustentam Certeza porque estão em texto nativo e marcadas ali como informadas em 23/12/2026. O BC, porém, segue "Em análise" (E087) e não nomeia quem as informou.

**Códigos:** nenhum código mudou de significado. S1, S4, S8, S10, S18, C4, C5, D2, D18, D22 e D27 foram encerradas e continuam registradas em Itens encerrados. D14 segue aberta, restrita ao horizonte da solução. C6 ficou restrita ao EWM; a parte sobre o SIGA passou a D27 e, com a resposta, a C7. Nas demais linhas, só o nome do sistema foi atualizado. Itens novos: C2 a C4, C6 a C8, S16, S17, S19 a S21 e D17 a D36.

**Decisões do desenho de arquitetura:** o documento numera as próprias decisões de D-01 a D-11. Aqui elas aparecem como DA-01 a DA-11, para não se confundirem com as dúvidas D1 a D29.

**Nomes:** "WMS do CD" é o sistema novo do CD (E135). "SIGA" é o sistema existente, em uso no Hub de Formas, que serve de base. Os documentos anteriores a 24/12 chamam de SIGA o sistema do CD; nas linhas da matriz, a referência foi atualizada para WMS do CD.

## Download do Problema

### Cenário atual

O CD GL28 ainda não opera. O SIGA, em uso no Hub de Formas, foi escolhido nos documentos iniciais para a gestão do armazém, porque viabiliza o go-live em abril de 2027 (E002, E022). Em 28/12, a premissa passou a ser um sistema novo, o WMS do CD, adaptado e construído com base no SIGA (E134). A divisão de papéis proposta é: necessidades no ECOPAM, documentos e saldo contábil no SAP, execução física no sistema de armazém e transporte no AWARE (E014, E015).

O diagnóstico do arquiteto indica que o SIGA atende parcialmente. As funções nasceram para formas e peças e servem de base, mas a integração com o SAP, o domínio de lotes e HU, as tarefas de armazém e a reconciliação precisam ser criados (E023 a E025).

O problema central é de encaixe entre capacidade e prazo `[inferência]`: há uma data de trabalho (E001), um go-live que cresceu com quatro itens (E082) e nenhuma contingência (E089). Faltam o desenho da operação física (E029, E031), o contrato de integração com o SAP (E026) e a equipe que vai operar (E009).

O que se sabe do processo das obras vem de um levantamento de 29/12/2025. Ele descreve baixa automática do estoque no fim do mês e ausência de controle de lote, inventário e dados logísticos (E063, E066, E067). Falta confirmar se esse quadro ainda vale.

### Premissas

- A data de trabalho é 15 de abril (E001). O ano, 2027, vem dos documentos (E002). O BC trata a data como "a princípio", a confirmar com os responsáveis (E081).
- SAP decide documentos, lote e lançamento contábil; o WMS do CD decide posição, tarefa e execução (E014, E046).
- Compras, requisições e MRP ficam fora do WMS do CD (E016, E017).
- O sistema deste projeto atende só o CD; Fábrica de Kits e Hub de Formas ficam fora (E084).
- A implementação do EWM não é escopo, mas as funções dele são referência para o que será construído (E113, E114, E121).
- O CD terá um sistema novo, o WMS do CD, adaptado e construído com base no SIGA (E134). A arquitetura proposta prevê aplicação e banco próprios, sem conexão com o SIGA (E118, E119). Ela ainda precisa ser formalizada pelos responsáveis (D30).
- **Em aberto:** se a compra nacional entra desde o início (E181) ou só depois das internacionais, como dizem o BC e os documentos anteriores (E004, E007, E083). Ver D34.

### Limitações técnicas

- Nenhuma interface com o SAP está implementada no SIGA (E143); a integração do WMS do CD com o SAP precisa ser definida (D31).
- O SIGA não fala RFC e depende de middleware (E027). São 22 interfaces mapeadas, sem custo estimado (E051, E028), e a lista precisa crescer para cobrir estorno e devolução (E092). As 22 não equivalem a 22 APIs (E167).
- O app do SIGA só funciona com conexão e lê apenas QR (E148, E150). Parte das operações de saída do Hub no app é simulada (E149).
- O que se sabe do SIGA vem da leitura do código, sem teste em uso (E142).
- Volumetria, SLA e responsáveis por erro estão pendentes no BPD (E057).
- O armazém depende de peso, dimensão e embalagem no cadastro (E040), dados que o levantamento de 2025 aponta como inexistentes (E067).

### Dados pessoais e conformidade

| Pergunta | Resposta | Origem |
| :--- | :--- | :--- |
| O produto trata dados pessoais? Quais? | Sim, se a especificação for mantida: placa e motorista no check-in (o "documento" citado pode ser do motorista ou da carga, a esclarecer), assinatura na prova de entrega e identidade do operador em cada movimento | E079 |
| Há dados sensíveis ou de crianças e adolescentes? | Não identificado nos insumos. A foto de evidência pode captar pessoas `[inferência]` | E079 |
| Quem são os titulares? | Operadores do CD, motoristas e quem recebe a carga na obra `[inferência]` | E033, E079 |
| Há exigência regulatória, contratual ou de segurança? | Mascaramento de dados sensíveis e autorização mínima por serviço; prazo de retenção pendente. Aplicação da LGPD a confirmar com o jurídico `[inferência]` | E080 |
| Quem responde por privacidade? | Não informado (ver D16) | `[pendente de dados]` |

## Matriz CSD

### Certezas

| # | Certeza | Evidência | Origem |
| :--- | :--- | :--- | :--- |
| C1 | 15 de abril é a data de trabalho para o WMS do CD operar (a confirmação com os responsáveis é parte de D1) | E001, E081 | Vinicius, facilitador, 28/12/2026 |
| C2 | Entram no go-live: devolução da obra ao CD, estorno após a contabilização no SAP, separação fracionada com reabastecimento interno e criação de ondas | E082 | BC-2026-063, 23/12/2026 |
| C3 | O sistema deste projeto atende só o CD; Fábrica de Kits e Hub de Formas ficam fora | E084 | BC-2026-063, 23/12/2026 |
| C6 | A implementação do EWM não é escopo; as funções dele servem de referência para o que será construído | E113, E114, E121 | Vinicius, facilitador, 28/12/2026 |
| C7 | A premissa da imersão é um sistema novo, o WMS do CD, adaptado e construído com base no SIGA (a arquitetura ainda não foi formalizada; ver D30) | E134 a E136 | Vinicius, facilitador, 28/12/2026 |
| C8 | Pela leitura do código, o SIGA cobre parte da operação de armazém: de 24 famílias de funções do EWM, 1 existe, 16 são parciais e 7 não foram comprovadas. Não há interface com o SAP nem função pronta para o CD sem adaptação (uso em produção não verificado) | E142, E143, E168 a E171 | AS IS do SIGA, indicado pelo facilitador, 28/12/2026 |

### Suposições

**Com base documental: conferir a fonte basta para virar certeza**

| # | Suposição (afirmação falseável) | Como validar | Origem |
| :--- | :--- | :--- | :--- |
| S2 | O SAP registra documentos e saldo, o WMS do CD executa o físico e o AWARE transporta | Conferir o Contexto Inicial com o arquiteto | E014, E015 |
| S3 | Compras, requisições e MRP não terão função no WMS do CD | Conferir o Contexto Inicial com o arquiteto e Planejamento | E016, E017, E158 |
| S5 | A equipe do CD só existirá a partir de março de 2027 | Conferir com a frente de Estruturação do CD | E009 |
| S6 | O material terá código único, com origem nacional ou importada registrada no lote | Conferir o resumo do Lote Classificado (os códigos fiscais ficam em D23) | E043, E044, E101 |
| S7 | A NF-e fica inteira no SAP e só sai após a saída de mercadoria confirmada | Conferir com Fiscal e SD | E050 |

**A testar: dependem de demonstração, dado ou decisão**

| # | Suposição (afirmação falseável) | Como validar | Origem |
| :--- | :--- | :--- | :--- |
| S9 | Integração, lote/HU, tarefas e reconciliação podem ser criados e testados até 15 de abril | Comparar ao calendário as estimativas do time da produção e do time SAP, previstas para o início de janeiro | E001, E025, E026, E094, E145 |
| S11 | Nem todas as interfaces são necessárias em abril, mesmo com a inclusão de estorno e devolução | Classificar cada interface, inclusive as novas, por necessidade em abril, junho e agosto | E005 a E007, E051, E082, E092 |
| S12 | O operador consegue trabalhar com o lote fixado pelo SAP, sem trocar o palete por conta própria | Simular a separação com o lote pedido em posição inacessível; comparar com o envio só do critério | E046, E099 |
| S13 | Os materiais da primeira importação terão peso, dimensão, embalagem e unidade no cadastro antes do recebimento | Amostrar o cadastro dos itens da primeira carga | E039, E040, E067 |
| S14 | O pátio e o galpão terão cobertura de rede suficiente para operar online | Medir no galpão contratado, ou decidir pelo modo offline | E036, E037, E148, E179 |
| S15 | Quem opera hoje o Hub de Formas pode representar a operação do CD até março | Confirmar com o Hub e comparar as tarefas dos dois ambientes | E009, E078, `[inferência]` |
| S16 | O WMS do CD consegue entregar no go-live as ondas que o negócio espera | Definir a expectativa (D17) e demonstrar no WMS do CD o agrupamento de entregas | E082, E090, E091, E151, E170, E175 |
| S17 | Devolução, estorno e separação fracionada com reabastecimento cabem no prazo junto com o fluxo básico | Incluir os três nas estimativas de janeiro e comparar com e sem eles | E082, E092, E094, E145, E151, E170, E173 |
| S19 | O APASSOS cuida só da importação e não executa tarefa dentro do armazém | Confirmar com o owner do APASSOS e o arquiteto o que o APASSOS faz dentro do CD, se fizer algo | E110, E111, E166, E178, E185 |
| S20 | O WMS do CD, com frontend, app, API e banco próprios, fica pronto até 15 de abril | Pedir ao time técnico, na imersão de 30/12, uma ordem de grandeza de esforço e prazo para o sistema novo; depois, a estimativa detalhada. Confirmar se as estimativas previstas para janeiro ainda consideram só a adaptação do SIGA | E001, E094, E118, E120, E133, E136, E145, E164 |
| S21 | Os fluxos e o código do SIGA servem de base para o WMS do CD e reduzem o esforço de construção | Conferir com o time do SIGA, em uso, a tabela "O que o SIGA oferece como base" e estimar o esforço de cada linha, com e sem o SIGA como base | E023, E024, E118, E120, E134, E143 a E145, E157, E172, E176 |

### Dúvidas

| # | Dúvida (pergunta objetiva) | Quem pode responder | Origem |
| :--- | :--- | :--- | :--- |
| D1 | O que o WMS do CD precisa executar em 15 de abril, se a documentação do CD é aprovada em maio, a primeira carga chega em junho e a operação do CD começa em agosto? Os responsáveis confirmam a data, à luz da ordem de grandeza pedida para 30/12 (S20)? | Boanerges Gomes e José Ronaldo | E001, E005 a E008, E081, E133, E136, E164 |
| D3 | José Ronaldo, sponsor do business case, também decide pela imersão? Quem representa a operação antes da contratação da equipe? | José Ronaldo e PMO | E009, E074 a E076, E088 |
| D4 | Qual é o fluxo físico, do pátio à doca, e quem executa cada passo? | Estruturação do CD | E029, E033 |
| D5 | Onde fica a área de separação fracionada, já decidida para o go-live, e qual é o layout do galpão a ser contratado? | Estruturação do CD | E030, E031, E082 |
| D6 | O galpão será contratado em janeiro ou em março, e qual é a alternativa se o prazo falhar? | Estruturação do CD e PMO | E010, E011, E032 |
| D7 | O SAP fixa o lote ou envia só o critério para o WMS do CD escolher? Por qual regra: FIFO, FEFO ou DI/FCI? | MM, Fiscal e time do WMS do CD | E046 a E049, E099, E182, E186 |
| D8 | O documento de integração é a remessa ou o documento de material? Na saída para SPE, nasce de STO ou de ordem de venda? | Arquiteto e SAP MM/SD | E052, E053, E103 |
| D9 | A entrada (101) é lançada na conferência ou após o put-away? | SAP MM, Fiscal e operação | E054, E190 |
| D10 | O que o operador faz quando o SAP rejeita a saída e o caminhão já partiu? | Operação, Fiscal e SAP SD | E055, E129 |
| D11 | Quando os saldos divergem, qual vale: SAP ou WMS do CD? Quem trata a diferença, em que tela e prazo, já que ela bloqueia o material? | Operação e SAP MM | E056, E057, E100, E130, E182 |
| D12 | Como nasce a necessidade que o CD atende: MRP standard, MRP passivo ou aprovação manual? A origem é ECOPAM ou Obra 360? | Planejamento/MRP | E015, E016, E058, E059, E062, E159, E160 |
| D13 | O AWARE cobre o agendamento de doca, como indica o anexo? Quem controla o pátio? | Arquiteto e Estruturação do CD | E014, E042, E102, E155, E180 |
| D14 | O WMS do CD é a solução definitiva ou o EWM só está fora desta etapa? | Vinicius; depois, a confirmar com TI e negócio | E018 a E021, E086, E087, E113, E122 |
| D15 | Quais são os recebimentos, entregas, linhas e usuários por dia e na hora de pico? | Boanerges Gomes e José Ronaldo | E057, E093 |
| D16 | Quem responde por privacidade e por quanto tempo ficam guardados registros de motoristas, operadores e fotos? | Jurídico e Segurança da Informação | E079, E080 |
| D17 | O que o negócio espera das ondas: agrupar entregas por horário e rota, ou uma função equivalente à do EWM? | Boanerges Gomes e operação, na imersão | E082, E090, E091, E170, E175 |
| D19 | Qual documento do SAP inicia a devolução da obra e o estorno, e quais interfaces faltam na matriz? | SAP MM/SD e time do SIGA | E082, E092, E131, E173 |
| D20 | O frete fica no AWARE ou no TM do SAP, quem decide e até quando? | Arquiteto e PMO | E095 |
| D21 | O que o CD faz se o WMS do CD não ficar pronto a tempo ou parar em operação? | Boanerges Gomes, na imersão | E089, E096, E156 |
| D23 | Dois valores de origem (nacional e importado) bastam para os códigos de 0 a 8 da NF-e? | Fiscal | E101 |
| D24 | Quais são as restrições de equipe, verba e congelamento do SAP até abril? | Roberta de Oliveira | E104 |
| D25 | O APS Import, da APASSOS, é instalado dentro do S/4HANA da MRV ou é um sistema externo que se integra a ele? | APASSOS, antes da imersão | E110 a E112, E123, E166, E185 |
| D26 | Quais funções do EWM o WMS do CD deve reproduzir, e o EWM básico será a linha de corte? | Operação, arquiteto e time do WMS do CD, na imersão | E091, E114, E115, E169 a E177 |
| D28 | O operador usa só o sistema do CD ou divide a jornada com o SAP? Quais telas cabem a cada perfil? (DA-03) | Operação, SAP e UX, na imersão | E127, E033, E163 |
| D29 | Quais erros são inaceitáveis, qual é a tolerância de cada um e quem é o dono da regra fiscal? (DA-11) | Fiscal, Comex, Suprimentos e operação | E124 a E126, E128 |
| D30 | Quem formaliza a arquitetura do WMS do CD, até quando, e quem será o dono do produto e da sustentação? (DA-01 e DA-10) | Arquitetura e sponsor | E117, E120, E122, E162 |
| D31 | Quem é o dono do contrato de integração entre o WMS do CD e o SAP, e qual middleware está disponível? (DA-05) | Time SAP e arquiteto | E026, E027, E075, E118, E143 |
| D32 | O processo de compras será realizado pelo CD? Se sim, por qual equipe e em qual etapa: definir a necessidade, negociar, emitir o pedido ou acompanhar a entrega? | Suprimentos, Planejamento/MRP e Estruturação do CD, na imersão | E016, E017, E137 a E139, E158, E159 |
| D33 | O CD vai armazenar quantidade acima do planejado, para reposição de peças ou como estoque de lotes de reposição? Se sim, quem define a quantidade, para quais materiais e por quanto tempo? | Suprimentos, Planejamento/MRP, obras e Estruturação do CD, na imersão | E137, E140, E141, E161 |
| D34 | A compra nacional entra desde o início ou os importados vêm primeiro? | Responsável pelo CD, Suprimentos e sponsor, na imersão | E004, E007, E013, E083, E181, E183, E184, E186 |
| D35 | O que vem primeiro na saída: a nota fiscal ou a baixa no estoque do SAP? | Fiscal, SAP SD e arquiteto, na imersão | E050, E129, E186 a E189 |
| D36 | Devolução, estorno e reabastecimento entram na primeira entrega? Se sim, como cada um funciona? | Responsável pelo CD, operação e sponsor, na imersão | E082, E132, E186 |

### O que mudou com a premissa do WMS do CD

Leitura desta análise a partir de C7 `[inferência]`.

- **Reaproveitamento:** os módulos do SIGA passam de sistema a adaptar para base de construção (S21).
- **Prazo:** 15 de abril depende de uma estimativa do produto novo, ausente dos documentos recebidos (S20).
- **Integração:** o contrato a fechar é entre o WMS do CD e o SAP; não há conexão com o SIGA (D31).
- **Sustentação:** o CD passa a ter produto próprio, com dono e equipe a definir (D30).
- **Business case:** o BC-2026-063 foi escrito para o SIGA. É preciso verificar se escopo e estimativas dele continuam válidos (S20, D30).

### O que o SIGA oferece como base

Resposta à dúvida D22, encerrada, e apoio a S21. A fonte é leitura do código, sem teste (E142). O funcionamento em uso ainda precisa ser confirmado pelo time do SIGA. Não é estimativa de esforço (E157).

**Oito práticas usadas como régua.** A coluna "Situação" é leitura desta análise `[inferência]`.

| Prática | Situação no SIGA | O que foi encontrado | Evidência |
| :--- | :--- | :--- | :--- |
| Estoque por posição | Parcial | Há saldo por posição no Hub; faltam lote, origem fiscal, HU e conciliação com o SAP | E143, E146, E147 |
| Movimento como tarefa | Não encontrado | Não há tarefa ligada a entrega ou lote | E145, E151, E170 |
| Regras configuráveis | Não encontrado para armazém | A peça é alocada em posição, sem sugestão automática de endereço | E151 |
| Agrupamento em ordens | Não encontrado | Não há ondas; a separação parte de reservas | E144, E151 |
| Filas e recursos | Não encontrado | Não há fila de trabalho por prioridade ou equipamento | E151 |
| Leitura e exceção | Parcial | Lê QR e registra divergência; faltam GS1, contagem cega e foto de avaria comprovadas | E150, E153 |
| Volume rastreável | Parcial | Há palete no romaneio, sem identidade própria comprovada | E154 |
| Inventário | Parcial | Há até três contagens; faltam aprovação separada e ajuste no SAP | E152 |

**Base para construção (S21).** Nada foi considerado pronto para uso no CD (E143).

| Existe e precisa ser adaptado (E144) | Precisa ser criado (E145) |
| :--- | :--- |
| Localização | Integração com o SAP |
| Saldo e movimentação | Material, lote e unidade de volume (HU) |
| Reserva e separação | Tarefas de armazém, ondas e ressuprimento |
| Recebimento e conferência | Controles de risco: contagem cega, quarentena, doca, liberação fiscal |
| Expedição e paletes | Consistência e conciliação entre sistemas |
| Inventário | Devolução e estorno |
| Validação de planilha | App de coletor |
| Acesso por estoque | Painéis operacionais |
| Etiqueta e leitura móvel | |

**Devolução e reversão, dois recortes.** No SIGA de formas, há retorno e cancelamento locais, por isso a análise de lacunas marca "parcial" (E173). No ciclo do CD com o SAP, nada foi comprovado, por isso consta como item a criar (E145). As duas leituras são compatíveis.

Devolução, estorno, ondas e ressuprimento são itens do go-live (C2) e estão na coluna do que precisa ser criado. Isso aumenta o risco de S9, S17 e S20 `[inferência]`.

### Ponto de partida para escolher as funções (D26)

Agrupamento proposto por esta análise para a discussão `[inferência]`. Não é escopo aprovado, e a comparação com o EWM não fixa versão (E176, E177). As 24 famílias vêm da análise de lacunas (E169).

| Grupo | Famílias | Critério |
| :--- | :--- | :--- |
| Base estrutural | Estrutura do armazém; produto; estoque; lote; volume (HU); recebimento; armazenagem dirigida; tarefas; movimentação interna; separação; embalagem, carga e saída; inventário; coletor e etiquetas; monitor e exceções; integração com o SAP | Uma depende da outra e vem antes das otimizações (E174) |
| Exigidas pelo go-live | Ressuprimento; ondas, filas e recursos; devolução e reversão | O BC as inclui no go-live (C2, E082) |
| A decidir por processo e volume | Qualidade e quarentena; cross-docking e otimização de endereço; pátio e veículos; kits e serviços; mão de obra e automação | Sem obrigação automática (E175); a quarentena é pedida na especificação de telas (E035) |
| Já existe em parte do SIGA | Acesso por usuário e estoque, com histórico | Ampliar para alçada e depósito (E171) |

**Divergência sobre ondas:** o BC as coloca no go-live (E082), e a análise de lacunas as trata como função a escolher por processo e volume (E175). D17 decide o alcance.

### Itens encerrados

| Código | Era | Situação |
| :--- | :--- | :--- |
| S4 (suposição) | O go-live cobre só compras internacionais | Passou a C4 (E083) e, depois, a D34 |
| C4 (certeza) | As compras nacionais vêm depois das internacionais | Reaberta em 28/12/2026. O comentário do responsável pelo CD (E181) contraria o BC (E083). Passou a D34 |
| S1 (suposição) | O SIGA será o sistema de gestão de armazém na entrega de 15 de abril | Encerrada pela decisão de escopo (E113); a premissa atual está em C7 |
| S8 (suposição) | Os módulos do SIGA podem ser adaptados a material genérico sem reconstrução | Encerrada: o CD terá um sistema novo (E134). O reaproveitamento é testado em S21 |
| S10 (suposição) | O SIGA consegue receber e enviar eventos por API ou middleware | Encerrada: o SIGA não participa da integração na arquitetura proposta (E119). Ver D31 |
| D2 (dúvida) | Quem é o dono do contrato de integração do SIGA e o que ele já expõe? | Substituída por D31, sobre o WMS do CD |
| D18 (dúvida) | O sistema do CD será separado do SIGA do Hub ou terá base comum? | Respondida pela premissa: sistema novo (E134), com aplicação e banco próprios na arquitetura proposta (E118, E119). Falta formalizar (D30) |
| D22 (dúvida) | O que o SIGA já atende das oito práticas do EWM e pode servir de base? | Respondida pelos documentos do SIGA (E142 a E154, E169). Passou a C8; a confirmação em uso fica em S21 |
| D27 (dúvida) | O CD usará o SIGA adaptado ou um sistema novo, com base no SIGA? | Respondida em 28/12/2026: sistema novo (E134). Passou a C7 |
| S18 (suposição) | Adaptar o SIGA custa menos que implantar o EWM | Fora do escopo desta matriz (E113). A comparação de custo continua no business case |
| C5 (certeza) | A solução será definitiva, sem fase temporária nem migração prevista | Retirada. O BC registra essa posição (E086), mas ela não foi confirmada pelo facilitador; ver D14 |
| Cenários 1, 2 e 3 | Escolha entre SIGA definitivo, SIGA provisório até o EWM e EWM definitivo (E105 a E109) | Comparação cancelada (E113). Os cenários que incluem o EWM saem do escopo |

## Dores Validadas do Negócio/Operação

**Nenhuma dor está validada.** As linhas abaixo são candidatas. P1 a P6 vêm do levantamento de dezembro de 2025 e tratam das obras, não do CD, que ainda não opera. P7 vem da reunião de 23/12/2026, lida pelos estudos de arquitetura; a transcrição não foi recebida. O impacto não foi medido em nenhuma delas. Não usar como base de meta antes da confirmação.

| # | Dor | Quem sofre | Evidência | Impacto no negócio |
| :--- | :--- | :--- | :--- | :--- |
| P1 | Candidata: não há saldo confiável em tempo real, porque o estoque é baixado no fim do mês e o MRV Obras não conversa com o SAP | Obras e Planejamento | E063, E064 | `[pendente de dados]` |
| P2 | Candidata: a necessidade informada muda muito: desvio acima de 40% em três meses e 73% dos itens comprados diferentes do orçado | Planejamento e Suprimentos | E060, E068, E069 | `[pendente de dados]` |
| P3 | Candidata: a ruptura só é percebida tarde, porque o atraso do pedido não cruza com estoque e cronograma | Obras | E070 | `[pendente de dados]` |
| P4 | Candidata: não há rastreio de lote, inventário nem perdas | Obras e Qualidade | E066 | `[pendente de dados]` |
| P5 | Candidata: transferência, devolução e nota de saída dependem de chamado e não atualizam o estoque | Obras e Fiscal | E065, E071, E072 | `[pendente de dados]` |
| P6 | Candidata: materiais sem peso, dimensão e embalagem no cadastro | CD (futuro) e Transporte | E040, E067 | `[pendente de dados]` |
| P7 | Candidata: erros nos dados de importação e na quantidade das cargas, com atraso, armazenagem extra, multa e perda | Comex, Fiscal, Suprimentos e obras | E124, E125 | `[pendente de dados]` |

O BC-2026-063 não acrescenta dor da operação. Ele registra riscos e quatro indicadores candidatos, sem linha de base nem meta (E097), que servem de insumo para os OKRs do Módulo 2.

## Dúvidas prioritárias

1. **D30, formalização do WMS do CD.** A premissa vale para a imersão, mas a arquitetura, o dono do produto e a sustentação ainda não têm aprovação registrada.
2. **D1, recorte de abril.** Define o MVP. C2 já fixa quatro itens no go-live, mas não diz se o "go-live" deles é abril, junho ou agosto `[inferência]`. Os estudos pedem uma data de prontidão própria para o WMS (E133). No dia 30/12, o time técnico deve dar uma ordem de grandeza para o sistema novo (E136), que mostra se 15 de abril é compatível com o recorte (S20). O recorte depende também de D34: a compra nacional desde o início acrescenta um fluxo de entrada ao MVP `[inferência]`.
3. **D17, ondas.** É o item de maior incerteza de escopo: no EWM são função avançada, e o sistema do CD teria de construí-las ou comprovar que as tem.

**Para resolver na imersão de 29 e 30/12:** D17 e D21, que o BC remete à imersão, D26, D28, D29 e D32 a D36, além do critério do lote (D7). D30 e D31 podem sair da imersão com responsável definido. D25 deve ser respondida pela APASSOS antes da imersão. S21 depende da confirmação do time do SIGA, que pode ocorrer na demonstração. Para D26, a tabela "Ponto de partida para escolher as funções" serve de base. O EWM entra nessas conversas só como referência de função, não como sistema a implantar (E114).

**O que as fontes dizem sobre D32 e D33**

- **Compras (D32):** o sistema já tem resposta documental: compras ficam no SAP e no ECOPAM, fora do WMS do CD (E016, E017, S3). A responsabilidade não tem: o CD pode ser a entidade compradora sem que a equipe dele compre, e a divisão com Suprimentos está por definir (E138). No fluxo proposto, quem compra é Suprimentos (E139). Respostas de negócio de 11/12 dão ao CD outra parte do processo: escolher obras e materiais atendidos e gerir o abastecimento, cruzando necessidade, estoque e trânsito (E159). A pergunta que resta é se a negociação e o pedido também cabem ao CD `[inferência]`.
- **Estoque de reposição (D33):** nas buscas feitas nos 30 documentos, não foi encontrada definição de estoque acima do planejado nem de lotes de reposição. O levantamento de 2025 também não encontrou estoque mínimo ou máximo em sistema (E141), e a análise do fluxo lista a regra de compra e reposição como pergunta a fechar (E161). Se a resposta for sim, ela afeta a área do galpão (D5), a regra de lote (D7), o cálculo da necessidade (D12) e a separação entre saldo livre e saldo de reposição `[inferência]`.

**Relação das dúvidas dos diagramas com itens já registrados**

- **Lote (D7):** já estava aberta. O business case e o desenho propõem que o SAP determine o lote; o anexo do EWM sugere avaliar o envio só do critério (E099).
- **Nota fiscal e baixa (D35):** S7 supõe a baixa primeiro, com base em E050 e E187. Os fluxos propostos deixam a ordem em aberto (E188). A jornada do armazém registra a posição contrária, atribuída a Reinaldo em conversa de 28/12: a emissão da nota dispara a baixa (E189). O diagrama 8 segue essa posição. O registro é secundário; a transcrição não foi recebida. S7 segue como suposição até a resposta.
- **Devolução, estorno e reabastecimento (D36):** C2 registra que o BC os inclui no go-live. O desenho pede ratificação (E132), e os diagramas os tratam como propostas (E186). C2 foi mantida; se a resposta for não, ela precisa ser revista. D19 trata só dos documentos e interfaces.

**Divergência sobre a compra nacional (D34)**

| Posição | Fonte | Data |
| :--- | :--- | :--- |
| Importados primeiro, nacionais depois | Contexto da imersão (E004, E007) e BC-2026-063 (E083) | 15/12 e 23/12/2026 |
| Estudar a antecipação das nacionais para o go-live | Report do PMO (E013) | 14/12/2026 |
| Compra nacional desde o início | Comentário do responsável pelo CD, citado no comparativo (E181), que ainda depende de aceite (E183) | 28/12/2026 |

A resposta afeta o recorte de abril (D1), a origem da necessidade (D12), as interfaces por fase (S11) e a estimativa do sistema novo (S20) `[inferência]`.

**Divergências trazidas pela documentação do SIGA**

- **Prazo (D1):** a análise do fluxo trata 15/04 como marco do APS Import e da primeira compra, com o prazo do WMS a confirmar (E164). A data de trabalho definida pelo facilitador não muda (C1).
- **APASSOS (S19 e D25):** o AS IS do SIGA descreve o APASSOS como software SAP de compras, pagamentos, workflow e adiantamentos (E166), e não só de importação. A análise de lacunas confirma que ele não é função de armazém (E178), e o comparativo de cenários alerta que APS Import não é o mesmo que APASSOS (E185). A APASSOS precisa esclarecer o que será contratado para este projeto.
- **Telas do CD:** a especificação de telas nasceu de inferências, segundo o registro da reunião de 23/12 (E165). Os itens dela são hipóteses a validar na imersão, não requisitos aprovados.

## Diferenças em relação à prévia

- **Arquitetura:** a dúvida "SIGA ou EWM" foi encerrada: a implementação do EWM não é escopo, e as funções dele são referência (C6). O CD terá um sistema novo, com base no SIGA (C7).
- **Prazo:** passou a certeza como data de trabalho (C1).
- **Dúvidas novas:** recorte de abril (D1), data do galpão (D6), pátio e doca (D13), as que vieram do BC (D17 a D24), a instalação do APS Import (D25), as funções do EWM a reproduzir (D26) e as que vieram dos estudos de arquitetura (D28 a D31) e as que o facilitador incluiu, sobre compras, estoque de reposição, compra nacional, ordem da nota fiscal, devolução, estorno e reabastecimento (D32 a D36).
- **Dores:** a prévia não listava nenhuma; agora há sete candidatas, ainda sem validação.
- **Mantido da prévia:** trânsito, entregas parciais e prioridade na falta de saldo devem ser tratados junto com D12.
