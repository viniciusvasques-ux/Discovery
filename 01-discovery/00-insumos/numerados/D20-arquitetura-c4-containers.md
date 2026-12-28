# D20 — arquitetura-c4-containers.md

D20:L0001 | # C4 de containers do WMS CD
D20:L0002 | > **Origem:** `originais/documentos/c4-containers-cd.drawio` · **Tipo:** Documento convertido · **Método:** leitura do XML do diagrama · **Validação:** Pendente
D20:L0003 | **Limites desta conversão:** textos e ligações do diagrama; posição, cor e traço não foram convertidos.
D20:L0004 | ---
D20:L0005 | ## Elementos
D20:L0006 | - WMS CD — produto independente (proposta)
D20:L0007 | - **Administrador do CD** [Person; ]: Analisa necessidades, disponibilidade, trânsito e exceções do abastecimento.
D20:L0008 | - **Operador do CD** [Person; ]: Executa recebimento, armazenagem, inventário, separação e expedição.
D20:L0009 | - **ECOPAM / PAM** [External Software System; Sistema de planejamento das obras (detalhes a confirmar)]: Origina necessidades das obras e R.C. conforme processo de negócio.
D20:L0010 | - **SAP S/4HANA + APS Import** [External Software System; MM / SD / IM / MRP / Fiscal / Comex]: Mestres, lotes, documentos e saldo IM. Planejamento e compras fora do WMS; parametrização a fechar.
D20:L0011 | - **Camada de integração SAP** [External Software System (proposta); Middleware / API / IDoc — a definir]: Correlaciona mensagens, aplica idempotência, ordenação, retry, monitoramento e reprocessamento.
D20:L0012 | - **Canal operacional CD** [Container (proposto); App/coletor próprio — a decidir]: Leitura e tarefas CD. Dispositivo, conectividade e offline dependem de validação; não é extensão do SigaMe.
D20:L0013 | - **SIGA — formas** [External Software System; Produto independente]: Somente referência de implementação. Sem chamada de negócio ou banco compartilhado com CD.
D20:L0014 | - **AWARE** [External Software System; Transporte e entrega — integração a definir]: Agenda coleta, acompanha trânsito e confirma a entrega na obra.
D20:L0015 | - **Frontend CD** [Container (proposto); React/TypeScript — proposta]: Aplicação própria de gestão e supervisão; integração ao Portal 360 e painel de necessidades a validar.
D20:L0016 | - **APIM corporativo** [External Container (reuso proposto); Azure API Management]: Gateway compartilhado; rotas, identidade e capacidade CD a validar.
D20:L0017 | - **API CD — backend modular** [Container (proposto); .NET Minimal API — proposta]: Domínio WMS próprio, concorrência, integração durável e auditoria. Execução física e resultado SAP separados.
D20:L0018 | - **Banco CD próprio** [Container (proposto); Azure SQL / EF Core — proposta]: Materiais, lotes, HU, posições, tarefas e mensagens. Sem tabelas, migrations ou saldo compartilhados com SIGA.
D20:L0019 | - C4 Level 2 — WMS CD independente do SIGA (opção 3)
D20:L0020 | - Direcionamento de 23/12, pendente de formalização. SIGA só referência, sem dependência de execução. Stack, contratos, middleware e jornada CD/SAP a validar.
D20:L0021 | - Azul claro = containers próprios CD propostos; azul escuro = gateway corporativo; cinza/laranja = sistemas externos; magenta = integração SAP proposta. Tracejado = a validar. SIGA sem seta: referência, não integração.
D20:L0022 | ## Ligações
D20:L0023 | - Administrador do CD → Frontend CD: Analisa necessidades (HTTPS)
D20:L0024 | - Operador do CD → Canal operacional CD: Executa tarefas (HTTPS/REST)
D20:L0025 | - Frontend CD → APIM corporativo: Consulta API (HTTPS/REST)
D20:L0026 | - APIM corporativo → API CD — backend modular: Roteia chamadas (HTTPS/REST)
D20:L0027 | - API CD — backend modular → Banco CD próprio: Persiste dados (EF Core / TDS)
D20:L0028 | - ECOPAM / PAM → SAP S/4HANA + APS Import: Necessidades (Integração)
D20:L0029 | - SAP S/4HANA + APS Import → Camada de integração SAP: Documentos SAP (API / IDoc — a validar)
D20:L0030 | - Camada de integração SAP → APIM corporativo: Envia eventos (HTTPS/REST — a validar)
D20:L0031 | - API CD — backend modular → Camada de integração SAP: Confirma GR/GI (HTTP/API via middleware — proposta)
D20:L0032 | - Camada de integração SAP → SAP S/4HANA + APS Import: Solicita movimentos (SAP API / IDoc — a validar)
D20:L0033 | - Camada de integração SAP → AWARE: Eventos logísticos (API / eventos — contrato a definir)
D20:L0034 | - Canal operacional CD → APIM corporativo: Usa operações móveis (HTTPS/REST)
