# D12 — resumo-lote-classificado.md

D12:L0001 | # Resumo executivo: lote classificado
D12:L0002 | > **Origem:** `originais/documentos/resumo-lote-classificado.docx` · **Tipo:** Documento convertido · **Método:** pandoc (docx para Markdown) · **Validação:** Pendente
D12:L0003 | **Limites desta conversão:** Imagens não descritas, salvo indicação.
D12:L0004 | ---
D12:L0005 | # Resumo executivo – Lote classificado para segregação de origem de material no CD
D12:L0006 | O CD manterá um único código de material, com custo médio móvel único, e identificará a origem (nacional ou importado) por lote classificado.
D12:L0007 | A decisão atende plenamente a necessidade de controle de estoque por origem e atende à exigência de ICMS 4% nas vendas interestaduais de importados, com controle de estoque por preço médio.
D12:L0008 | Atende também o necessário para Obrigações Fiscais Acessórias.
D12:L0009 | ## Contexto
D12:L0010 | A Resolução do Senado 13/2012 obriga a alíquota de ICMS de 4% nas vendas interestaduais de mercadoria importada, no lugar da alíquota interestadual padrão (7% ou 12%).
D12:L0011 | O CD abastece obras da MRV e SPEs com materiais que, para o mesmo código, podem vir de importação direta ou de fornecedor nacional.
D12:L0012 | Por isso o sistema precisa saber, em cada saída, de qual origem o material veio.
D12:L0013 | A NF-e deve sair com a alíquota, a origem da mercadoria e, quando há conteúdo de importação parcial, o número da FCI corretos.
D12:L0014 | Uma NF com alíquota errada gera passivo fiscal na SPE destinatária.
D12:L0015 | ## Por que a decisão se sustenta
D12:L0016 | O estoque do CD é valorizado a custo médio móvel único, e o negócio não precisa saber o preço do material importado separado do nacional.
D12:L0017 | Sem essa necessidade, separar a origem na contabilidade do estoque **(este é o objetivo da solução usando o Split Valuation),** não traz benefício e, com o Lote Classificado, a origem passa a ser apenas um atributo do lote.
D12:L0018 | - **Menos complexidade operacional.** A alternativa de avaliação separada por origem exigiria informar o tipo de avaliação em toda movimentação do CD e teria impacto relevante no ambiente já customizado.
D12:L0019 | - **Um código de material só.** Nacional e importado convivem no mesmo código, sem duplicar cadastro nem estoque.
D12:L0020 | - **Origem preservada na cadeia.** O lote acompanha o material do recebimento até a NF-e, e a informação continua disponível para rastreio e auditoria fiscal.
D12:L0021 | - **Segregação onde ela é exigida.** A lei exige perfil tributário distinto por origem, não custo distinto; o lote atende ao primeiro sem impor o segundo.
D12:L0022 | - **Solução Permanente.** Não é uma solução transitória. É uma solução que atende de maneira definitiva e consistente um ou mais CDs, ao longo do provável crescimento deste modelo na MRV.
D12:L0023 | ## Como funciona na prática
D12:L0024 | 1. **Recebimento:** cada entrada gera um lote classificado por origem, como nacional ou importado, e o sistema não aceita a entrada sem a origem preenchida.
D12:L0025 | 2. **Estoque:** todos os lotes compõem um único saldo, valorizado a custo médio móvel.
D12:L0026 | 3. **Pedido da obra e ordem de venda:** quando o atendimento usa lotes das duas origens, o pedido é ajustado para um item por origem, de modo que cada documento fiscal tenha um único perfil tributário.
D12:L0027 | Se o saldo for insuficiente, a ordem permanece bloqueada.
D12:L0028 | 4. **Cálculo do imposto:** a origem do lote alimenta a determinação fiscal, que aplica 4% ao importado e a alíquota padrão ao nacional.
D12:L0029 | 5. **NF-e:** sai com alíquota, origem da mercadoria e, quando aplicável, o número da FCI.
D12:L0030 | ## Riscos e mitigações
D12:L0031 | | Risco | Mitigação |
D12:L0032 | |---|---|
D12:L0033 | | Lote sem origem ou classificado errado, levando a NF com alíquota incorreta | Bloqueio da entrada sem origem preenchida e relatório periódico de lotes sem classificação |
D12:L0034 | | Atendimento de um pedido com lotes das duas origens | Ajuste do pedido e da ordem de venda para um item por origem, com restauração dos documentos originais em caso de erro |
D12:L0035 | | Conteúdo de importação parcial, que exige FCI | Percentual de importação e número da FCI registrados no próprio lote |
D12:L0036 | | Dependência de desenvolvimento para ligar o lote ao cálculo fiscal e à NF-e | Homologação com cenários nacional, importado e misto antes da entrada em produção |
D12:L0037 | | Custo transferido para obras e SPEs é o médio, sem distinguir a origem de cada unidade | Risco aceito, pois decorre da premissa de custo único |
