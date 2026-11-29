const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const OLD='136210a02d6e3a49b4a755a6d2206af0a7e9499d';
const res={slug:S};
for(let k=0;k<40&&!document.getElementById('listing-description-textarea');k++) await sleep(500); await sleep(1500);
const fp=async(url)=>{let b; for(let t=0;t<3;t++){try{b=await fetch(url,{cache:'no-store'}).then(r=>r.blob());break;}catch(e){await sleep(800);}} const bm=await createImageBitmap(b); const c=new OffscreenCanvas(12,8); const x=c.getContext('2d'); x.drawImage(bm,0,0,12,8); const d=x.getImageData(0,0,12,8).data; const a=[]; for(let i=0;i<d.length;i+=4)a.push((d[i]+d[i+1]+d[i+2])/3); return a;};
const ref=await fp(`https://raw.githubusercontent.com/splewn/etsy-tasarimlar/${OLD}/mockups/${S}/${S}-08-details.jpg`);
const imgs=()=>[...document.querySelectorAll('[aria-roledescription=sortable] img')].filter(i=>/il_570xN/.test(i.src)&&!i.closest('[role=dialog]'));
const L=imgs(); const dist=[]; for(const i of L){const f=await fp(i.src); dist.push(f.reduce((s,v,j)=>s+Math.abs(v-ref[j]),0)/f.length);}
const sorted=[...dist].sort((a,b)=>a-b); const idx=dist.indexOf(sorted[0]); res.dist=dist.map(x=>x.toFixed(0)).join(',');
res.n0=L.length;
if(!(sorted[0]<30 && sorted[1]-sorted[0]>12)){res.err='ambiguous'; return res;}
L[idx].closest('button').click(); await sleep(1500);
let d=[...document.querySelectorAll('[role=dialog]')].find(d=>d.offsetParent&&/Photo and video/.test(d.innerText));
const bs=[...d.querySelectorAll('button')]; const ai=bs.findIndex(b=>b.innerText.trim()=='Alt text'); bs[ai+1].click(); await sleep(1500);
d=[...document.querySelectorAll('[role=dialog]')].find(d=>d.offsetParent&&/Photo and video/.test(d.innerText)); [...d.querySelectorAll('button')].find(b=>b.innerText.trim()=='Done')?.click(); for(let k=0;k<10&&[...document.querySelectorAll('[role=dialog]')].some(d=>d.offsetParent&&/Photo and video/.test(d.innerText));k++) await sleep(500); await sleep(800);
res.n1=imgs().length; if(res.n1!==res.n0-1){res.err='delete failed'; return res;}
const all=()=>[...document.querySelectorAll('[aria-roledescription=sortable] img')].filter(i=>!i.closest('[role=dialog]')).length; const a0=all();
const b=await fetch(`https://raw.githubusercontent.com/splewn/etsy-tasarimlar/main/mockups/${S}/${S}-08-details.jpg?v=2`).then(r=>r.blob()); const inp=document.querySelector('input[name=listing-media-upload]'); const dt=new DataTransfer(); dt.items.add(new File([b],`${S}-08-details.jpg`,{type:'image/jpeg'})); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true}));
for(let k=0;k<20&&all()<=a0;k++) await sleep(1000); await sleep(3000);
res.n2=all(); res.a0=a0;
const ta=document.getElementById('listing-description-textarea'); const nv=ta.value.split('\n').filter(l=>!/\bAI\b|Printify/i.test(l)).join('\n'); if(nv!==ta.value){Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(ta,nv); ta.dispatchEvent(new Event('input',{bubbles:true})); ta.dispatchEvent(new Event('change',{bubbles:true})); ta.dispatchEvent(new Event('blur',{bubbles:true})); await sleep(800);}
res.descClean=!/\bAI\b|Printify/i.test(ta.value);
if(res.n2>a0&&res.descClean){localStorage.setItem('fix_'+S,JSON.stringify(res)); const pb=[...document.querySelectorAll('button')].find(b=>/^Publish changes$/.test(b.innerText.trim())); pb.click(); for(let k=0;k<40&&location.pathname.includes('edit');k++) await sleep(500); res.saved=!location.pathname.includes('edit');}
return res;
