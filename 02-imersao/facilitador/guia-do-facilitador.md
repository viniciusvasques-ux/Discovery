# Guia do facilitador: imersão SIGA no CD

28 de dez. de 2026 · @Vinicius Vasques

Este guia acompanha o arquivo Imersao-WMS-do-CD-com-anotacoes.html, versão de 30 telas mais 5 de apêndice (A1 a A5), e usa essa numeração. Várias telas têm um segundo quadro logo abaixo (dúvidas, detalhes ou espaços para preencher): na apresentação, role a página para vê-lo; os quadros “Ver detalhes” abrem com um clique. A tela 2 (base do produto) traz estratégia, visão e KRs, rascunhos não aprovados dos Módulos 2 e 3. No HTML, as telas estão agrupadas por assunto: Abertura e contexto (1 a 4), Direção e prazo (5 a 9), Operação do CD (10 a 18), Pessoas e fechamento do dia 29 (19 e 20), SIGA hoje (21 a 25), WMS do CD no futuro (26 a 28), Entrega de 15/04 e encerramento (29 e 30) e Apêndice (A1 a A5). Telas mais densas podem exigir rolagem na apresentação. O PDF ainda tem o visual anterior, com o mesmo conteúdo e a mesma numeração. O guia é só para quem facilita: não compartilhe com os participantes.

## Para confirmar hoje

A agenda atual coloca o SIGA no começo do dia 30. O time do SIGA precisa estar pronto às 8:40, e não às 10:35.

- [ ] Resposta da APASSOS: APASSOS e APS Import são a mesma coisa? Qual cuida das compras e qual cuida da importação? O APS Import fica dentro do S/4HANA da MRV ou é um sistema externo que se integra a ele?
- [ ] Com arquitetura e sponsor: quem formaliza a arquitetura do WMS do CD, e quando? A direção foi confirmada por você em 28/12, mas os estudos ainda são proposta

* [ ] Time do SIGA no dia 30, às 8:40, com o sistema aberto e um material de teste que não seja forma nem peça
* [ ] Telas 21 a 25 enviadas ao time do SIGA, para conferir antes
* [ ] Alguém que possa decidir nos dois fechamentos, às 11:45
* [ ] Arquiteto e time do SAP nos dois dias, avisados de que no dia 30, às 11:25, darão uma ordem de grandeza de esforço para o WMS do CD
* [ ] Quem está estruturando o CD no dia 29, às 10:40, e no dia 30, às 9:15
* [ ] Alguém de obra, da logística de transportes e do fiscal no dia 29, às 10:40
* [ ] Um operador do Hub de Formas, já que a equipe do CD ainda não existe
* [ ] Boanerges Gomes ou José Ronaldo: o business case indica os dois para confirmar a data de 15/04 e o volume do CD
* [ ] Business case e anexo do EWM fora do board: um traz valores, e o outro usa material restrito da SAP
* [ ] Board liberado para edição e uma pessoa para anotar as decisões

Os grupos funcionam bem com 8 a 12 pessoas. Com menos de 6, faça tudo junto.

## Dia 29/12: entender

### 8:30 Abertura (10 min) · telas 1 a 3

- **Diga:** “Hoje vamos entender o CD. Amanhã vamos desenhar como o app funciona. O que está no board é um começo, e o papel de vocês é corrigir.”
- **Faça:** mostre a agenda e o resumo. A tela 2 (base do produto) não tem horário na agenda: avise que é um rascunho para consulta, e use o quadro de personas da tela 19 às 10:40. Cada pessoa diz nome, área e o que precisa levar daqui.

### 8:40 Download do projeto (40 min) · telas 4 e 5

- **Faça:** apresente a tela 4 e o diagrama da tela 5 (15 min), abra o quadro de perguntas da tela 5 para post-its em silêncio (10 min) e leia com o grupo (15 min).
- **Pergunte:** o que mudou? O que mais ameaça o 15 de abril? O que ninguém falou ainda?
- **Se atrasar:** apresente em 10 min.

### 9:20 O que já temos e o que já foi decidido (45 min) · telas 6 a 10

1. Abra com o quadro “quem controla o armazém” da tela 6: o WMS do CD é um sistema novo, construído com base no SIGA e sem ligação com ele. A arquitetura ainda precisa ser formalizada (3 min).
2. Passe pelos prós, contras e expectativas no segundo quadro da tela 7. O grupo acrescenta com post-its (7 min).
3. Na tabela da tela 7, dê um dono a cada um dos seis pontos (7 min).
4. Mostre os materiais na tela A1, no apêndice (2 min).
5. Confirme as decisões 2 a 9 na tela 6, 1 min e meio cada (12 min). A decisão 1 já foi tratada na abertura do bloco. A 4 é uma pergunta: o business case diz que os importados vêm primeiro, e o responsável pelo CD disse, em 28/12, que a compra nacional entra desde o início. Quem decide: responsável pelo CD, Suprimentos e sponsor.
6. Feche na tela 8: papel de cada sistema e fronteiras (6 min) e as duas perguntas sobre o papel do CD, compras e estoque extra, no quadro “Ver detalhes” (8 min). O que ficar sem resposta ganha dono na tela 20. A tela 10 (fluxo de compras) apoia a pergunta de compras.

- **Pergunte, em cada decisão:** “Alguém sabe de algo que contradiz isto?” Nas compras: quem pede, quem aprova e quem compra? Respostas de negócio de 11/12 dizem que o CD escolhe as obras e os materiais que atende. A análise de requisitos propõe manter compras no SAP e no ECOPAM, e os estudos propõem que Suprimentos compre. Falta saber quem negocia e faz o pedido. No estoque extra: de quais materiais, quanto e quem decide?
- **Se alguém trouxer o EWM:** diga que as funções dele servem de modelo para o WMS do CD e serão vistas no dia 30. Se a conversa for sobre implantar o EWM, leve para o estacionamento.
- **Cuidado:** a apresentação do SteerCo de dezembro ainda cita a migração futura para o EWM. Alguém pode lembrar disso.
- **Se atrasar:** fique com a abertura do bloco, a tabela da tela 7, as decisões 2, 4 e 8 e as duas perguntas da tela 8.

### 10:05 Intervalo (15 min)

### 10:20 O caminho até a entrega (20 min) · tela 9

- **Faça:** mostre as etapas (5 min), peça um risco por pessoa (10 min) e defina quem ajuda nos três maiores (5 min). Use a tabela de riscos para comparar e colocar os donos; o caminho até a entrega está no quadro de baixo.
- **Pergunte:** dá tempo de construir e testar até 15/04? O que precisa começar antes?

### 10:40 Tarefas do CD e personas do app (65 min) · telas 11 a 19

1. Mostre a tela 11 e explique as oito etapas da jornada (3 min).
2. Divida em dois grupos (25 min): um fica com a chegada (telas 12 e 13), e o outro, com a entrega para as obras (telas 14 e 15). Quem terminar antes discute as telas 16 a 18: contagem e as propostas de devolução, estorno e reposição, que o grupo ainda vai decidir. Deixe em aberto, com dono, duas perguntas: o SAP fixa o lote ou envia só o critério? A nota sai antes ou depois da baixa?
3. Cada grupo apresenta ao outro (6 min por grupo).
4. Preencha a tela 19 com todos: o que cada papel faz no app e quem o representa hoje (15 min).
5. Votação (7 min): cinco votos por pessoa no que é indispensável, nas telas 11 a 16.
6. Leia o resultado (3 min).

- **Pergunte:** o que vem antes e depois? Quem vai acumular funções no começo? Quem aprova um ajuste de estoque? Se faltar material para duas obras, quem decide?
- **Se atrasar:** na tela 19, fique com supervisor, conferentes e separador. Mantenha a votação, que será usada no dia 30.
- **Limite:** o tempo é justo. O que não couber passa para o quadro por papel da tela 26, no dia 30.

### 11:45 Fechamento (15 min) · tela 20

- **Faça:** leia as decisões, distribua as perguntas que podem ser respondidas até amanhã e confirme a demonstração do SIGA às 8:40.
- **Priorize:** se a compra nacional entra desde o início, qual é o papel do APASSOS e do APS Import e quem escolhe o lote.

## Dia 30/12: desenhar

### 8:30 Retomada (10 min) · tela 20

- **Faça:** resuma o dia 29 em 3 min e ouça as respostas das pendências.

### 8:40 O que o SIGA faz e o que não faz (35 min) · telas 21 a 25

1. Mostre como o SIGA é hoje na tela 21 (10 min). Na tabela “Em uso hoje?”, peça ao time do SIGA para marcar o que já está em uso. Depois, passe pela tela 22: o SIGA é o ponto de partida, e o WMS do CD é um sistema separado (2 min).
2. Apresente as telas 23 e 24: são funções do EWM que servem de modelo para o WMS do CD. Das 23 funções, 7 são para adaptar e 16 para construir: 3 e 8 na tela 23, 4 e 8 na tela 24. Em 9 dessas 16 (6 na tela 23 e 3 na tela 24), o SIGA tem algo próximo, na coluna “O que o SIGA tem”. Nas outras 7, nada foi encontrado (3 min).
3. O time do SIGA demonstra recebimento, localização, separação e celular, com um material que não seja forma nem peça. Use as perguntas da tela 25 como roteiro: a coluna “O que o código mostra” já traz uma resposta, e a demonstração confirma ou corrige. Uma segunda pessoa preenche o quadro “o que falta em cada ponto” da tela 22 (11 min).
4. Com o que foi mostrado, preencha “O grupo confirma” nas telas 23 e 24: adaptar do SIGA, construir ou deixar para depois (5 min).
5. Dê um dono a cada item que continuar em aberto (4 min).

- **Regra:** só conta como “adaptar” o que foi mostrado ou confirmado pelo time do SIGA. Adaptar é aproveitar o que existe em um sistema novo, sem ligar os dois.
- **Pergunte:** isso funciona hoje com cimento ou louça, por exemplo? O CD precisa desta função em 15/04?
- **Cuidado:** estar no EWM não obriga o WMS do CD a ter a função. O grupo decide o que entra. Isso vale também para as ondas: o business case as pede em 15/04, mas a comparação do SIGA com o EWM diz que elas dependem do processo e do volume. Nomes parecidos também não garantem a mesma função: romaneio não é a remessa do SAP, e reserva não é tarefa.
- **Se atrasar:** preencha só a coluna “Em uso hoje?” da tela 21 e decida a coluna “Pedidos no business case” da tela 22. O quadro de baixo da tela 22 pode ser respondido depois, por escrito.
- **Se não houver demonstração:** use a coluna “O que o código mostra” e deixe tudo como “a confirmar”.

### 9:15 Mapa do To Be: como vai funcionar o app (65 min) · telas 26 a 28 e A2

1. Conte a história de um palete importado, da chegada até a obra (8 min).
2. Corrija momento por momento, com alguém respondendo por cada linha (20 min). Consulte as telas 12 a 18.
3. Na tela A2 (apêndice), compare como o EWM faz com o desenho atual e registre como será no CD (10 min). Depois, na tela 27, dê um dono a cada tipo de erro e marque as oito regras: concordamos, precisa mudar ou quem autoriza exceção (15 min).
4. Preencha o “E se...?” na tela 28 (12 min). Comece por “O WMS do CD parar?”: hoje não há plano B.

- **Pergunte:** que informação passa daqui para a próxima etapa? E se ela não chegar? Quem percebe primeiro?
- **Erros a demonstrar** (terceiro quadro da tela 27): sem tempo a mais. Peça o resultado esperado dos casos 3, 5 e 7, que os seis tipos de erro não detalham. Os demais podem ser respondidos depois, por escrito.
- **Se atrasar:** garanta os momentos 2 e 3 e as três primeiras das seis regras da tela A2: quem escolhe o lote, qual saldo vale e quando a entrada vale. As oito regras da tela 27 podem ser respondidas depois, por escrito.

### 10:20 Intervalo (15 min)

### 10:35 Mapa do To Be: como vai funcionar o app (50 min) · tela 26, quadro por papel

1. Explique as colunas com um exemplo: o conferente vê o pedido, registra a quantidade e recebe a etiqueta (5 min).
2. Divida em dois grupos (25 min): um com chegada, conferência, guarda e contagem, e o outro com separação, carga e prioridades.
3. Cada grupo apresenta ao outro (5 min por grupo).
4. Resolva as dúvidas ou dê um dono a cada uma (10 min).

- **Pergunte:** o que a pessoa precisa ver para fazer? Como ela sabe que terminou?
- **Por que importa:** este quadro é a principal entrada para o desenho das telas.

### 11:25 O que precisa estar pronto em 15/04 (20 min) · tela 29

- **Faça:** leia a pergunta (2 min) e distribua os itens mais votados (10 min). Depois, peça ao time técnico uma ordem de grandeza para o WMS do CD: uma faixa em sprints para a coluna “Pronto em 15/04” e o que pode mudar essa faixa (8 min).
- **Lembre o grupo:** é uma proposta, e a ordem de grandeza é só um indício. O compromisso vem depois da estimativa do time. Se ninguém puder dar a faixa, registre quem responde e até quando.
- **Se os cinco itens não couberem:** registre o motivo e quem precisa rever. Eles vieram do business case, então a mudança precisa voltar para lá.
- **Se faltar quem decide:** registre como recomendação e leve ao sponsor e ao PMO.

### 11:45 Encerramento (15 min) · telas 20, 30, A4 e A5

- **Faça:** leia as decisões em voz alta e confirme dono e prazo de cada pergunta.
- **Antes da decisão 1 e 2** (telas A4 e A5, no apêndice): são de consulta, sem tempo próprio na agenda. Se sobrar tempo, dê dono às sete provas. Use as cinco perguntas se alguém da diretoria pedir posição. Não apresente a arquitetura como aprovada.
- **Pergunte:** “O que precisamos resolver primeiro para não perder o 15 de abril?”
- **Não encerre sem resposta ou dono para:** as onze decisões da tela 30. Se o tempo acabar, garanta a 1 (arquitetura e dono do WMS), a 4 (escopo de 15/04 e ondas), a 5 (troca de dados com o SAP) e a 10 (suporte e plano B).

## Como anotar no HTML e levar ao Miro

1. Para anotar, abra o HTML no navegador: escreva nas áreas tracejadas, no campo abaixo de cada tela ou em post-its. As anotações ficam só naquele navegador. Ao terminar cada dia, use “Salvar arquivo”; uma pessoa reúne os arquivos em “Juntar anotações”, e “Exportar texto” gera o resumo. Para o Miro, envie o PDF para o board.
2. Clique nele e escolha [Extract pages](https://help.miro.com/hc/en-us/articles/360017731013-Uploading-files-to-boards). Cada página vira uma imagem.
3. O PDF tem 35 páginas, uma por tela: 1 a 20 são a abertura e o dia 29, 21 a 30 o dia 30 e 31 a 35 o apêndice. As telas com quadro extra viram páginas mais altas. Organize em duas ou três linhas, por dia.
4. Bloqueie as imagens, para ninguém movê-las sem querer.
5. Use post-its por cima, principalmente nas áreas tracejadas.

O texto das páginas não é editável no Miro. Os textos fixos do HTML também não são editáveis na página: registre a correção na anotação da tela. Para o Miro, use o PDF pronto. Se precisar gerar outro a partir do HTML, imprima pelo Chrome ou pelo Edge e abra antes o apêndice e os quadros “Ver detalhes” e confira o resultado: o PDF pronto usa uma altura de página por tela, e a impressão do navegador pode quebrar diferente.

| Cor do post-it | O que quer dizer |
| --- | --- |
| Azul | Está nos documentos, falta o grupo confirmar |
| Amarelo | Achamos que é assim |
| Verde | O grupo confirmou |
| Rosa | Dúvida |
| Branco | Ideia de quem está participando |

A linha do tempo de sprints fica fora do HTML e do PDF. Os detalhes estão no [calendário de sprints](https://claude.ai/artifact/A3TwnhFsCr1aHZLUFJK71A).

## Fontes e ligação com a matriz de Discovery

Use esta tabela para levar as respostas de volta à matriz.

| Tela | Assunto | Na matriz |
| --- | --- | --- |
| 6 | WMS do CD novo, com o SIGA como base e o EWM como referência | C7, C6, D14, D30 |
| 6, 7 e 20 | APASSOS na importação e onde fica o APS Import | S19, D25 |
| 7, 21 e 22 | Base do SIGA, o que criar e o que confirmar | S21, E142 e E143; E082, E090 e E098. A tela 21 usa as mesmas fontes (E142 a E167) |
| 7 | Pontos 1 a 6, na ordem | D30, D30, S20, D31, D25, D21 |
| 6 | Decisões 1 a 9, na ordem | C7 e C6, S2, S3, D34, S5, S6, S7, C2, C3 |
| 8 | Doca, frete, confirmação da obra, compras e estoque extra, na ordem | D13, D20, E062, D32, D33 |
| 9 | Riscos 1 a 5, na ordem | E082 e E094; E026 e E027; E089; E009 e E031; E040 e E067 |
| 16 a 18 | Contagem, devolução e estorno | D19, D36 e fluxos operacionais de 24/12 |
| 19 | Papéis e quem representa a operação | E033, E009, D3, S15 |
| 20 | Galpão, dados pessoais, compras e estoque extra. Frete, lote, nota e volume estão na tela 30; APS Import na 7; compra nacional na 6 | D20, D6, D15, D16, D25, D32, D33, D7, D34. D35 trata da ordem entre nota e baixa (DA-06) |
| 23 e 24 | Funções do EWM como referência | D26, C8, S21, E143, E168 a E180, E082 e o anexo do business case. Ondas: D17 |
| 25 | Perguntas da demonstração | C8 e S21 (a D22 foi encerrada) |
| 26 | Pedido da obra, entrada, lote e diferença de saldo | D12, D9, D7, D11 |
| A2 | Lote, saldo, entrada, estorno e devolução | D7, D11, D9, D19 e o anexo do business case |
| 27 | Erros a barrar e regras que não podem ser quebradas | D29, P7 e E124 a E126 |
| 28 | Plano B | D21 |
| 30 | Decisões 1 a 11, na ordem | DA-01 a DA-11 (a 1 com D30, a 3 com D28, a 5 com D31, a 11 com D29) |
| 27, A4 e A5 | Erros de maior impacto, provas e perguntas da diretoria | Documento comparativo de soluções de 28/12, em parte na matriz (E181 a E185) |

**Limites**

- A situação do SIGA vem da documentação enviada em 28/12, que leu o código dos três repositórios. Nada foi testado, e a versão no ar não foi conferida.
- A ordem dos riscos é uma proposta nossa, sem medida de probabilidade ou impacto.
- O quadro por papel da tela 26 é uma proposta nova, criada para o bloco das 10:35 da agenda atual.
- As decisões 2, 3, 5, 6 e 7 vêm de documentos ainda não conferidos com a fonte.

* Na tela 7, os itens com asterisco são leitura nossa. Os outros vêm dos documentos.
* A divisão dos 45 minutos do bloco das 9:20 é proposta nossa.

- Nas telas 23 e 24, a lista de funções vem do anexo do business case, com estorno e devolução incluídos por já estarem na entrega. “Adaptar” e “Construir” seguem a análise de requisitos de 28/12, feita por módulo. A distribuição por função é leitura nossa.
- “Construir” significa que a função pedida não foi encontrada no código do SIGA, mesmo quando há algo próximo. A comparação do SIGA com o EWM usa grupos mais amplos: de 24, 1 existe para formas, 16 existem em parte e 7 não foram comprovados. Por isso, itens como devolução e estorno aparecem lá como “parcial” e aqui como “Construir”: o SIGA tem retorno e cancelamento de formas, mas não o ciclo com o SAP. Esses números não são percentual de aderência e não servem para estimar prazo. A função ainda pode existir em outro ambiente, e o time do SIGA confirma. Na tela 21, “Não identificado” segue a mesma regra.
- O EWM é descrito como produto padrão, a partir de fontes públicas reunidas no anexo. Nada foi testado em sistema. As telas 16, 27 e 30 vêm dos estudos de arquitetura de 24/12, que são proposta e não têm estimativa de esforço.

Fontes: matriz de Discovery (rascunho), Contexto Inicial da Imersão, BPD GL28 v1.5, SteerCo de dezembro de 2026, e-mail do PMO de 14/12/2026, Especificação de Escopo do CD e BC-2026-063 (versão 0.10, de 23/12/2026), com os impactos do desenho e o anexo do EWM, e estudos de arquitetura de 24/12/2026 (desenho da solução, fluxos operacionais, redução de erros e diagrama C4).

Fontes das telas 21 a 25: AS IS do SIGA, comparação do SIGA com o EWM (28/12), análise de requisitos, documentação geral, visão de containers e stack, enviados por você em 28/12. Eles substituem, onde há diferença, os documentos do seu Google Drive consultados antes, que atribuíam separação e contagem ao SIGA ME: [dicionário de dados do SIGA](https://docs.google.com/document/d/1tUqTTWXmgWP0BseQofKTBGcr2gTHjL8stuuvwYWc3wE/edit) (maio de 2026), [Times Offsite](https://docs.google.com/document/d/1t97KUtI6ar7-Hkselgnu6__uqLml5WcWxEiRxgs_l5k/edit) (julho), [Portal 360](https://docs.google.com/document/d/1PDclaXKc8BCGwCotWzPe_2kNa_ZAuvQYQkd4MByOqH0/edit) (novembro), [quadro do Hub de Formas](https://drive.google.com/file/d/1m4sq6DZEKSOkkfgnweNk4J6SReiZWaFc/view) (junho), que traz valores e não deve ir para o board, [Bootcamp do Ecossistema](https://drive.google.com/file/d/1EG2QE9Y4ZAjNCJHB3HPqV7YzJt0BPRZq/view) (30/06/2026) e [Jornada Integrada da Produção](https://drive.google.com/file/d/1lehrWoBFIz_bnJVAGymULveRVxrv2CoH/view) (09/12/2025). As duas últimas são transcrições automáticas, com erros.
