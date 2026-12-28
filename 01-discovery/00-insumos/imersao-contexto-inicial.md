# Imersão SIGA no CD: visão de contexto inicial

> **Origem:** `originais/documentos/imersao-contexto-inicial.pdf` · **Tipo:** Documento convertido · **Método:** pdftotext -layout · **Validação:** Pendente

**Limites desta conversão:** A extração mistura colunas em slides e tabelas; gráficos e imagens não descritos.

---

[p. 1]
Imersão SIGA no CD – Visão de contexto
inicial
​Dec 15, 2026 · ​Vinícius Santos Galo Neto

O SIGA, sistema usado hoje no Hub de Formas, foi validado no SteerCo de 11/12/2026 para
a gestão de armazém do Centro de Distribuição (CD) de São Paulo do Projeto Guanxì. A
imersão do time do SIGA vai montar o desenho de solução do SIGA dentro do CD, com o
go-live da Fase 1 do projeto em 15/04/2027 como referência de prazo.

Este documento dá ao UX/UI Designer o contexto inicial para preparar o material, planejar
o tempo e definir a quantidade de encontros. Os itens marcados como "a confirmar" ainda
não têm fonte e precisam de validação antes do agendamento.

Pessoas envolvidas
Os nomes abaixo vêm dos registros do Projeto Guanxì e do produto SIGA. Os papéis na
imersão são uma sugestão e precisam de confirmação.

Papel na imersão Pessoa Papel registrado / Situação
frente

Sponsor Ronaldo Motta Sponsor do SIGA / A confirmar se
SIGA-ME (Hub de participa
Formas) e do Projeto
Guanxì

Sponsor (sugerido Arnaldo Maciel Responsável pelo A confirmar: nos
pelo designer) Bellato business case do SIGA registros ele é
/ SIGA-ME; área responsável, não
Diretoria de Offsites sponsor
Hub de Formas

Responsável pelo Lívia Sem registro nas A confirmar nome
produto fontes completo e papel

Negócio – Guanxì José Ronaldo Responsável pelo A confirmar
business case do
Guanxì (Diretoria de
Suprimentos e
Logística)

[p. 2]
Papel na imersão Pessoa Papel registrado / Situação
frente

Técnico – Sistemas Roberta De Responsáveis pela A confirmar
de TI do CD Oliveira Wan Der frente Sistemas de TI
Maas e Bruno do CD (BPDs, SIGA ×
Miranda Tertuliano EWM)

Técnico – André Marques, Autor do diagnóstico Confirmado
Arquitetura arquiteto que fez o do SIGA no CD
diagnóstico

Técnico – time SIGA Time do SIGA Desenvolvimento do A confirmar nomes
SIGA no Hub de Formas

Negócio – Boanerges Modelo operacional A confirmar
Estruturação do CD Gomes, Daniel integrado CD + HUB de
Machado e Formas + Fábrica de
Francielly Pires Kits, organograma,
abastecimento

Negócio – Andy Carvalhaes e Plano de implantação A confirmar
Planejamento / MRP Felipe Motta do MRP no CD (prazo
31/01/2027)

Planejamento de Luiz Volker Arquiteto de soluções A confirmar
compras e do Projeto de Global participação
abastecimento do Sourcing; dono da
CD pendência do
planejamento de
compras e
abastecimento do CD

Negócio – Fiscal Bruno Tertuliano e Solução Fiscal do CD e Convidados, a
Francielly Pires BPO Fiscal confirmar

Negócio – Daniel Teles Importações e Convidado, a
Importações homologação de confirmar
materiais

PMO Matheus Pires PMO do Projeto Guanxì Convidado, a
Correa confirmar

Operação do CD Equipe do CD Contratação prevista Ainda não existe; a
para mar/27 confirmar quem
representa a
operação

[p. 3]
Contexto do produto e motivo da imersão
O SIGA foi escolhido para operar o armazém do CD de São Paulo a partir da Fase 1, porque
é o caminho que viabiliza o go-live em abril de 2027. O SAP EWM fica para fases
posteriores, com plano de migração ainda a definir.

Projeto Guanxì. Estrutura a MRV para importação em escala. O objetivo-fim é uma
empresa de aquisição e distribuição operativa com CD físico. O CD de São Paulo (centro
SAP GL28) é o hub logístico corporativo: recebe, armazena e abastece obras e SPEs. A
importação é um dos cenários de suprimento, ao lado de compras nacionais,
transferências e compra e venda intercompany.

Decisões já tomadas que afetam o SIGA no CD:

SteerCo de 11/12/2026: validados o go-live da Fase 1 (abr/27), o Lote Classificado para
segregar a origem do material e o SIGA para gestão de armazém.
Material com código único, lote sem valoração e classificação ZORIGEM_FISCAL
(NACIONAL / IMPORTADO), um lote por recebimento.
Preço médio como referência de valoração dos estoques.
O SAP S/4HANA é o sistema de registro (pedidos, STO, entregas, lote, estoque MM e
documentos de material). O SIGA é o WMS descentralizado e dono das posições
físicas, das tarefas e da execução. O AWARE cuida do transporte e da entrega na obra.
As necessidades nascem no ECOPAM. O SAP gera a transferência (STO) quando há
saldo no CD e o pedido de compra quando não há.

Marcos do projeto ligados ao CD:

Data Marco

jan/27 BPO Fiscal e galpão contratados (aluguel do galpão
e dos equipamentos do CD)

31/01/2027 Modelo operacional e modelagem CD, HUB e FKit;
layouts e fluxos de abastecimento; processos,
escopo e entregáveis do MRP; cronograma e
faseamento da operação do CD

mar/27 Equipe do CD contratada

15/04/2027 Go-live da Fase 1: compras internacionais via
sistema e BPO Fiscal em operação

jun/27 1ª importação no CD: teste assistido do CD com
material importado

[p. 4]
Data Marco

ago/27 (indicativa) Go-live da Fase 2: operação do CD, compras
nacionais e internacionais, integração física CD +
HUB + FKit

a definir Fase 3: operação full sem BPO, integração
societária CD + HUB + FKit

Objetivo da imersão e o que precisamos saber ao final
Objetivo: montar o desenho de solução do uso do SIGA dentro do CD de São Paulo. As
perguntas abaixo são uma proposta montada a partir do diagnóstico do arquiteto e do
desenho de solução SAP do CD (BPD GL28). Precisam ser validadas pelo responsável pelo
produto antes da imersão.

Ao final da imersão, precisamos saber:

1. Como é a jornada física do material no CD, do pátio à doca de expedição, e quem
executa cada passo.
2. Quais telas e fluxos do SIGA e do app mobile servem como base e o que muda em cada
um para operar materiais SAP genéricos, e não só formas e peças.
3. Como o operador trabalha com lote, HU/SSCC, etiquetas e leitura por coletor no
recebimento, na armazenagem, na separação e na expedição.
4. Como funcionam as tarefas de armazém: quem cria, quem executa, como se confirma
e o que acontece em exceção (avaria, divergência, lote errado).
5. Que eventos o SIGA troca com o SAP (recebimento esperado, entrada, entrega
liberada, picking, carga fechada, estorno) e onde o usuário enxerga pendências e
erros de integração.
6. Como é feita a reconciliação de saldo SAP × SIGA e quem trata as diferenças.
7. O que é o mínimo necessário para o go-live da Fase 1 (15/04/2027) e para a 1ª
importação no CD (jun/27), e o que fica para a Fase 2.
8. O que fica fora do SIGA: compras, requisições, MRP, organização de compras, LOF e
contratos permanecem no SAP / ECOPAM.

Escopo inicial
A divisão de papéis entre SAP e SIGA está definida. O que falta descobrir é o desenho
operacional do armazém e a forma de adaptar o SIGA a ele.

[p. 5]
Tema Definido A descobrir na imersão

Papel do SIGA WMS do CD: posições, Quais módulos atuais são
endereços, ocupação, tarefas, reaproveitados e o tamanho
separação, reabastecimento da adaptação de cada um
da área de picking, staging,
carregamento e inventário
por posição

Papel do SAP Pedidos, STO, entregas, lote, Como o usuário do SIGA vê o
estoque MM, documentos de que vem do SAP e o retorno
material, NF-e; o SAP decide o de cada evento
lote e o SIGA obedece

Compras e planejamento Ficam no SAP / ECOPAM: Nada no SIGA; só confirmar
organização de compras de as fronteiras
referência, LOF, MRP,
requisições de compra e
contrato de referência; as
Reservas do SIGA não
substituem as requisições do
PAM nem o MRP

Lote e origem Lote classificado NACIONAL / Mistura de lotes na mesma
IMPORTADO; um lote por posição; regra de saída
recebimento; sem mistura de (FIFO, FEFO ou por DI);
origem no documento fiscal entrega com vários lotes

Estrutura física Proposta de áreas: pátio, Layout real do galpão (ainda
recebimento e conferência, em contratação); área de
qualidade (PNC), área picking fracionado, citada
intermediária, blocado, porta- como inevitável e ainda fora
paletes com 13 setores por da lista
grupo de mercadoria,
separação, conferência final,
doca

Etiquetas e leitura HU com SSCC (GS1-128); Hardware, impressão,
etiqueta de posição; leitura etiqueta do fornecedor (sem
por coletor ASN)

Integrações SAP ↔ SIGA por eventos; Contrato de interface do
SAP/SIGA ↔ AWARE no SIGA (não há documentação
transporte pública da API); contingência
quando o SIGA falhar

[p. 6]
Tema Definido A descobrir na imersão

Reconciliação Saldo SIGA por centro, Rotina, tela e responsável
depósito, material, lote e tipo pelo tratamento
de estoque deve bater com o
SAP; diferença bloqueia a
chave afetada

Frete Etapas de planejamento, Impacto no SIGA da opção
contratação, carga e TM Basic do SAP; quem
liquidação do frete entre a opera a carga
conferência e a NF-e

Integração com HUB de Integração física prevista para Se o SIGA do CD e o do HUB
Formas e Fábrica de Kits a Fase 2 (ago/27) operam juntos; fluxo de
abastecimento CD ↔ Fábrica
de Kits

Diagnóstico do arquiteto
O SIGA atual atende parcialmente algumas operações físicas do Centro de Distribuição,
como localização por posições, estoque de peças, recebimento e conferência, separação,
romaneios e inventário. Como essas funções foram desenvolvidas para formas e peças,
servem como base, mas precisaremos adaptá-las para funcionar de forma genérica.

Podem ser adaptados como base os módulos de localização, estoque/alocações,
inventário, recebimento, separação/romaneios e o app mobile. Eles precisarão ser
estendidos para operar materiais SAP, lotes, HU/SSCC, tarefas de armazém e integração
com deliveries e movimentos do SAP. As Reservas atuais não substituem as Requisições
de Compra do PAM nem o MRP.

Será necessário criar a integração SAP–SIGA, o domínio WMS de materiais/lotes/HU, a
execução de tarefas de armazém e a reconciliação SAP × SIGA. A Organização de
Compras de Referência, a LOF, o MRP passivo, as R.C. e o Contrato de Referência devem
permanecer no processo SAP/ECOPAM, evitando duplicar a gestão de compras no SIGA.

Situação Itens

Reaproveitar como base e estender Localização, estoque/alocações, inventário,
recebimento, separação/romaneios, app mobile

Criar Integração SAP–SIGA; domínio WMS de materiais,
lotes e HU; execução de tarefas de armazém;
reconciliação SAP × SIGA

[p. 7]
Situação Itens

Manter fora do SIGA (SAP / ECOPAM) Organização de Compras de Referência, LOF, MRP
passivo, R.C., Contrato de Referência

Materiais existentes
Cinco materiais já descrevem o desenho do CD e a situação do projeto; os dois primeiros
são a base técnica da imersão.

Material O que traz para a imersão Data

BPD GL28 – Centro de Desenho SAP do CD: lote Versão 1.5
Distribuição, versão 1.5 classificado, papel do SIGA como
WMS descentralizado, matriz de
responsabilidades SAP × SIGA ×
AWARE, cenários passo a passo,
catálogo de GAPs de integração e
de lote, casos de teste

Estudo – CD EWM / SIGA (IM Estrutura física do armazém, Sem data
SAP) etiquetagem com HU/SSCC, leitura
por coletor, controle por lote,
proposta de áreas do CD e
caminho do material, interfaces
SAP ↔ SIGA, regras que não podem
falhar, frete, glossário de termos de
armazém

Diagnóstico do arquiteto Aderência do SIGA atual e o que Dez/2026
reaproveitar, criar e manter fora

Report PMO e One Page do Status, marcos, decisões críticas e 11/12 e 14/12/2026
Projeto Guanxì ações da frente do CD e de
Sistemas de TI

Business case BC-2026-040 – Contexto do produto SIGA hoje Na base de
SIGA / SIGA-ME (Hub de business cases
Formas)

Não estão nos materiais: o layout do galpão (em contratação), o contrato de interface do
SIGA e os fluxos do SIGA no Hub de Formas, que o time do SIGA pode trazer.

[p. 8]
Agendas e restrições de calendário
A disponibilidade dos participantes ainda não foi levantada. As próximas 2 semanas têm 3
dias úteis cada.

Datas do projeto que pesam no planejamento dos encontros:

Data O que acontece Relação com a imersão

20/12/2026 Prazo da ação sobre o modelo Insumo para a jornada física do CD
operacional integrado CD + HUB de
Formas + Fábrica de Kits,
organograma e abastecimento

31/01/2027 Prazo dos layouts e fluxos de O desenho do SIGA depende desses
abastecimento HUB, CD e Kits, do fluxos
modelo operacional e do plano de
implantação do MRP no CD

mar/27 Equipe do CD contratada Até lá, a operação do CD não tem
time próprio para validar telas

15/04/2027 Go-live da Fase 1 Prazo de referência do desenho

jun/27 1ª importação no CD (teste assistido) Primeiro uso real do SIGA no CD

Participante Disponibilidade

Sponsor PENDENTE

Responsável pelo produto PENDENTE

Time técnico (Sistemas de TI do CD, arquiteto, time PENDENTE
SIGA)

Time de negócio (Estruturação do CD, PENDENTE
Planejamento / MRP)

Convidados (Fiscal, Importações, PMO) PENDENTE

Pontos a confirmar antes de agendar
Seis pontos precisam de resposta para fechar a lista de participantes e o número de
encontros.

[p. 9]
Sponsor da imersão: Ronaldo Motta, sponsor registrado do SIGA, ou Arnaldo Maciel
Bellato, responsável pelo business case do SIGA?
Lívia: nome completo e confirmação de que é a responsável pelo produto SIGA.
Nomes do time do SIGA e do arquiteto que fez o diagnóstico.
Quem representa a operação do CD antes da contratação da equipe (mar/27).
As perguntas de "o que precisamos saber ao final" estão completas?
Disponibilidade de cada grupo nas próximas 2 semanas, de 3 dias úteis cada.
