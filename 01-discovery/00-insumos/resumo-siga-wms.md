# Resumo executivo: justificativa do SIGA como WMS do CD

> **Origem:** `originais/documentos/resumo-siga-wms.docx` · **Tipo:** Documento convertido · **Método:** pandoc (docx para Markdown) · **Validação:** Pendente

**Limites desta conversão:** Imagens não descritas, salvo indicação.

---

# Resumo executivo – Justificativa do SIGA como WMS do CD

O CD da MRV usará o **SIGA**, WMS (*Warehouse Management System*) já em operação na empresa, para endereçamento, etiquetagem, leitura por coletor e controle por lote.
O SAP S/4HANA fica simples: cuida apenas do estoque por centro e depósito (IM), das remessas e do faturamento.
O EWM Embedded (Extended Warehouse Management - Gestão Estendida de Depósitos) do S/4HANA não será ativado agora e continua como opção futura.

**Contexto**

O CD precisa etiquetar o material na entrada, ler as etiquetas com coletor, organizar o estoque em seção, rua e prateleira e controlar por lote, para atender obras e SPEs com rapidez e acerto.
Foram comparadas duas formas: o EWM Embedded dentro do S/4HANA e um WMS externo, o SIGA, integrado ao SAP por API.

## Por que o SIGA agora

- **A MRV ainda não gere estoque por endereço no SAP.** O EWM exige desenhar e manter estrutura de depósito, tipos de armazenagem e regras dentro do ERP. Essa competência não existe hoje na casa, e criá-la ao mesmo tempo em que o CD entra em operação aumenta o risco.

- **O SAP permanece simples.** Com o SIGA, o SAP mantém só o estoque padrão por depósito e o faturamento: menos configuração, menos transações, menos treinamento e menor impacto nas atualizações do S/4HANA.

- **O SIGA já está em uso na MRV.** Aproveitamos a ferramenta e a experiência de uso existentes, em vez de iniciar um processo novo do zero.

- **O prazo e o risco do projeto são menores.** O esforço se concentra na integração entre SAP e SIGA, e não na implantação de um módulo novo e na mudança de cultura ao mesmo tempo.

- **A decisão é reversível.** Com o SAP limitado a estoque e faturamento e as 22 interfaces mapeadas, o WMS fica isolado do restante do SAP. Adotar o EWM no futuro não exige refazer o faturamento.

- **Recurso Disponíveis.** Como consequência da Reforma Tributária, há uma carência significativa no mercado especializado SAP de consultores EWM. No caso do SIGA, temos recursos técnicos especializados disponíveis, com presença local no caso do CD de Sumaré.

## Comparativo resumido

| Critério | SIGA (decisão) | EWM Embedded |
|---|---|---|
| Aderência aos requisitos do CD | Necessário ajuste no SIGA | Atende no padrão SAP |
| Conhecimento já existente na MRV | Ferramenta em uso | Não existe |
| Complexidade do SAP | Baixa: estoque padrão e faturamento | Maior: estrutura de depósito, processos e regras no ERP |
| Integração | Necessária: API e middleware, 22 interfaces | Nativa no S/4HANA |
| Mudança para a operação do CD | Menor: ferramenta conhecida | Maior: processo e ferramenta novos |
| Crescimento futuro | Depende do roadmap do SIGA | Recursos avançados disponíveis, com licença adicional |
| Custo | A estimar (integração, middleware, suporte) | Referência na seção de custo |

## Riscos assumidos e mitigação

| Risco | Mitigação |
|---|---|
| Duas bases de estoque (SAP e SIGA) podem divergir | Reconciliação diária por material, lote e depósito, com dono e prazo para corrigir |
| Mensagem perdida, duplicada ou fora de ordem na integração | ID único por mensagem, ordem de envio, fila de erros com reprocesso e monitoramento diário |
| Saída confirmada no SIGA e rejeitada no SAP depois da carga | Procedimento de contingência definido antes do go-live; conferência do lançamento no SAP antes de reenviar |
| NF-e com quantidade, lote ou volume errado vindo do SIGA | NF-e continua 100% no SAP e só é emitida após a saída de mercadoria confirmada; regras de volume e peso definidas no BPD. |
| Dependência do fornecedor do SIGA e do middleware | Contrato de suporte com níveis de serviço e documentação das 22 interfaces |

## Custo de referência

Para dimensionar a alternativa descartada, estimamos o projeto do EWM Embedded em **20 semanas e aproximadamente 900 horas**, ou **R\$ 198K** só de mão de obra a R\$ 200 por hora (R\$ 118K com 10% de contingência).
É uma estimativa preliminar, com 12 fases e 3 perfis, que não incluem licenças, coletores nem infraestrutura.
Não leva em conta o custo do impacto cultural.

O custo da integração SAP–SIGA (22 interfaces, middleware e testes) ainda não foi estimado e precisa ser levantado antes da comparação final.
Por isso, esta decisão se apoia em complexidade, prazo e risco, e não em preço.

## Quando reavaliar o EWM Embedded

O tema volta à mesa se ocorrer qualquer um destes pontos:

- Multiplicação de CDs ou um crescimento que o SIGA não acompanhe.

- Necessidade de recursos avançados (ondas, slotting, pátio, mão de obra) que o SIGA não ofereça.

- Custo ou incidentes da integração acima do previsto, como divergência de estoque recorrente.

- Amadurecimento da MRV em gestão de estoque com EWM.
