# D11 — planejamento-ewm.md

D11:L0001 | # Planejamento do projeto EWM SAP
D11:L0002 | > **Origem:** `originais/documentos/planejamento-ewm.docx` · **Tipo:** Documento convertido · **Método:** pandoc (docx para Markdown) · **Validação:** Pendente
D11:L0003 | **Limites desta conversão:** Imagens não descritas, salvo indicação.
D11:L0004 | ---
D11:L0005 | **Planejamento – Implementação EWM Embedded**
D11:L0006 | 1. **Cronograma**
D11:L0007 | | | **\#** | Fase | Entregáveis principais | Início (sem.) | Duração (sem.) | Fim (sem.) | Dias úteis | Escopo | |
D11:L0008 | |---|---|---|---|---|---|---|---|---|---|
D11:L0009 | | | **1** | Mobilização e governança | Equipe, plano de projeto, ambiente, escopo e critérios de aceite | 1 | 1 | 1 | 2 | Núcleo | |
D11:L0010 | | | **2** | Análise e Blueprint | Processos de entrada e saída, estrutura física, lote e etiqueta, desenho de integração | 2 | 4 | 5 | 20 | Núcleo | |
D11:L0011 | | | **3** | Fundação e estrutura física | Warehouse, storage types, seções, bins, packaging specification e mapeamento ERP-EWM | 7 | 2 | 8 | 10 | Núcleo | |
D11:L0012 | | | **4** | Entrada: HU, etiqueta, put-away, RF | HU e etiqueta SSCC, put-away por regra, RF com perfil de verificação e GR no ERP | 9 | 2 | 10 | 10 | Núcleo | |
D11:L0013 | | | **5** | Saída: picking, GI, faturamento | Picking FEFO, embalagem, carga, GI automático, jobs de faturamento e NF-e | 11 | 2 | 12 | 10 | Núcleo | |
D11:L0014 | | | **6** | Frete: TM Basic e TU | Freight unit e freight order, contrato de frete, TU no EWM, FSD e CT-e | 13 | 1 | 13 | 5 | Opcional | |
D11:L0015 | | | **7** | Dados mestres e migração | Packspec, dimensões e peso, bins, saldos por lote e bin, cargas de teste e cutover | 7 | 1 | 7 | 5 | Núcleo | |
D11:L0016 | | | **8** | Testes integrados e UAT | Ciclos integrados, teste de RF e impressão, UAT e performance | 14 | 2 | 15 | 10 | Núcleo | |
D11:L0017 | | | **9** | Treinamento e preparação | Treinamento de operadores e key users, plano de Cutover e ensaio | 17 | 2 | 18 | 10 | Núcleo | |
D11:L0018 | | | **10** | Go-live e Cutover | Corte de saldos, ativação do Warehouse e suporte no chão | 19 | 1 | 19 | 1 | Núcleo | |
D11:L0019 | | | **11** | Operação assistida | Suporte reforçado, ajuste de regras, conciliação ERP-EWM e encerramento | 20 | 1 | 20 | 2 | Núcleo | |
D11:L0020 | | | **12** | Gestão do projeto (contínua) | Governança, riscos, comunicação, controle de escopo e de custo | 1 | 20 | 20 | 100 | Núcleo | |
D11:L0021 | | | | | | | | | | | |
D11:L0022 | 2. **GANT**
D11:L0023 | | | |        |        |        |        |        |        |        |        |        |         |         |         |         |         |         |         |         |         |         |         |
D11:L0024 | |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
D11:L0025 | |     | **Fase** | **S1** | **S2** | **S3** | **S4** | **S5** | **S6** | **S7** | **S8** | **S9** | **S10** | **S11** | **S12** | **S13** | **S14** | **S15** | **S16** | **S17** | **S18** | **S19** | **S20** |
D11:L0026 | |     | Mobilização e governança | █ | | | | | | | | | | | | | | | | | | | |
D11:L0027 | |     | Análise e blueprint | | █ | █ | █ | █ | | | | | | | | | | | | | | | |
D11:L0028 | |     | Fundação e estrutura física | | | | | | | █ | █ | | | | | | | | | | | | |
D11:L0029 | |     | Entrada: HU, etiqueta, put-away, RF | | | | | | | | | █ | █ | | | | | | | | | | |
D11:L0030 | |     | Saída: picking, GI, faturamento | | | | | | | | | | | █ | █ | | | | | | | | |
D11:L0031 | |     | Frete: TM Basic e TU | | | | | | | | | | | | | █ | | | | | | | |
D11:L0032 | |     | Dados mestres e migração | | | | | | | █ | | | | | | | | | | | | | |
D11:L0033 | |     | Testes integrados e UAT | | | | | | | | | | | | | | █ | █ | | | | | |
D11:L0034 | |     | Treinamento e preparação | | | | | | | | | | | | | | | | | █ | █ | | |
D11:L0035 | |     | Go-live e cutover | | | | | | | | | | | | | | | | | | | █ | |
D11:L0036 | |     | Operação assistida | | | | | | | | | | | | | | | | | | | | █ |
D11:L0037 | |     | Gestão do projeto (contínua) | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ | █ |
D11:L0038 | 3. **Mapa de Alocação**
D11:L0039 | | Perfil | Fase | Alocação | Horas | Custo (R\$) | Início (sem.) | Fim (sem.) | Semanas |
D11:L0040 | |---|---|---|---|---|---|---|---|
D11:L0041 | | PConsultor EWM | Análise e blueprint | 100% | 160,0 | R\$ 32.000,00 | 2 | 5 | 4 |
D11:L0042 | | Consultor EWM | Fundação e estrutura física | 100% | 80,0 | R\$ 16.000,00 | 7 | 8 | 2 |
D11:L0043 | | Consultor EWM | Entrada: HU, etiqueta, put-away, RF | 100% | 80,0 | R\$ 16.000,00 | 9 | 10 | 2 |
D11:L0044 | | Consultor EWM | Saída: picking, GI, faturamento | 100% | 80,0 | R\$ 16.000,00 | 11 | 12 | 2 |
D11:L0045 | | Consultor EWM | Testes integrados e UAT | 100% | 80,0 | R\$ 16.000,00 | 14 | 15 | 2 |
D11:L0046 | | Consultor EWM | Treinamento e preparação | 50% | 40,0 | R\$ 8.000,00 | 17 | 18 | 2 |
D11:L0047 | | Consultor EWM | Go-live e cutover | 100% | 40,0 | R\$ 8.000,00 | 19 | 19 | 1 |
D11:L0048 | | Consultor EWM | Operação assistida | 100% | 40,0 | R\$ 8.000,00 | 20 | 20 | 1 |
D11:L0049 | | Consultor TM Basic | Análise e blueprint | 25% | 40,0 | R\$ 8.000,00 | 2 | 5 | 4 |
D11:L0050 | | Consultor TM Basic | Frete: TM Basic e TU | 100% | 40,0 | R\$ 8.000,00 | 13 | 13 | 1 |
D11:L0051 | | Consultor TM Basic | Testes integrados e UAT | 25% | 20,0 | R\$ 4.000,00 | 14 | 15 | 2 |
D11:L0052 | | Consultor TM Basic | Go-live e cutover | 25% | 10,0 | R\$ 2.000,00 | 19 | 19 | 1 |
D11:L0053 | | Desenvolvedor ABAP e Adobe Forms | Entrada: HU, etiqueta, put-away, RF | 100% | 80,0 | R\$ 16.000,00 | 9 | 10 | 2 |
D11:L0054 | | Desenvolvedor ABAP e Adobe Forms | Saída: picking, GI, faturamento | 50% | 40,0 | R\$ 8.000,00 | 11 | 12 | 2 |
D11:L0055 | | Desenvolvedor ABAP e Adobe Forms | Frete: TM Basic e TU | 50% | 20,0 | R\$ 4.000,00 | 13 | 13 | 1 |
D11:L0056 | | Desenvolvedor ABAP e Adobe Forms | Testes integrados e UAT | 50% | 40,0 | R\$ 8.000,00 | 14 | 15 | 2 |
D11:L0057 | | Desenvolvedor ABAP e Adobe Forms | Operação assistida | 25% | 10,0 | R\$ 2.000,00 | 20 | 20 | 1 |
D11:L0058 | 4. **Resumo Financeiro**
D11:L0059 | | | | | | |
D11:L0060 | |---|---|---|---|---|
D11:L0061 | | | **Geral** | | | |
D11:L0062 | | | Custo base (R\$) | R\$ 180.000,00 | | |
D11:L0063 | | | Reserva de contingência (R\$) | R\$ 18.000,00 | | |
D11:L0064 | | | **Total estimado (R\$)** | **R\$ 198.000,00** | | |
D11:L0065 | | | Custo direto da fase opcional de frete (R\$) | R\$ 12.000,00 | | |
D11:L0066 | | | Total sem a fase opcional de frete, com contingência (R\$) | R\$ 184.800,00 | | |
D11:L0067 | | | Horas totais | 900,0 | | |
D11:L0068 | | | Duração (semanas de 5 dias úteis) | 20 | | |
D11:L0069 | | | | | | |
D11:L0070 | | | **Custo por perfil** | | | |
D11:L0071 | | | Perfil | Horas | Custo (R\$) | % do custo base |
D11:L0072 | | | Consultor EWM | 600,0 | R\$ 120.000,00 | 66,7% |
D11:L0073 | | | Consultor TM Basic | 110,0 | R\$ 22.000,00 | 12,2% |
D11:L0074 | | | Desenvolvedor ABAP e Adobe Forms | 190,0 | R\$ 38.000,00 | 21,1% |
D11:L0075 | | | **Total** | 900,0 | R\$ 180.000,00 | 100,0% |
D11:L0076 | | | | | | |
D11:L0077 | | | **Custo por fase** | | | |
D11:L0078 | | | Fase | Horas | Custo (R\$) | % do custo base |
D11:L0079 | | | Mobilização e governança | 0,0 | R\$ 0,00 | 0,0% |
D11:L0080 | | | Análise e blueprint | 200,0 | R\$ 40.000,00 | 22,2% |
D11:L0081 | | | Fundação e estrutura física | 80,0 | R\$ 16.000,00 | 8,9% |
D11:L0082 | | | Entrada: HU, etiqueta, put-away, RF | 160,0 | R\$ 32.000,00 | 17,8% |
D11:L0083 | | | Saída: picking, GI, faturamento | 120,0 | R\$ 24.000,00 | 13,3% |
D11:L0084 | | | Frete: TM Basic e TU | 60,0 | R\$ 12.000,00 | 6,7% |
D11:L0085 | | | Dados mestres e migração | 0,0 | R\$ 0,00 | 0,0% |
D11:L0086 | | | Testes integrados e UAT | 140,0 | R\$ 28.000,00 | 15,6% |
D11:L0087 | | | Treinamento e preparação | 40,0 | R\$ 8.000,00 | 4,4% |
D11:L0088 | | | Go-live e cutover | 50,0 | R\$ 10.000,00 | 5,6% |
D11:L0089 | | | Operação assistida | 50,0 | R\$ 10.000,00 | 5,6% |
D11:L0090 | | | Gestão do projeto (contínua) | 0,0 | R\$ 0,00 | 0,0% |
D11:L0091 | | | **Total** | 900,0 | R\$ 180.000,00 | 100,0% |
