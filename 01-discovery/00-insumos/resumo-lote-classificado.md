# Resumo executivo: lote classificado

> **Origem:** `originais/documentos/resumo-lote-classificado.docx` · **Tipo:** Documento convertido · **Método:** pandoc (docx para Markdown) · **Validação:** Pendente

**Limites desta conversão:** Imagens não descritas, salvo indicação.

---

# Resumo executivo – Lote classificado para segregação de origem de material no CD

O CD manterá um único código de material, com custo médio móvel único, e identificará a origem (nacional ou importado) por lote classificado.
A decisão atende plenamente a necessidade de controle de estoque por origem e atende à exigência de ICMS 4% nas vendas interestaduais de importados, com controle de estoque por preço médio.
Atende também o necessário para Obrigações Fiscais Acessórias.

## Contexto

A Resolução do Senado 13/2012 obriga a alíquota de ICMS de 4% nas vendas interestaduais de mercadoria importada, no lugar da alíquota interestadual padrão (7% ou 12%).
O CD abastece obras da MRV e SPEs com materiais que, para o mesmo código, podem vir de importação direta ou de fornecedor nacional.

Por isso o sistema precisa saber, em cada saída, de qual origem o material veio.
A NF-e deve sair com a alíquota, a origem da mercadoria e, quando há conteúdo de importação parcial, o número da FCI corretos.
Uma NF com alíquota errada gera passivo fiscal na SPE destinatária.

## Por que a decisão se sustenta

O estoque do CD é valorizado a custo médio móvel único, e o negócio não precisa saber o preço do material importado separado do nacional.
Sem essa necessidade, separar a origem na contabilidade do estoque **(este é o objetivo da solução usando o Split Valuation),** não traz benefício e, com o Lote Classificado, a origem passa a ser apenas um atributo do lote.

- **Menos complexidade operacional.** A alternativa de avaliação separada por origem exigiria informar o tipo de avaliação em toda movimentação do CD e teria impacto relevante no ambiente já customizado.

- **Um código de material só.** Nacional e importado convivem no mesmo código, sem duplicar cadastro nem estoque.

- **Origem preservada na cadeia.** O lote acompanha o material do recebimento até a NF-e, e a informação continua disponível para rastreio e auditoria fiscal.

- **Segregação onde ela é exigida.** A lei exige perfil tributário distinto por origem, não custo distinto; o lote atende ao primeiro sem impor o segundo.

- **Solução Permanente.** Não é uma solução transitória. É uma solução que atende de maneira definitiva e consistente um ou mais CDs, ao longo do provável crescimento deste modelo na MRV.

## Como funciona na prática

1. **Recebimento:** cada entrada gera um lote classificado por origem, como nacional ou importado, e o sistema não aceita a entrada sem a origem preenchida.

2. **Estoque:** todos os lotes compõem um único saldo, valorizado a custo médio móvel.

3. **Pedido da obra e ordem de venda:** quando o atendimento usa lotes das duas origens, o pedido é ajustado para um item por origem, de modo que cada documento fiscal tenha um único perfil tributário.
Se o saldo for insuficiente, a ordem permanece bloqueada.

4. **Cálculo do imposto:** a origem do lote alimenta a determinação fiscal, que aplica 4% ao importado e a alíquota padrão ao nacional.

5. **NF-e:** sai com alíquota, origem da mercadoria e, quando aplicável, o número da FCI.

## Riscos e mitigações

| Risco | Mitigação |
|---|---|
| Lote sem origem ou classificado errado, levando a NF com alíquota incorreta | Bloqueio da entrada sem origem preenchida e relatório periódico de lotes sem classificação |
| Atendimento de um pedido com lotes das duas origens | Ajuste do pedido e da ordem de venda para um item por origem, com restauração dos documentos originais em caso de erro |
| Conteúdo de importação parcial, que exige FCI | Percentual de importação e número da FCI registrados no próprio lote |
| Dependência de desenvolvimento para ligar o lote ao cálculo fiscal e à NF-e | Homologação com cenários nacional, importado e misto antes da entrada em produção |
| Custo transferido para obras e SPEs é o médio, sem distinguir a origem de cada unidade | Risco aceito, pois decorre da premissa de custo único |
