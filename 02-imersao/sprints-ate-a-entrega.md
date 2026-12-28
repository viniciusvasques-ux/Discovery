# SIGA no CD: sprints até a entrega

O sprint atual vai de 28/12 a 08/01, com a imersão em 29 e 30/12 e as telas prontas até 08/01. De 11/01 até a entrega, em 15 de abr. de 2027, temos **6 sprints completos e um sétimo mais curto**, num total de 65,5 dias úteis. Com os 9 dias do sprint atual, são 74,5. O que entra em cada sprint é uma proposta: ainda falta escolher o que é essencial e ouvir a estimativa do time do SIGA.

## Linha do tempo

*Chart: Cinco sprints para construir e só 5 dias para testar tudo junto (Linha do tempo · sprint atual, 7 sprints e entrada em operação)*

Proposta para conversar com o time do SIGA. Sprints de duas semanas, a partir do atual\
Imersão e escolha do essencial\
Desenho das telas\
Conversa entre SIGA e SAP\
Materiais, lotes e etiqueta\
Recebimento\
Guardar, separar e repor\
Ondas, carga e saída\
Contagem, estorno e devolução\
Testes e treinamento\
Entrada em operação\
Ano-Novo\
Carnaval e Cinzas\
Sexta-feira Santa

## O que fazer em cada sprint

| Sprint | Quando | Dias úteis | O que fazer | Pronto quando |
| --- | --- | --- | --- | --- |
| Atual, imersão | 28/12 a 31/12 | 4 | Fazer a imersão (29 e 30/12) e escolher o essencial | A lista do que é essencial está fechada |
| Atual, telas | 04/01 a 08/01 | 5 | Desenhar as telas do que é essencial | Até 08/01, o time do SIGA tem as telas para começar a construir |
| 1 | 11/01 a 22/01 | 10 | Combinar como SIGA e SAP vão conversar, incluir estorno e devolução na lista de trocas e fazer um primeiro teste | Uma informação vai do SAP ao SIGA e volta |
| 2 | 25/01 a 05/02 | 10 | Cadastrar materiais e lotes, etiquetar paletes e ler com o coletor | Um material do SAP ganha lote e etiqueta no SIGA |
| 3 | 08/02 a 19/02 | **7,5** (Carnaval e Cinzas) | Receber, contar e registrar falta ou sobra | O palete contado aparece como entrada no SAP |
| 4 | 22/02 a 05/03 | 10 | Guardar, localizar, bloquear, separar (inclusive parte do palete) e repor a área de separação | O palete é guardado, encontrado e separado pela leitura da etiqueta |
| 5 | 08/03 a 19/03 | 10 | Criar ondas (pedidos separados juntos), conferir a carga e registrar a saída | A carga confirmada libera a nota fiscal |
| 6 | 22/03 a 02/04 | **9** (Sexta-feira Santa) | Contar o estoque, comparar saldos, desfazer registros e receber devolução da obra | O saldo do SIGA continua igual ao do SAP depois de um estorno e de uma devolução |
| 7, primeira semana | 05/04 a 09/04 | 5 | Testar tudo junto, treinar e corrigir | O caminho completo funciona com material nacional, importado e os dois juntos |
| 7, entrada em operação | 12/04 a 15/04 | 4 | Carregar os dados e fazer a última checagem | O SIGA está funcionando |

**Carnaval e feriados**

- **Sprint atual:** perde a sexta, 01/01. A conta considera 31/12 como dia de trabalho.
- **Sprint 3:** começa na segunda de Carnaval e perde 2,5 dias: 08 e 09/02 e meio dia na Quarta-feira de Cinzas (10/02). Na prática, o trabalho começa na quarta à tarde. Vale fazer o planejamento na sexta, 05/02.
- **Sprint 6:** perde a sexta, 26/03, no meio do sprint.
- **Feriado na cidade do time:** é feriado em Ribeirão Preto em 20/01 (sprint 1) e na cidade de São Paulo em 25/01 (sprint 2). Se alguém do time trabalha nesses lugares, o sprint perde um dia. Em Sumaré e em Belo Horizonte, não encontrei feriado municipal no período.

O prazo das telas é 08/01, no fim do sprint atual. Para caber em 5 dias, entram só as telas do que é essencial, na ordem da construção: primeiro materiais, etiqueta e recebimento.

## O que pode mudar o plano

- **Mais trabalho no mesmo prazo:** o business case de 23/12 colocou na entrega a devolução da obra, o estorno, a separação de parte do palete com reposição e as ondas. Eles entraram nos sprints 4, 5 e 6, que ficaram mais cheios. Só a estimativa dirá se cabem.
- **Estimativas:** as do SIGA e as das integrações com o SAP estão previstas para o início de janeiro. Com elas, este plano precisa ser refeito.
- **Telas em 5 dias:** só dá para começar em 04/01 com o essencial escolhido na imersão, até 30/12. O que ficar em aberto pode obrigar a refazer telas depois.
- **Testes:** é o ponto mais apertado. São só 5 dias para testar tudo junto, treinar e corrigir. Para aliviar, cada parte deve ser testada no fim do próprio sprint.
- **O que é essencial:** o sprint 6 já não pode virar só um sprint de testes, porque recebeu estorno e devolução. Duas perguntas podem aliviar o prazo: a contagem pode começar simples? A devolução da obra pode ficar pronta depois de 15/04, já que só acontece após a primeira saída de material? A segunda muda o que está no business case.
- **A conversa entre SIGA e SAP:** ainda não há documentação de como o SIGA troca informações. Sem um responsável já no sprint 1, a construção não começa bem no sprint 2. A semana de 04 a 08/01 pode ser usada para definir esse nome.
- **Três respostas que faltam:** quando a entrada do material passa a valer, quem escolhe o lote que sai e o que se espera das ondas. As três mudam as telas, então o ideal é responder antes de 04/01. O limite para a construção é o início dos sprints 3, 4 e 5.
- **Plano B:** não existe hoje. A imersão precisa definir o que fazer se o SIGA atrasar ou parar.
- **Quem testa:** a equipe do CD ainda não existe. Precisamos definir quem vai testar e quem será treinado.

## Para o time técnico

Os códigos são os da matriz de interfaces entre SAP e SIGA.

| Sprint | Interfaces |
| --- | --- |
| 1 | Teste com uma de entrada e uma de saída; definir as novas, de estorno e devolução |
| 2 | IF-01 a IF-04, IF-21, IF-22 |
| 3 | IF-05 a IF-08 |
| 4 | IF-09 a IF-11, IF-17, IF-19 |
| 5 | IF-12 a IF-14, IF-16 |
| 6 | IF-18, IF-20, novas de estorno e devolução (fora das 22) e reprocessamento sem duplicar |
| 7 | Todas as que forem essenciais |

A IF-15 (ordem de frete) ficou fora e a IF-16 pode mudar: as duas dependem de decidir se o frete fica no AWARE ou no módulo de transporte do SAP. Os fluxos FLX-01 a FLX-08 do anexo do EWM podem servir de roteiro de teste.

São 74,5 dias úteis ao todo: 9 no sprint atual e 65,5 a partir de 11/01. O Carnaval é ponto facultativo, então a conta supõe que a empresa para na segunda, na terça e na manhã de quarta. Se houver expediente normal, o sprint 3 volta a 10 dias.

Datas conferidas em 28/12/2026: [feriados nacionais de 2027](https://investnews.com.br/off-work/calendario-feriados-2027/), [Sumaré e Ribeirão Preto](https://trt15.jus.br/sites/portal/files/fields/normas-institucionais/anexos/2026/anexo_portaria-cr-no-3-de-14-de-dezembro-de-2026_id57847.pdf) e [Belo Horizonte](https://www8.tjmg.jus.br/institucional/at/pdf/pc17982026.pdf), esta pelo calendário de 2026.

Na matriz de Discovery, as dúvidas citadas acima são D1 (essencial), D2 (conversa entre sistemas), D7 (lote) e D9 (entrada). Fontes: matriz de interfaces, Contexto Inicial da Imersão, matriz de Discovery e BC-2026-063 (versão 0.10), com os impactos do desenho e o anexo do EWM.
