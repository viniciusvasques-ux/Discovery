# Terminologia EWM

> **Origem:** `originais/documentos/terminologia-ewm.xlsx` · **Tipo:** Documento convertido · **Método:** openpyxl (valores) · **Validação:** Pendente

**Limites desta conversão:** Formatação condicional, comentários e fórmulas não convertidos.

---

## Aba Planilha1 (visible, A2:E27)

| | Termos Técnicos EWM | Descrição | OBS | |
| | EWM | Extended Warehouse Management | SIGA | |
| | Warehouse Number | Identificação do Armazem (Centro) é a unidade organizacional de nível mais alto que representa um complexo físico de armazenagem (ou um depósito completo), agrupando áreas como storage types, storage sections, storage bins e activity areas sob uma mesma gestão. | | |
| | Storage Type | Tipo de Deposito é uma subdivisão física ou lógica de um depósito (Warehouse Number), formada por um ou mais endereços (Storage Bins) e definida por suas características físicas, função ou fluxo de movimentação | | |
| | Storage Section | Seção de Armazenagem é uma subdivisão lógica de um storage type (tipo de depósito) que agrupa storage bins (endereços/posições) com características semelhantes para apoiar regras de armazenagem (putaway) e separação (picking). | | |
| | Storage Bin | Posição no deposito (Rua, Posição, Nível). é a menor unidade espacial do armazém e representa o endereço exato onde os produtos ou unidades de manipulação (HUs) ficam armazenados. Ele funciona como uma coordenada (por exemplo, 01-02-03 para corredor, pilha e nível) e é único dentro do número de depósito | | |
| | Activity Area | Area de Atividade é um agrupamento lógico de posições de depósito (storage bins) criado para organizar e otimizar a execução de atividades específicas no armazém, como picking, putaway (abastecimento/armazenagem), replenishment (reposição) ou inventário físico. | | |
| | Bin Structure | Estrutura de Endereços define o padrão de coordenadas e gera em massa os Storage Bins (endereços físicos exatos onde os produtos ficam armazenados, de até 18 caracteres) dentro de um armazém. | | |
| | Storage Bin Type | Tipo de posição de Deposito classifica as posições (storage bins) com base em suas características físicas e de capacidade, como dimensões e limites de carga. | | |
| | Handling Unit (HU) | Unidade de Manuseio é uma unidade física formada pela combinação de material de embalagem (como palete, caixa ou contêiner) e os produtos armazenados ou transportados nela. Ela recebe um número de identificação único (como EAN 128 ou SSCC) para rastrear o conjunto inteiro durante os processos do armazém. | | |
| | Outbound Delivery | Remessa de Saída gerencia a separação, embalagem, carregamento e saída de mercadorias do armazém — geralmente a partir de uma ordem de venda ou transferência. Documento: DELIVERY. | | |
| | Inbound Delivery | Entrada de Mercadoria representa a previsão ou chegada física de mercadorias ao armazém, vinda de fornecedores ou transferências, e serve como o documento base para disparar as atividades internas de recebimento e armazenagem. Documento: DELIVERY. | | |
| | Packaging Specification | Ou PackSpec é um dado mestre que define as regras de embalagem de um produto: níveis de embalagem (ex.: caixa, palete), quantidades alvo, materiais de embalagem e etapas de trabalho para os operadores do armazém. Funciona como uma "receita" para criar Handling Units (HUs) de forma automática e padronizada. | | |
| | Post Processing Framework | O Post Processing Framework (PPF) no SAP EWM (Extended Warehouse Management) é o mecanismo padrão que gera, agenda e executa ações automáticas ou manuais com base em condições de documentos logísticos. Ele atua como sucessor do controle de mensagens clássico, oferecendo mais flexibilidade na automação de saídas e etapas subsequentes dentro do armazém. | SIGA? | |
| | Put-away | Armazenagem é o processo de mover as mercadorias da área de recebimento (ou zona de GR/desconsolidação) até o local físico de armazenagem no depósito, criando e confirmando Warehouse Tasks (WTs) para manter o estoque organizado e preciso. | | |
| | Warehouse Task | É o documento que instrui e executa movimentações de mercadorias (físicas ou lógicas) e alterações de estoque dentro do armazém, como putaway (armazenagem), picking (separação), movimentações internas e transferências. | | |
| | GR - Goods Receipt | Recebimento de Mercadoria | | |
| | GI - Goods Issue | Saída de Mercadoria | | |
| | STO | Stock Transfer Order - Ordem de Transferencia de Mercadoria entre Centros (ou SCPs Internas) | | |
| | OV | Ordem de Venda - Documento de Venda para SPEs (Ou SCPs Externas) | | |
| | Etiquetas SSCC | (Serial Shipping Container Code) identificam unidades logísticas (como pallets ou caixas) com um código único de 18 dígitos no padrão GS1-128 (EAN128), permitindo rastreabilidade do recebimento até a expedição. | | |
| | ASN | ASN (Advanced Shipping Notification) — ou aviso prévio de remessa — representa a Inbound Delivery (remessa entrante) que informa ao armazém o que vai chegar, quando chega e como está embalado antes mesmo de o caminhão encostar. | | |
