# Contexto: SIGA no Centro de Distribuição GL28

> Índice de decisões da iniciativa. Cada módulo acrescenta ou atualiza apenas a própria seção, em linhas curtas. Detalhes ficam nos artefatos; aqui entram decisões e ponteiros. Não copiar tabelas nem listas de Out of Scope. Aprovações ficam em `aprovacoes.md`.

| | |
| :--- | :--- |
| **Slug** | `cd-gl28-siga` |
| **Sponsor** | José Ronaldo (business case, E088); confirmar se também responde pela imersão |
| **Trilha** | A definir; sugestão: Completa (problema novo e hipóteses de risco alto) |
| **Frentes** | Design — Vinicius (a confirmar); Produto — a definir |
| **Módulo atual** | 1 — Discovery, aguardando aprovação |
| **Última atualização** | 2026-12-28 |

## 1–2. Por quê

- **Propósito:** a definir no Módulo 2
- **Visão de Produto:**
- **Dores validadas:** nenhuma; sete candidatas (P1 a P6, das obras; P7, erros de importação e carga), sem impacto medido
- **OKRs:** KR1 — ; KR2 — ; KR3 —
- **Restrições:** 15 de abril como data de trabalho (C1); quatro itens no go-live (C2); só o CD (C3); implementação do EWM fora do escopo, com as funções dele como referência (C6); sistema novo, o WMS do CD, com base no SIGA (C7), com arquitetura a formalizar (D30); contrato de integração com o SAP a definir (D31); no SIGA, nada pronto para o CD sem adaptação e nenhuma interface SAP (C8); dados de motorista, operador e assinatura se a especificação for mantida
- **Hipóteses:** a formular no Módulo 2, a partir de S9, S11 a S17 e S19 a S21
- **Detalhes:** `00-insumos/INVENTARIO.md`, `evidencias.md`, `01-discovery.md`, `02-estrategia.md`

## 3–4. Usuário e escopo

- **Protopersona:**
- **Jornada To-Be:** J1 — ; J2 —
- **MVP:** FF-01 — ; FF-02 —
- **Fora do MVP:**
- **Ressalvas de viabilidade:**
- **Integrações com outros produtos:** [nenhuma / dependências e fornecimentos, uma linha]
- **Detalhes e Out of Scope:** `03-modelagem.md`, `04-feature-frames.md`

## 5. Interface

- **Telas:** T-01 — ; T-02 —
- **Lacunas do Design System:**
- **Teste de usabilidade:** [não executado / resultado]
- **Detalhes:** `05-prototipacao.md`

## 6. Handoff

- **Issues:**
- **Instrumentação:** [eventos e linhas de base pendentes]
- **Pendências técnicas:**
- **Detalhes:** `06-handoff.md`

## 7–8. Pós-entrega

- **Achados priorizados:**
- **Experimentos:**

## Produto (comunicação e decisão)

Seção da frente de Produto. A frente de Design não a altera, e a de Produto não altera as demais.

- **One-Pager:** [não elaborado / uma linha]
- **Business Case:** [não elaborado / benefício / completo, e o que está pendente de dados]
- **Decisões:** DEC-01 — ; DEC-02 —
- **Roadmap:** [não elaborado / uma linha]
- **Resumo executivo:** [não elaborado / bloco resumido]
- **Detalhes:** `produto/`

## Portfólio (PMStudio)

Preenchida quando a iniciativa for acompanhada no PMStudio; lida por `iniciativa.py exportar-pmstudio`. Os valores seguem a configuração do workspace (`docs/integracao-pmstudio.md`). Itens separados por `;`.

- **Categoria:**
- **Fase:**
- **Modelo de gestão:**
- **Líderes:**
- **Tipo de valor:**
- **Alavancas:**
- **Ambições:**

## Dúvidas abertas

| # | Dúvida | Quem pode responder |
| :--- | :--- | :--- |
| D30 | Quem formaliza a arquitetura do WMS do CD e quem é o dono do produto? | Arquitetura e sponsor |
| D14 | O WMS do CD é a solução definitiva ou o EWM só está fora desta etapa? | Vinicius; depois, TI e negócio |
| D1 | O que o WMS do CD precisa executar em 15 de abril? | Boanerges Gomes e José Ronaldo |
| D17 | O que o negócio espera das ondas? | Boanerges Gomes e operação |
| D26 | Quais funções do EWM o WMS do CD deve reproduzir? | Operação, arquiteto e time do WMS do CD |
| D31 | Quem é o dono do contrato de integração entre o WMS do CD e o SAP? | Time SAP e arquiteto |
| D21 | O que o CD faz se o WMS do CD não ficar pronto ou parar? | Boanerges Gomes |
| D32 | O processo de compras será realizado pelo CD? | Suprimentos e Planejamento/MRP |
| D33 | O CD vai armazenar acima do planejado, para reposição? | Suprimentos, Planejamento/MRP e obras |
| D34 | A compra nacional entra desde o início ou os importados vêm primeiro? | Responsável pelo CD, Suprimentos e sponsor |
| D35 | O que vem primeiro na saída: a nota fiscal ou a baixa no estoque? | Fiscal, SAP SD e arquiteto |
| D36 | Devolução, estorno e reabastecimento entram na primeira entrega? | Responsável pelo CD, operação e sponsor |
| Demais | Ver `01-discovery.md` | — |
