# Planejamento do projeto EWM SAP

> **Origem:** `originais/documentos/planejamento-ewm.docx` · **Tipo:** Documento convertido · **Método:** pandoc (docx para Markdown) · **Validação:** Pendente

**Limites desta conversão:** Imagens não descritas, salvo indicação.

---

**Planejamento – Implementação EWM Embedded**

1. **Cronograma**

| | **\#** | Fase | Entregáveis principais | Início (sem.) | Duração (sem.) | Fim (sem.) | Dias úteis | Escopo | |
|---|---|---|---|---|---|---|---|---|---|
| | **1** | Mobilização e governança | Equipe, plano de projeto, ambiente, escopo e critérios de aceite | 1 | 1 | 1 | 2 | Núcleo | |
| | **2** | Análise e Blueprint | Processos de entrada e saída, estrutura física, lote e etiqueta, desenho de integração | 2 | 4 | 5 | 20 | Núcleo | |
| | **3** | Fundação e estrutura física | Warehouse, storage types, seções, bins, packaging specification e mapeamento ERP-EWM | 7 | 2 | 8 | 10 | Núcleo | |
| | **4** | Entrada: HU, etiqueta, put-away, RF | HU e etiqueta SSCC, put-away por regra, RF com perfil de verificação e GR no ERP | 9 | 2 | 10 | 10 | Núcleo | |
| | **5** | Saída: picking, GI, faturamento | Picking FEFO, embalagem, carga, GI automático, jobs de faturamento e NF-e | 11 | 2 | 12 | 10 | Núcleo | |
| | **6** | Frete: TM Basic e TU | Freight unit e freight order, contrato de frete, TU no EWM, FSD e CT-e | 13 | 1 | 13 | 5 | Opcional | |
| | **7** | Dados mestres e migração | Packspec, dimensões e peso, bins, saldos por lote e bin, cargas de teste e cutover | 7 | 1 | 7 | 5 | Núcleo | |
| | **8** | Testes integrados e UAT | Ciclos integrados, teste de RF e impressão, UAT e performance | 14 | 2 | 15 | 10 | Núcleo | |
| | **9** | Treinamento e preparação | Treinamento de operadores e key users, plano de Cutover e ensaio | 17 | 2 | 18 | 10 | Núcleo | |
| | **10** | Go-live e Cutover | Corte de saldos, ativação do Warehouse e suporte no chão | 19 | 1 | 19 | 1 | Núcleo | |
| | **11** | Operação assistida | Suporte reforçado, ajuste de regras, conciliação ERP-EWM e encerramento | 20 | 1 | 20 | 2 | Núcleo | |
| | **12** | Gestão do projeto (contínua) | Governança, riscos, comunicação, controle de escopo e de custo | 1 | 20 | 20 | 100 | Núcleo | |
| | | | | | | | | | |

2. **GANT**

| | |        |        |        |        |        |        |        |        |        |         |         |         |         |         |         |         |         |         |         |         |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|     | **Fase** | **S1** | **S2** | **S3** | **S4** | **S5** | **S6** | **S7** | **S8** | **S9** | **S10** | **S11** | **S12** | **S13** | **S14** | **S15** | **S16** | **S17** | **S18** | **S19** | **S20** |
|     | Mobilização e governança | █ | | | | | | | | | | | | | | | | | | | |
|     | Análise e blueprint | | █ | █ | █ | █ | | | | | | | | | | | | | | | |
|     | Fundação e estrutura física | | | | | | | █ | █ | | | | | | | | | | | | |
|     | Entrada: HU, etiqueta, put-away, RF | | | | | | | | | █ | █ | | | | | | | | | | |
|     | Saída: picking, GI, faturamento | | | | | | | | | | | █ | █ | | | | | | | | |
|     | Frete: TM Basic e TU | | | | | | | | | | | | | █ | | | | | | | |
|     | Dados mestres e migração | | | | | | | █ | | | | | | | | | | | | | |
|     | Testes integrados e UAT | | | | | | | | | | | | | | █ | █ | | | | | |
|     | Treinamento e preparação | | | | | | | | | | | | | | | | | █ | █ | | |
|     | Go-live e cutover | | | | | | | | | | | | | | | | | | | █ | |
|     | Operação assistida | | | | | | | | | | | | | | | | | | | | █ |
|     | Gestão do projeto (contínua) | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ |

3. **Mapa de Alocação**

| Perfil | Fase | Alocação | Horas | Custo (R\$) | Início (sem.) | Fim (sem.) | Semanas |
|---|---|---|---|---|---|---|---|
| PConsultor EWM | Análise e blueprint | 100% | 160,0 | R\$ 32.000,00 | 2 | 5 | 4 |
| Consultor EWM | Fundação e estrutura física | 100% | 80,0 | R\$ 16.000,00 | 7 | 8 | 2 |
| Consultor EWM | Entrada: HU, etiqueta, put-away, RF | 100% | 80,0 | R\$ 16.000,00 | 9 | 10 | 2 |
| Consultor EWM | Saída: picking, GI, faturamento | 100% | 80,0 | R\$ 16.000,00 | 11 | 12 | 2 |
| Consultor EWM | Testes integrados e UAT | 100% | 80,0 | R\$ 16.000,00 | 14 | 15 | 2 |
| Consultor EWM | Treinamento e preparação | 50% | 40,0 | R\$ 8.000,00 | 17 | 18 | 2 |
| Consultor EWM | Go-live e cutover | 100% | 40,0 | R\$ 8.000,00 | 19 | 19 | 1 |
| Consultor EWM | Operação assistida | 100% | 40,0 | R\$ 8.000,00 | 20 | 20 | 1 |
| Consultor TM Basic | Análise e blueprint | 25% | 40,0 | R\$ 8.000,00 | 2 | 5 | 4 |
| Consultor TM Basic | Frete: TM Basic e TU | 100% | 40,0 | R\$ 8.000,00 | 13 | 13 | 1 |
| Consultor TM Basic | Testes integrados e UAT | 25% | 20,0 | R\$ 4.000,00 | 14 | 15 | 2 |
| Consultor TM Basic | Go-live e cutover | 25% | 10,0 | R\$ 2.000,00 | 19 | 19 | 1 |
| Desenvolvedor ABAP e Adobe Forms | Entrada: HU, etiqueta, put-away, RF | 100% | 80,0 | R\$ 16.000,00 | 9 | 10 | 2 |
| Desenvolvedor ABAP e Adobe Forms | Saída: picking, GI, faturamento | 50% | 40,0 | R\$ 8.000,00 | 11 | 12 | 2 |
| Desenvolvedor ABAP e Adobe Forms | Frete: TM Basic e TU | 50% | 20,0 | R\$ 4.000,00 | 13 | 13 | 1 |
| Desenvolvedor ABAP e Adobe Forms | Testes integrados e UAT | 50% | 40,0 | R\$ 8.000,00 | 14 | 15 | 2 |
| Desenvolvedor ABAP e Adobe Forms | Operação assistida | 25% | 10,0 | R\$ 2.000,00 | 20 | 20 | 1 |

4. **Resumo Financeiro**

| | | | | |
|---|---|---|---|---|
| | **Geral** | | | |
| | Custo base (R\$) | R\$ 180.000,00 | | |
| | Reserva de contingência (R\$) | R\$ 18.000,00 | | |
| | **Total estimado (R\$)** | **R\$ 198.000,00** | | |
| | Custo direto da fase opcional de frete (R\$) | R\$ 12.000,00 | | |
| | Total sem a fase opcional de frete, com contingência (R\$) | R\$ 184.800,00 | | |
| | Horas totais | 900,0 | | |
| | Duração (semanas de 5 dias úteis) | 20 | | |
| | | | | |
| | **Custo por perfil** | | | |
| | Perfil | Horas | Custo (R\$) | % do custo base |
| | Consultor EWM | 600,0 | R\$ 120.000,00 | 66,7% |
| | Consultor TM Basic | 110,0 | R\$ 22.000,00 | 12,2% |
| | Desenvolvedor ABAP e Adobe Forms | 190,0 | R\$ 38.000,00 | 21,1% |
| | **Total** | 900,0 | R\$ 180.000,00 | 100,0% |
| | | | | |
| | **Custo por fase** | | | |
| | Fase | Horas | Custo (R\$) | % do custo base |
| | Mobilização e governança | 0,0 | R\$ 0,00 | 0,0% |
| | Análise e blueprint | 200,0 | R\$ 40.000,00 | 22,2% |
| | Fundação e estrutura física | 80,0 | R\$ 16.000,00 | 8,9% |
| | Entrada: HU, etiqueta, put-away, RF | 160,0 | R\$ 32.000,00 | 17,8% |
| | Saída: picking, GI, faturamento | 120,0 | R\$ 24.000,00 | 13,3% |
| | Frete: TM Basic e TU | 60,0 | R\$ 12.000,00 | 6,7% |
| | Dados mestres e migração | 0,0 | R\$ 0,00 | 0,0% |
| | Testes integrados e UAT | 140,0 | R\$ 28.000,00 | 15,6% |
| | Treinamento e preparação | 40,0 | R\$ 8.000,00 | 4,4% |
| | Go-live e cutover | 50,0 | R\$ 10.000,00 | 5,6% |
| | Operação assistida | 50,0 | R\$ 10.000,00 | 5,6% |
| | Gestão do projeto (contínua) | 0,0 | R\$ 0,00 | 0,0% |
| | **Total** | 900,0 | R\$ 180.000,00 | 100,0% |
