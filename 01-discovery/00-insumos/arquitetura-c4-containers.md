# C4 de containers do WMS CD
> **Origem:** `originais/documentos/c4-containers-cd.drawio` · **Tipo:** Documento convertido · **Método:** leitura do XML do diagrama · **Validação:** Pendente
**Limites desta conversão:** textos e ligações do diagrama; posição, cor e traço não foram convertidos.
---
## Elementos

- WMS CD — produto independente (proposta)
- **Administrador do CD** [Person; ]: Analisa necessidades, disponibilidade, trânsito e exceções do abastecimento.
- **Operador do CD** [Person; ]: Executa recebimento, armazenagem, inventário, separação e expedição.
- **ECOPAM / PAM** [External Software System; Sistema de planejamento das obras (detalhes a confirmar)]: Origina necessidades das obras e R.C. conforme processo de negócio.
- **SAP S/4HANA + APS Import** [External Software System; MM / SD / IM / MRP / Fiscal / Comex]: Mestres, lotes, documentos e saldo IM. Planejamento e compras fora do WMS; parametrização a fechar.
- **Camada de integração SAP** [External Software System (proposta); Middleware / API / IDoc — a definir]: Correlaciona mensagens, aplica idempotência, ordenação, retry, monitoramento e reprocessamento.
- **Canal operacional CD** [Container (proposto); App/coletor próprio — a decidir]: Leitura e tarefas CD. Dispositivo, conectividade e offline dependem de validação; não é extensão do SigaMe.
- **SIGA — formas** [External Software System; Produto independente]: Somente referência de implementação. Sem chamada de negócio ou banco compartilhado com CD.
- **AWARE** [External Software System; Transporte e entrega — integração a definir]: Agenda coleta, acompanha trânsito e confirma a entrega na obra.
- **Frontend CD** [Container (proposto); React/TypeScript — proposta]: Aplicação própria de gestão e supervisão; integração ao Portal 360 e painel de necessidades a validar.
- **APIM corporativo** [External Container (reuso proposto); Azure API Management]: Gateway compartilhado; rotas, identidade e capacidade CD a validar.
- **API CD — backend modular** [Container (proposto); .NET Minimal API — proposta]: Domínio WMS próprio, concorrência, integração durável e auditoria. Execução física e resultado SAP separados.
- **Banco CD próprio** [Container (proposto); Azure SQL / EF Core — proposta]: Materiais, lotes, HU, posições, tarefas e mensagens. Sem tabelas, migrations ou saldo compartilhados com SIGA.
- C4 Level 2 — WMS CD independente do SIGA (opção 3)
- Direcionamento de 23/12, pendente de formalização. SIGA só referência, sem dependência de execução. Stack, contratos, middleware e jornada CD/SAP a validar.
- Azul claro = containers próprios CD propostos; azul escuro = gateway corporativo; cinza/laranja = sistemas externos; magenta = integração SAP proposta. Tracejado = a validar. SIGA sem seta: referência, não integração.

## Ligações

- Administrador do CD → Frontend CD: Analisa necessidades (HTTPS)
- Operador do CD → Canal operacional CD: Executa tarefas (HTTPS/REST)
- Frontend CD → APIM corporativo: Consulta API (HTTPS/REST)
- APIM corporativo → API CD — backend modular: Roteia chamadas (HTTPS/REST)
- API CD — backend modular → Banco CD próprio: Persiste dados (EF Core / TDS)
- ECOPAM / PAM → SAP S/4HANA + APS Import: Necessidades (Integração)
- SAP S/4HANA + APS Import → Camada de integração SAP: Documentos SAP (API / IDoc — a validar)
- Camada de integração SAP → APIM corporativo: Envia eventos (HTTPS/REST — a validar)
- API CD — backend modular → Camada de integração SAP: Confirma GR/GI (HTTP/API via middleware — proposta)
- Camada de integração SAP → SAP S/4HANA + APS Import: Solicita movimentos (SAP API / IDoc — a validar)
- Camada de integração SAP → AWARE: Eventos logísticos (API / eventos — contrato a definir)
- Canal operacional CD → APIM corporativo: Usa operações móveis (HTTPS/REST)
