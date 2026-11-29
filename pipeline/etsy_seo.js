const CFG=__CFG__;
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
for(let k=0;k<40&&!/Shipping option/.test(document.body.innerText);k++) await sleep(500);
for(let y=0;y<document.body.scrollHeight;y+=600){scrollTo(0,y); await sleep(100);} await sleep(800);
const sa=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()=='Show all attributes'); if(sa){sa.click(); await sleep(1500);}
const res={id:CFG.id};
const ins=()=>[...document.querySelectorAll('input[placeholder="Type to search…"]')];
const box=(n)=>{const i=ins().find(i=>{let p=i;for(let k=0;k<8;k++){p=p.parentElement; if(p.textContent.trim().startsWith(n))return true;}return false}); if(!i)return null; let p=i; for(let k=0;k<8;k++){p=p.parentElement; if(p.textContent.trim().startsWith(n))return p;}};
const lblOf=c=>document.querySelector(`label[for="${c.id}"]`)?.textContent.trim();
const pick=async(n,t)=>{const b=box(n); if(!b)return 'nobox'; const c=[...b.querySelectorAll('input[type=checkbox]')].find(c=>lblOf(c)==t); if(c&&!c.checked){c.click(); await sleep(800);} return [...box(n).querySelectorAll('input[type=checkbox]')].find(c=>lblOf(c)==t)?.checked;};
const radio=async(field,t)=>{const l=[...document.querySelectorAll('label')].find(l=>l.textContent.trim()==t&&(()=>{let p=l;for(let k=0;k<8;k++){p=p.parentElement; if(p.textContent.trim().startsWith(field))return true;}return false})()); const i=l&&(document.getElementById(l.htmlFor)||l.querySelector('input')); if(i&&!i.checked){i.click(); await sleep(500);} return i?.checked;};
const ta=document.getElementById('listing-title-input'); if(ta&&ta.value!==CFG.title){Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(ta,CFG.title); ta.dispatchEvent(new Event('input',{bubbles:true})); ta.dispatchEvent(new Event('change',{bubbles:true})); ta.dispatchEvent(new Event('blur',{bubbles:true})); await sleep(500);}
res.title=ta?.value==CFG.title;
res.rooms=[]; for(const r of CFG.rooms) res.rooms.push(await pick('Room',r));
res.craft=await pick('Craft','Printing & printmaking');
res.mat=await radio('Mat included','No'); res.frame=await radio('Framing','Unframed');
const si=ins().find(i=>{let p=i;for(let k=0;k<8;k++){p=p.parentElement; if(p.textContent.trim().startsWith('Style'))return true;}return false});
if(si){let b=si; for(let k=0;k<8;k++){b=b.parentElement; if(b.textContent.trim().startsWith('Style'))break;} if(si.value!==CFG.style){si.focus(); si.click(); await sleep(1000); const btn=[...b.querySelectorAll('button[role^=menuitem]')].find(x=>x.textContent.trim()==CFG.style); btn?.click(); await sleep(1000);} res.style=si.value;}
document.body.click(); await sleep(300);
if(!document.querySelector('video')){const b=await fetch(`https://raw.githubusercontent.com/splewn/etsy-tasarimlar/main/videos/${CFG.slug}.mp4`).then(r=>r.blob()); const f=new File([b],`${CFG.slug}.mp4`,{type:'video/mp4'}); const i=document.querySelector('input[name=listing-media-upload]'); const dt=new DataTransfer(); dt.items.add(f); i.files=dt.files; i.dispatchEvent(new Event('change',{bubbles:true})); for(let k=0;k<60&&!document.querySelector('video');k++) await sleep(1000); await sleep(3000);}
res.video=!!document.querySelector('video');
const ok=res.title&&res.rooms.every(x=>x===true)&&res.craft===true&&res.mat&&res.frame&&res.style==CFG.style&&res.video;
const pb=[...document.querySelectorAll('button')].find(b=>/^Publish changes$/.test(b.innerText.trim()));
if(ok&&pb&&!pb.disabled){pb.click(); for(let k=0;k<30&&location.pathname.includes('edit');k++) await sleep(500); res.saved=!location.pathname.includes('edit');} else res.saved=false;
res
