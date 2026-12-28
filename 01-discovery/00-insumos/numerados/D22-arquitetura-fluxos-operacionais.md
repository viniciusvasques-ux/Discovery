# D22 — arquitetura-fluxos-operacionais.md

D22:L0001 | # Fluxos operacionais propostos para o Centro de Distribuição
D22:L0002 | **Atualização:** 24/12/2026
D22:L0003 | **Status:** processos-alvo para validação com negócio, SAP e operação. O WMS CD é um produto independente; SIGA é apenas referência, não participante dos fluxos.
D22:L0004 | As [fontes e divergências](./analise-reuniao-e-materiais-2026-12-23.md) delimitam o que foi discutido na reunião, informado no BC e proposto pela UX. Nenhum fluxo abaixo comprova implementação ou contrato SAP homologado.
D22:L0005 | ## 1. Demanda, compra e atendimento
D22:L0006 | ```mermaid
D22:L0007 | flowchart LR
D22:L0008 | A[Obras registram necessidades no ECOPAM/PAM] --> B[SAP consolida demanda e elegibilidade OCR/LOF]
D22:L0009 | B --> C[Planejamento e análise de estoque e trânsito]
D22:L0010 | C --> D{Atendimento ou reposição?}
D22:L0011 | D -->|Atender obra| E[SAP gera documentos aprovados por cenário holding/SPE]
D22:L0012 | E --> F[Delivery liberada para execução no WMS CD]
D22:L0013 | D -->|Repor CD| G[Suprimentos executa compra no processo SAP]
D22:L0014 | G --> H[APS Import no cenário de importação]
D22:L0015 | G --> I[Compra nacional na etapa aprovada]
D22:L0016 | H --> J[Documento SAP de recebimento esperado]
D22:L0017 | I --> J
D22:L0018 | ```
D22:L0019 | - Organização de Compras de Referência e LOF definem obras/materiais elegíveis. Cadastros, demanda e compras não são duplicados no CD.
D22:L0020 | - O CD como entidade compradora/fornecedor interno não significa que o operador WMS execute a compra. Definir RACI de Suprimentos, administradores CD e SAP/APS.
D22:L0021 | - MRP passivo, ausência de OC automática, PD/estratégia 40/PIRs do AD0 e MRP standard do PMO não foram harmonizados. O diagrama não escolhe parametrização nem automatismo.
D22:L0022 | - Definir documentos de atendimento por cenário: transferência holding e venda/SPE não são intercambiáveis. Não assumir uma STO para todos os casos.
D22:L0023 | - Visão comercial pode considerar trânsito; **picking só usa estoque físico elegível**. Confirmar comprometimentos, conversões e cálculo de disponibilidade.
D22:L0024 | - O local do painel de necessidade/estoque/trânsito e a jornada CD/SAP continuam em aberto.
D22:L0025 | ## 2. Recebimento e armazenagem
D22:L0026 | ```mermaid
D22:L0027 | sequenceDiagram
D22:L0028 | participant SAP as SAP IM/MM e processo APS
D22:L0029 | participant INT as Integração corporativa a definir
D22:L0030 | participant CD as WMS CD independente
D22:L0031 | participant OP as Operador no canal CD
D22:L0032 | SAP->>INT: Mestres e documento esperado, itens/lotes e versão
D22:L0033 | INT->>CD: Entrega mensagem correlacionada
D22:L0034 | CD-->>INT: Aceite ou rejeição funcional do documento
D22:L0035 | CD->>OP: Apresenta tarefa de conferência
D22:L0036 | OP->>CD: Registra quantidade, lote, unidade e divergências
D22:L0037 | CD->>OP: Gera/associa HU e etiqueta; orienta put-away
D22:L0038 | OP->>CD: Lê HU e endereço e confirma tarefa
D22:L0039 | CD->>INT: Solicita GR no marco aprovado e preserva pendência
D22:L0040 | INT->>SAP: Solicita posting correlacionado
D22:L0041 | SAP-->>INT: Retorna documento material ou erro
D22:L0042 | INT-->>CD: Retorna resultado funcional SAP
D22:L0043 | CD->>CD: Atualiza estado contábil integrado sem duplicidade
D22:L0044 | ```
D22:L0045 | O exemplo posiciona o GR após put-away; **o evento definitivo continua a decidir** (conferência, armazenagem ou outro marco). Confirmação física, saldo disponível e contabilização são estados distintos. Um ACK de transporte não comprova o GR.
D22:L0046 | ASN do fornecedor não é premissa. Definir origem do pré-recebimento SAP, geração do lote e HU/SSCC, impressão/reimpressão e dados mínimos antes da tarefa. Layout, áreas intermediárias, capacidade e mistura de lotes devem ser validados no galpão real, sem fixar os números dos modelos de estudo.
D22:L0047 | Conferência cega e foto de avaria são propostas UX. Em divergência ou qualidade, segregar/bloquear conforme regra aprovada e encaminhar ao responsável; não disponibilizar estoque indevido nem alterar documento fiscal no WMS.
D22:L0048 | ## 3. Separação, carga e liberação física
D22:L0049 | ```mermaid
D22:L0050 | sequenceDiagram
D22:L0051 | participant SAP as SAP SD/MM e Fiscal
D22:L0052 | participant INT as Integração corporativa a definir
D22:L0053 | participant CD as WMS CD independente
D22:L0054 | participant OP as Operação do CD
D22:L0055 | participant TRANS as Transporte AWARE/TM a definir
D22:L0056 | SAP->>INT: Delivery liberada, itens/lotes e versão
D22:L0057 | INT->>CD: Envia demanda de expedição
D22:L0058 | CD-->>INT: Aceita ou rejeita documento/alteração
D22:L0059 | Note over SAP,CD: Proposta inicial: lote SAP deve ser respeitado
D22:L0060 | CD->>CD: Agrupa onda e cria tarefas conforme regra aprovada
D22:L0061 | CD->>OP: Orienta picking, com ressuprimento quando necessário
D22:L0062 | OP->>CD: Lê posição, HU/lote e quantidade; confirma packing/carga
D22:L0063 | CD->>INT: Envia quantidades, lote, HU, volumes/pesos e solicitação GI
D22:L0064 | INT->>SAP: Atualiza delivery e solicita posting
D22:L0065 | SAP-->>INT: Confirma GI/documento material ou rejeita
D22:L0066 | INT-->>CD: Retorna resultado
D22:L0067 | alt GI confirmado
D22:L0068 | SAP->>SAP: Executa faturamento e autorização fiscal
D22:L0069 | SAP-->>INT: Informa status fiscal/liberação autorizada
D22:L0070 | INT-->>CD: Disponibiliza evidência de liberação
D22:L0071 | CD->>OP: Libera saída física se todos os controles estiverem válidos
D22:L0072 | CD->>TRANS: Publica marco da carga/saída conforme contrato
D22:L0073 | else GI rejeitado ou resultado desconhecido
D22:L0074 | CD->>OP: Mantém carga pendente e aciona tratamento/contingência
D22:L0075 | end
D22:L0076 | ```
D22:L0077 | O contrato de status fiscal ainda precisa ser incluído/fechado. A ordem técnica GI/faturamento/NF-e depende do cenário SAP/Fiscal; a invariável proposta é **veículo não sair só porque está carregado**: exigir liberação fiscal autorizada ou contingência fiscal formalmente válida.
D22:L0078 | Transporte pode ser planejado antes da carga; o diagrama não restringe sua agenda ao último evento.
D22:L0079 | - Lote/origem diferente da tarefa deve ser recusado; substituição exige autorização e atualização dos documentos, sem troca silenciosa para completar quantidade.
D22:L0080 | - Respeitar unidade/conversão e rastreio ao fracionar HU; recompor saldo/conteúdo sem duplicar comprometimentos.
D22:L0081 | - Definir ondas (agrupamento, corte, prioridade, liberação e cancelamento) e ressuprimento reserva → picking. O BC os informa no go-live; a reunião não detalha o comportamento.
D22:L0082 | - AWARE/TM/CD: definir quem agenda, monta carga, registra veículo/lacre, confirma saída e recebe POD. Não presumir que IF-15/IF-16 cubram todo o transporte.
D22:L0083 | ## 4. Inventário e conciliação
D22:L0084 | 1. CD abre escopo por posição/material/lote/HU, aplica política aprovada de bloqueio e controla eventos concorrentes.
D22:L0085 | 2. Operador conta; diferença pode exigir recontagem. Aprovação respeita alçada e segregação de funções.
D22:L0086 | 3. CD registra contagem, diferença aprovada e solicitação de ajuste correlacionada.
D22:L0087 | 4. SAP contabiliza ou rejeita; CD mantém rastreio do resultado antes de encerrar a pendência integrada.
D22:L0088 | 5. Conciliação compara SAP IM e CD por centro/depósito/material/lote/tipo de estoque, com corte temporal compatível e mensagens pendentes identificadas.
D22:L0089 | 6. Diferença gera ocorrência com responsável, investigação e correção autorizada na origem. Não ajustar automaticamente um sistema para “bater” com o outro.
D22:L0090 | Mudanças exclusivamente físicas entre bins do mesmo depósito MM não geram por si só documento material. Alterações que afetem quantidade, lote, tipo de estoque, centro ou depósito exigem tratamento no SAP.
D22:L0091 | Definir bloqueio/liberação da chave divergente, tolerâncias e prazos, sem presumir que o ledger SAP represente sempre a contagem física correta.
D22:L0092 | ## 5. Devolução da obra e estorno após contabilização
D22:L0093 | São ciclos diferentes, **informados no BC como escopo de go-live**, ainda a detalhar e ratificar:
D22:L0094 | ### Devolução física
D22:L0095 | 1. Registrar solicitação/motivo e documento SAP/fiscal autorizado para o retorno, vinculado à origem quando aplicável.
D22:L0096 | 2. Planejar coleta/retorno com o responsável pelo transporte.
D22:L0097 | 3. Receber no CD com identificação de material, lote, origem, HU e quantidade; tratar falta de identificação como exceção, não atribuição arbitrária.
D22:L0098 | 4. Segregar para conferência/inspeção; decidir liberação, bloqueio, reparo, descarte ou outra destinação aprovada.
D22:L0099 | 5. Confirmar contabilização/documentos no SAP e reconciliar os efeitos. Material devolvido não retorna automaticamente ao saldo separável.
D22:L0100 | ### Estorno pós-posting
D22:L0101 | 1. Localizar documento/item/movimento original e seu estado físico, fiscal e contábil.
D22:L0102 | 2. Validar autorização, dependências e sequência fiscal/logística de reversão no SAP, inclusive se a carga já saiu ou houve consumo.
D22:L0103 | 3. Solicitar/receber reversão com correlação própria e referência ao original; manter estado pendente até confirmação.
D22:L0104 | 4. Executar tarefas físicas compensatórias quando cabíveis, preservando histórico; não apagar o original nem “cancelar” só na tela CD.
D22:L0105 | 5. Reconciliar saldos e documentos. Em timeout, confirmar se o estorno já foi lançado antes de repetir.
D22:L0106 | A matriz IF-01 a IF-22 não define interfaces dedicadas suficientes para esses ciclos. Acrescentar contratos de devolução e reversão sem atribuir novos IDs oficiais nesta documentação. Cancelamento antes do início da operação não substitui estorno depois da contabilização.
D22:L0107 | ## 6. Exceções e recuperação
D22:L0108 | | Situação | Tratamento proposto |
D22:L0109 | |---|---|
D22:L0110 | | Alteração/cancelamento antes da execução | Validar chave/versão/estado e responder aceite ou rejeição funcional. |
D22:L0111 | | Alteração após início físico | Sinalizar conflito; resolver tarefas e documentos antes de aceitar nova versão. |
D22:L0112 | | Confirmação ou mensagem repetida | Recuperar resultado correlacionado; não criar segunda tarefa, GR, GI ou ajuste. |
D22:L0113 | | Timeout após envio ao SAP | Resultado desconhecido: consultar documento/referência antes de reenviar. |
D22:L0114 | | Falha permanente em uma mensagem | Atribuir responsável e estacionar para tratamento; não bloquear indefinidamente o processamento de todos os demais documentos. |
D22:L0115 | | Falta de rede no coletor | Retomar tarefa/confirmar resultado sem duplicar; execução offline depende de decisão específica. |
D22:L0116 | | Lote/HU/endereço errado ou estoque bloqueado | Impedir confirmação e registrar exceção acionável; revalidar restrições também na confirmação. |
D22:L0117 | | Falta/sobra ou avaria | Registrar motivo, quantidade e evidência exigida; separar responsabilidade fornecedor × armazém e efeitos SAP/Fiscal. |
D22:L0118 | | GI/GR rejeitado ou NF-e sem autorização | Manter estados e pendências visíveis; não gerar sucesso aparente nem liberar saída indevida. |
D22:L0119 | | Falha de impressão | Reimprimir identificador da HU existente com auditoria, sem gerar outra entrada ou nova HU involuntária. |
D22:L0120 | ## 7. Critérios de validação de ponta a ponta
D22:L0121 | - CD opera sem chamar API/banco de negócio do SIGA; repositórios e releases independentes.
D22:L0122 | - Demanda, compra e MRP permanecem em SAP/ECOPAM/APS; documento de atendimento é válido no cenário holding/SPE.
D22:L0123 | - Carga inicial e mestres permitem correlação antes de executar tarefas.
D22:L0124 | - Retry/timeout e duas confirmações concorrentes não duplicam tarefa, reserva operacional, GR, GI, ajuste ou estorno.
D22:L0125 | - Picking rejeita lote/origem diferente e quantidade/unidade inválida, inclusive em HU fracionada.
D22:L0126 | - Onda, falta no picking e ressuprimento têm fluxo aprovado e não deixam estoque duplamente comprometido.
D22:L0127 | - Carga sem confirmação GI ou autorização/contingência fiscal não obtém liberação física indevida.
D22:L0128 | - Devolução parcial/total passa por destinação; estorno preserva original e reflete os dois lados.
D22:L0129 | - Contagem, reconciliação e mensagens em trânsito são explicáveis por documento/chave, com alçada e trilha de auditoria.
D22:L0130 | - Dispositivo retomado após queda e impressão repetida preservam identidade e resultado.
D22:L0131 | - Importação com dado faltante, incorreto ou duplicado é barrada ou posta em quarentena antes de gerar compra/entrada; carga com quantidade ou origem diferente da autorizada não fecha. Invariantes e técnicas de estresse em [princípio de redução de erros](./principio-reducao-de-erros.md).
D22:L0132 | As referências EWM 1FS/1FU/1FW/1FY/1G2/1V5/1V7/1V9 fornecem cenários de teste, não contratos SAP do CD já aprovados.
D22:L0133 | ## 8. Descoberta e marcos
D22:L0134 | Na imersão, fechar perfil × ação × sistema, incluindo desejo de operador usar só o CD versus jornada SAP/CD; ASN/pré-recebimento; lote/FEFO/FIFO/DI; UX de exceções; fronteira transporte; rede/offline; hardware, impressão e layout.
D22:L0135 | Separar os marcos reportados de abril (APS Import/primeira compra), junho (primeira carga) e agosto (expansão indicativa). A data de prontidão WMS e seus critérios precisam de aprovação própria, conforme o [desenho](./desenho-solucao.md).
D22:L0136 | Treinamento, suporte, contingência, dados saneados e ensaio de virada compõem a prontidão; código isolado não basta.
D22:L0137 | ## 9. Referências
D22:L0138 | - [Desenho da solução](./desenho-solucao.md)
D22:L0139 | - [Fontes, timestamps e conflitos](./analise-reuniao-e-materiais-2026-12-23.md)
D22:L0140 | - [Matriz de interfaces histórica](<./Material/OneDrive/Importação e CD/4. Matriz de interfaces SAP x SIGA.xlsx>)
D22:L0141 | - [BPD GL28](<./Material/OneDrive/Importação e CD/SIGA para o CD/BPD_GL28_V1.5.docx>)
D22:L0142 | - [Aderência do SIGA](./analise-requisitos-cd-siga.md) e [evolução da imersão/UX](./analise-fluxo-e-imersao.md)
