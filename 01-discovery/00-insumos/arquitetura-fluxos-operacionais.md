# Fluxos operacionais propostos para o Centro de Distribuição

**Atualização:** 24/12/2026  
**Status:** processos-alvo para validação com negócio, SAP e operação. O WMS CD é um produto independente; SIGA é apenas referência, não participante dos fluxos.

As [fontes e divergências](./analise-reuniao-e-materiais-2026-12-23.md) delimitam o que foi discutido na reunião, informado no BC e proposto pela UX. Nenhum fluxo abaixo comprova implementação ou contrato SAP homologado.

## 1. Demanda, compra e atendimento

```mermaid
flowchart LR
    A[Obras registram necessidades no ECOPAM/PAM] --> B[SAP consolida demanda e elegibilidade OCR/LOF]
    B --> C[Planejamento e análise de estoque e trânsito]
    C --> D{Atendimento ou reposição?}
    D -->|Atender obra| E[SAP gera documentos aprovados por cenário holding/SPE]
    E --> F[Delivery liberada para execução no WMS CD]
    D -->|Repor CD| G[Suprimentos executa compra no processo SAP]
    G --> H[APS Import no cenário de importação]
    G --> I[Compra nacional na etapa aprovada]
    H --> J[Documento SAP de recebimento esperado]
    I --> J
```

- Organização de Compras de Referência e LOF definem obras/materiais elegíveis. Cadastros, demanda e compras não são duplicados no CD.
- O CD como entidade compradora/fornecedor interno não significa que o operador WMS execute a compra. Definir RACI de Suprimentos, administradores CD e SAP/APS.
- MRP passivo, ausência de OC automática, PD/estratégia 40/PIRs do AD0 e MRP standard do PMO não foram harmonizados. O diagrama não escolhe parametrização nem automatismo.
- Definir documentos de atendimento por cenário: transferência holding e venda/SPE não são intercambiáveis. Não assumir uma STO para todos os casos.
- Visão comercial pode considerar trânsito; **picking só usa estoque físico elegível**. Confirmar comprometimentos, conversões e cálculo de disponibilidade.
- O local do painel de necessidade/estoque/trânsito e a jornada CD/SAP continuam em aberto.

## 2. Recebimento e armazenagem

```mermaid
sequenceDiagram
    participant SAP as SAP IM/MM e processo APS
    participant INT as Integração corporativa a definir
    participant CD as WMS CD independente
    participant OP as Operador no canal CD

    SAP->>INT: Mestres e documento esperado, itens/lotes e versão
    INT->>CD: Entrega mensagem correlacionada
    CD-->>INT: Aceite ou rejeição funcional do documento
    CD->>OP: Apresenta tarefa de conferência
    OP->>CD: Registra quantidade, lote, unidade e divergências
    CD->>OP: Gera/associa HU e etiqueta; orienta put-away
    OP->>CD: Lê HU e endereço e confirma tarefa
    CD->>INT: Solicita GR no marco aprovado e preserva pendência
    INT->>SAP: Solicita posting correlacionado
    SAP-->>INT: Retorna documento material ou erro
    INT-->>CD: Retorna resultado funcional SAP
    CD->>CD: Atualiza estado contábil integrado sem duplicidade
```

O exemplo posiciona o GR após put-away; **o evento definitivo continua a decidir** (conferência, armazenagem ou outro marco). Confirmação física, saldo disponível e contabilização são estados distintos. Um ACK de transporte não comprova o GR.

ASN do fornecedor não é premissa. Definir origem do pré-recebimento SAP, geração do lote e HU/SSCC, impressão/reimpressão e dados mínimos antes da tarefa. Layout, áreas intermediárias, capacidade e mistura de lotes devem ser validados no galpão real, sem fixar os números dos modelos de estudo.

Conferência cega e foto de avaria são propostas UX. Em divergência ou qualidade, segregar/bloquear conforme regra aprovada e encaminhar ao responsável; não disponibilizar estoque indevido nem alterar documento fiscal no WMS.

## 3. Separação, carga e liberação física

```mermaid
sequenceDiagram
    participant SAP as SAP SD/MM e Fiscal
    participant INT as Integração corporativa a definir
    participant CD as WMS CD independente
    participant OP as Operação do CD
    participant TRANS as Transporte AWARE/TM a definir

    SAP->>INT: Delivery liberada, itens/lotes e versão
    INT->>CD: Envia demanda de expedição
    CD-->>INT: Aceita ou rejeita documento/alteração
    Note over SAP,CD: Proposta inicial: lote SAP deve ser respeitado
    CD->>CD: Agrupa onda e cria tarefas conforme regra aprovada
    CD->>OP: Orienta picking, com ressuprimento quando necessário
    OP->>CD: Lê posição, HU/lote e quantidade; confirma packing/carga
    CD->>INT: Envia quantidades, lote, HU, volumes/pesos e solicitação GI
    INT->>SAP: Atualiza delivery e solicita posting
    SAP-->>INT: Confirma GI/documento material ou rejeita
    INT-->>CD: Retorna resultado
    alt GI confirmado
        SAP->>SAP: Executa faturamento e autorização fiscal
        SAP-->>INT: Informa status fiscal/liberação autorizada
        INT-->>CD: Disponibiliza evidência de liberação
        CD->>OP: Libera saída física se todos os controles estiverem válidos
        CD->>TRANS: Publica marco da carga/saída conforme contrato
    else GI rejeitado ou resultado desconhecido
        CD->>OP: Mantém carga pendente e aciona tratamento/contingência
    end
```

O contrato de status fiscal ainda precisa ser incluído/fechado. A ordem técnica GI/faturamento/NF-e depende do cenário SAP/Fiscal; a invariável proposta é **veículo não sair só porque está carregado**: exigir liberação fiscal autorizada ou contingência fiscal formalmente válida. Transporte pode ser planejado antes da carga; o diagrama não restringe sua agenda ao último evento.

- Lote/origem diferente da tarefa deve ser recusado; substituição exige autorização e atualização dos documentos, sem troca silenciosa para completar quantidade.
- Respeitar unidade/conversão e rastreio ao fracionar HU; recompor saldo/conteúdo sem duplicar comprometimentos.
- Definir ondas (agrupamento, corte, prioridade, liberação e cancelamento) e ressuprimento reserva → picking. O BC os informa no go-live; a reunião não detalha o comportamento.
- AWARE/TM/CD: definir quem agenda, monta carga, registra veículo/lacre, confirma saída e recebe POD. Não presumir que IF-15/IF-16 cubram todo o transporte.

## 4. Inventário e conciliação

1. CD abre escopo por posição/material/lote/HU, aplica política aprovada de bloqueio e controla eventos concorrentes.
2. Operador conta; diferença pode exigir recontagem. Aprovação respeita alçada e segregação de funções.
3. CD registra contagem, diferença aprovada e solicitação de ajuste correlacionada.
4. SAP contabiliza ou rejeita; CD mantém rastreio do resultado antes de encerrar a pendência integrada.
5. Conciliação compara SAP IM e CD por centro/depósito/material/lote/tipo de estoque, com corte temporal compatível e mensagens pendentes identificadas.
6. Diferença gera ocorrência com responsável, investigação e correção autorizada na origem. Não ajustar automaticamente um sistema para “bater” com o outro.

Mudanças exclusivamente físicas entre bins do mesmo depósito MM não geram por si só documento material. Alterações que afetem quantidade, lote, tipo de estoque, centro ou depósito exigem tratamento no SAP. Definir bloqueio/liberação da chave divergente, tolerâncias e prazos, sem presumir que o ledger SAP represente sempre a contagem física correta.

## 5. Devolução da obra e estorno após contabilização

São ciclos diferentes, **informados no BC como escopo de go-live**, ainda a detalhar e ratificar:

### Devolução física

1. Registrar solicitação/motivo e documento SAP/fiscal autorizado para o retorno, vinculado à origem quando aplicável.
2. Planejar coleta/retorno com o responsável pelo transporte.
3. Receber no CD com identificação de material, lote, origem, HU e quantidade; tratar falta de identificação como exceção, não atribuição arbitrária.
4. Segregar para conferência/inspeção; decidir liberação, bloqueio, reparo, descarte ou outra destinação aprovada.
5. Confirmar contabilização/documentos no SAP e reconciliar os efeitos. Material devolvido não retorna automaticamente ao saldo separável.

### Estorno pós-posting

1. Localizar documento/item/movimento original e seu estado físico, fiscal e contábil.
2. Validar autorização, dependências e sequência fiscal/logística de reversão no SAP, inclusive se a carga já saiu ou houve consumo.
3. Solicitar/receber reversão com correlação própria e referência ao original; manter estado pendente até confirmação.
4. Executar tarefas físicas compensatórias quando cabíveis, preservando histórico; não apagar o original nem “cancelar” só na tela CD.
5. Reconciliar saldos e documentos. Em timeout, confirmar se o estorno já foi lançado antes de repetir.

A matriz IF-01 a IF-22 não define interfaces dedicadas suficientes para esses ciclos. Acrescentar contratos de devolução e reversão sem atribuir novos IDs oficiais nesta documentação. Cancelamento antes do início da operação não substitui estorno depois da contabilização.

## 6. Exceções e recuperação

| Situação | Tratamento proposto |
|---|---|
| Alteração/cancelamento antes da execução | Validar chave/versão/estado e responder aceite ou rejeição funcional. |
| Alteração após início físico | Sinalizar conflito; resolver tarefas e documentos antes de aceitar nova versão. |
| Confirmação ou mensagem repetida | Recuperar resultado correlacionado; não criar segunda tarefa, GR, GI ou ajuste. |
| Timeout após envio ao SAP | Resultado desconhecido: consultar documento/referência antes de reenviar. |
| Falha permanente em uma mensagem | Atribuir responsável e estacionar para tratamento; não bloquear indefinidamente o processamento de todos os demais documentos. |
| Falta de rede no coletor | Retomar tarefa/confirmar resultado sem duplicar; execução offline depende de decisão específica. |
| Lote/HU/endereço errado ou estoque bloqueado | Impedir confirmação e registrar exceção acionável; revalidar restrições também na confirmação. |
| Falta/sobra ou avaria | Registrar motivo, quantidade e evidência exigida; separar responsabilidade fornecedor × armazém e efeitos SAP/Fiscal. |
| GI/GR rejeitado ou NF-e sem autorização | Manter estados e pendências visíveis; não gerar sucesso aparente nem liberar saída indevida. |
| Falha de impressão | Reimprimir identificador da HU existente com auditoria, sem gerar outra entrada ou nova HU involuntária. |

## 7. Critérios de validação de ponta a ponta

- CD opera sem chamar API/banco de negócio do SIGA; repositórios e releases independentes.
- Demanda, compra e MRP permanecem em SAP/ECOPAM/APS; documento de atendimento é válido no cenário holding/SPE.
- Carga inicial e mestres permitem correlação antes de executar tarefas.
- Retry/timeout e duas confirmações concorrentes não duplicam tarefa, reserva operacional, GR, GI, ajuste ou estorno.
- Picking rejeita lote/origem diferente e quantidade/unidade inválida, inclusive em HU fracionada.
- Onda, falta no picking e ressuprimento têm fluxo aprovado e não deixam estoque duplamente comprometido.
- Carga sem confirmação GI ou autorização/contingência fiscal não obtém liberação física indevida.
- Devolução parcial/total passa por destinação; estorno preserva original e reflete os dois lados.
- Contagem, reconciliação e mensagens em trânsito são explicáveis por documento/chave, com alçada e trilha de auditoria.
- Dispositivo retomado após queda e impressão repetida preservam identidade e resultado.
- Importação com dado faltante, incorreto ou duplicado é barrada ou posta em quarentena antes de gerar compra/entrada; carga com quantidade ou origem diferente da autorizada não fecha. Invariantes e técnicas de estresse em [princípio de redução de erros](./principio-reducao-de-erros.md).

As referências EWM 1FS/1FU/1FW/1FY/1G2/1V5/1V7/1V9 fornecem cenários de teste, não contratos SAP do CD já aprovados.

## 8. Descoberta e marcos

Na imersão, fechar perfil × ação × sistema, incluindo desejo de operador usar só o CD versus jornada SAP/CD; ASN/pré-recebimento; lote/FEFO/FIFO/DI; UX de exceções; fronteira transporte; rede/offline; hardware, impressão e layout.

Separar os marcos reportados de abril (APS Import/primeira compra), junho (primeira carga) e agosto (expansão indicativa). A data de prontidão WMS e seus critérios precisam de aprovação própria, conforme o [desenho](./desenho-solucao.md). Treinamento, suporte, contingência, dados saneados e ensaio de virada compõem a prontidão; código isolado não basta.

## 9. Referências

- [Desenho da solução](./desenho-solucao.md)
- [Fontes, timestamps e conflitos](./analise-reuniao-e-materiais-2026-12-23.md)
- [Matriz de interfaces histórica](<./Material/OneDrive/Importação e CD/4. Matriz de interfaces SAP x SIGA.xlsx>)
- [BPD GL28](<./Material/OneDrive/Importação e CD/SIGA para o CD/BPD_GL28_V1.5.docx>)
- [Aderência do SIGA](./analise-requisitos-cd-siga.md) e [evolução da imersão/UX](./analise-fluxo-e-imersao.md)
