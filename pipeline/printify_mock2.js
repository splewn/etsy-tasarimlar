// allMock2(slug, kind, names, replace, commit): upload files in given order; replace=false keeps current selection and appends
window.allMock2=async(slug,kind,names,replace,commit)=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));await sl(1000);const ins=[...document.querySelectorAll('input[type=file]')];if(!ins.length) return 'no input';const dt=new DataTransfer();for(const n of names){const b=await fetch(`https://raw.githubusercontent.com/splewn/etsy-tasarimlar/${commit}/mockups/${slug}/${slug}-${kind}-${n}.jpg`).then(r=>r.blob());if(b.size<5000)return 'bad '+n;dt.items.add(new File([b],`${slug}-${kind}-${n}.jpg`,{type:'image/jpeg'}));}const inp=ins[ins.length-1];inp.files=dt.files;inp.dispatchEvent(new Event('change',{bubbles:true}));
let c;for(let k=0;k<30;k++){await sl(1000);c=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='Confirm'&&!b.disabled);if(c)break;}
if(!c)return 'noconfirm';
const lbl=[...document.querySelectorAll('*')].find(e=>e.children.length===0&&/Replace previous mockup selection/.test(e.textContent));let p=lbl;for(let k=0;k<5&&p&&!p.querySelector('input[type=checkbox],[role=switch],button[role=switch]');k++)p=p.parentElement;const sw=p&&(p.querySelector('input[type=checkbox]')||p.querySelector('[role=switch]'));const on=sw&&(sw.checked!==undefined?sw.checked:sw.getAttribute('aria-checked')==='true');if(sw&&on!==replace){sw.click();await sl(500);}
const on2=sw&&(sw.checked!==undefined?sw.checked:sw.getAttribute('aria-checked')==='true');
await sl(1000);c.click();await sl(7000);return ['ok',on,on2]};
'defined'
