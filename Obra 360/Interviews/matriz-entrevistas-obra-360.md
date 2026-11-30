# Matriz consolidada — Entrevistas e pesquisa quantitativa Obra 360

> Evidências derivadas de transcrições qualitativas e de 6 respostas da pesquisa quantitativa. Os indicadores antecedentes vieram de telemetria e ajudaram a direcionar as entrevistas; não são, por si só, prova de causa.

## Universo da pesquisa

- Entrevistas: Bruna (Cachoeiras), João e Solimar (Cachoeira) e participantes do Sensia Solarium.
- Pesquisa quantitativa: 6 participantes anônimos, respostas entre 24/11/2026 e 26/11/2026.
- Dados antecedentes: telemetria Firebase/Clarity, analytics comportamental e roteiros de observação em campo.
- Interpretação: n=6 permite convergências exploratórias, não inferência estatística sobre toda a população.

## 1. Informação antecedente usada para direcionar os questionários

Antes das entrevistas, os dados indicavam:

| Evidência antecedente | Hipótese que passou a ser investigada | Perguntas/observações direcionadas |
|---|---|---|
| Concentração de acesso entre os dias 8–12 e cerca de 600 usuários simultâneos | Uso mensal em lote, motivado pelo fechamento da medição | O que acontece fisicamente nesses dias? Como a medição e o fechamento são preparados? |
| 85,24% de dead taps e 28,61% de rage taps | Fricção visual, demora de resposta ou confiabilidade do app | Onde o usuário toca sem resultado? O que ocorre enquanto a tela aguarda ou sincroniza? |
| 50% das sessões usam busca | Navegação hierárquica pode ser lenta ou difícil de localizar | Usuário encontra a OP pela hierarquia ou pela busca? Por quê? |
| 15,6 minutos de sessão e várias telas por jornada | O processo exige contexto físico e alternância entre locais e serviços | Que informação vem do canteiro e qual parte é feita no app? |
| Controles paralelos e baixa atualização diária | O dado nasce fora do app e é transcrito depois | Dados são anotados em papel/Excel/WhatsApp antes do lançamento? Como evitar essa duplicação? |
| Catraca subutilizada | Presença automática não está clara ou não corresponde à frente real | Confiança no dado automático? Como corrigir alocações diferentes da realidade física? |
| FVS com baixa adesão | Vistoria pode ocorrer fora do encerramento ou ser realizada tarde | FVS acontece antes ou depois da encerramento? O que bloqueia o uso no campo? |

## 2. Relação entre a telemetria e os achados das entrevistas

| Tema | Telemetria antecedente | Evidência das entrevistas | Relação causal investigada | Resultado |
|---|---|---|---|---|
| Uso em lote mensal | Pico concentrado nos dias 8–12 | A medição é preparada em planilha/papel e a data de fechamento organiza a rotina | O fechamento mensal cria uma pressão de lote; falta atualidade semanal pode explicar a concentração | **Causa plausível, consistente em várias fontes** |
| Alternância para meios externos | 85% de dead taps/rage taps como sinal operacional, sem causa direta | 6/6 respostas quantitativas usam ou organizam dados fora do app; entrevistas citam planilha/papel | Custo de navegação, confiabilidade e limitação de campo podem explicar o uso paralelo; não há confirmação de causa única | **Convergência de mecanismo, causa não única** |
| Lentidão e conectividade | Rage taps e concentração de acessos | Instabilidade, pouca internet e poucos celulares são recorrentes | Sobrecarga e falta de conexão podem produzir repetição de toque, não apenas interface ruim | **Causa plausível confirmada pelas entrevistas** |
| Navegação por busca | 53% das sessões usam busca no analytics | Usuários preferem atalho rápido ou confirmação por local recente | Falta de contexto no catálogo pode gerar busca, mas a hierarquia pode também exigir muitos passos | **Causa plausível, requer teste de navegação** |
| Pacotes e medição conjunta | Funcionalidades de lote existem, mas têm adesão baixa | Bruna e João/Solimar relatam repetição por unidade/pavimento; Sensia sugere pacote | Baixa visibilidade e rigidez da regra podem impedir uso; outra causa é avanço desigual por unidade | **Causa parcial confirmada** |
| Catraca | Evidências de uso como presença automática não são claras | 4/6 não sabiam da alocação automática; participantes relatam conflito quando a pessoa trabalhou em outra frente | Desconhecimento explica parte da subutilização; alocação incorreta reduz confiança | **Causa mista: visibilidade + dados** |
| FVS | 5% de visualizações e baixa adesão | FVS é feita antes ou depois conforme a necessidade; preencher no celular pode ser pesado sem rede | Momento de uso, preenchimento longo e conectividade podem explicar o uso tardio | **Causa provável, não isolada** |
| Materiais | Divergências físicas/sistêmicas e baixa integração | Códigos, unidades e estoque não correspondem à linguagem da obra | Catálogo rígido e falta de sincronização podem gerar trabalho paralelo | **Causa plausível com evidência qualitativa** |

## 3. Síntese cruzada das entrevistas e quantitativo

### Controles paralelos

Todos os 6 participantes declararam coletar ou organizar dados fora do app antes do uso. Entrevistas confirmam planilhas, papel e WhatsApp. Isso sustenta a hipótese de que a duplicação é um mecanismo operacional real, mas não prova que o app seja a causa exclusiva.

### Uso diário

O CSV mostra falta de tempo, lentidão e insegurança como motivos frequentes para não apontar no mesmo dia. Entrevistas também relatam rotina corrida e cobrança concentrada no fechamento. Relação provável: o app não entrega valor imediato suficiente no momento da produção.

### Conectividade

A lentidão aparece tanto na telemetria quanto em respostas de campo. Entrevistas descrevem falha de rede, celulares compartilhados e sincronização vermelha. Relação confirmada como mecanismo: perda de confiança pode levar à espera ou ao registro externo.

### Medição em lote

A telemetria não determina se a navegação em lote funciona. Entrevistas mostram repetição de lançamento por apartamento/pavimento e interesse em pacote. Relação parcial: existe oportunidade funcional, mas ela depende de regras que respeitem diferenças físicas por unidade.

### Catraca e FVS

A baixa adesão não deve ser interpretada apenas como desconhecimento. Entrevistas mostram que o dado só é útil se corresponder à frente real e que a FVS precisa acompanhar a qualidade física da atividade.

## 4. Indicadores usuabilidade

| Métrica | Média n=6 | Faixa |
|---|---:|---:|
| Uso frequente | 7,0 | 3–10 |
| Complexidade adequada | 5,0 | 2–8 |
| Fácil de usar | 8,2 | 4–10 |
| Uso independente | 8,2 | 6–10 |
| Prático/agiliza tarefas | 4,3 | 2–10 |
| Consistente | 5,7 | 0–10 |
| Aprender rápido | 9,0 | 8–10 |
| Navegação direta | 6,0 | 3–10 |
| Confiança | 7,8 | 3–10 |
| Intuitivo | 7,7 | 3–10 |

A facilidade de aprendizagem convive com baixa praticidade percebida. Isso reforça que o problema central pode estar menos na compreensão básica e mais no custo operacional da tarefa no canteiro.

## 5. Recursos desejados

- Check-in rápido da frente em até um toque: 3 respostas.
- Lista da catraca às 16h30 para validação: 2 respostas.
- Pendências e prioridades antes do campo: 2 respostas.
- Meta semanal versus realizado por torre: 3 respostas.
- Medição já preparada no fechamento: 3 respostas.
- Modo offline: 2 respostas.
- Último local/tower/pavimento: 1 resposta.
- Registro por foto/voz: 1 resposta.

## 6. Hipóteses refinadas

| Hipótese | Base cruzada | Confirmação atual |
|---|---|---|
| H1 — O fechamento mensal concentra o uso | Pico de telemetria + falas sobre dias 8–12 + fechamento mensal | **Consistente, não causalmente isolada** |
| H2 — Offline reduz repetição e perda de dados | Rage taps + rede instável + pedidos de modo offline | **Alta prioridade; confirmar em teste controlado** |
| H3 — Check-in curto reduz acúmulo no fechamento | Uso diário pouco prático + pedido de check-in em 1 toque | **Convergente; requer protótipo** |
| H4 — Catraca é sinal, não confirmação definitiva | 4/6 não sabiam da alocação automática + conflito de frente real | **Validada como premissa; integração exige revisão humana** |
| H5 — Catálogo contextual reduz erros de material | Códigos/unidades divergentes + dificuldade quantitativa limitada | **Convergente em amostra pequena** |
| H6 — Pacotes exigem escopo e exceções por unidade | Baixa adesão + avanço desigual por unidade | **Não validada; testar em protótipo** |

## 7. Prioridades gerenciais

### P0

1. Offline-first com sincronização visível e rascunhos preservados.
2. Captura rápida contextual por torre, pavimento e frente.
3. Validação da catraca sem assumir alocação automaticamente.
4. Transparência de baixa de material e histórico de alteração.

### P1

1. Check-in semanal em até dois minutos.
2. Medição em lote com exceções por unidade.
3. Catálogo por descrição/aplicação e unidade contextual.
4. Histórico auditável de OP, vistoria e encerramento.

## 8. Validação humana pendente

- Revisar trechos de transcrição contra a gravação.
- Confirmar perfil, obra e função dos participantes quantitativos.
- Diferenciar declaração de intenção de comportamento observado.
- Testar as hipóteses em protótipo e observar tempo, erros e retrabalho.
- Não tratar correlação entre telemetria e entrevistas como causalidade confirmada.

## Limites da análise

- n=6 na pesquisa quantitativa.
- Transcrições automáticas sujeitas a imprecisão.
- Telemetria não identifica diretamente motivo ou intenção.
- Dados comportamentais podem refletir redes, dispositivos e modelo do fluxo.
- Relações de causa exigem teste controlado ou observação com evidência comportamental adicional.
