# D19 — bc-2026-063-impactos-do-desenho.md

D19:L0001 | # Impactos do desenho de solução no BC-2026-063
D19:L0002 | PROPOSTA em 23/12/2026, a validar bloco a bloco. Três achados pesam mais: a data de 15/04/2027 para o SIGA operar, ainda a confirmar; a falta de estimativa de custo das duas alternativas; e o que o negócio espera das ondas.
D19:L0003 | ## Fontes adicionais
D19:L0004 | - F6 – Resumo executivo – Justificativa do SIGA como WMS do CD (mesmo texto de Projeto\_Guanxì.docx)
D19:L0005 | - F7 – Estudo Interfaces SAP x SIGA
D19:L0006 | - F8 – Matriz de interfaces SAP x SIGA
D19:L0007 | - F9 – Planejamento Projeto EWM SAP
D19:L0008 | - F10 – SteerCo PMO Projeto Guanxì, dezembro de 2026
D19:L0009 | - F11 – AD0 – Integração de Demanda e Planejamento no CD, V1 (documento e apresentação)
D19:L0010 | - F12 – Lote classificado, Split Valuation, Opções Importado x Nacional e Quadro Comparativo
D19:L0011 | - F13 – E-mails de 11/12, 14/12 e 15/12/2026 sobre o CD, o BPD GL28 e a decisão SIGA x EWM
D19:L0012 | - F14 – Estudo: funcionamento do SAP EWM básico, Reinaldo Ferreira Sima, 22/12/2026
D19:L0013 | - F15 – Documentação SAP EWM, com evidências do S/4HANA QAS, 23/12/2026
D19:L0014 | - F16 – Demais arquivos da pasta Documentações SAP EWM (apresentações, fluxogramas e roteiros de teste da SAP)
D19:L0015 | F1 a F5 seguem a lista da aba principal. F3 é o Estudo Detalhado SIGA + IM SAP.
D19:L0016 | ## Impactos sobre valor, custo e prazo
D19:L0017 | | # | Achado | Fonte | Impacto no BC | Seção |
D19:L0018 | | --- | --- | --- | --- | --- |
D19:L0019 | | 1 | O go-live de 15/04/2027 é do APS Import e da 1ª compra internacional via sistema. A documentação administrativa do CD é aprovada em mai/27, a 1ª carga chega em jun/27 e a operação do CD começa em ago/27 (data indicativa).
D19:L0020 | As premissas da Fase 1 citam “CD ativo, com inbound e outbound sistêmicos para compras internacionais” | F10 | Usuário, 23/12/2026: 15/04/2027, a princípio, a confirmar com os responsáveis; as compras nacionais vêm depois das internacionais. F10 prevê a 1ª carga em jun/27 e o nacional em ago/27.
D19:L0021 | Muda o prazo do MVP e o início da captura | 4.6, 4.9, 4.12 |
D19:L0022 | | 2 | O plano do EWM tem 20 semanas. Se começasse em 04/01/2027, terminaria em 21/05/2027 (CALCULADO): depois de 15/04, antes da 1ª carga em jun/27 | F9 | DESCONSIDERADO em 23/12/2026, a pedido do usuário: ainda não há estimativa válida do EWM. Não usar em comparação de prazo | 4.5, 4.6 |
D19:L0023 | | 3 | Custo de referência do EWM: 900 h × R$ 200 = R$ 180.000; com contingência de R$ 18.000, R$ 198.000; sem a fase de frete, R$ 184.800 | F9 | DESCONSIDERADO em 23/12/2026, a pedido do usuário: ainda não há estimativa válida do EWM (projeto e licença). Não usar em cálculo | 4.5 |
D19:L0024 | | 4 | O custo da integração SAP–SIGA (22 interfaces, middleware e testes) “ainda não foi estimado”. A adaptação dos módulos do SIGA também não tem estimativa | F6, F4 | Sem esse valor não há comparação econômica, ROI, VPL, TIR nem payback | 4.7, 4.8.1 |
D19:L0025 | | 5 | O SIGA é “sistema temporário”, com migração para o EWM sem data (F10); para F6, o EWM “continua como opção futura”; em 14/12 a TI registrou que o plano será discutido depois do go-live (F13) | F6, F10, F13 | RESOLVIDO em 23/12/2026: por diretriz de Reinaldo, a solução é definitiva, SIGA ou EWM, sem fase temporária.
D19:L0026 | O cenário com migração sai da análise. F10 ainda traz “temporário” e precisa ser alinhado no projeto | 4.5, 4.8.1, 4.11 |
D19:L0027 | | 6 | As funções previstas para a 1ª importação estão, em geral, no EWM básico, incluído na licença do S/4HANA. Documento de material criado por sistema externo pode contar na licença de acesso digital | Anexo EWM | A licença do EWM pode não ser custo evitado, e a do SIGA pode não ser zero.
D19:L0028 | A apresentação L0 da SAP de 2026 (F16) restringe o básico em carga, qualidade, exceções e indicadores, ao contrário de outros materiais da SAP. Confirmar com o contrato SAP | 4.5, 4.7 |
D19:L0029 | | 7 | As despesas do CD são cobradas por adicional único sobre o material movimentado (modelo Cost Plus) | F5, 09/10/2026 | O custo anual do SIGA entra na despesa do CD e chega às obras | 4.7, 4.10 |
D19:L0030 | | 8 | O CD atende só as obras e os materiais que ele define (Organização de Compras de Referência e LOF).
D19:L0031 | Modelo físico: 6.314 m², 7 docas e cerca de 4.725 posições palete na área do CD | F10, F11, F13 | Falta o volume (recebimentos, entregas, linhas e usuários por dia) para dimensionar coletores, equipe e benefícios | 4.4, 4.7, 4.8.2 |
D19:L0032 | ## Impactos sobre escopo e regras
D19:L0033 | | # | Achado | Fonte | Impacto no BC | Seção |
D19:L0034 | | --- | --- | --- | --- | --- |
D19:L0035 | | 9 | O SAP decide o lote e o SIGA obedece. A regra de saída varia: FIFO, FEFO ou por DI | F2, F3, F7, F12 | Regra de negócio a fechar antes do desenvolvimento | 4.4, 4.10 |
D19:L0036 | | 10 | A característica de origem tem dois valores (NACIONAL e IMPORTADO); a NF-e usa códigos de 0 a 8 | F2, F12, Anexo EWM | Validar com o Fiscal, para não refazer cadastro e integração | 4.11 |
D19:L0037 | | 11 | A matriz de 22 interfaces não tem interface dedicada para estorno após a contabilização nem para devolução da obra | F8 | DECIDIDO em 23/12/2026: os dois entram no go-live. A matriz de 22 interfaces precisa ser ampliada, e a estimativa da integração aumenta | 4.4, 4.7 |
D19:L0038 | | 12 | O BPD bloqueia novos movimentos quando o saldo diverge; F6 e F7 preveem conciliação diária com fila de análise | F2, F6, F7 | Um bloqueio indevido para a separação. Virar indicador e risco com dono | 4.8.2, 4.11 |
D19:L0039 | | 13 | O frete aparece em dois desenhos: TM Basic do SAP com ordem de frete (F3, F8) e AWARE (F2) | F2, F3, F8 | Define se as interfaces IF-15 e IF-16 entram no escopo | 4.4, 4.12 |
D19:L0040 | | 14 | O BPD afirma que não haverá planejamento automático; F11 propõe MRP PD com estratégia 40; F13 descreve MRP passivo; F10 cita MRP standard do SAP | F2, F10, F11, F13 | Fora do escopo do SIGA, mas afeta a previsão de volume. Registrar como dependência | 4.12 |
D19:L0041 | | 15 | Para SPE, o BPD usa STO intercompany; F11 usa pedido de compra e ordem de venda | F2, F11 | Muda o documento que chega ao SIGA na remessa de saída | 4.4, 4.12 |
D19:L0042 | | 16 | A integração física do CD com o Hub de Formas e a Fábrica de Kits está prevista para ago/27 no mesmo galpão | F1, F10 | DECIDIDO em 23/12/2026: o SIGA deste BC atende só o CD. Falta definir o fluxo de material entre o CD e a Fábrica de Kits | 4.4, 4.12 |
D19:L0043 | | 17 | O momento de lançar a entrada está em aberto (conferência ou armazenagem), assim como o tratamento da saída recusada pelo SAP com a carga já expedida | F7 | Contingência é condição para o go-live | 4.10, 4.11 |
D19:L0044 | | 18 | Middleware e contrato da interface não estão confirmados. O release observado em QAS é o S/4HANA 2023 (F15); produção não foi verificada | F2, F7, F15 | Dependência técnica que trava a estimativa do item 4 | 4.7, 4.12 |
D19:L0045 | ## Impactos sobre implantação
D19:L0046 | | # | Achado | Fonte | Impacto no BC | Seção |
D19:L0047 | | --- | --- | --- | --- | --- |
D19:L0048 | | 19 | A equipe do CD só é contratada em mar/27, e o recurso de gestão de mudança não tem encaminhamento | F1, F10 | Falta quem valide telas e receba treinamento antes de abr/27 | 4.11, 4.12 |
D19:L0049 | | 20 | Peso, dimensão e especificação de embalagem por material são pré-requisito de armazenagem e capacidade | F3 | Esforço de dados mestres a incluir no investimento, com dono | 4.7, 4.11 |
D19:L0050 | | 21 | O BPO Fiscal opera a partir de abr/27 ou de mai/27, conforme a página do SteerCo | F10 | Divergência de fonte a esclarecer; não altera o escopo do SIGA | 4.12 |
D19:L0051 | | 22 | O picking fracionado foi apontado como inevitável, mas não está na lista de áreas | F3 | DECIDIDO em 23/12/2026: separação fracionada e reabastecimento interno entram no go-live | 4.4 |
D19:L0052 | | 23 | O S/4HANA QAS tem o EWM instalado, mas nenhum depósito EWM configurado | F15 | A alternativa EWM parte de configuração nova. Considerar quando houver estimativa | 4.5 |
D19:L0053 | | 24 | O estudo propõe oito práticas do EWM básico para medir o SIGA; as respostas estão em aberto | F14 | Sem a régua respondida, não se sabe quanto do SIGA precisa ser construído, e o investimento não fecha | 4.4, 4.7 |
D19:L0054 | | 25 | Ondas entram no go-live. No EWM, ondas são função avançada, com licença adicional.
D19:L0055 | F6 lista a necessidade de ondas “que o SIGA não ofereça” como motivo para reavaliar o EWM | Usuário, 23/12/2026; F6, F14, F16 | Se a necessidade for a função de ondas completa, a alternativa EWM exige licença adicional (valor PENDENTE) e o SIGA precisa construí-la ou comprovar que a tem.
D19:L0056 | Ponto levado à imersão | 4.5, 4.7, 4.11 |
D19:L0057 | | 26 | Os entregáveis do plano do EWM (R$ 198.000, 20 semanas) não citam ondas, devolução, estorno nem reabastecimento | F9 | DESCONSIDERADO em 23/12/2026, a pedido do usuário. A estimativa futura do EWM deve cobrir o mesmo escopo do SIGA | 4.5 |
D19:L0058 | ## Requisitos do EWM
D19:L0059 | O catálogo de requisitos do SAP EWM standard, base para o desenvolvimento interno, está no [Anexo do BC-2026-063](https://claude.ai/artifact/J8Na4ykF3qX9n1ev8xkVJn).
