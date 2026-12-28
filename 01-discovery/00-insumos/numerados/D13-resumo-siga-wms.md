# D13 — resumo-siga-wms.md

D13:L0001 | # Resumo executivo: justificativa do SIGA como WMS do CD
D13:L0002 | > **Origem:** `originais/documentos/resumo-siga-wms.docx` · **Tipo:** Documento convertido · **Método:** pandoc (docx para Markdown) · **Validação:** Pendente
D13:L0003 | **Limites desta conversão:** Imagens não descritas, salvo indicação.
D13:L0004 | ---
D13:L0005 | # Resumo executivo – Justificativa do SIGA como WMS do CD
D13:L0006 | O CD da MRV usará o **SIGA**, WMS (*Warehouse Management System*) já em operação na empresa, para endereçamento, etiquetagem, leitura por coletor e controle por lote.
D13:L0007 | O SAP S/4HANA fica simples: cuida apenas do estoque por centro e depósito (IM), das remessas e do faturamento.
D13:L0008 | O EWM Embedded (Extended Warehouse Management - Gestão Estendida de Depósitos) do S/4HANA não será ativado agora e continua como opção futura.
D13:L0009 | **Contexto**
D13:L0010 | O CD precisa etiquetar o material na entrada, ler as etiquetas com coletor, organizar o estoque em seção, rua e prateleira e controlar por lote, para atender obras e SPEs com rapidez e acerto.
D13:L0011 | Foram comparadas duas formas: o EWM Embedded dentro do S/4HANA e um WMS externo, o SIGA, integrado ao SAP por API.
D13:L0012 | ## Por que o SIGA agora
D13:L0013 | - **A MRV ainda não gere estoque por endereço no SAP.** O EWM exige desenhar e manter estrutura de depósito, tipos de armazenagem e regras dentro do ERP. Essa competência não existe hoje na casa, e criá-la ao mesmo tempo em que o CD entra em operação aumenta o risco.
D13:L0014 | - **O SAP permanece simples.** Com o SIGA, o SAP mantém só o estoque padrão por depósito e o faturamento: menos configuração, menos transações, menos treinamento e menor impacto nas atualizações do S/4HANA.
D13:L0015 | - **O SIGA já está em uso na MRV.** Aproveitamos a ferramenta e a experiência de uso existentes, em vez de iniciar um processo novo do zero.
D13:L0016 | - **O prazo e o risco do projeto são menores.** O esforço se concentra na integração entre SAP e SIGA, e não na implantação de um módulo novo e na mudança de cultura ao mesmo tempo.
D13:L0017 | - **A decisão é reversível.** Com o SAP limitado a estoque e faturamento e as 22 interfaces mapeadas, o WMS fica isolado do restante do SAP. Adotar o EWM no futuro não exige refazer o faturamento.
D13:L0018 | - **Recurso Disponíveis.** Como consequência da Reforma Tributária, há uma carência significativa no mercado especializado SAP de consultores EWM. No caso do SIGA, temos recursos técnicos especializados disponíveis, com presença local no caso do CD de Sumaré.
D13:L0019 | ## Comparativo resumido
D13:L0020 | | Critério | SIGA (decisão) | EWM Embedded |
D13:L0021 | |---|---|---|
D13:L0022 | | Aderência aos requisitos do CD | Necessário ajuste no SIGA | Atende no padrão SAP |
D13:L0023 | | Conhecimento já existente na MRV | Ferramenta em uso | Não existe |
D13:L0024 | | Complexidade do SAP | Baixa: estoque padrão e faturamento | Maior: estrutura de depósito, processos e regras no ERP |
D13:L0025 | | Integração | Necessária: API e middleware, 22 interfaces | Nativa no S/4HANA |
D13:L0026 | | Mudança para a operação do CD | Menor: ferramenta conhecida | Maior: processo e ferramenta novos |
D13:L0027 | | Crescimento futuro | Depende do roadmap do SIGA | Recursos avançados disponíveis, com licença adicional |
D13:L0028 | | Custo | A estimar (integração, middleware, suporte) | Referência na seção de custo |
D13:L0029 | ## Riscos assumidos e mitigação
D13:L0030 | | Risco | Mitigação |
D13:L0031 | |---|---|
D13:L0032 | | Duas bases de estoque (SAP e SIGA) podem divergir | Reconciliação diária por material, lote e depósito, com dono e prazo para corrigir |
D13:L0033 | | Mensagem perdida, duplicada ou fora de ordem na integração | ID único por mensagem, ordem de envio, fila de erros com reprocesso e monitoramento diário |
D13:L0034 | | Saída confirmada no SIGA e rejeitada no SAP depois da carga | Procedimento de contingência definido antes do go-live; conferência do lançamento no SAP antes de reenviar |
D13:L0035 | | NF-e com quantidade, lote ou volume errado vindo do SIGA | NF-e continua 100% no SAP e só é emitida após a saída de mercadoria confirmada; regras de volume e peso definidas no BPD. |
D13:L0036 | | Dependência do fornecedor do SIGA e do middleware | Contrato de suporte com níveis de serviço e documentação das 22 interfaces |
D13:L0037 | ## Custo de referência
D13:L0038 | Para dimensionar a alternativa descartada, estimamos o projeto do EWM Embedded em **20 semanas e aproximadamente 900 horas**, ou **R\$ 198K** só de mão de obra a R\$ 200 por hora (R\$ 118K com 10% de contingência).
D13:L0039 | É uma estimativa preliminar, com 12 fases e 3 perfis, que não incluem licenças, coletores nem infraestrutura.
D13:L0040 | Não leva em conta o custo do impacto cultural.
D13:L0041 | O custo da integração SAP–SIGA (22 interfaces, middleware e testes) ainda não foi estimado e precisa ser levantado antes da comparação final.
D13:L0042 | Por isso, esta decisão se apoia em complexidade, prazo e risco, e não em preço.
D13:L0043 | ## Quando reavaliar o EWM Embedded
D13:L0044 | O tema volta à mesa se ocorrer qualquer um destes pontos:
D13:L0045 | - Multiplicação de CDs ou um crescimento que o SIGA não acompanhe.
D13:L0046 | - Necessidade de recursos avançados (ondas, slotting, pátio, mão de obra) que o SIGA não ofereça.
D13:L0047 | - Custo ou incidentes da integração acima do previsto, como divergência de estoque recorrente.
D13:L0048 | - Amadurecimento da MRV em gestão de estoque com EWM.
