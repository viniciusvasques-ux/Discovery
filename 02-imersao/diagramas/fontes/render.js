const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const R='deck/project/',d=JSON.parse(fs.readFileSync(R+'deck.json'));
const css=fs.readFileSync(R+'deck.css','utf8');
const body=d.order.map(i=>fs.readFileSync(R+'slides/'+i+'.html','utf8')).join('\n');
const h=`<!DOCTYPE html><html lang="pt-BR"><head><!-- MRV-CLASSIFICACAO: USO-INTERNO --><meta charset="utf-8"><meta name="mrv-classificacao" content="uso-interno"><title>${d.title}</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;800&display=swap"><style>@page{size:1920px 1080px;margin:0}body{margin:0;-webkit-print-color-adjust:exact}section{position:relative;width:1920px;height:1080px;overflow:hidden;break-after:page}section:last-child{break-after:auto}aside{display:none}x-shape{display:block;clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%)}${css}</style></head><body>${body}</body></html>`;
fs.writeFileSync('p.html',h);
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:+process.argv[2]||1});
await p.goto('file://'+process.cwd()+'/p.html',{waitUntil:'networkidle'});
const rep=await p.evaluate(()=>{const N='http://www.w3.org/2000/svg',out=[];document.querySelectorAll('section').forEach(s=>{
 const cs=[...s.querySelectorAll('x-connector')];const v=document.createElementNS(N,'svg');v.setAttribute('width',1920);v.setAttribute('height',1080);v.style.cssText='position:absolute;left:0;top:0';
 cs.forEach(c=>{const g=k=>+c.getAttribute(k);let[x1,y1,x2,y2]=['x1','y1','x2','y2'].map(g);const st=getComputedStyle(c),e=c.getAttribute('head')=='end',L=Math.hypot(x2-x1,y2-y1),u=(x2-x1)/L,w=(y2-y1)/L;
 const l=document.createElementNS(N,'line');const k=e?14:0;[['x1',x1],['y1',y1],['x2',x2-u*k],['y2',y2-w*k],['stroke',st.color],['stroke-width',parseFloat(c.style.borderWidth)||4],['stroke-linecap','round']].forEach(a=>l.setAttribute(...a));if(c.style.borderStyle=='dashed')l.setAttribute('stroke-dasharray','12 10');v.append(l);
 if(e){const q=document.createElementNS(N,'polygon');q.setAttribute('points',`${x2},${y2} ${x2-u*18-w*9},${y2-w*18+u*9} ${x2-u*18+w*9},${y2-w*18-u*9}`);q.setAttribute('fill',st.color);v.append(q)}});
 if(cs.length){cs[0].before(v);cs.forEach(c=>c.remove())}
 s.querySelectorAll('.bx,.lane,.sp').forEach(b=>{if(b.scrollHeight>b.clientHeight+1||b.scrollWidth>b.clientWidth+1)out.push(s.id+' OVER '+b.textContent.slice(0,50))});
 const ps=[...s.querySelectorAll('.lb,.q,.ft')].map(e=>{const r=document.createRange();r.selectNodeContents(e);return[e,r.getBoundingClientRect()]});
 const bs=[...s.querySelectorAll('.bx,.sp,[data-group]')].map(e=>[e,e.getBoundingClientRect()]);
 ps.forEach(([e,a],i)=>{[...bs,...ps.slice(i+1)].forEach(([f,b])=>{if(a.left<b.right-1&&a.right>b.left+1&&a.top<b.bottom-1&&a.bottom>b.top+1)out.push(s.id+' HIT '+e.textContent.slice(0,30)+' | '+f.textContent.slice(0,30))})});
});return out.concat([document.fonts.check('24px Outfit')+' '+document.fonts.size])});
console.log(rep.join('\n'));
fs.writeFileSync('final.html',await p.content());const ss=await p.$$('section');fs.mkdirSync('png',{recursive:true});
for(let i=0;i<ss.length;i++)await ss[i].screenshot({path:`png/${String(i+1).padStart(2,'0')}-${d.order[i]}.png`});
await p.pdf({path:'out.pdf',width:'1920px',height:'1080px',printBackground:true});await b.close()})()
