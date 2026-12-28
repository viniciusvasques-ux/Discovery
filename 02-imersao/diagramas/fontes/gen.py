import json,os,html
R='deck/project/'
S={}
N=11
def tg(t):
    for k in('estudos','BC','leitura nossa'): t=t.replace(f'[{k}]',f'<span style="color:#5F5F5F">·&nbsp;{k.replace(" ","&nbsp;")}</span>')
    return t
class Sl:
    def __init__(s,id,title,n,base,foot='Sem marca: conversa com o Reinaldo, 28/12. BC: business case. Estudos: documentos do projeto.'):
        s.id=id;s.b=[];s.c=[];s.l=[];s.bg=[];s.n={};s.title=title;s.k=n;s.base=base;s.foot=foot
    def box(s,id,x,y,w,h,t,k='pe',who=None,b=None):
        t=tg(t)
        s.n[id]=(x,y,w,h)
        inner=(f'<p class="who">{who}</p>' if who else '')+f'<p class="t">{t}</p>'
        s.b.append(f'<div class="bx {k}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{inner}</div>')
        if b: s.badge(b,x-22,y-26)
    def badge(s,n,x,y): s.l.append(f'<p class="nm" style="left:{x}px;top:{y}px">{n}</p>')
    def dia(s,id,x,y,w,h,t):
        s.n[id]=(x,y,w,h);ln=t.count('<br>')+1;hh=ln*29
        s.b.append(f'<div data-group style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px"><x-shape kind="diamond" style="position:absolute;left:0px;top:0px;width:{w}px;height:{h}px;background:#222222"></x-shape><p class="dt" style="left:0px;top:{(h-hh)//2}px;width:{w}px">{t}</p></div>')
    def pt(s,i,side,o=0):
        x,y,w,h=s.n[i]
        return {'r':(x+w,y+h//2+o),'l':(x,y+h//2+o),'t':(x+w//2+o,y),'b':(x+w//2+o,y+h)}[side]
    def ln(s,pts,st=''):
        cl={'':'color:#006B3F','m':'color:#FF8B22','o':'color:#666666;border-style:dashed','d':'color:#666666;border-style:dashed'}[st]
        for i in range(len(pts)-1):
            (a,b),(c,d)=pts[i],pts[i+1]
            hd='end' if i==len(pts)-2 else 'none'
            s.c.append(f'<x-connector x1="{a}" y1="{b}" x2="{c}" y2="{d}" head="{hd}" style="{cl};border-width:{8 if st=="m" else 4}px"></x-connector>')
    def go(s,a,sa,b,sb,st='',oa=0,ob=0,mid=None):
        p,q=s.pt(a,sa,oa),s.pt(b,sb,ob)
        if p[0]==q[0] or p[1]==q[1]: P=[p,q]
        elif sa in'lr' and sb in 'lr':
            m=mid if mid else (p[0]+q[0])//2; P=[p,(m,p[1]),(m,q[1]),q]
        elif sa in'lr': P=[p,(q[0],p[1]),q]
        elif sb in'lr': P=[p,(p[0],q[1]),q]
        else:
            m=mid if mid else (p[1]+q[1])//2; P=[p,(p[0],m),(q[0],m),q]
        s.ln(P,st)
    def lab(s,x,y,w,t,c='',al='left'):
        s.l.append(f'<p class="lb {c}" style="left:{x}px;top:{y}px;width:{w}px;text-align:{al}">{t}</p>')
    def raw(s,h): s.bg.append(h)
    def out(s,notes):
        h=f'<section id="{s.id}" lang="pt-BR">\n<div class="hd"><p class="eyebrow">Diagrama {s.k} de {N} · {s.base}</p><h2>{s.title}</h2></div>\n'
        h+='\n'.join(s.bg+s.b+s.c+s.l)
        h+=f'\n<p class="ft">{s.foot}</p><p class="ft src">Uso interno · Proposta de 28/12/2026</p>\n<aside>{notes}</aside>\n</section>\n'
        open(R+f'slides/{s.id}.html','w').write(h);S[s.id]=s.title

SC=open('scene.svg').read()
HAS='Já existe no SIGA, falta no WMS';NEW='Não existe no SIGA: criar'
def strip(s,a,b,y=716,h=126):
    for x,k,t,v in((96,'has',HAS,a),(972,'new',NEW,b)):
        s.b.append(f'<div class="sp {k}" style="left:{x}px;top:{y}px;width:852px;height:{h}px"><p class="who">{t}</p><p class="t">{tg(v)}</p></div>')
def opn(s,qs,xs,ws,y=856,h=142):
    s.raw(f'<div class="lane lop" style="left:96px;top:{y}px;width:1728px;height:{h}px"><p class="ln">Em aberto</p></div>')
    for q,x,w in zip(qs,xs,ws):
        if q: s.l.append(f'<p class="q" style="left:{x}px;top:{y+14}px;width:{w}px">{tg(q)}</p>')
def opn3(s,qs): 
    n=len(qs);w=(1824-310)//n
    opn(s,qs,[310+i*w for i in range(n)],[w-36]*n)
class LN:
    def __init__(L,s,names,n=5):
        L.s=s;L.n=n;L.H=172;L.Y={}
        L.p=(1514+(66 if n==5 else 70))//n;L.w=L.p-(66 if n==5 else 70)
        for i,a in enumerate(names):
            y=152+i*(172+8);L.Y[i]=y
            s.raw(f'<div class="lane l{i}" style="left:96px;top:{y}px;width:1728px;height:172px"><p class="ln">{a}</p></div>')
    def x(L,c): return 306+c*L.p
    def b(L,id,c,l,t,k,n=None,span=1): L.s.box(id,L.x(c),L.Y[l]+26,L.w+(span-1)*L.p,122,t,k,b=n)
    def d(L,id,c,l,t): L.s.dia(id,L.x(c)-4,L.Y[l]+6,L.w+8,160,t)
    def q(L,qs): opn(L.s,qs,[L.x(c) for c in range(L.n)],[L.w+(30 if c<L.n-1 else 0) for c in range(L.n)])
    def yes(L,c,l,t='Sim'): L.s.lab(L.x(c)-60,L.Y[l]+48,60,t)
    def no(L,c,l,t='Não'): L.s.lab(L.x(c)+L.w//2+16,L.Y[l]-22,80,t)
P=['Pessoas','WMS do CD','SAP']

# 1
s=Sl('mapa','A jornada do material tem oito etapas, do aviso de chegada à saída',1,'Visão geral')
s.raw(SC)
E=[('Previsão de chegada','Nada equivalente','Aviso vindo do SAP'),('Recebimento e descarga','Romaneio e conferência','Lote, avaria e resposta ao SAP'),('Preparação para guardar','Etiqueta QR de peça','Ordem, endereço e etiqueta de lote'),('Armaze-<br>namento','Posição e saldo','Saldo por lote e capacidade'),('Formação de carga','Reserva e romaneio','Pedidos do SAP e ondas (BC)'),('Separação','Validação do saldo','Tarefa por lote e endereço'),('Carga','Palete no romaneio','Palete com código único'),('Despacho','Registro de saída','Nota e baixa pelo SAP')]
for i,(a,h,n) in enumerate(E):
    x=96+i*218;w=202
    s.b.append(f'<div class="bx wm" style="left:{x}px;top:496px;width:{w}px;height:104px"><p class="t"><b>{a}</b></p></div>');s.badge(i+1,x-10,472)
    if i: s.ln([(x-16,548),(x,548)],'')
    s.b.append(f'<div class="sp has" style="left:{x}px;top:654px;width:{w}px;height:78px"><p class="t">{h}</p></div>')
    s.b.append(f'<div class="sp new" style="left:{x}px;top:786px;width:{w}px;height:106px"><p class="t">{n}</p></div>')
s.c=[]
s.lab(96,616,1700,'<b>'+HAS+'</b>');s.lab(96,748,1700,'<b>'+NEW+'</b>')
s.b.append('<div class="bx sa" style="left:96px;top:910px;width:420px;height:84px"><p class="t"><b>SAP:</b> avisa a chegada e dá entrada no estoque</p></div>')
s.b.append('<div class="bx ot" style="left:532px;top:910px;width:856px;height:84px"><p class="t">Das etapas 3 a 7, endereço e tarefas ficam só no WMS do CD</p></div>')
s.b.append('<div class="bx sa" style="left:1404px;top:910px;width:420px;height:84px"><p class="t"><b>SAP:</b> emite as notas e dá baixa no estoque</p></div>')
s.out('')

# 2
s=Sl('sistemas','O WMS do CD cuida do galpão. O SAP cuida de saldo, nota e contabilidade.',2,'Todas as etapas')
s.box('eco',96,170,300,130,'Diz o que cada obra precisa','ot','ECOPAM')
s.box('aps',96,520,300,130,'Documentos da importação [estudos]','ot','APASSOS')
s.b.append('<div class="bx big sa" style="left:536px;top:170px;width:330px;height:480px"><h3>SAP</h3><p class="t">Quantidade em estoque</p><p class="t">Determina o lote que sai (BC)</p><p class="t">Nota fiscal</p><p class="t">Contabilidade</p><p class="t">Não conhece o endereço do material</p></div>')
s.b.append('<div class="bx big wm strong" style="left:1160px;top:170px;width:330px;height:480px"><h3>WMS do CD</h3><p class="t">Recebimento e etiqueta</p><p class="t">Endereço e tarefas</p><p class="t">Formação de carga</p><p class="t">Separação e palete</p><p class="t">Inventário</p></div>')
s.box('aw',1604,170,220,130,'Transporte [estudos]','ot','AWARE')
s.box('ob',1604,345,220,130,'Recebe o material','pe','Obra')
s.box('sg',1604,520,220,130,'Base do WMS, sem ligação','ot da','SIGA')
s.ln([(396,235),(536,235)],'o');s.ln([(396,585),(536,585)])
s.ln([(866,250),(1160,250)]);s.ln([(1160,390),(866,390)]);s.ln([(866,540),(1160,540)])
s.lab(880,188,266,'Notas esperadas, com material e lote','','center');s.lab(880,298,266,'Entrada, carga e diferença da contagem','','center');s.lab(880,478,266,'Notas fiscais para imprimir','','center')
s.ln([(1490,235),(1604,235)],'o');s.ln([(1714,300),(1714,345)])
strip(s,'Saldo, posição, conferência e romaneio, feitos para formas. Nenhuma ligação com o SAP foi encontrada.','Todas as trocas com o SAP. A integração de entrada citada na conversa precisa ser confirmada.')
opn3(s,['O ECOPAM envia o pedido direto ao WMS ou passa pelo SAP?','O APASSOS terá ligação direta com o WMS?','O frete fica no AWARE ou no SAP TM? O horário da doca fica no WMS ou no AWARE?'])
s.out('')

# 3
s=Sl('compras','Compras: a necessidade da obra usa o saldo do CD ou gera uma compra',3,'Antes da etapa 1, até a etapa 5')
X=[96,394,692,990,1288,1586];w=238;h=132;a,b,c=162,336,510
s.box('a',X[0],b,w,h,'Diz do que a obra precisa','ot','ECOPAM')
s.box('b',X[1],b,w,h,'Reúne as necessidades [estudos]','sa','SAP')
s.dia('c',X[2],b-14,w,160,'Há saldo<br>no CD?')
s.box('d',X[3],a,w+60,h,'Gera transferência (holding) ou venda (SPE) [estudos]','sa','SAP')
s.box('i',X[5],a,w,h,'Forma a carga para a obra','wm','WMS do CD',b=5)
s.box('e',X[3],c,w,h,'Compra o material [estudos]','pe','Suprimentos')
s.box('f',X[4],c,w,h,'Cuida dos documentos [estudos]','ot','APASSOS',b=1)
s.box('g',X[5],c,w,h,'Registra o aviso de chegada','sa','SAP')
s.box('h',X[5],b,w,h,'Recebe e guarda, etapas 2 a 4','wm','WMS do CD',b=2)
s.go('a','r','b','l');s.go('b','r','c','l');s.go('c','t','d','l');s.go('c','b','e','l');s.go('d','r','i','l');s.go('e','r','f','l');s.go('f','r','g','l');s.go('g','t','h','b');s.go('h','t','i','b')
s.lab(826,240,120,'Sim');s.lab(826,536,120,'Não')
s.box('n',X[0],c+8,536,116,'<b>Em aberto:</b> compra nacional desde o início ou depois da importada? O caminho seria o mesmo, sem o APASSOS [leitura nossa]','ot da')
strip(s,'Nada equivalente. Há só importação de planilhas em formatos de formas.','Aviso de chegada vindo do SAP, com lote e origem. Cargas a partir dos pedidos do SAP.')
opn3(s,['O CD também negocia e compra, ou só Suprimentos?','O CD guarda estoque extra para reposição?','O planejamento calcula sozinho ou alguém aprova?','A compra nacional entra desde o início ou depois, como diz o BC?'])
s.out('')

# 4
s=Sl('chegada','Chegada: do aviso da carga até o caminhão na doca',4,'Etapas 1 e 2 da jornada')
L=LN(s,['Pessoas','WMS do CD','SAP e APASSOS'])
L.b('p0',0,0,'ECOPAM diz o que vai entrar','ot',1)
L.b('s0',0,2,'APASSOS reúne os documentos [estudos]','ot')
L.b('s1',1,2,'SAP registra o aviso de chegada e a pré-entrada','sa')
L.b('w1',1,1,'Recebe do SAP a lista de notas esperadas','wm')
L.b('p1',1,0,'Supervisor define horário e prioridade [estudos]','pe')
L.b('p2',2,0,'Portaria registra placa e nota [estudos]','pe')
L.d('d',3,1,'Há doca<br>livre?')
L.b('p3',3,0,'Caminhão espera no pátio [estudos]','pe')
L.b('w4',4,1,'Mostra a doca para a portaria [estudos]','wm')
L.b('p4',4,0,'Caminhão chega à doca para descarga','pe',2)
s.go('p0','b','s0','t');s.go('s0','r','s1','l');s.go('s1','t','w1','b');s.go('w1','t','p1','b');s.go('p1','r','p2','l');s.go('p2','r','d','l');s.go('d','t','p3','b');s.go('d','r','w4','l');s.go('w4','t','p4','b')
L.no(3,1);L.yes(4,1)
strip(s,'Nada para previsão de chegada. No recebimento, há romaneio de entrada na web e no app SigaMe.','Aviso de chegada vindo do SAP, com lote e origem. Horário e doca, se ficarem no WMS [leitura nossa]')
L.q(['O APASSOS terá ligação direta com o WMS?','O horário da doca fica no WMS ou no AWARE?','E se chegar sem horário ou sem pedido?','Quem chama o próximo caminhão?','Quem executa cada passo?'])
s.out('')

# 5
s=Sl('recebimento','Recebimento: o OK dá entrada no SAP, e a ordem diz onde guardar',5,'Etapas 2, 3 e 4 da jornada')
L=LN(s,P,4)
L.b('p0',0,0,'Material é descarregado e conferido com a nota','pe',2)
L.b('w0',0,1,'Mostra as notas. O operador confere e confirma','wm')
L.d('d',1,1,'Conferência<br>deu OK?')
L.b('p1',1,0,'Fica separado até alguém decidir [estudos]','pe da')
L.b('s1',1,2,'Lança a entrada física e depois a fiscal. O estoque entra aqui','sa')
L.b('w2',2,1,'Emite a ordem de armazenamento e imprime a etiqueta','wm',3)
L.b('p2',2,0,'Material etiquetado aguarda a empilhadeira','pe')
L.b('p3',3,0,'Empilhadeira leva até o endereço da ordem','pe',4)
L.b('w3',3,1,'Registra material, lote, quantidade, local e posição','wm')
s.go('p0','b','w0','t');s.go('w0','r','d','l');s.go('d','t','p1','b');s.go('d','b','s1','t');s.go('d','r','w2','l');s.go('w2','t','p2','b');s.go('p2','r','p3','l');s.go('p3','b','w3','t')
L.no(1,1);L.yes(2,1);s.lab(L.x(1)+L.w//2+16,L.Y[2]-14,80,'Sim')
s.lab(L.x(2),L.Y[2]+58,700,'O SAP não participa das etapas 3 e 4<br>e não conhece o endereço.')
strip(s,'Romaneio com conferência e divergência, na web e no app. Etiqueta QR de peça. Posições, bloqueios e saldo.','Recebimento por documento do SAP, avaria e quarentena. Ordem como tarefa, sugestão de endereço, etiqueta e saldo por lote.')
L.q(['Quem descarrega? Vem em contêiner, solto ou em palete?','A área para produto com avaria ou divergência entra na planta?','A entrada vale no OK? Um dos estudos deixa em aberto','Entrada fiscal: MIGO, como no quadro, ou MIRO, como nos estudos?'])
s.out('')

# 6
s=Sl('galpao','Dentro do galpão: o caminho do material, da doca ao despacho',6,'Etapas 2 a 8 da jornada')
rk=''
for y in(110,352):
    for i in range(5):
        x=560+i*76-96
        rk+=f'<g transform="translate({x},{y})"><path d="M0 0h68v40h-68z" fill="#DFF5EA" stroke="#006B3F" stroke-width="2"/><path d="M7 10h15v24h-15zM27 10h15v24h-15zM47 10h15v24h-15z" fill="#FF8B22"/></g>'
trk=lambda x:f'<g transform="translate({x},206)"><path d="M0 0h84v54h-84z" fill="#006B3F"/><path d="M88 16h20l14 19v19h-34z" fill="#FF8B22"/><circle cx="20" cy="56" r="10" fill="#222"/><circle cx="62" cy="56" r="10" fill="#222"/><circle cx="104" cy="56" r="10" fill="#222"/></g>'
s.raw(f"""<svg aria-label="Planta esquemática: o material entra pela esquerda, passa por recebimento, preparação, depósitos, separação e carga, e sai pelo despacho" style="position:absolute;left:96px;top:148px" width="1728" height="560" viewBox="0 0 1728 560"><rect width="1728" height="560" rx="12" fill="#F7F5F3"/>
<path d="M150 20H1578V432H150z" fill="#FFF" stroke="#006B3F" stroke-width="7"/><path d="M304 24V428M456 24V428M856 24V428M1126 140V428M1356 24V428M860 140H1352" stroke="#DDD" stroke-width="3" fill="none"/><path d="M150 196v84M1578 196v84" stroke="#FFF" stroke-width="9"/>{rk}{trk(14)}{trk(1592)}
<rect x="150" y="488" width="1428" height="60" rx="6" fill="#006B3F"/></svg>""")
def z(x,y,w,t): s.l.append(f'<p class="lb" style="left:{x}px;top:{y}px;width:{w}px"><b>{t}</b></p>')
for n,x,y,t,w in[(2,262,186,'Recebi-<br>mento',130),(3,414,186,'Prepa-<br>ração',130),(4,566,180,'Armazenamento',320),(5,966,180,'Formação de carga',330),(6,966,302,'Separação',150),(7,1236,302,'Carga',120),(8,1466,186,'Despacho',140)]:
    s.badge(n,x,y)
    if n in(4,5,6,7): z(x+50,y+7,w,t)
    else: z(x,y+52,w,t)
s.lab(566,228,330,'Depósito 1');s.lab(566,542,330,'Depósito 2')
s.ln([(222,390),(1690,390)],'m')
s.ln([(1100,400),(1100,470),(934,470),(934,404)],'o');s.lab(966,480,150,'Sobra volta<br>ao depósito')
s.ln([(320,584),(320,636)]);s.ln([(1580,584),(1580,636)]);s.lab(340,594,300,'entra no estoque');s.lab(1270,594,296,'sai do estoque','','right')
s.l.append('<p class="lb" style="left:246px;top:651px;width:1428px;text-align:center;color:#FFFFFF"><b>SAP: quantidade, nota fiscal e contabilidade</b></p>')
strip(s,'Hub, fileira e posição, bloqueios, saldo por posição e movimentação entre posições.','Zonas, capacidade por posição, saldo por lote, confirmação do destino por leitura e área de doca.')
opn3(s,['Esquema sem escala. Qual será a planta real do galpão?','A área de qualidade, para avaria e divergência, entra na planta?','Onde fica a área de separação fracionada? (BC)'])
s.out('')

# 7
s=Sl('separacao','Separação: o WMS forma a carga, e o SAP determina o lote',7,'Etapas 5 e 6 da jornada')
L=LN(s,P)
L.b('p0',0,0,'Obra faz o pedido','pe')
L.b('w0',0,1,'Recebe os pedidos','wm',5)
L.b('s0',0,2,'Guarda a transferência ou a venda [estudos]','sa')
L.b('w1',1,1,'Forma a carga e gera o romaneio, com os lotes','wm')
L.b('s1',1,2,'Determina o lote que sai [BC]','sa')
L.b('p1',1,0,'Operador busca os lotes indicados','pe',6)
L.b('p2',2,0,'<b>Proposta:</b> reabastecer a separação','pr')
L.d('d',2,1,'Lote<br>certo?')
L.d('e',3,1,'Sobrou<br>material?')
L.b('p3',3,0,'Material segue para a carga','pe',7)
L.b('w4',4,1,'Emite nova ordem e etiqueta para a sobra','wm')
L.b('p4',4,0,'Sobra volta ao depósito','pe')
s.go('p0','b','w0','t');s.go('s0','t','w0','b');s.go('w0','r','w1','l');s.go('s1','t','w1','b',oa=-50,ob=-50);s.go('w1','t','p1','b')
s.go('p1','r','d','l',oa=34);s.go('p2','l','p1','r','d',oa=-30,ob=-30)
yb=L.Y[2]+4;m=L.w//2
s.ln([(L.x(2)+m,L.Y[1]+166),(L.x(2)+m,yb),(L.x(1)+m+70,yb),(L.x(1)+m+70,L.Y[1]+148)])
s.lab(L.x(2)-40,yb+12,330,'Não: o WMS bloqueia lote diferente [BC]'.replace('[BC]','(BC)'))
s.go('d','r','e','l');L.yes(3,1);s.go('e','t','p3','b');L.no(3,1);s.go('e','r','w4','l');L.yes(4,1);s.go('w4','t','p4','b')
s.lab(L.x(3),L.Y[2]+58,570,'O SAP não participa da separação.')
strip(s,'Reserva, separação e romaneio de saída de peças. Validação do saldo disponível. Movimentação manual.','Cargas com pedidos do SAP, tarefa por lote e endereço, bloqueio de lote. Ondas e separação fracionada (BC).')
L.q(['O pedido vem direto do ECOPAM ou passa pelo SAP?','O que o negócio espera das ondas? (BC)','Reabastecer (BC): por mínimo ou por demanda?','A conferência final fica aqui ou vira etapa?','O SAP fixa o lote (BC) ou envia só o critério?'])
s.out('')

# 8
s=Sl('saida','Saída: o caminhão só sai com as notas emitidas pelo SAP',8,'Etapas 7 e 8 da jornada')
L=LN(s,P)
L.b('p0',0,0,'Material vai para o palete e para o caminhão','pe',7)
L.b('w0',0,1,'Registra lotes e quantidades da carga','wm')
L.b('w1',1,1,'Pede a emissão das notas','wm',8)
L.b('s1',1,2,'Emite uma nota por obra: venda ou transferência','sa')
L.d('d',2,2,'Nota<br>emitida?')
L.b('w2',2,1,'Bloqueia a saída sem liberação [estudos]','wm')
L.b('s3',3,2,'Baixa o estoque','sa')
L.b('w3',3,1,'Imprime os documentos e baixa o próprio estoque','wm')
L.b('p3',3,0,'Caminhão sai com as notas e o romaneio','pe')
L.b('p4',4,0,'Obra recebe e confirma [estudos]','pe')
L.b('w4',4,1,'Recebe a confirmação [estudos]','wm da')
s.go('p0','b','w0','t');s.go('w0','r','w1','l');s.go('w1','b','s1','t');s.go('s1','r','d','l');s.go('d','t','w2','b');s.go('d','r','s3','l');s.go('s3','t','w3','b');s.go('w3','t','p3','b');s.go('p3','r','p4','l');s.go('p4','b','w4','t','o')
L.no(2,2);L.yes(3,2)
s.lab(L.x(1),L.Y[0]+44,560,'Um palete pode levar mais de um lote.<br>Venda para SPE, transferência para holding.')
strip(s,'Paletes no romaneio de saída. Registro de saída e histórico de movimentação.','Palete com código único e conteúdo por lote, conferência com o pedido, nota e baixa pelo SAP, bloqueio sem liberação.')
L.q(['O frete é contratado no CD? AWARE ou SAP TM?','Nota antes da baixa? Os estudos dizem o contrário','Quem resolve a recusa do SAP?','E se o SAP rejeitar a baixa com o caminhão na rua?','Onde a obra confirma: SAP, AWARE ou Obra 360?'])
s.out('')

# 9
PR='Proposta para a imersão, ainda não decidida'
s=Sl('devolucao','Devolução: o material volta e só fica disponível depois da inspeção',9,PR)
X=[96,566,1036,1506];w=318;h=136;y=176
s.box('a',X[0],y,w,h,'Pede a devolução e informa o motivo [estudos]','pe pr','Obra')
s.box('b',X[1],y,w,h,'Programa a volta [estudos]','ot pr','Transporte a definir')
s.box('c',X[2],y,w,h,'Registra a volta, ligada ao documento de origem','wm pr','WMS do CD')
s.box('d',X[3],y,w,h,'Bloqueia até a inspeção [estudos]','wm pr','WMS do CD')
s.dia('e',X[3]+19,434,280,190,'Qual<br>o destino?')
for i,t in enumerate(('Volta ao estoque','Continua bloqueado','Reparo ou descarte')): s.box(f'f{i}',X[2],404+i*88,w,74,t,'wm pr c')
s.box('g',X[1],461,w,h,'Registra a devolução','sa pr','SAP')
s.box('k',X[0],461,w,h,'Só então libera o que voltou ao estoque [estudos]','wm pr','WMS do CD')
s.go('a','r','b','l');s.go('b','r','c','l');s.go('c','r','d','l');s.go('d','b','e','t')
s.ln([(1525,529),(1354,529)])
for yy in(441,617):
    s.ln([(1440,529),(1440,yy),(1354,yy)])
    s.c.append(f'<x-connector x1="1036" y1="{yy}" x2="960" y2="{yy}" head="none" style="color:#006B3F;border-width:4px"></x-connector><x-connector x1="960" y1="{yy}" x2="960" y2="529" head="none" style="color:#006B3F;border-width:4px"></x-connector>')
s.ln([(1036,529),(884,529)]);s.go('g','l','k','r')
strip(s,'Retorno e cancelamento locais, só para formas.','Retorno com documento de origem, inspeção, destino e lançamento no SAP.')
opn3(s,['A devolução entra no go-live? O business case diz que sim (BC)','Quem autoriza, quem transporta e quem decide o destino?','Qual documento acompanha a volta? E se vier sem lote?'])
s.out('')

# 10
s=Sl('estorno','Estorno: desfazer um lançamento sem apagar o histórico',10,PR)
X=[96,454,812,1170,1528];w=296;y=338;h=140
s.box('a',X[0],y,w,h,'Acha o lançamento original [estudos]','wm pr','WMS do CD')
s.dia('b',X[1]+8,y-20,280,180,'A carga<br>já saiu?')
s.box('c',X[2],y,w,h,'Pede o estorno, com autorização','wm pr','WMS do CD')
s.dia('d',X[3]+8,y-20,280,180,'O SAP<br>respondeu?')
s.box('e',X[4],y,w,h,'Registra a reversão, ligada ao original','sa pr','SAP')
s.box('n1',X[1],164,w+358,104,'A definir: carga na rua, nota e obra','pe da','Em aberto')
s.box('n2',X[3],164,w+358,104,'Consulta antes de reenviar o pedido [estudos]','wm pr','WMS do CD')
s.box('f',X[4],548,w,h,'Devolve o material ao endereço [estudos]','pe pr','Operação do CD')
s.box('g',X[2],548,w+358,h,'Confere se os saldos ficaram iguais. O lançamento original continua no histórico [estudos]','wm pr','WMS do CD e SAP')
s.b.append('<div class="bx ot" style="left:96px;top:548px;width:654px;height:140px"><p class="who">O que é estorno</p><p class="t">Desfazer uma entrada ou saída já lançada no SAP. Na devolução, o material foi entregue e voltou.</p></div>')
s.go('a','r','b','l');s.ln([(742,408),(812,408)]);s.go('c','r','d','l');s.ln([(1458,408),(1528,408)]);s.go('e','b','f','t');s.go('f','l','g','r')
s.ln([(602,318),(602,268)],'o');s.ln([(1318,318),(1318,268)])
s.lab(620,280,80,'Sim');s.lab(748,366,64,'Não');s.lab(1336,280,80,'Não');s.lab(1464,366,64,'Sim')
strip(s,'Não encontrado no SIGA.','Reversão ligada ao lançamento original, com autorização e confirmação do SAP.')
opn3(s,['O estorno entra no go-live? O business case diz que sim (BC)','Quem pode pedir e quem aprova?','O que fazer se o caminhão já saiu e o SAP rejeitar?'])
s.out('')

# 11
s=Sl('contagem','Contagem: a diferença vira baixa no SAP para igualar os dois saldos',11,'Controle de estoque, enquanto o material está guardado')
s.box('a',X[0],y,w,h,'Gera a lista cega ou a contagem rotativa','wm','WMS do CD')
s.box('b',X[1],y,w,h,'Conta e lê a etiqueta','pe','Operador')
s.dia('c',X[2]+8,y-20,280,180,'Bate com<br>a posição?')
s.box('d',X[3],y,w,h,'Conta de novo para confirmar [estudos]','pe','Operador')
s.box('e',X[4],y,w,h,'Aprova a diferença [estudos]','pe da','Aprovador a definir')
s.box('ok',X[2],164,w,104,'Encerra a contagem','wm','WMS do CD')
s.box('f',X[4],548,w,h,'Lança a diferença como perda','sa','SAP')
s.box('g',X[2],548,w+358,h,'Quantidades iguais nos dois sistemas. Comparação diária por material e lote [estudos]','wm','WMS do CD e SAP')
s.b.append('<div class="bx ot" style="left:96px;top:548px;width:654px;height:140px"><p class="who">Lista cega</p><p class="t">Quem conta não vê o saldo do sistema. Assim, o número informado é o que está na prateleira.</p></div>')
s.go('a','r','b','l');s.ln([(750,408),(820,408)]);s.ln([(1100,408),(1170,408)]);s.go('d','r','e','l');s.go('e','b','f','t');s.go('f','l','g','r');s.ln([(960,318),(960,268)])
s.lab(978,280,80,'Sim');s.lab(1106,366,64,'Não')
strip(s,'Saldo por posição, inventário com até três contagens, cálculo de acuracidade e movimentação entre posições.','Contagem por lote e endereço, lista cega, aprovação da diferença e ajuste no SAP.')
opn3(s,['Quem aprova a perda: gestor do CD ou Controladoria?','Que diferença passa sem aprovação?','Se sobrar material na contagem, como o ajuste entra no SAP?'])
s.out('')

css='''section{background:#FFFFFF;color:#222222;font-family:'Outfit',Arial,sans-serif}
h2,h3{margin:0;font-weight:800}
p{margin:0;font-size:24px;line-height:1.18}
.hd{position:absolute;left:0px;top:0px;width:1920px;height:130px;box-sizing:border-box;background:#006B3F;color:#FFFFFF;padding:18px 96px;display:flex;flex-direction:column;justify-content:center;gap:4px}
.eyebrow{font-size:24px;font-weight:600}
h2{font-size:44px;line-height:1.1}
.bx{position:absolute;box-sizing:border-box;border-radius:12px;border:3px solid #222222;padding:6px 14px;display:flex;flex-direction:column;justify-content:center;gap:4px}
.who{font-weight:800}
.pe{background:#FFFFFF;border-color:#222222}
.wm{background:#DFF5EA;border-color:#006B3F}
.sa{background:#006B3F;border-color:#006B3F;color:#FFFFFF}
.sa span{color:#FFFFFF !important}
.ot{background:#F7F5F3;border-color:#8A8A8A}
.da{border-style:dashed;border-color:#666666}
.pr{border-style:dashed;border-color:#FF8B22;border-width:4px}
.strong{border-width:6px}
.big{justify-content:flex-start;padding:18px 20px;gap:14px}
.big h3{font-size:32px;line-height:1.1}
.c{align-items:center}
.lane{position:absolute;box-sizing:border-box;border-radius:12px;padding:0px 18px;display:flex;flex-direction:column;justify-content:center;background:#F7F5F3}
.lane .ln{font-size:28px;font-weight:800;width:170px;line-height:1.15}
.l1{background:#EDF8F2}
.lop{background:#EFEBE6}
.q{position:absolute;font-weight:600}
.sp{position:absolute;box-sizing:border-box;border-radius:4px;border-left:8px solid #006B3F;padding:4px 10px 4px 14px;display:flex;flex-direction:column;justify-content:center;gap:2px;background:#F3FAF6}
.new{border-left-color:#FF8B22;background:#FFF5EB}
.dt{position:absolute;margin:0;font-size:24px;line-height:29px;font-weight:600;color:#FFFFFF;text-align:center}
.lb{position:absolute}
.nm{position:absolute;width:42px;height:42px;line-height:42px;border-radius:21px;background:#FF8B22;color:#222222;text-align:center;font-weight:800;font-size:24px}
.ft{position:absolute;left:96px;top:1020px;width:1180px;font-size:24px;color:#5F5F5F}
.src{left:1284px;width:540px;text-align:right}
'''
open(R+'deck.css','w').write(css)
json.dump({'title':'Fluxos do CD em diagramas','order':list(S)},open(R+'deck.json','w'))
