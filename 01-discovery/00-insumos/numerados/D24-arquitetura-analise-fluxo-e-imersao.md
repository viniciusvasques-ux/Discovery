# D24 — arquitetura-analise-fluxo-e-imersao.md

D24:L0001 | # Análise evolutiva do fluxo, imersão e UX do CD
D24:L0002 | **Análise inicial:** 15/12/2026
D24:L0003 | **Atualização:** 24/12/2026, após reunião de 23/12 e materiais OneDrive.
D24:L0004 | ## 1. Síntese atual
D24:L0005 | O fluxo do Arnaldo e a imersão inicial continuam úteis para separar ledger/documentos SAP da execução física WMS e do transporte. Porém, a interpretação de “evoluir o SIGA para o CD” foi substituída pelo direcionamento de **produto CD independente, usando SIGA como referência**.
D24:L0006 | A [consolidação da reunião e das fontes](./analise-reuniao-e-materiais-2026-12-23.md) contém evidências por timestamp, inventário comentado, duplicatas e limitações. O novo [desenho](./desenho-solucao.md) é proposta a formalizar; não significa ADR aprovado, ambiente implantado ou contratos homologados.
D24:L0007 | ## 2. Evolução das premissas
D24:L0008 | | Tema | Leitura dos materiais anteriores | Atualização com reunião e OneDrive |
D24:L0009 | |---|---|---|
D24:L0010 | | Produto | SIGA como WMS da Fase 1, possível extensão de API/MFE/app. | Reunião 12:19–14:39: referência SIGA e adiamento de serviços comuns. CD terá aplicações, API, dados e releases próprios, sem dependência de negócio do SIGA. |
D24:L0011 | | EWM futuro | PDF/PMO apontam migração posterior. | BC atualizado informa solução definitiva, sem temporário. Ratificar com governança; não assumir migração obrigatória nem encerramento formal de toda a decisão WMS/EWM. |
D24:L0012 | | UX | Jornadas detalhadas poderiam parecer escopo fechado. | Às 25:39, UX confirma origem inferencial. Usar como hipóteses para imersão, não como requisito aprovado. |
D24:L0013 | | Operador e SAP | Integração poderia sugerir que tudo seria feito no WMS. | Às 26:14–26:49 permanece conflito entre experiência só no CD e jornada híbrida CD/SAP. Mapear ações/telas antes de estimar. |
D24:L0014 | | Global Sourcing | Ênfase em SAP IM + WMS + AWARE. | Reunião 29:09–34:08 e AD0 explicitam APS Import, Suprimentos e ECOPAM/PAM. Não duplicar Comex, compra ou MRP no WMS. |
D24:L0015 | | Lote | Código único, lote classificado, custo médio; SAP determina e WMS obedece. | Reunião reforça identificação e segregação física por lote/origem. Sem bipagem correta, o documento SAP sozinho não evita erro. Fiscal deve validar domínio legal, DI/FCI e seleção FIFO/FEFO/DI. |
D24:L0016 | | Piloto | Modelos de áreas/docas/posições e integração física de operações. | São Paulo e mix/obras selecionados; Sumaré/local/layout ainda não confirmados. Co-localização não unifica produtos/estoques. Sem RFID/robótica inicial. |
D24:L0017 | | Escopo de saída/reversa | Fracionamento e várias otimizações apareciam para descoberta. | BC informa go-live com fracionamento, ressuprimento, ondas, devolução e estorno pós-posting. Detalhar/ratificar sem tratar tudo como opcional nem como aprovação explícita da reunião. |
D24:L0018 | | Prazo | SIGA desde abril, carga em junho, operação em agosto. | Abril é marco APS Import/primeira compra; BC também pede WMS em 15/04, a confirmar. Definir marcos e aceites WMS próprios. |
D24:L0019 | ## 3. Contribuições preservadas do fluxo e da imersão
D24:L0020 | - **Ownership:** SAP mantém mestres, documentos, saldo IM, fiscal e contabilidade; WMS CD mantém endereços, ocupação, HU, tarefas e execução física.
D24:L0021 | - **Movimento físico × contábil:** transferência entre bins do mesmo depósito não exige por si só documento MM; mudanças que afetam quantidade/lote/tipo de estoque/centro/depósito precisam de tratamento SAP.
D24:L0022 | - **Reconciliação:** comparar as chaves relevantes com corte compatível e tratar mensagens em trânsito. Bloqueio da chave divergente e autoridade para ajuste dependem de política operacional, não de correção automática.
D24:L0023 | - **Integração:** correlação, idempotência, versão, ordenação, ACK técnico separado do resultado funcional, retry e fila de tratamento. APIs do fluxo são candidatas a validar no release SAP.
D24:L0024 | - **Transporte:** AWARE é referência para coleta, trânsito e entrega; relação com TM Basic e responsabilidade por agenda/docas/carga/POD ainda aberta.
D24:L0025 | - **Armazém:** pátio, recebimento, conferência, qualidade, áreas intermediárias, armazenagem, picking, staging e expedição são candidatos a mapear no layout contratado.
D24:L0026 | ## 4. UX: o que agregar e o que validar
D24:L0027 | A [especificação de UI/UX](./especifica_o_do_sistema_de_cd_hub_offsite_mrv_co.md) acrescenta:
D24:L0028 | | Jornada/perfil | Contribuição | Validação necessária |
D24:L0029 | |---|---|---|
D24:L0030 | | Portaria/agendamento | Janela, check-in de veículo/motorista e direcionamento a doca. | Agenda em AWARE/TM/CD? Há YMS no escopo? Quem mantém capacidade e janela? |
D24:L0031 | | Recebimento | Conferência cega, falta/sobra/avaria com evidências, LPN e quarentena. | Dados visíveis, motivos, alçada, GR e relação com Fiscal/qualidade. |
D24:L0032 | | Movimentação | Put-away sugerido, transferência, ressuprimento e staging. | Estrutura de áreas, capacidade, mistura e restrições verificadas na confirmação. |
D24:L0033 | | Separação/expedição | Ondas, fracionamento, HU, packing, conferência, lacre e carga. | Lote autorizado, unidade/conversões, falta no picking, regra de onda e liberação fiscal. |
D24:L0034 | | Inventário | Contagem/recontagem, bloqueios, consolidação e desunitarização. | Tolerâncias, concorrência, alçada, efeitos SAP e conciliação. |
D24:L0035 | | Entrega/reversa | POD, sobras, rejeições, retorno de ativos. | Fronteira transporte/CD, documentos SAP/fiscais, inspeção e destinação. Retornáveis não são automaticamente o domínio de formas. |
D24:L0036 | | Supervisão | Ocupação, fila, docas, acuracidade e atuação em exceções. | Métricas, fonte/corte dos dados, ações autorizadas e responsáveis. |
D24:L0037 | Validade/FEFO, tonalidade/calibre, embalagens, UOM, fotos/assinaturas e vínculo a documento/PEP são propostas a selecionar por material e necessidade. Não impor todos os atributos a todo SKU.
D24:L0038 | ASN externo e offline-first não são premissas confirmadas. Definir pré-recebimento por documento SAP e conectividade do novo canal CD; o SigaMe atual não prova execução offline nem será adaptado automaticamente.
D24:L0039 | ## 5. Complementos decisivos dos materiais SAP/EWM
D24:L0040 | - **Fluxos standard:** entrada, carga inicial, inventário, ressuprimento, saída, lotes e qualidade oferecem roteiros para testes de aderência. Produção, Kanban e transporte integrado têm aplicabilidade condicional.
D24:L0041 | - **Modelo de execução:** documento esperado → tarefa → confirmação; estoque recebido não significa necessariamente disponível, e disparo de contabilização não significa confirmação SAP.
D24:L0042 | - **Exceções:** distinguir falta do fornecedor de perda do armazém; bloqueio e motivo devem produzir reação/encaminhamento conhecido.
D24:L0043 | - **Integração de WMS externo:** descrições de EWM não demonstram que CD precise de número de depósito EWM, qRFC, transações `/SCWM/*` ou licença idêntica. SAP/Basis deve validar o desenho externo.
D24:L0044 | - **Retorno e estorno:** completar a matriz IF-01 a IF-22; cancelamento antes da operação não resolve reversão após posting.
D24:L0045 | - **Basic/Advanced:** não usar como prioridade automática; ondas podem ser necessárias mesmo classificadas como avançadas. Há diferenças entre edições/releases e alegações conflitantes de cobertura/licença.
D24:L0046 | - **Ambiente e custo:** relato de EWM instalado em QAS não prova configuração/licença/produção. A estimativa antiga EWM foi desconsiderada no BC; não sustenta economia do desenvolvimento próprio.
D24:L0047 | - **Implantação:** sizing por picos/tarefas, impressão e integrações; dados saneados, corte, conciliação, treinamento e contingência fazem parte do projeto.
D24:L0048 | ## 6. Perguntas para fechar antes de implementar
D24:L0049 | 1. Quem aprova produto, escopo, arquitetura, fiscal, integração e operação CD? A PO de formas não deve ser presumida PO do CD.
D24:L0050 | 2. Quais perfis atuam só no CD e quais continuam em SAP? Quais integrações tornam isso possível?
D24:L0051 | 3. Qual MRP, documentos holding/SPE, prioridade de atendimento, regra de compra/reposição e cálculo de disponibilidade?
D24:L0052 | 4. Quem determina lote, qual regra de saída e quais dados legais trafegam? Quando pode haver substituição e como é autorizada?
D24:L0053 | 5. Quando contabilizar GR/GI, autorizar NF-e, liberar veículo, devolver e estornar? Qual contingência é válida?
D24:L0054 | 6. Quais regras de onda, picking fracionado e ressuprimento entram na data WMS aprovada?
D24:L0055 | 7. Qual fronteira AWARE/TM/CD para agenda, doca, carga, trânsito e POD?
D24:L0056 | 8. Qual local/layout, mix, volume, dispositivo, rede, impressão e disponibilidade? Offline é necessário para quais ações?
D24:L0057 | 9. Qual contrato SAP/release/edição/Digital Access, middleware disponível, dono de erro e SLA?
D24:L0058 | 10. Qual custo completo e critério de prontidão, sem confundir software com implantação física ou savings do Global Sourcing?
D24:L0059 | ## 7. Documentos derivados
D24:L0060 | - [AS IS do SIGA](./as-is-siga.md): baseline funcional e técnico verificado em 28/12/2026; implementação local não comprova disponibilidade em produção.
D24:L0061 | - [Desenho](./desenho-solucao.md): opção 3, componentes/dados próprios e decisões pendentes.
D24:L0062 | - [Fluxos](./fluxos-operacionais.md): atores CD, estados de integração, saída fiscal, retorno e estorno.
D24:L0063 | - [Aderência SIGA](./analise-requisitos-cd-siga.md): referência funcional, não extensão/reuso obrigatório em execução.
D24:L0064 | - [C4](./c4-containers-cd.drawio): fronteira CD independente e SIGA apenas como referência.
D24:L0065 | As decisões arquiteturais atuais do SIGA são referências daquele produto; não proíbem nem aprovam automaticamente uma tecnologia de integração no CD.
