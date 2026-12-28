# Comparação dos cenários de solução para o WMS do CD

**Atualização:** 28/12/2026

**Status:** análise para decisão executiva; recomendação preliminar, não decisão aprovada.

**Escopo:** comparar alternativas de WMS para o Centro de Distribuição, todas considerando APASSOS no contexto de compras da MRV.

## 1. Síntese executiva

O **Cenário 1 — WMS próprio do CD derivado seletivamente do SIGA + APASSOS** é a recomendação preliminar para avaliação da Diretoria. Sua justificativa mais forte não é “o SIGA já existe, então o CD estará pronto” nem a alegação de que será necessariamente mais barato. É a possibilidade de construir **um produto definitivo e independente para o CD**, reaproveitando conhecimento e partes de código verificadas do SIGA, evitando uma solução provisória e uma migração planejada para outro WMS.

Essa recomendação só se sustenta se o time demonstrar, antes de assumir prazo e investimento, que:

1. o código reaproveitado reduz esforço sem carregar acoplamentos inadequados ao domínio de formas;
2. o produto CD terá domínio, dados, aplicação, suporte e ciclo de entrega próprios;
3. as regras de SAP, Fiscal e Operações para recebimento, lote/origem, quantidades, carga e liberação foram validadas;
4. o mesmo escopo operacional e os mesmos critérios de aceite foram estimados para os três cenários;
5. custo total, capacidade do time, licenças SAP, integração e datas foram comparados com evidências.

**Não há ainda base para afirmar que o Cenário 1 será o mais barato ou o único capaz de atender à data.** O business case registra que as estimativas anteriores do EWM foram desconsideradas e que os custos do WMS próprio, das interfaces e do EWM precisam ser levantados em bases comparáveis. Portanto, a decisão deve ser condicional à validação dessas evidências, e não sustentada por uma estimativa antiga ou pela expectativa de que “reutilizar código” equivale a uma adaptação simples.

## 2. Premissas comuns aos três cenários

### 2.1 Papel do APASSOS

Conforme o entendimento informado pelo solicitante, APASSOS é uma solução dentro do SAP para controlar o pedido de compras da MRV, incluindo fluxos de pagamento, workflow, adiantamentos e processos correlatos. Assim:

- APASSOS é comum aos três cenários; sua presença, isoladamente, não distingue uma alternativa de WMS das outras.
- APASSOS governa processos de compras e aprovações conforme seu escopo SAP. **Não substitui o WMS** na execução física, endereçamento, tarefas, HU, separação, conferência ou inventário do CD.
- O WMS deve receber do ecossistema SAP os documentos e dados necessários à execução e devolver resultados logísticos pelos contratos definidos com SAP. Não se presume integração ponto a ponto entre APASSOS e o WMS.
- O fluxo exato — inclusive se APASSOS cria, aprova ou apenas acompanha documentos que depois chegam ao WMS — precisa ser demonstrado por SAP/Suprimentos. APS Import/Comex também não deve ser confundido com APASSOS.
- Dependências, disponibilidade, licenças e custo de APASSOS/SAP devem ser tratados como premissas comuns, mas seus impactos nos três desenhos de integração precisam ser incluídos no orçamento.

### 2.2 Fonte de verdade e escopo equivalente

Em qualquer cenário, SAP permanece a autoridade proposta para materiais, documentos, saldo IM, fiscal e contabilização; o WMS responde pela execução física e pelo estoque operacional do CD, com conciliação. A escolha de WMS não transfere para o WMS o cálculo fiscal, a emissão de NF-e ou a decisão contábil.

As alternativas devem ser comparadas com a mesma linha de base de negócio, a ratificar: recebimento importado e nacional; identificação e segregação por lote/origem; conferência de quantidades; put-away e movimentação; saída com picking fracionado, ressuprimento e ondas conforme necessidade aprovada; conferência e fechamento da carga; dependência da liberação SAP/fiscal antes da saída física; devolução da obra; estorno após contabilização; inventário e tratamento de exceções. Por comentário do responsável pelo CD (28/12), a linha de base inclui explicitamente: trilha de compra **nacional** desde o início; **definição do lote da compra** antes da etiqueta; e **inventário** com contagem cega, alçadas, causa e plano de ação por divergência e desdobramento no SAP ([capítulo de inventário](./inventario-cd.md)). Cada cenário deve demonstrar esses três pontos. Essa linha reflete escopo informado no business case, não substitui seu detalhamento e aceite pelos donos de processo.

### 2.3 Como interpretar “derivado do SIGA”

Para esta comparação, “derivado do SIGA” significa **avaliar e reaproveitar seletivamente código, padrões e conhecimento do produto atual**, quando tecnicamente adequados, para construir um produto do CD. Não significa:

- executar o CD dentro do SIGA de formas ou compartilhar a mesma base de dados/saldo;
- fazer o WMS do CD depender de chamadas de negócio ao SIGA;
- copiar todo o SIGA ou presumir que regras de Peças, Reservas e Romaneios se aplicam a materiais e logística do CD;
- afirmar que o código está pronto, que todo componente é reutilizável ou que sua reutilização já reduziu prazo/custo.

Antes do reaproveitamento, é necessário inventariar módulos e dependências, verificar propriedade/licenças e segredos, testar isolamento de domínio, identificar alterações necessárias e registrar o que será copiado, adaptado ou refeito. A forma de manter correções entre os produtos — cópia inicial controlada, pacote compartilhado ou outra abordagem — também precisa ser decidida. Um fork com sincronização indefinida pode criar acoplamento de manutenção, embora não exista dependência operacional em runtime.

## 3. Cenário 1 — sistema próprio do CD derivado do SIGA + APASSOS

### O que é

Construir um WMS de propriedade do produto CD, com aplicação/canal operacional, API, modelo de domínio, dados, implantação, monitoramento e ciclo de releases próprios. O SIGA serve de base seletiva para acelerar capacidades comuns que passem pela avaliação de aderência; as regras e dados do CD são concebidos para o domínio de materiais, lotes, HUs, endereços, tarefas e cargas. APASSOS continua no SAP no domínio de compras e aprovações.

O produto do CD pode compartilhar serviços corporativos (por exemplo, identidade, APIM e infraestrutura) quando aprovados, mas não precisa do SIGA em execução para receber, separar ou expedir. A fronteira e a arquitetura propostas estão descritas no [desenho da solução](./desenho-solucao.md).

### Prós

- **Aproveita ativos reais do time:** código, padrões de interface, experiência operacional e conhecimento do domínio SIGA podem reduzir descoberta e implementação se os componentes forem realmente compatíveis.
- **Pode ser ajustado aos riscos específicos do CD:** controles de cadastro/importação, lote/origem, quantidade, fracionamento e fechamento de carga podem ser desenhados como invariantes do produto, com bloqueios e trilhas próprias.
- **Um WMS definitivo desde o início:** evita planejar uma primeira solução já destinada a ser substituída e evita a migração de inventário, HUs, endereços, tarefas e documentos abertos para outro WMS.
- **Evolução orientada pelo negócio MRV:** a MRV mantém controle do backlog, prioridades, regras operacionais e evolução do produto, sem depender exclusivamente do roadmap de um WMS de fornecedor.
- **Domínio e falhas isolados:** separação de dados e releases reduz o risco de uma mudança do CD afetar o SIGA de formas, desde que ownership e pipelines realmente sejam independentes.
- **Escopo construído por etapas:** dá para limitar um piloto a obras, materiais e processos selecionados, expandindo após validar operação, integração e controles de erro.

### Contras e riscos

- **“Código derivado” não equivale a produto pronto:** a maior parte do esforço pode estar em regras novas, integrações SAP, estados contábil/fiscal, operação e certificação, não nas telas ou estruturas reaproveitadas.
- **Risco de herdar dívida técnica:** arquitetura, nomenclatura, entidades, convenções ou escolhas do SIGA podem não representar um WMS de materiais. Reaproveitar sem isolamento perpetua limitações e torna correções mais difíceis.
- **Duas aplicações semelhantes para manter:** correções úteis aos dois produtos podem divergir. Se a estratégia de compartilhamento não for explícita, o time pode manter um fork difícil de atualizar ou duplicar correções relevantes.
- **Responsabilidade de produto e operação recai sobre a MRV/time:** backlog, suporte, segurança, observabilidade, disponibilidade, gestão de vulnerabilidades, continuidade, documentação e evolução precisam de responsáveis permanentes.
- **Integração SAP não é eliminada:** contratos, idempotência, tratamento de timeout, conciliação, confirmação funcional e homologação continuam necessários. Interfaces podem ser mais customizadas do que em um WMS SAP standard.
- **Ajustes fiscais exigem autoridade das áreas:** um WMS próprio pode validar e bloquear eventos, mas não deve inventar regras tributárias nem assumir o lugar de SAP/Fiscal.
- **Risco de subestimar validação:** testes de pico, dispositivos, Wi-Fi, leitura/etiquetas, virada, suporte ao piloto e treinamento também compõem o esforço; não são resolvidos pela reutilização de fonte.

### Condições para ser uma escolha defensável

1. Revisão técnica de reaproveitamento com lista de ativos, esforço evitado medido, dívida encontrada e decisão copiar/adaptar/refazer.
2. Arquitetura CD independente e ownership nomeado, sem compartilhamento de banco, saldo ou processo de negócio com SIGA.
3. Custos de desenvolvimento, integração, sustentação e segurança estimados para o mesmo horizonte e escopo do EWM.
4. Demonstração dos casos de erro críticos com Operações, SAP e Fiscal: a solução deve bloquear ou sinalizar divergências antes do efeito físico, fiscal ou contábil.

## 4. Cenário 2 — SIGA provisório, depois EWM + APASSOS

### O que é

Implantar e adaptar o SIGA como solução de transição para iniciar a operação do CD; em uma segunda etapa, implantar SAP EWM e migrar a execução do CD para ele. APASSOS permanece no SAP ao longo das duas etapas. Esta alternativa **assume intencionalmente dois WMS em sequência** e uma mudança planejada de sistema durante o ciclo de vida do CD.

### Prós

- **Pode antecipar uma operação inicial**, caso o SIGA esteja apto a suportar o escopo mínimo mais cedo do que o EWM e exista uma janela que não possa ser atendida aguardando a implementação definitiva.
- **Permite ganhar experiência operacional antes do EWM:** piloto pode revelar volumes, qualidade de dados, leiaute, exceções e jornada real para orientar configuração posterior.
- **Mantém um destino SAP previsto:** se a decisão estratégica já exigir EWM em horizonte definido, o cenário oferece um caminho explícito para chegar a ele em vez de perpetuar o SIGA.
- **Pode reduzir o risco de implantação big bang do EWM**, desde que o período provisório tenha escopo limitado, data de saída e critérios de migração claros.

### Contras e riscos

- **Paga e entrega duas soluções:** adaptação do SIGA, interfaces e suporte da primeira etapa somam-se à implantação, licenças, configuração, integração e sustentação do EWM.
- **A migração é um projeto de risco, não uma troca de tela:** precisa converter e reconciliar saldos, lotes/origens, HUs e seus conteúdos, endereços, bloqueios, documentos em andamento, tarefas abertas e histórico necessário para auditoria.
- **Integrações e controles podem ser construídos duas vezes:** o contrato com SAP para o SIGA provisório pode precisar ser refeito para EWM; mapear equivalência não garante comportamento idêntico nem ausência de duplicidade.
- **Mudança em operação ativa:** corte pode parar recebimentos/expedições, criar divergência entre físico e SAP e exigir inventário ou janela de congelamento. A estratégia de retorno ao sistema anterior também precisa ser testada.
- **Treinamento e mudança duplicados:** operadores e suporte aprendem dois fluxos; perfis, dispositivos, relatórios e procedimentos podem mudar entre fases.
- **A solução provisória pode virar permanente:** se EWM atrasar, o prazo temporário se alonga, aumentando custo de sustentação e tornando a migração mais difícil; “temporário” sem funding e marco de saída não controla esse risco.
- **Pode duplicar riscos justamente nas etapas críticas:** se controles de erro, origem fiscal ou load verification não estiverem completos no provisório, o primeiro ciclo de importação/carga continuará vulnerável.

### Quando poderia fazer sentido

Somente se houver prova de que o EWM não pode estar pronto para um marco operacional obrigatório, que o SIGA consegue cumprir com segurança o escopo provisório, e que o valor de evitar atraso excede o custo incremental de dois WMS e da migração. Deve haver saída com data/critério, orçamento aprovado para ambas as fases, migração ensaiada e proibição de escrita simultânea de estoque nos dois sistemas.

Sem esses elementos, o cenário combina a incerteza de prazo/custo de um WMS próprio com os custos e riscos da implantação EWM, sem capturar o benefício de uma única solução definitiva.

## 5. Cenário 3 — EWM + APASSOS

### O que é

Implantar SAP EWM como WMS definitivo desde o início, em integração com os processos SAP e APASSOS. O desenho, edição/release, licenças, depósito, configuração, extensões, interface com o ERP, dispositivos e responsabilidades de operação precisam ser detalhados para o cenário MRV. A existência de componentes EWM em QAS não comprova depósito configurado, prontidão de produção, escopo licenciado ou estimativa aprovada.

### Prós

- **Aderência à estratégia SAP:** mantém execução do armazém no ecossistema SAP e pode aproveitar integração, dados e governança corporativa existentes quando o cenário e o release confirmarem esse benefício.
- **Uma solução definitiva e sem migração programada:** evita a etapa provisória e a conversão planejada de estoque entre WMS.
- **Capacidades WMS standard para avaliar:** recebimento, put-away, HU, tarefas, waves, inventário, reposição e integração com estoque SAP podem reduzir a necessidade de construir funcionalidades equivalentes, conforme edição, configuração e escopo.
- **Responsabilidade de produto mais alinhada ao fornecedor**, se houver suporte, consultoria e competências SAP adequados; isso não elimina a responsabilidade MRV por processo, parametrização, testes e operação.
- **Possível padronização com outros processos SAP:** pode beneficiar suporte e governança corporativa se os processos, equipes e arquitetura-alvo forem compatíveis.

### Contras e riscos

- **Custo e licença não estão validados:** a estimativa anterior de projeto foi desconsiderada. Licença de EWM, recursos avançados, Digital Access, consultoria, integrações, ambiente e sustentação precisam ser cotados para o contrato e release efetivos.
- **“SAP standard” ainda exige desenho e configuração:** warehouse number, tipos/áreas/endereço, estratégias, HU/SSCC, RF, exceções, autorizações e integrações precisam ser definidos, construídos/configurados e homologados.
- **Aderência ao processo MRV pode exigir extensão ou mudança de processo:** regras de lote/origem, importação, fracionamento, ondas, devolução, estorno e composição de carga devem ser demonstradas no release escolhido; não presumir aderência completa pelo nome EWM.
- **Prazo depende de disponibilidade de especialistas e decisões:** SAP/Basis, Fiscal, integração, licenças, dados, dispositivos e operação precisam estar disponíveis. Não há estimativa validada que prove atendimento aos marcos operacionais.
- **Dependência do roadmap/ecossistema SAP:** mudanças de versão, contratos, parceiros e especialistas podem afetar custo e velocidade de evolução.
- **Risco de escopo/licença por edição:** funções avançadas podem exigir edição, componentes ou licenças adicionais. A classificação “Basic/Advanced” deve ser comprovada para o cenário e contrato específicos.
- **Integração com sistemas fora do EWM segue necessária:** APASSOS, APS Import/Comex, AWARE/TM e canais corporativos exigem fluxos, monitoramento e propriedade claros mesmo dentro do ecossistema SAP.

### Quando poderia ser a melhor escolha

Quando o fit-gap comprovar que EWM atende o escopo MRV com pouca extensão, o contrato/licenciamento estiver confirmado, SAP garantir recursos e data, e o custo total de implantação e sustentação for competitivo no mesmo horizonte comparativo. É a alternativa mais forte se a prioridade executiva for padronização SAP e houver capacidade de implantação, não apenas por ser produto SAP.

## 6. Comparação executiva

As classificações abaixo são qualitativas e condicionais. Não representam estimativas ou pontuações aprovadas.

| Critério | Cenário 1 — Próprio derivado do SIGA | Cenário 2 — SIGA provisório → EWM | Cenário 3 — EWM direto |
|---|---|---|---|
| WMS definitivo | CD próprio | EWM, após transição | EWM |
| Número de implantações WMS | Uma | Duas | Uma |
| Uso do código SIGA | Seletivo, após análise e sob ownership CD | Adaptação operacional provisória; depende do desenho do SIGA escolhido | Não necessário ao produto de execução |
| Migração entre WMS | Não planejada | Obrigatória e crítica | Não planejada |
| Integração SAP | Construída/homologada para o WMS próprio | Precisa servir ao provisório e depois ao EWM, com conversão/corte | Configuração e integração SAP/EWM a desenhar e homologar |
| Fit para processo específico MRV | Alto potencial, ao custo de construir e validar | Pode ser ajustado no provisório e depois refeito/alinhado ao EWM | Fit depende do standard, configuração, edição e extensões |
| Prazo | Pode se beneficiar de ativos SIGA; ainda sem prova de esforço/prazo final | Pode antecipar a primeira etapa, mas posterga a solução final e adiciona migração | Depende de configuração, licença, equipe e integração; prazo não confirmado |
| Custo de ciclo de vida | Desenvolvimento + integração + operação/sustentação próprios; ainda não comparado | Custo das duas fases, operação provisória e migração | Licença + implementação/configuração + integração + sustentação; ainda não comparado |
| Principal benefício | Controle e adaptação ao CD sem migração programada | Mitigação de um prazo inicial, caso comprovada | Padronização e solução SAP definitiva |
| Principal risco | Subestimar construção e manutenção do produto | Pagar duas vezes e migrar estoque/processos em operação | Subestimar licença, fit-gap, configuração e capacidade SAP |
| Evidência que mais falta | Auditoria de reuso, plano de produto e estimativa de esforço total | Plano e custo de migração, duração do provisório e gatilho de saída | Cotação/licença, fit-gap e plano de implantação com equipe/data |

### Leitura da matriz

- **Cenário 1 versus Cenário 2:** o Cenário 1 evita a migração planejada; o Cenário 2 só compensa essa duplicidade se a janela de negócio exigir operar antes do EWM e o benefício de antecipação for mensurável.
- **Cenário 1 versus Cenário 3:** a comparação não é “desenvolver de graça versus licenciar caro”. É controle de produto e fit específico versus capacidades SAP standard, comparados por custo total, prazo comprovado, aderência, equipe, risco e operação.
- **Cenário 2 versus Cenário 3:** se o EWM for a decisão definitiva, avaliar se a primeira etapa SIGA reduz risco real de data ou apenas adiciona uma implantação e uma migração que poderiam ser evitadas.
- **APASSOS não é critério diferenciador do WMS:** deve existir nos três cenários, com responsabilidades e custos comuns claramente separados dos custos incrementais de cada alternativa.

## 7. Justificativa recomendada para apresentar à Diretoria

> Recomendamos avaliar como preferencial o desenvolvimento de um WMS próprio do CD, derivado seletivamente do SIGA, em conjunto com APASSOS no SAP. A proposta mantém a execução do CD como produto definitivo e independente, aproveita ativos internos somente quando a análise técnica comprovar reutilização segura e evita introduzir uma migração de WMS como parte do plano-base. A escolha não pressupõe menor custo nem prontidão do SIGA: depende de estimativa comparável, validação de fit, contratos SAP e evidência de que os controles críticos de importação e carga podem ser implementados, testados e operados nos marcos necessários.

### Argumentos que sustentam a preferência — se comprovados

1. **Evitar custo e risco de uma transição não obrigatória:** no Cenário 2, a migração para EWM é parte do desenho, com custo e risco próprios. Se a empresa quer um WMS definitivo, a solução provisória precisa provar o valor de antecipação que justifica pagar a transição.
2. **Reaproveitar o que já existe sem herdar o domínio errado:** o SIGA pode reduzir descoberta e acelerar padrões de conferência, localização e operação; a aderência é item a item, e regras de Peças/Reservas não são copiadas para materiais do CD.
3. **Projetar os controles para os erros de maior impacto:** validação de cadastro/importação, lote/origem e quantidades de carga deve ser demonstrada nos três cenários. No próprio CD, a MRV pode priorizar essas invariantes e critérios de aceite, mantendo SAP como autoridade fiscal/contábil.
4. **Manter autonomia do produto:** um CD com API, dados, implantação e suporte próprios pode evoluir sem sincronizar releases do SIGA de formas nem depender de execução dele.
5. **Decidir com custo completo, não com percepção:** comparar investimento, licenças, integração, implantação, risco de parada e sustentação. A preferência pelo Cenário 1 só se mantém se o seu TCO e risco forem aceitáveis frente ao EWM.

### Por que não escolher automaticamente os outros

- **Não escolher o Cenário 2 por “ser mais rápido”:** exigir cronograma que prove o marco antecipado, escopo provisório seguro, custo adicional, duração máxima, funding da migração e ensaio de corte. Sem isso, “provisório” pode virar uma segunda plataforma permanente.
- **Não escolher o Cenário 3 apenas por “ser SAP standard”:** exigir demonstração do processo de ponta a ponta no release/licença disponíveis, estimativa de implementação e integração, disponibilidade de equipe e confirmação de data. “EWM instalado em QAS” não equivale a CD pronto para operação.
- **Não escolher o Cenário 1 apenas por “já temos SIGA”:** exigir avaliação de reuso, arquitetura alvo, dono de produto e sustentação, backlog do CD, estimativa de construção e prova de controles críticos.

## 8. Provas necessárias antes da decisão final

1. **Fit-gap comum:** para cada requisito da linha de base, registrar cenário, suporte standard ou código/configuração necessária, evidência demonstrada, área que aceita e teste previsto.
2. **Estimativa em base comum:** mesmo escopo, volumes, premissas, equipe, ambiente, integração, testes, implantação, contingência e horizonte de sustentação. Para Cenário 2, incluir as duas fases e migração.
3. **Custo total de propriedade:** considerar desenvolvimento/configuração, licenças, Digital Access, middleware/APIs, infraestrutura, segurança, dispositivos, consultoria, dados, capacitação, suporte, upgrades e custo de oportunidade da equipe.
4. **Cronograma integrado:** separar APS Import/compra, prontidão WMS, teste integrado, primeira entrada física, saída fiscal, piloto assistido e expansão. O business case registra marcos distintos; a data WMS precisa de aceite próprio.
5. **Demonstração de erros:** usar exemplos de material incorreto/incompleto, origem divergente, lote da compra definido incorretamente, unidade/quantidade errada, duplicidade/timeout SAP, carga com quantidade ou lote incompatível e divergência de inventário com ajuste no SAP, em compras importadas e nacionais. Aprovar resultado esperado com Fiscal, SAP e Operações.
6. **Modelo de operação e suporte:** nomear product owner, responsáveis SAP/integração, equipe de sustentação, SLA, monitoração, contingência, treinamento e alçada de correção.
7. **Se houver reaproveitamento SIGA:** evidenciar módulos selecionados, compatibilidade, esforço evitado, dívida não herdada, estratégia de atualização/correção e revisão de propriedade/licenças.
8. **Se houver transição (Cenário 2):** definir sistema de registro único em cada fase, política de congelamento, reconciliação, ensaio de migração, critérios de rollback, data de saída e financiamento aprovado do EWM.

## 9. Perguntas que a Diretoria pode fazer

| Pergunta provável | Resposta sustentada hoje | Evidência que falta |
|---|---|---|
| Por que não usar EWM diretamente? | É alternativa válida e definitiva; não há comparação concluída de custo, licença, fit-gap e prazo. | Proposta SAP/implementador, release/licença, cronograma, demonstração e TCO. |
| O SIGA está pronto para o CD? | Não. Há capacidades úteis como referência, mas o CD tem domínio e processos próprios. | Fit-gap, arquitetura CD, backlog e estimativa de reuso/adaptação. |
| O desenvolvimento próprio será mais barato? | Ainda não é possível afirmar. | TCO homogêneo e custo da equipe/sustentação no mesmo horizonte. |
| Como evitamos erro fiscal se o WMS é próprio? | SAP/Fiscal continuam autoridade; o WMS valida execução, identifica divergência e impede a liberação quando o processo aprovado exigir. | Regras assinadas, contratos, estados, contingências e testes ponta a ponta. |
| Por que não usar SIGA temporariamente e migrar depois? | Só se o benefício de antecipação superar o custo de duas implantações e a migração. | Plano/custo de migração, janela operacional e prova de que Cenário 1 ou 3 não atendem o marco. |
| APASSOS já resolve a integração com o CD? | Não se deve presumir isso. APASSOS está no processo de compras SAP; o WMS precisa dos documentos e respostas logísticas por interfaces definidas. | Fluxo demonstrado APASSOS → SAP → WMS e responsabilidades SAP/Suprimentos. |
| E se o código SIGA não servir? | Cenário 1 continua sendo produto próprio, mas perde o benefício esperado de reuso e pode deixar de ser preferível. | Revisão técnica antes do compromisso de prazo e investimento. |

## 10. Evidências, limites e documentos relacionados

- A [consolidação da reunião e dos materiais](./analise-reuniao-e-materiais-2026-12-23.md) registra que a diretriz informada em 23/12 foi solução definitiva, sem etapa temporária; o PMO anterior ainda mencionava SIGA temporário e migração para EWM.
- O [business case](<./Material/OneDrive/Importação e CD/BC-2026-063 · SIGA para o CD – Business case.md>) registra que valores anteriores do EWM foram desconsiderados, que custos do produto próprio e da integração estão pendentes e que a diretriz de solução definitiva ainda precisa ser refletida nos materiais executivos.
- O [desenho preliminar](./desenho-solucao.md) especifica a fronteira independente proposta para o CD.
- A [análise crítica dos fluxos em PDF e HTML](./analise-fluxos-cd-pdf-html.md) registra riscos de processo e inconsistências que devem ser corrigidos independentemente do WMS escolhido.
- O [princípio de redução de erros](./principio-reducao-de-erros.md) descreve invariantes, testes e indicadores para validação.
- O [questionário de preparação e imersões](./questionario-preparacao-e-imersao-cd.md) deve usar os três cenários para preparar a conversa executiva sem apresentar premissas não comprovadas como fatos.

Este documento não é parecer fiscal, cotação SAP, estimativa de projeto ou decisão arquitetural aprovada. Fontes sobre EWM, SIGA e custos têm os limites e a proveniência descritos na consolidação referenciada.
