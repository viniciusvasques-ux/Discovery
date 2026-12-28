# Especificação de Escopo: Sistema de Centro de Distribuição (Hub Offsite)

**Contexto:** Ecossistema Industrializado MRV&CO (integrado ao Portal 360, Obra 360, SIGA/SIGA Me e SAP).  
**Modelo Operacional:** O CD atua estritamente como **nó de custódia e movimentação** (recebe, armazena, controla e despacha). Decisões de compra, negociação comercial, engenharia de kits e dosagem industrial permanecem nos sistemas de origem (Suprimentos/ERP, Fábrica de Kits e Usina de Concreto).

---

## 1. Personas Envolvidas e Responsabilidades

A arquitetura de perfis (RBAC) separa a execução física em pátio da governança de saldo e da gestão de exceções:

| Persona | Ambiente / Interface | Papel Principal | Tarefas Previstas no Sistema |
| :--- | :--- | :--- | :--- |
| **Portaria / Agendamento (YMS)** | Web Desktop / Tablet | Controle de acesso e docas | Validar janela de entrega agendada; fazer *check-in* de veículo/motorista; vincular chave da NF-e/ASN; direcionar para doca ou pátio externo. |
| **Conferente de Recebimento** | Coletor (RF) / App Mobile (*SIGA Me*) | Validação de entrada | Executar conferência cega (sem ver quantidade da NF); registrar faltas, sobras ou avarias com evidência fotográfica; gerar/bipar etiquetas de palete (LPN). |
| **Operador de Movimentação / Empilhadeira** | Coletor Veicular (VMT) / Mobile | Movimentação física | Executar tarefas de armazenagem (*put-away*) nos endereços sugeridos; realizar ressuprimento interno (pulmão → *picking*); mover cargas para *staging*. |
| **Separador (*Picker*)** | Coletor (RF) / App Mobile | Coleta e unitarização | Atender listas/ondas de separação (*pick-up*); bipar endereço, item e lote; criar novos paletes (LPN) quando não houver; levar volumes à área de saída. |
| **Conferente de Expedição** | Coletor (RF) / Tablet | Auditoria e embarque | Validar volumes separados contra o romaneio/*packing list*; registrar lacre/veículo; confirmar embarque e baixa de custódia; acompanhar emissão de nota de transporte. |
| **Inventariante / Controlador de Estoque** | Coletor (RF) / Web Desktop | Integridade de saldo | Executar inventários rotativos (contagem cíclica); bloquear/desbloquear endereços ou lotes; consolidar/desunitarizar paletes; tratar itens em quarentena. |
| **Supervisor do CD** | Web Desktop (Dashboard) | Governança e exceções | Monitorar ocupação de docas, fila de expedição e acuracidade; aprovar ajustes de inventário e avarias; encaminhar divergências fiscais/físicas ao ERP/Suprimentos. |
| **Atores Externos (Integração)** | Portal 360 / Obra 360 / SAP | Origem e destino | **Suprimentos:** envia PO/ASN e trata divergências comerciais. **Obra 360:** puxa demanda e confirma chegada/rejeição (POD). **SAP:** processa entrada fiscal definitiva e títulos. |

---

## 2. Tarefas Previstas por Etapa do Fluxo

### 2.1. Pré-Recebimento e Chegada (*Inbound*)
* **Visibilidade de chegada de compras:** Painel de entregas previstas alimentado via ASN (Aviso Prévio de Embarque) e XML da NF-e enviados pelos sistemas externos.
* **Validação prévia e janela de doca:** Bloqueio de agendamento caso haja divergência fiscal entre Pedido de Compra (PO) e XML, ou falta de capacidade na doca.
* **Check-in de pátio:** Registro de chegada, vinculação de placa/motorista/documento e emissão de senha de atracação.

### 2.2. Recebimento e Entrada
* **Conferência cega:** Contagem física via leitura de código de barras/QR Code, ocultando a quantidade declarada na NF para evitar vícios de conferência.
* **Entrada de NF (fronteira fiscal):** Confirmação do recebimento físico e disparo do evento para o ERP/SAP efetuar o *three-way match* e a entrada fiscal definitiva.
* **Tratamento de exceções na entrada:** Em caso de falta, sobra, avaria ou divergência de lote/validade, o saldo entra automaticamente em status `QUARENTENA/DIVERGENCIA` com notificação ao gestor externo.
* **Geração de LPN (Unitarização):** Etiquetagem de cada palete recebido como uma unidade rastreável única dentro do CD.

### 2.3. Organização e Armazenagem (*Put-away*)
* **Indicação automática de posição:** O sistema sugere o endereço WMS (rua/módulo/nível/vão ou pátio externo) considerando família do material, peso/volume, giro (Curva ABC) e incompatibilidade física.
* **Aviso/Liberação para área de fluxo:** Transferência de custódia lógica da doca de recebimento para o endereço definitivo ou diretamente para *staging* (*cross-docking* quando já houver reserva).
* **Ressuprimento interno:** Geração automática de tarefas para descer paletes do pulmão (aéreo) para o nível de *picking* (solo) antes da ruptura.

### 2.4. Gestão e Análise de Estoque
* **Visibilidade de saldos:** Consulta em tempo real segmentada por **Disponível (Livre)**, **Reservado (comprometido com obra/OS)** e **Bloqueado (avaria/quarentena/inventário)**.
* **Inventário rotativo (contagem cíclica):** Bloqueio temporário de posições para auditoria sem interromper o restante da operação.
* **Movimentações internas:** Transferência entre endereços, reendereçamento, consolidação de paletes fracionados e desunitarização.

### 2.5. Separação, Saída e Transporte (*Outbound*)
* **Pick-up / Separação:** Atendimento de reservas e solicitações de retirada via listas de separação otimizadas por rota de corredor.
* **Criação de palete na saída:** Função para unitarizar itens avulsos ou fracionados em um novo LPN vinculado ao destino/obra quando não houver palete fechado.
* **Preparação de saída e romaneio:** Consolidação na área de *staging*, conferência final de embarque e emissão do *Packing List* / romaneio de carga.
* **Nota de transporte:** Integração para emissão e vínculo de NF-e de remessa/transferência e documentos de transporte (CT-e / MDF-e).
* **Acompanhamento de chegada (POD):** Monitoramento do status de trânsito até a confirmação de recebimento na obra/destino, incluindo registro de prova de entrega (canhoto/assinatura).

### 2.6. Logística Reversa e Contingência
* **Retorno e devolução:** Entrada controlada de sobras de obra, cargas rejeitadas ou ativos retornáveis (ex.: fôrmas de alumínio com necessidade de manutenção).
* **Contingência offline:** Registro local de bipagens em coletores durante queda de rede no pátio, com fila de sincronização e reconciliação retroativa junto ao ERP/SAP.

---

## 3. Itens Importantes e Regras de Negócio Críticas

1. **Separação de Custódia por Regime de Material:**
   Mesmo sem função fabril no CD, o sistema precisa distinguir no endereço:
   * **Ativos retornáveis / serializados** (ex.: fôrmas e escoramentos do SIGA, com histórico de avaria).
   * **Lotes fechados / kits por destino** (vinculados a uma unidade habitacional/PEP específico).
   * **Insumos consumíveis / livres** (controlados por saldo, lote e validade).

2. **Controle de Lote, Validade (FEFO) e Tonalidade/Calibre:**
   Materiais com validade crítica (cimento, argamassas, aditivos) exigem expedição via **FEFO** (*First Expired, First Out*). Revestimentos e pisos exigem amarração de lote/tonalidade para evitar diferenças visuais na obra.

3. **Conversão de Unidades de Medida (UOM):**
   O sistema deve suportar múltiplos fatores de conversão para o mesmo SKU (ex.: recebido em *palete* ou *tonelada*, armazenado em *caixa/m²*, separado e expedido em *peça/saco*).

4. **Fronteira Clara com Sistemas Externos (Contrato de Eventos):**
   O CD não decide *o quê* nem *quanto* comprar. A integração deve operar por eventos imutáveis (`RECEBIDO`, `RECEBIDO_COM_RESSALVA`, `ENDERECADO`, `RESERVADO`, `EXPEDIDO`, `AVARIADO_EM_CUSTODIA`, `DIVERGENCIA_INVENTARIO`).

5. **Usabilidade para Operação de Pátio (*SIGA Me* / RF):**
   Interfaces móveis devem priorizar contraste para leitura sob sol, botões amplos para uso com luvas/mãos ocupadas, fluxo linear de bipagem e operação *offline-first*.

6. **Trilha de Auditoria Completa:**
   Toda movimentação e exceção precisa registrar **quem**, **quando**, **qual LPN/lote**, **endereço origem/destino**, **documento/PEP vinculado** e **evidência** (foto ou assinatura digital).