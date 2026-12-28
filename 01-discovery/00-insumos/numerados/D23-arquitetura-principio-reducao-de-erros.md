# D23 — arquitetura-principio-reducao-de-erros.md

D23:L0001 | # Princípio orientador — minimizar erros no CD
D23:L0002 | **Atualização:** 24/12/2026
D23:L0003 | **Status:** proposta de princípio de desenho e de estresse; metas numéricas, tolerâncias e regras fiscais dependem de validação com as áreas responsáveis.
D23:L0004 | **Origem:** leitura da [reunião de 23/12](./Material/Reunioes/Transcricao%20-%20CD%20no%20SIGA%20-%202026-12-23.md) e orientação do solicitante: a palavra central foi **erro**.
D23:L0005 | ## 1. Por que este é o critério principal
D23:L0006 | O CD lida com importação, entrada física, separação e geração de cargas em que o erro não é apenas inconveniente: ele se propaga para o fiscal, o estoque e o prazo da obra.
D23:L0007 | Os impactos relatados são atrasos, custos de armazenagem, multas e perdas de produto; valores, penalidades e regras específicas ainda precisam ser levantados com Fiscal, Comex e Suprimentos.
D23:L0008 | Duas frentes de erro foram destacadas:
D23:L0009 | 1. **Importação:** produto errado, informações incorretas ou ausentes.
D23:L0010 | 2. **Geração de cargas:** quantidade errada de itens importados e nacionais por causa da parte fiscal.
D23:L0011 | Na reunião, o estado correto do documento SAP também não bastou: o físico precisa corresponder ao que foi lançado (identificação, lote, origem e bipagem).
D23:L0012 | Por isso o desenho deve tratar **a prevenção, a detecção e a contenção do erro como requisito de arquitetura**, no mesmo nível de funcionalidade, e não como teste posterior.
D23:L0013 | **Meta proposta:** nenhum erro de classe crítica (fiscal, quantidade, lote/origem) pode **passar sem ser detectado ou contido**. “Zero erro” absoluto não é demonstrável; o que se pode demonstrar é que as falhas são impedidas, detectadas antes de produzir efeito ou isoladas e corrigidas com rastreabilidade.
D23:L0014 | ## 2. Classes de erro e consequência
D23:L0015 | | Classe | Exemplos a prevenir | Consequência possível | Momento mais barato de impedir |
D23:L0016 | |---|---|---|---|
D23:L0017 | | E1 — Cadastro e importação | Material errado ou duplicado, unidade/embalagem incorreta, origem, descrição, peso ou classificação fiscal ausentes ou divergentes, fornecedor/documento incompleto. | Compra/entrada com identidade errada, bloqueio fiscal, atraso no desembaraço ou no recebimento.
D23:L0018 | | Antes do dado ser aceito ou enviado ao SAP. |
D23:L0019 | | E2 — Quantidade e unidade | Conversão de unidade, arredondamento, fracionamento, soma diferente da autorizada, quantidade carregada maior ou menor que a documentada. | Divergência fiscal, falta ou excesso na obra, ajuste posterior. | Na reserva/separação e novamente antes da carga. |
D23:L0020 | | E3 — Origem e tratamento fiscal | Mistura de produto importado e nacional, lote/origem divergente do documento, uso de uma regra ou alíquota sem validação. | Multa, retenção de carga, nota incorreta. | Na identificação do lote e na liberação da saída. |
D23:L0021 | | E4 — Físico e identificação | Etiqueta errada, leitura ignorada, endereço incorreto, HU incompleta, lote trocado no picking. | O sistema afirma uma coisa e o galpão contém outra; perda e rotas de retrabalho. | No ponto de leitura, com bloqueio quando não bate. |
D23:L0022 | | E5 — Integração | Duplicidade, perda, ordem trocada, timeout com resultado desconhecido, versão antiga aplicada. | Saldo ou documento duplicado, estados divergentes entre CD e SAP. | Contrato idempotente, correlação e conciliação. |
D23:L0023 | | E6 — Processo e autoridade | Ajuste sem alçada, exceção sem dono, correção que apaga histórico, contagem aprovada por quem a executou. | Perda de rastreabilidade e correção não auditável. | Perfis, dupla aprovação e trilha imutável. |
D23:L0024 | ## 3. Princípios de desenho
D23:L0025 | | # | Princípio | Implicação para o produto |
D23:L0026 | |---|---|---|
D23:L0027 | | 1 | **Barrar na entrada** | Dados obrigatórios e coerentes são validados antes de seguirem no processo. Registro incompleto fica em pendência com motivo e responsável, não segue “para ajustar depois”. |
D23:L0028 | | 2 | **Falhar fechado** | Em dúvida, o sistema bloqueia a etapa: sem identificação, lote/origem válidos ou autorização fiscal, não há picking confirmado, carga fechada ou liberação de saída. Exceção exige perfil, motivo e trilha. |
D23:L0029 | | 3 | **Uma fonte por dado** | Cada informação tem dono (SAP, APS Import, ECOPAM/PAM ou CD). O CD não recalcula nem “corrige silenciosamente” dado de outra fonte; sinaliza divergência. |
D23:L0030 | | 4 | **Confirmar pelo físico** | O estado operacional só avança após leitura/identificação correta do item, lote/origem, quantidade e endereço. Digitação manual é exceção e fica registrada. |
D23:L0031 | | 5 | **Conferência independente nos pontos de maior risco** | Segunda checagem (outra pessoa, outra leitura ou outra regra automática) para recebimento de importados, substituição de lote, fracionamento, fechamento de carga, ajuste e estorno. Pontos exatos a definir com Operações e Fiscal. |
D23:L0032 | | 6 | **Invariantes verificáveis** | As invariantes da seção 4 são codificadas e testadas continuamente (ver seção 5), não apenas descritas em documento. |
D23:L0033 | | 7 | **Estados separados** | Físico, integração, resultado funcional, contábil e fiscal são independentes, como já exige o [desenho](./desenho-solucao.md). Um “sucesso” não pode ocultar outro estado pendente. |
D23:L0034 | | 8 | **Correção por novo evento** | Erros são corrigidos por estorno, ajuste ou nova versão com referência ao original. Não se sobrescreve nem apaga histórico. |
D23:L0035 | | 9 | **Isolar sem parar tudo** | Um documento ou item com erro vai para quarentena/fila de exceção com responsável; os demais seguem. Uma mensagem inválida não pode monopolizar o processamento (controle da [seção 6 do desenho](./desenho-solucao.md)). |
D23:L0036 | | 10 | **Aprender com cada erro** | Todo erro tem classe, causa raiz, etapa onde deveria ter sido barrado e ação preventiva. Isso alimenta regras, treinamento e testes de regressão. |
D23:L0037 | ## 4. Invariantes e controles propostos
D23:L0038 | Os itens abaixo são hipóteses de controle; seu conteúdo fiscal e de negócio deve ser validado.
D23:L0039 | | ID | Invariante ou controle | Classes tratadas |
D23:L0040 | |---|---|---|
D23:L0041 | | INV-01 | Todo item recebido tem identidade única de material, unidade, origem e lote conforme regra definida; sem isso, fica em quarentena. | E1, E3 |
D23:L0042 | | INV-02 | Dados de importação passam por checklist de completude e coerência antes de gerar compra/entrada: campos exigidos, formato, consistência entre documentos e duplicidade. | E1 |
D23:L0043 | | INV-03 | Em qualquer operação, a soma das quantidades por documento/item/lote/origem não excede o saldo autorizado e não cria nem perde quantidade em transformações de unidade. | E2 |
D23:L0044 | | INV-04 | Conversões de unidade e arredondamentos usam regra única, explícita e testada; quantidade sempre acompanha a unidade. | E2 |
D23:L0045 | | INV-05 | Itens importados e nacionais não se misturam em uma carga ou posição quando a regra exigir separação; a origem lida precisa coincidir com a origem exigida pelo documento. | E3, E4 |
D23:L0046 | | INV-06 | A carga só pode ser fechada se o conteúdo lido é igual ao conteúdo autorizado (item, lote/origem, quantidade). Diferença bloqueia ou exige exceção autorizada. | E2, E3, E4 |
D23:L0047 | | INV-07 | Carregado não equivale a autorizado a sair: a liberação depende do resultado fiscal/contábil exigido ou de contingência formalmente válida. | E3, E5 |
D23:L0048 | | INV-08 | Nenhuma mensagem de integração gera efeito duplicado; timeout leva à consulta antes de reenvio; versão antiga não substitui versão nova. | E5 |
D23:L0049 | | INV-09 | Toda alteração de saldo, lote, endereço, documento ou parâmetro tem usuário, horário, motivo, valor antes/depois e referência ao documento de origem. | E6 |
D23:L0050 | | INV-10 | A conciliação periódica entre CD, SAP e contagem física produz ocorrência e responsável, sem sobrescrever saldo automaticamente. | E4, E5 |
D23:L0051 | ## 5. Como estressar a solução
D23:L0052 | O objetivo é tentar quebrar cada invariante antes do piloto, com dados e cenários que incluam o improvável.
D23:L0053 | | Técnica | O que fazer | Exemplos |
D23:L0054 | |---|---|---|
D23:L0055 | | Catálogo de erros | Criar uma lista viva de erros reais e plausíveis (com apoio de Comex, Fiscal, Suprimentos e Operações), cada um com resultado esperado: impedir, detectar, isolar ou corrigir. | Material trocado, planilha com campo faltante, unidade diferente, lote de outra origem, duas obras no mesmo item. |
D23:L0056 | | Testes por propriedade | Gerar muitas combinações de quantidades, unidades, frações e origens e verificar INV-03, INV-04 e INV-06. | Conservação de quantidade; soma da carga ≤ autorizado; arredondamento não cria diferença. |
D23:L0057 | | Entradas hostis | Carregar planilhas e documentos com campos ausentes, duplicados, formatos inválidos, valores extremos e versões conflitantes. | Quantidade zero ou negativa, data impossível, código ligeiramente diferente. |
D23:L0058 | | Falhas de integração | Simular perda, duplicidade, atraso, ordem invertida, timeout após gravação e resposta lenta do SAP. | Mesma confirmação enviada duas vezes; resposta que nunca chega; mensagem inválida no início da fila. |
D23:L0059 | | Erro humano e dispositivo | Testar leitura de etiqueta ilegível, bipagem fora de ordem, confirmação dupla, queda de rede, perda de bateria e tentativa de contornar a leitura. | Operador digita lote manualmente; muda de tela no meio da confirmação. |
D23:L0060 | | Cenários fiscais | Montar casos com especialistas fiscais para entrada e saída, importado e nacional, parcial e total, estorno e contingência, com resultado esperado assinado. | Exemplos apresentados na reunião servem de ponto de partida; não são regras aprovadas. |
D23:L0061 | | Execução paralela | Antes do piloto real, processar operações com dados reais saneados em paralelo ao processo atual e comparar resultados. | Mesma carga calculada pelo processo atual e pelo CD. |
D23:L0062 | | Piloto com conciliação diária | Começar com escopo limitado e conciliar CD × SAP × físico todos os dias, tratando cada diferença como aprendizado. | Meta e prazo de piloto a definir. |
D23:L0063 | | Exercício de recuperação | Treinar o time para encontrar, isolar e corrigir um erro conhecido, medindo tempo e rastreabilidade. | Carga com quantidade errada detectada depois de fechada. |
D23:L0064 | ## 6. Indicadores sugeridos
D23:L0065 | Definir linha de base e metas com o negócio; este documento não fixa números.
D23:L0066 | | Indicador | Pergunta que responde |
D23:L0067 | |---|---|
D23:L0068 | | Erros por mil linhas importadas, por classe | O dado entra melhor ao longo do tempo? |
D23:L0069 | | Percentual de erros barrados antes do SAP e antes da saída | Os controles funcionam na etapa mais barata? |
D23:L0070 | | **Erros que escaparam** (descobertos após o efeito), por classe | Quanto ainda passa? O indicador mais importante para E2 e E3. |
D23:L0071 | | Divergências de carga (quantidade/origem) por carga | A geração de cargas está confiável? |
D23:L0072 | | Itens e documentos em quarentena, idade e responsável | Há acúmulo sem tratamento? |
D23:L0073 | | Tempo de detecção e de correção | Quanto tempo o erro permanece ativo? |
D23:L0074 | | Divergência da conciliação CD × SAP × físico | Os três estados estão alinhados? |
D23:L0075 | | Ocorrências por causa raiz e ação preventiva concluída | Estamos aprendendo? |
D23:L0076 | | Custos evitados e incorridos (armazenagem, multa, perda, atraso) | Qual impacto financeiro? Fonte e método precisam ser definidos. |
D23:L0077 | ## 7. Critérios de aceite sugeridos para o piloto
D23:L0078 | - Cada classe de erro crítica tem cenários automatizados e manuais com resultado esperado aprovado pelo dono da regra.
D23:L0079 | - Nenhum cenário crítico conhecido resulta em carga liberada, estoque confirmado ou documento SAP incorreto sem alerta e bloqueio.
D23:L0080 | - A equipe consegue explicar, para qualquer erro, onde foi detectado, quem decidiu a correção e qual evidência permanece.
D23:L0081 | - A conciliação no piloto não tem diferença crítica sem ocorrência e dono.
D23:L0082 | - Critério de interrupção do piloto (quando parar por erro) definido antes do início.
D23:L0083 | ## 8. Perguntas que precisam ser respondidas pelo negócio
D23:L0084 | 1. Quais são os cinco erros mais custosos já vividos em importação e carga, com quantidade, custo e causa?
D23:L0085 | 2. Quais dados são indispensáveis para aceitar uma importação, quem fornece cada um e quem valida?
D23:L0086 | 3. Em quais regras de quantidade e origem a divergência é impeditiva, tolerável ou depende de aprovação?
D23:L0087 | 4. Qual evidência fiscal precisa existir para um item ser incluído em uma carga e para a carga sair?
D23:L0088 | 5. Que erro seria considerado inaceitável a ponto de interromper o piloto?
D23:L0089 | 6. Quem é o dono de cada regra fiscal e consegue validar os cenários de teste?
D23:L0090 | As perguntas estão distribuídas no [questionário das reuniões](./questionario-preparacao-e-imersao-cd.md) pela lente de erro descrita na seção 1 daquele documento.
D23:L0091 | ## 9. Relação com os demais documentos
D23:L0092 | - [Desenho da solução](./desenho-solucao.md): onde estes princípios se tornam restrições de arquitetura e a decisão D-11.
D23:L0093 | - [Fluxos operacionais](./fluxos-operacionais.md): onde os pontos de controle devem ser refletidos.
D23:L0094 | - [Consolidação da reunião](./analise-reuniao-e-materiais-2026-12-23.md): evidências de origem.
