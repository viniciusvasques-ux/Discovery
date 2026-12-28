# Princípio orientador — minimizar erros no CD

**Atualização:** 24/12/2026  
**Status:** proposta de princípio de desenho e de estresse; metas numéricas, tolerâncias e regras fiscais dependem de validação com as áreas responsáveis.  
**Origem:** leitura da [reunião de 23/12](./Material/Reunioes/Transcricao%20-%20CD%20no%20SIGA%20-%202026-12-23.md) e orientação do solicitante: a palavra central foi **erro**.

## 1. Por que este é o critério principal

O CD lida com importação, entrada física, separação e geração de cargas em que o erro não é apenas inconveniente: ele se propaga para o fiscal, o estoque e o prazo da obra. Os impactos relatados são atrasos, custos de armazenagem, multas e perdas de produto; valores, penalidades e regras específicas ainda precisam ser levantados com Fiscal, Comex e Suprimentos.

Duas frentes de erro foram destacadas:

1. **Importação:** produto errado, informações incorretas ou ausentes.
2. **Geração de cargas:** quantidade errada de itens importados e nacionais por causa da parte fiscal.

Na reunião, o estado correto do documento SAP também não bastou: o físico precisa corresponder ao que foi lançado (identificação, lote, origem e bipagem). Por isso o desenho deve tratar **a prevenção, a detecção e a contenção do erro como requisito de arquitetura**, no mesmo nível de funcionalidade, e não como teste posterior.

**Meta proposta:** nenhum erro de classe crítica (fiscal, quantidade, lote/origem) pode **passar sem ser detectado ou contido**. “Zero erro” absoluto não é demonstrável; o que se pode demonstrar é que as falhas são impedidas, detectadas antes de produzir efeito ou isoladas e corrigidas com rastreabilidade.

## 2. Classes de erro e consequência

| Classe | Exemplos a prevenir | Consequência possível | Momento mais barato de impedir |
|---|---|---|---|
| E1 — Cadastro e importação | Material errado ou duplicado, unidade/embalagem incorreta, origem, descrição, peso ou classificação fiscal ausentes ou divergentes, fornecedor/documento incompleto. | Compra/entrada com identidade errada, bloqueio fiscal, atraso no desembaraço ou no recebimento. | Antes do dado ser aceito ou enviado ao SAP. |
| E2 — Quantidade e unidade | Conversão de unidade, arredondamento, fracionamento, soma diferente da autorizada, quantidade carregada maior ou menor que a documentada. | Divergência fiscal, falta ou excesso na obra, ajuste posterior. | Na reserva/separação e novamente antes da carga. |
| E3 — Origem e tratamento fiscal | Mistura de produto importado e nacional, lote/origem divergente do documento, uso de uma regra ou alíquota sem validação. | Multa, retenção de carga, nota incorreta. | Na identificação do lote e na liberação da saída. |
| E4 — Físico e identificação | Etiqueta errada, leitura ignorada, endereço incorreto, HU incompleta, lote trocado no picking. | O sistema afirma uma coisa e o galpão contém outra; perda e rotas de retrabalho. | No ponto de leitura, com bloqueio quando não bate. |
| E5 — Integração | Duplicidade, perda, ordem trocada, timeout com resultado desconhecido, versão antiga aplicada. | Saldo ou documento duplicado, estados divergentes entre CD e SAP. | Contrato idempotente, correlação e conciliação. |
| E6 — Processo e autoridade | Ajuste sem alçada, exceção sem dono, correção que apaga histórico, contagem aprovada por quem a executou. | Perda de rastreabilidade e correção não auditável. | Perfis, dupla aprovação e trilha imutável. |

## 3. Princípios de desenho

| # | Princípio | Implicação para o produto |
|---|---|---|
| 1 | **Barrar na entrada** | Dados obrigatórios e coerentes são validados antes de seguirem no processo. Registro incompleto fica em pendência com motivo e responsável, não segue “para ajustar depois”. |
| 2 | **Falhar fechado** | Em dúvida, o sistema bloqueia a etapa: sem identificação, lote/origem válidos ou autorização fiscal, não há picking confirmado, carga fechada ou liberação de saída. Exceção exige perfil, motivo e trilha. |
| 3 | **Uma fonte por dado** | Cada informação tem dono (SAP, APS Import, ECOPAM/PAM ou CD). O CD não recalcula nem “corrige silenciosamente” dado de outra fonte; sinaliza divergência. |
| 4 | **Confirmar pelo físico** | O estado operacional só avança após leitura/identificação correta do item, lote/origem, quantidade e endereço. Digitação manual é exceção e fica registrada. |
| 5 | **Conferência independente nos pontos de maior risco** | Segunda checagem (outra pessoa, outra leitura ou outra regra automática) para recebimento de importados, substituição de lote, fracionamento, fechamento de carga, ajuste e estorno. Pontos exatos a definir com Operações e Fiscal. |
| 6 | **Invariantes verificáveis** | As invariantes da seção 4 são codificadas e testadas continuamente (ver seção 5), não apenas descritas em documento. |
| 7 | **Estados separados** | Físico, integração, resultado funcional, contábil e fiscal são independentes, como já exige o [desenho](./desenho-solucao.md). Um “sucesso” não pode ocultar outro estado pendente. |
| 8 | **Correção por novo evento** | Erros são corrigidos por estorno, ajuste ou nova versão com referência ao original. Não se sobrescreve nem apaga histórico. |
| 9 | **Isolar sem parar tudo** | Um documento ou item com erro vai para quarentena/fila de exceção com responsável; os demais seguem. Uma mensagem inválida não pode monopolizar o processamento (controle da [seção 6 do desenho](./desenho-solucao.md)). |
| 10 | **Aprender com cada erro** | Todo erro tem classe, causa raiz, etapa onde deveria ter sido barrado e ação preventiva. Isso alimenta regras, treinamento e testes de regressão. |

## 4. Invariantes e controles propostos

Os itens abaixo são hipóteses de controle; seu conteúdo fiscal e de negócio deve ser validado.

| ID | Invariante ou controle | Classes tratadas |
|---|---|---|
| INV-01 | Todo item recebido tem identidade única de material, unidade, origem e lote conforme regra definida; sem isso, fica em quarentena. | E1, E3 |
| INV-02 | Dados de importação passam por checklist de completude e coerência antes de gerar compra/entrada: campos exigidos, formato, consistência entre documentos e duplicidade. | E1 |
| INV-03 | Em qualquer operação, a soma das quantidades por documento/item/lote/origem não excede o saldo autorizado e não cria nem perde quantidade em transformações de unidade. | E2 |
| INV-04 | Conversões de unidade e arredondamentos usam regra única, explícita e testada; quantidade sempre acompanha a unidade. | E2 |
| INV-05 | Itens importados e nacionais não se misturam em uma carga ou posição quando a regra exigir separação; a origem lida precisa coincidir com a origem exigida pelo documento. | E3, E4 |
| INV-06 | A carga só pode ser fechada se o conteúdo lido é igual ao conteúdo autorizado (item, lote/origem, quantidade). Diferença bloqueia ou exige exceção autorizada. | E2, E3, E4 |
| INV-07 | Carregado não equivale a autorizado a sair: a liberação depende do resultado fiscal/contábil exigido ou de contingência formalmente válida. | E3, E5 |
| INV-08 | Nenhuma mensagem de integração gera efeito duplicado; timeout leva à consulta antes de reenvio; versão antiga não substitui versão nova. | E5 |
| INV-09 | Toda alteração de saldo, lote, endereço, documento ou parâmetro tem usuário, horário, motivo, valor antes/depois e referência ao documento de origem. | E6 |
| INV-10 | A conciliação periódica entre CD, SAP e contagem física produz ocorrência e responsável, sem sobrescrever saldo automaticamente. | E4, E5 |

## 5. Como estressar a solução

O objetivo é tentar quebrar cada invariante antes do piloto, com dados e cenários que incluam o improvável.

| Técnica | O que fazer | Exemplos |
|---|---|---|
| Catálogo de erros | Criar uma lista viva de erros reais e plausíveis (com apoio de Comex, Fiscal, Suprimentos e Operações), cada um com resultado esperado: impedir, detectar, isolar ou corrigir. | Material trocado, planilha com campo faltante, unidade diferente, lote de outra origem, duas obras no mesmo item. |
| Testes por propriedade | Gerar muitas combinações de quantidades, unidades, frações e origens e verificar INV-03, INV-04 e INV-06. | Conservação de quantidade; soma da carga ≤ autorizado; arredondamento não cria diferença. |
| Entradas hostis | Carregar planilhas e documentos com campos ausentes, duplicados, formatos inválidos, valores extremos e versões conflitantes. | Quantidade zero ou negativa, data impossível, código ligeiramente diferente. |
| Falhas de integração | Simular perda, duplicidade, atraso, ordem invertida, timeout após gravação e resposta lenta do SAP. | Mesma confirmação enviada duas vezes; resposta que nunca chega; mensagem inválida no início da fila. |
| Erro humano e dispositivo | Testar leitura de etiqueta ilegível, bipagem fora de ordem, confirmação dupla, queda de rede, perda de bateria e tentativa de contornar a leitura. | Operador digita lote manualmente; muda de tela no meio da confirmação. |
| Cenários fiscais | Montar casos com especialistas fiscais para entrada e saída, importado e nacional, parcial e total, estorno e contingência, com resultado esperado assinado. | Exemplos apresentados na reunião servem de ponto de partida; não são regras aprovadas. |
| Execução paralela | Antes do piloto real, processar operações com dados reais saneados em paralelo ao processo atual e comparar resultados. | Mesma carga calculada pelo processo atual e pelo CD. |
| Piloto com conciliação diária | Começar com escopo limitado e conciliar CD × SAP × físico todos os dias, tratando cada diferença como aprendizado. | Meta e prazo de piloto a definir. |
| Exercício de recuperação | Treinar o time para encontrar, isolar e corrigir um erro conhecido, medindo tempo e rastreabilidade. | Carga com quantidade errada detectada depois de fechada. |

## 6. Indicadores sugeridos

Definir linha de base e metas com o negócio; este documento não fixa números.

| Indicador | Pergunta que responde |
|---|---|
| Erros por mil linhas importadas, por classe | O dado entra melhor ao longo do tempo? |
| Percentual de erros barrados antes do SAP e antes da saída | Os controles funcionam na etapa mais barata? |
| **Erros que escaparam** (descobertos após o efeito), por classe | Quanto ainda passa? O indicador mais importante para E2 e E3. |
| Divergências de carga (quantidade/origem) por carga | A geração de cargas está confiável? |
| Itens e documentos em quarentena, idade e responsável | Há acúmulo sem tratamento? |
| Tempo de detecção e de correção | Quanto tempo o erro permanece ativo? |
| Divergência da conciliação CD × SAP × físico | Os três estados estão alinhados? |
| Ocorrências por causa raiz e ação preventiva concluída | Estamos aprendendo? |
| Custos evitados e incorridos (armazenagem, multa, perda, atraso) | Qual impacto financeiro? Fonte e método precisam ser definidos. |

## 7. Critérios de aceite sugeridos para o piloto

- Cada classe de erro crítica tem cenários automatizados e manuais com resultado esperado aprovado pelo dono da regra.
- Nenhum cenário crítico conhecido resulta em carga liberada, estoque confirmado ou documento SAP incorreto sem alerta e bloqueio.
- A equipe consegue explicar, para qualquer erro, onde foi detectado, quem decidiu a correção e qual evidência permanece.
- A conciliação no piloto não tem diferença crítica sem ocorrência e dono.
- Critério de interrupção do piloto (quando parar por erro) definido antes do início.

## 8. Perguntas que precisam ser respondidas pelo negócio

1. Quais são os cinco erros mais custosos já vividos em importação e carga, com quantidade, custo e causa?
2. Quais dados são indispensáveis para aceitar uma importação, quem fornece cada um e quem valida?
3. Em quais regras de quantidade e origem a divergência é impeditiva, tolerável ou depende de aprovação?
4. Qual evidência fiscal precisa existir para um item ser incluído em uma carga e para a carga sair?
5. Que erro seria considerado inaceitável a ponto de interromper o piloto?
6. Quem é o dono de cada regra fiscal e consegue validar os cenários de teste?

As perguntas estão distribuídas no [questionário das reuniões](./questionario-preparacao-e-imersao-cd.md) pela lente de erro descrita na seção 1 daquele documento.

## 9. Relação com os demais documentos

- [Desenho da solução](./desenho-solucao.md): onde estes princípios se tornam restrições de arquitetura e a decisão D-11.
- [Fluxos operacionais](./fluxos-operacionais.md): onde os pontos de controle devem ser refletidos.
- [Consolidação da reunião](./analise-reuniao-e-materiais-2026-12-23.md): evidências de origem.
