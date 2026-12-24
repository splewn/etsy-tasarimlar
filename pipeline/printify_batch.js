// Printify batch helpers (rebuilt 11 Dec 2026 after the browser profile lost the old ones).
// Usage on printify.com: localStorage.B10H = <this file>; eval(localStorage.B10H)
// Flow per product (copy of an existing product of same type):
//   1. /app/editor/<id>           -> RUND(slug, kind)  (kind: canvas|pillow|blanket); if Save stalls, take a screenshot so the page repaints
//   2. /app/product-details/<id>  (full load) -> R=null; MOCK(slug, kind) in background, poll R
//   3. /app/product-details/<id>  (full load again) -> VERM(sigKey) then RUN2(slug, kind) (fills title/desc/tags, GPSR on pillows, checks prices, publishes)
// Change C to the batch commit and listings/batchN.json, pipeline/batchN-mockup-sigs.json for a new batch.

const C='ca48362';const RAW='https://raw.githubusercontent.com/splewn/etsy-tasarimlar/'+C+'/';
window.sl=ms=>new Promise(r=>setTimeout(r,ms));
window.LOADD=async()=>{if(!window.B10)window.B10=await fetch(RAW+'listings/batch19.json').then(r=>r.json());if(!window.SIGS)window.SIGS=await fetch(RAW+'pipeline/batch19-mockup-sigs.json').then(r=>r.json());if(!window.__TREE)window.__TREE=(await (await fetch('https://api.github.com/repos/splewn/etsy-tasarimlar/git/trees/'+C+'?recursive=1')).json()).tree;};
window.SIG=async(url,cols,rows)=>{const b=await fetch(url).then(r=>r.blob());const bm=await createImageBitmap(b);const c=new OffscreenCanvas(cols*10,rows*10);const x=c.getContext('2d');x.drawImage(bm,0,0,cols*10,rows*10);const d=x.getImageData(0,0,cols*10,rows*10).data;const out=[];for(let r=0;r<rows;r++)for(let q=0;q<cols;q++){let s=0;for(let y=0;y<10;y++)for(let z=0;z<10;z++){const i=((r*10+y)*cols*10+q*10+z)*4;s+=0.299*d[i]+0.587*d[i+1]+0.114*d[i+2]}out.push(s/100)}return out};
window.BEST=async(key,u)=>{const s=SIGS[key];let sg;try{sg=await SIG(u,6,4)}catch(e){return [null,1e9]}let best=null,bd=1e9;for(const k in s){const d=s[k].reduce((a,v,j)=>a+Math.abs(v-sg[j]),0)/24;if(d<bd){bd=d;best=k}}return [best,bd]};
window.SELIMGS=()=>[...document.querySelectorAll('main img.mockup-image')].filter(i=>!(i.closest('button')&&i.closest('button').querySelector('[role=checkbox]'))).map(i=>i.src);
window.DESIGN=async(slug,kind)=>{await LOADD();for(let i=0;i<20&&!document.querySelector('pfd-drag-and-drop');i++)await sl(1000);await sl(2000);
const lay=()=>document.querySelectorAll('pfd-layer-preview-item').length;
for(let k=0;k<5&&lay();k++){const d=document.querySelector('pfd-layer-preview-item button[aria-label="Delete"]');d.click();await sl(1200);}
const path=kind==='canvas'?'designs/'+slug+'.jpg':'products/'+slug+'-'+kind+'.jpg';const name=path.split('/').pop();
const b=await fetch(RAW+path).then(r=>r.blob());if(b.size<100000)return 'badfile';const dt=new DataTransfer();dt.items.add(new File([b],name,{type:'image/jpeg'}));
const dz=document.querySelector('pfd-drag-and-drop');for(const t of ['dragenter','dragover']){dz.dispatchEvent(new DragEvent(t,{bubbles:true,cancelable:true,dataTransfer:dt}));await sl(200);}
dz.dispatchEvent(new DragEvent('drop',{bubbles:true,cancelable:true,dataTransfer:dt}));
let L='';for(let i=0;i<40;i++){await sl(2000);L=[...document.querySelectorAll('pfd-layer-preview-item')].map(e=>e.innerText.replace(/\s+/g,' ').slice(0,80)).join(' || ');if(L.includes(name)&&/DPI/.test(L))break;}
return [lay(),L]};
window.SAVEP=async()=>{let sv;for(let i=0;i<60;i++){sv=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='Save product');if(sv&&!sv.disabled)break;await sl(1500)}if(sv.disabled)return 'savedisabled';sv.click();for(let i=0;i<30;i++){await sl(1500);if(/product-details/.test(location.href))break}for(let i=0;i<20&&!/Publish/.test(document.body.innerText);i++)await sl(1000);return location.href};
window.MOCK=async(slug,kind)=>{await LOADD();const dir=kind==='canvas'?slug:kind==='pillow'?slug:slug+'-blanket';const key=dir in SIGS?dir:slug;
if(!/mockup-library/.test(location.href)){for(let i=0;i<60;i++){const b=[...document.querySelectorAll('button')].find(b=>b.innerText.replace(/\s+/g,' ').trim()==='upload Upload'||b.innerText.trim()==='View all mockups');if(b){b.click();break}await sl(1000)}}
for(let i=0;i<20&&!/mockup-library/.test(location.href);i++)await sl(1000);await sl(3000);
const d=document.querySelector('[role=dialog]');if(d&&!/Upload mockups/.test(d.innerText)){const c=d.querySelector('button[aria-label*="lose"]')||[...d.querySelectorAll('button')].find(x=>/close/.test(x.innerText));c&&c.click();await sl(800);}
if(!document.querySelector('input[type=file]')){const ub=[...document.querySelectorAll('main button')].filter(b=>b.innerText.replace(/\s+/g,' ').trim()==='upload Upload');ub[ub.length-1].click();await sl(1500);}
const files=__TREE.filter(t=>t.path.startsWith('mockups/'+dir+'/')&&t.path.endsWith('.jpg')).map(t=>t.path.split('/').pop()).sort();
const ins=[...document.querySelectorAll('input[type=file]')];if(!ins.length)return 'noinput';const dt=new DataTransfer();for(const n of files){const bb=await fetch(RAW+'mockups/'+dir+'/'+n).then(r=>r.blob());dt.items.add(new File([bb],n,{type:'image/jpeg'}));}
const inp=ins[ins.length-1];inp.files=dt.files;inp.dispatchEvent(new Event('change',{bubbles:true}));
let c;for(let k=0;k<60;k++){await sl(1000);c=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='Confirm'&&!b.disabled);if(c)break;}if(!c)return 'noconfirm';
const lbl=[...document.querySelectorAll('*')].find(e=>e.children.length===0&&/Replace previous mockup selection/.test(e.textContent));let p=lbl;for(let k=0;k<5&&p&&!p.querySelector('input[type=checkbox],[role=switch]');k++)p=p.parentElement;const sw=p&&(p.querySelector('input[type=checkbox]')||p.querySelector('[role=switch]'));if(sw&&!sw.checked){(sw.closest('label')||sw).click();await sl(500);}
c.click();await sl(10000);
return await SELECT(key,files.length)};
window.SELECT=async(key,nf)=>{const mu=[...document.querySelectorAll('[role=tab]')].find(t=>t.innerText.trim()==='My Uploads');if(mu&&mu.getAttribute('aria-selected')!=='true'){mu.click();await sl(2500);}
for(let i=0;i<20&&[...document.querySelectorAll('main img.mockup-image')].filter(i=>i.closest('button')&&i.closest('button').querySelector('[role=checkbox]')).length<nf;i++)await sl(1500);
const want=Object.keys(SIGS[key]).sort();
const clr=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='Clear all');clr&&clr.click();await sl(1500);
const imgs=[...document.querySelectorAll('main img.mockup-image')].filter(i=>i.closest('button')&&i.closest('button').querySelector('[role=checkbox]'));
const m={};for(const i of imgs){const [k,dd]=await BEST(key,i.src);if(k&&dd<12&&(!m[k]||m[k].d>dd))m[k]={i,d:dd};}
const miss=want.filter(k=>!m[k]);if(miss.length)return ['missing',miss,imgs.length];
for(const k of want){const cb=m[k].i.closest('button').querySelector('[role=checkbox]');if(cb.getAttribute('aria-checked')!=='true')cb.click();await sl(800);}
await sl(1500);const got=[];for(const u of SELIMGS()){const [k,dd]=await BEST(key,u);got.push(k+':'+Math.round(dd))}
const ok=got.length===want.length&&got.every((g,i)=>g.startsWith(want[i]+':'));if(!ok)return ['order',got];
[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='Save selection').click();for(let i=0;i<20;i++){await sl(1500);if(/product-details/.test(location.href))break}
for(let i=0;i<20&&!/Publish/.test(document.body.innerText);i++)await sl(1000);await sl(2000);
return [got.length,(document.body.innerText.match(/\d+\/20 mockups selected/)||[])[0]]};
window.FILLD=async(slug,gpsr)=>{const x=B10[slug];
function setv(el,v){const p=el.tagName==='TEXTAREA'?HTMLTextAreaElement.prototype:HTMLInputElement.prototype;Object.getOwnPropertyDescriptor(p,'value').set.call(el,v);['input','change','blur'].forEach(t=>el.dispatchEvent(new Event(t,{bubbles:true})));}
const t=document.querySelector('[data-testid=input-area] input, input[data-testid=input-area]');setv(t,x.title);
const ds=document.querySelector('textarea[data-testid=product-description], [data-testid=product-description] textarea');setv(ds,x.desc);
const clr=document.querySelector('[data-testid=clearTagsButton]');if(clr){(clr.querySelector('button')||clr).click();await sl(600);}
const w=document.querySelector('[data-testid=inputProductTags]');const inp=w.querySelector('input')||w;const btn=document.querySelector('[data-testid=addTagButton] button')||document.querySelector('[data-testid=addTagButton]');
for(const tg of x.tags){Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(inp,tg);inp.dispatchEvent(new Event('input',{bubbles:true}));await sl(150);btn.click();await sl(250);}
const cbs=()=>[...document.querySelectorAll('input[type=checkbox]')].map(c=>{let p=c;for(let k=0;k<4;k++)p=p.parentElement;return [c,p.innerText.replace(/\s+/g,' ').replace('check','').trim()]});
const g=cbs().find(x=>/product safety information/.test(x[1]));if(g&&gpsr!==null&&g[0].checked!==gpsr){(g[0].closest('[role=checkbox]')||g[0].closest('label')||g[0]).click();await sl(800);}
const tc=cbs().find(x=>x[1]==='Tags');if(tc&&!tc[0].checked){(tc[0].closest('[role=checkbox]')||tc[0].closest('label')||tc[0]).click();await sl(800);}
const s=document.body.innerText;const i=s.indexOf('Tags\n');
const g2=cbs().find(x=>/product safety information/.test(x[1])),t2=cbs().find(x=>x[1]==='Tags');
return {title:t.value===x.title,dlen:ds.value.length,gpsr:g2&&g2[0].checked,tagsPub:t2&&t2[0].checked,tagN:(s.slice(i,i+800).match(/\nclose/g)||[]).length,bad:/printify|\bAI\b/i.test(ds.value+t.value),usd:(s.match(/USD \d+\.\d\d/g)||[]).slice(0,40)}};
window.PUB=async()=>{const b=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='Publish');if(!b||b.disabled)return 'nobtn';b.click();
for(let i=0;i<20;i++){await sl(1500);const d=[...document.querySelectorAll('[role=dialog]')].map(d=>d.innerText).join('|');if(d)return ['dlg',d.slice(0,300)];if(!/product-details/.test(location.href))return ['nav',location.href]}return ['wait',location.href]};
window.POLL=async()=>{for(let i=0;i<40&&!window.R;i++)await sl(1000);return window.R||['running',location.href]};
window.EXP={canvas:['56.99','74.99','89.99','104.99','147.99'],pillow:['61.99','68.99'],blanket:['46.99','71.99','93.99']};
window.RUN2=async(slug,kind)=>{const f=await FILLD(slug,kind==='pillow'?true:kind==='canvas'?false:null);const u=f.usd.map(x=>x.slice(4));const ok=f.title&&f.tagN===13&&f.tagsPub&&!f.bad&&EXP[kind].every(p=>u.includes(p))&&(kind==='blanket'||f.gpsr===(kind==='pillow'));delete f.usd;if(!ok)return ['CHECKFAIL',f,u.slice(0,12)];const p=await PUB();return [f,p]};
window.VERM=async(key)=>{for(let i=0;i<30&&!/\d+\/20 selected/.test(document.querySelector('main')?.innerText||'');i++)await sl(1000);await LOADD();const n=+((document.querySelector('main').innerText.match(/(\d+)\/20 selected/)||[])[1]||0);const imgs=[...document.querySelectorAll('main img')].filter(i=>/\.(jpe?g|png|webp)/.test(i.src)).slice(1,1+n);const got=[];for(const i of imgs){const [k,d]=await BEST(key,i.src);got.push(k+':'+Math.round(d))}const want=Object.keys(SIGS[key]).sort();return {n,ok:n===want.length&&got.every((g,i)=>g.startsWith(want[i]+':')),got}};
window.RUND=(slug,kind)=>{window.R=null;(async()=>{try{const d=await DESIGN(slug,kind);const u=await SAVEP();window.R=[d,u]}catch(e){window.R='ERR '+e}})();return 'started'};
'ok'

// ---- batch12 additions (14 Dec 2026) ----
// LOADD caches B10 / SIGS / mockup tree in localStorage (B10_<C>, SIGS_<C>, TREE_<C>)
// to avoid GitHub API rate limits. POLL loops 15x. S1/S2/S3 guard each step with localStorage.STEP.
window.LOADD=async()=>{const ck=k=>{try{return JSON.parse(localStorage.getItem(k+C)||'null')}catch(e){return null}};if(!window.B10){window.B10=ck('B10_')||await fetch(RAW+'listings/batch19.json').then(r=>r.json());localStorage.setItem('B10_'+C,JSON.stringify(window.B10))}if(!window.SIGS){window.SIGS=ck('SIGS_')||await fetch(RAW+'pipeline/batch19-mockup-sigs.json').then(r=>r.json());localStorage.setItem('SIGS_'+C,JSON.stringify(window.SIGS))}if(!window.__TREE){let t=ck('TREE_');if(!t){const all=(await (await fetch('https://api.github.com/repos/splewn/etsy-tasarimlar/git/trees/'+C+'?recursive=1')).json()).tree;t=all.filter(x=>/^mockups\//.test(x.path)&&Object.keys(window.B10).some(s=>x.path.startsWith('mockups/'+s+'/')||x.path.startsWith('mockups/'+s+'-blanket/'))).map(x=>({path:x.path}));localStorage.setItem('TREE_'+C,JSON.stringify(t))}window.__TREE=t}};
window.POLL=async()=>{for(let i=0;i<15&&!window.R;i++)await sl(1000);return window.R||['running',location.href]};
window.S1=(slug,kind)=>{localStorage.STEP='';window.R=null;(async()=>{try{const d=await DESIGN(slug,kind);const u=await SAVEP();const ok=/product-details/.test(u)&&d[0]===1&&String(d[1]).includes(slug);if(ok)localStorage.STEP=slug+':saved';window.R=[ok,d,u]}catch(e){window.R='ERR '+e}})();return 'started'};
window.S2=(slug,kind)=>{window.R=null;if(localStorage.STEP!==slug+':saved'){window.R='SKIP '+localStorage.STEP;return window.R}(async()=>{try{const m=await MOCK(slug,kind);if(Array.isArray(m)&&typeof m[0]==='number')localStorage.STEP=slug+':mock';window.R=['m',m]}catch(e){window.R='ERR '+e}})();return 'started'};
window.S3=async(slug,kind)=>{if(localStorage.STEP!==slug+':mock')return 'SKIP '+localStorage.STEP;const key=kind==='blanket'?slug+'-blanket':slug;const v=await VERM(key);if(!v.ok)return v;const r=await RUN2(slug,kind);if(Array.isArray(r[1])&&r[1][0]==='nav')localStorage.STEP=slug+':pub';return [v.n,r]};
// Flow per product: editor -> S1 (wait ~15s canvas/pillow, ~30s blanket) -> POLL; product-details?r=1 -> S2 -> POLL until ['m',[n,..]];
// product-details?r=2 -> await S3. Do not navigate while MOCK runs.
