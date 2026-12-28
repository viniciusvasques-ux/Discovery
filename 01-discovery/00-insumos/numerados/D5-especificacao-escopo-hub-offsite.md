# D5 — especificacao-escopo-hub-offsite.md

D5:L0001 | # Especificação de Escopo: Sistema de Centro de Distribuição (Hub Offsite)
D5:L0002 | **Contexto:** Ecossistema Industrializado MRV&CO (integrado ao Portal 360, Obra 360, SIGA/SIGA Me e SAP).
D5:L0003 | **Modelo Operacional:** O CD atua estritamente como **nó de custódia e movimentação** (recebe, armazena, controla e despacha). Decisões de compra, negociação comercial, engenharia de kits e dosagem industrial permanecem nos sistemas de origem (Suprimentos/ERP, Fábrica de Kits e Usina de Concreto).
D5:L0004 | ---
D5:L0005 | ## 1. Personas Envolvidas e Responsabilidades
D5:L0006 | A arquitetura de perfis (RBAC) separa a execução física em pátio da governança de saldo e da gestão de exceções:
D5:L0007 | | Persona | Ambiente / Interface | Papel Principal | Tarefas Previstas no Sistema |
D5:L0008 | | :--- | :--- | :--- | :--- |
D5:L0009 | | **Portaria / Agendamento (YMS)** | Web Desktop / Tablet | Controle de acesso e docas | Validar janela de entrega agendada; fazer *check-in* de veículo/motorista; vincular chave da NF-e/ASN; direcionar para doca ou pátio externo. |
D5:L0010 | | **Conferente de Recebimento** | Coletor (RF) / App Mobile (*SIGA Me*) | Validação de entrada | Executar conferência cega (sem ver quantidade da NF); registrar faltas, sobras ou avarias com evidência fotográfica; gerar/bipar etiquetas de palete (LPN). |
D5:L0011 | | **Operador de Movimentação / Empilhadeira** | Coletor Veicular (VMT) / Mobile | Movimentação física | Executar tarefas de armazenagem (*put-away*) nos endereços sugeridos; realizar ressuprimento interno (pulmão → *picking*); mover cargas para *staging*. |
D5:L0012 | | **Separador (*Picker*)** | Coletor (RF) / App Mobile | Coleta e unitarização | Atender listas/ondas de separação (*pick-up*); bipar endereço, item e lote; criar novos paletes (LPN) quando não houver; levar volumes à área de saída. |
D5:L0013 | | **Conferente de Expedição** | Coletor (RF) / Tablet | Auditoria e embarque | Validar volumes separados contra o romaneio/*packing list*; registrar lacre/veículo; confirmar embarque e baixa de custódia; acompanhar emissão de nota de transporte. |
D5:L0014 | | **Inventariante / Controlador de Estoque** | Coletor (RF) / Web Desktop | Integridade de saldo | Executar inventários rotativos (contagem cíclica); bloquear/desbloquear endereços ou lotes; consolidar/desunitarizar paletes; tratar itens em quarentena. |
D5:L0015 | | **Supervisor do CD** | Web Desktop (Dashboard) | Governança e exceções | Monitorar ocupação de docas, fila de expedição e acuracidade; aprovar ajustes de inventário e avarias; encaminhar divergências fiscais/físicas ao ERP/Suprimentos. |
D5:L0016 | | **Atores Externos (Integração)** | Portal 360 / Obra 360 / SAP | Origem e destino | **Suprimentos:** envia PO/ASN e trata divergências comerciais. **Obra 360:** puxa demanda e confirma chegada/rejeição (POD). **SAP:** processa entrada fiscal definitiva e títulos. |
D5:L0017 | ---
D5:L0018 | ## 2. Tarefas Previstas por Etapa do Fluxo
D5:L0019 | ### 2.1. Pré-Recebimento e Chegada (*Inbound*)
D5:L0020 | * **Visibilidade de chegada de compras:** Painel de entregas previstas alimentado via ASN (Aviso Prévio de Embarque) e XML da NF-e enviados pelos sistemas externos.
D5:L0021 | * **Validação prévia e janela de doca:** Bloqueio de agendamento caso haja divergência fiscal entre Pedido de Compra (PO) e XML, ou falta de capacidade na doca.
D5:L0022 | * **Check-in de pátio:** Registro de chegada, vinculação de placa/motorista/documento e emissão de senha de atracação.
D5:L0023 | ### 2.2. Recebimento e Entrada
D5:L0024 | * **Conferência cega:** Contagem física via leitura de código de barras/QR Code, ocultando a quantidade declarada na NF para evitar vícios de conferência.
D5:L0025 | * **Entrada de NF (fronteira fiscal):** Confirmação do recebimento físico e disparo do evento para o ERP/SAP efetuar o *three-way match* e a entrada fiscal definitiva.
D5:L0026 | * **Tratamento de exceções na entrada:** Em caso de falta, sobra, avaria ou divergência de lote/validade, o saldo entra automaticamente em status `QUARENTENA/DIVERGENCIA` com notificação ao gestor externo.
D5:L0027 | * **Geração de LPN (Unitarização):** Etiquetagem de cada palete recebido como uma unidade rastreável única dentro do CD.
D5:L0028 | ### 2.3. Organização e Armazenagem (*Put-away*)
D5:L0029 | * **Indicação automática de posição:** O sistema sugere o endereço WMS (rua/módulo/nível/vão ou pátio externo) considerando família do material, peso/volume, giro (Curva ABC) e incompatibilidade física.
D5:L0030 | * **Aviso/Liberação para área de fluxo:** Transferência de custódia lógica da doca de recebimento para o endereço definitivo ou diretamente para *staging* (*cross-docking* quando já houver reserva).
D5:L0031 | * **Ressuprimento interno:** Geração automática de tarefas para descer paletes do pulmão (aéreo) para o nível de *picking* (solo) antes da ruptura.
D5:L0032 | ### 2.4. Gestão e Análise de Estoque
D5:L0033 | * **Visibilidade de saldos:** Consulta em tempo real segmentada por **Disponível (Livre)**, **Reservado (comprometido com obra/OS)** e **Bloqueado (avaria/quarentena/inventário)**.
D5:L0034 | * **Inventário rotativo (contagem cíclica):** Bloqueio temporário de posições para auditoria sem interromper o restante da operação.
D5:L0035 | * **Movimentações internas:** Transferência entre endereços, reendereçamento, consolidação de paletes fracionados e desunitarização.
D5:L0036 | ### 2.5. Separação, Saída e Transporte (*Outbound*)
D5:L0037 | * **Pick-up / Separação:** Atendimento de reservas e solicitações de retirada via listas de separação otimizadas por rota de corredor.
D5:L0038 | * **Criação de palete na saída:** Função para unitarizar itens avulsos ou fracionados em um novo LPN vinculado ao destino/obra quando não houver palete fechado.
D5:L0039 | * **Preparação de saída e romaneio:** Consolidação na área de *staging*, conferência final de embarque e emissão do *Packing List* / romaneio de carga.
D5:L0040 | * **Nota de transporte:** Integração para emissão e vínculo de NF-e de remessa/transferência e documentos de transporte (CT-e / MDF-e).
D5:L0041 | * **Acompanhamento de chegada (POD):** Monitoramento do status de trânsito até a confirmação de recebimento na obra/destino, incluindo registro de prova de entrega (canhoto/assinatura).
D5:L0042 | ### 2.6. Logística Reversa e Contingência
D5:L0043 | * **Retorno e devolução:** Entrada controlada de sobras de obra, cargas rejeitadas ou ativos retornáveis (ex.: fôrmas de alumínio com necessidade de manutenção).
D5:L0044 | * **Contingência offline:** Registro local de bipagens em coletores durante queda de rede no pátio, com fila de sincronização e reconciliação retroativa junto ao ERP/SAP.
D5:L0045 | ---
D5:L0046 | ## 3. Itens Importantes e Regras de Negócio Críticas
D5:L0047 | 1. **Separação de Custódia por Regime de Material:**
D5:L0048 | Mesmo sem função fabril no CD, o sistema precisa distinguir no endereço:
D5:L0049 | * **Ativos retornáveis / serializados** (ex.: fôrmas e escoramentos do SIGA, com histórico de avaria).
D5:L0050 | * **Lotes fechados / kits por destino** (vinculados a uma unidade habitacional/PEP específico).
D5:L0051 | * **Insumos consumíveis / livres** (controlados por saldo, lote e validade).
D5:L0052 | 2. **Controle de Lote, Validade (FEFO) e Tonalidade/Calibre:**
D5:L0053 | Materiais com validade crítica (cimento, argamassas, aditivos) exigem expedição via **FEFO** (*First Expired, First Out*). Revestimentos e pisos exigem amarração de lote/tonalidade para evitar diferenças visuais na obra.
D5:L0054 | 3. **Conversão de Unidades de Medida (UOM):**
D5:L0055 | O sistema deve suportar múltiplos fatores de conversão para o mesmo SKU (ex.: recebido em *palete* ou *tonelada*, armazenado em *caixa/m²*, separado e expedido em *peça/saco*).
D5:L0056 | 4. **Fronteira Clara com Sistemas Externos (Contrato de Eventos):**
D5:L0057 | O CD não decide *o quê* nem *quanto* comprar. A integração deve operar por eventos imutáveis (`RECEBIDO`, `RECEBIDO_COM_RESSALVA`, `ENDERECADO`, `RESERVADO`, `EXPEDIDO`, `AVARIADO_EM_CUSTODIA`, `DIVERGENCIA_INVENTARIO`).
D5:L0058 | 5. **Usabilidade para Operação de Pátio (*SIGA Me* / RF):**
D5:L0059 | Interfaces móveis devem priorizar contraste para leitura sob sol, botões amplos para uso com luvas/mãos ocupadas, fluxo linear de bipagem e operação *offline-first*.
D5:L0060 | 6. **Trilha de Auditoria Completa:**
D5:L0061 | Toda movimentação e exceção precisa registrar **quem**, **quando**, **qual LPN/lote**, **endereço origem/destino**, **documento/PEP vinculado** e **evidência** (foto ou assinatura digital).
