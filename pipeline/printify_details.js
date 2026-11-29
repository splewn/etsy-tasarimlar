// usage: (new AsyncFunction(code))() after setting window.KEY
const KEY=window.KEY;
await new Promise(r=>setTimeout(r,2500));
const d=await fetch('https://raw.githubusercontent.com/splewn/etsy-tasarimlar/main/listings/products-2026-11-29.json').then(r=>r.json());const x=d[KEY];
function setv(el,v){const p=el.tagName==='TEXTAREA'?HTMLTextAreaElement.prototype:HTMLInputElement.prototype;Object.getOwnPropertyDescriptor(p,'value').set.call(el,v);['input','change','blur'].forEach(t=>el.dispatchEvent(new Event(t,{bubbles:true})));}
const t=document.querySelector('[data-testid=input-area] input, input[data-testid=input-area]');setv(t,x.title);
const ds=document.querySelector('textarea[data-testid=product-description], [data-testid=product-description] textarea');setv(ds,x.desc);
const clr=document.querySelector('[data-testid=clearTagsButton]');if(clr){(clr.querySelector('button')||clr).click();await new Promise(r=>setTimeout(r,500));}
const w=document.querySelector('[data-testid=inputProductTags]');const inp=w.querySelector('input')||w;const btn=document.querySelector('[data-testid=addTagButton] button')||document.querySelector('[data-testid=addTagButton]');
for(const tg of x.tags){Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(inp,tg);inp.dispatchEvent(new Event('input',{bubbles:true}));await new Promise(r=>setTimeout(r,150));btn.click();await new Promise(r=>setTimeout(r,250));}
const c=document.querySelectorAll('input[data-testid=checkboxInput]')[0];if(!c.checked)(c.closest('label')||c.parentElement).click();
await new Promise(r=>setTimeout(r,800));
const dt=[...document.querySelectorAll('*')].find(e=>e.children.length===0&&e.textContent.trim()==='Detailed table view');dt&&dt.click();await new Promise(r=>setTimeout(r,1200));
const s=document.body.innerText;const i=s.indexOf('Tags\n');const k=s.indexOf('Detailed table view');
return [t.value===x.title, ds.value.length, c.checked, (s.slice(i,i+500).match(/\nclose/g)||[]).length, /printify|\bAI\b/i.test(ds.value+t.value), s.slice(k,k+700).match(/USD [\d.]+/g)];
