const sleep=ms=>new Promise(r=>setTimeout(r,ms));
for(let k=0;k<30&&!/Shipping option/.test(document.body.innerText);k++) await sleep(500);
for(let y=0;y<document.body.scrollHeight;y+=600){scrollTo(0,y); await sleep(120);} await sleep(800);
const lab=i=>{const l=i.labels?.[0]||document.querySelector(`label[for="${i.id}"]`);return (l?.innerText||'')};
const r=(name,re)=>[...document.querySelectorAll(`input[name=${name}]`)].find(i=>re.test(lab(i)));
const idid=r('whoMade',/^I did/); if(!idid.checked){idid.click(); await sleep(1000);}
const alt=[...document.querySelectorAll('input[name=howMade]')].find(i=>i.value=='altered'); if(alt&&!alt.checked){alt.click(); await sleep(500);}
for(const re of [/^Computerized/,/^An AI generator/]){const c=r('whatTools',re); if(c&&!c.checked){c.click(); await sleep(400);}}
await sleep(500);
if(!(window.SHIP_PROFILE+'Fixed'===((document.body.innerText.match(/Shipping option[^\n]*\n+([^\n]*)/)||[])[1]||'').trim())){
const sb=[...document.querySelectorAll('button')].filter(b=>b.innerText.trim()=='Change').find(b=>{let p=b;for(let i=0;i<6;i++){p=p.parentElement; if(/Shipping option/.test(p?.innerText||''))return true;}return false;});
sb.click(); await sleep(1500);
const dlg=[...document.querySelectorAll('[role=dialog]')].find(d=>/Shipping profiles/.test(d.innerText));
const ap=[...dlg.querySelectorAll('button')].filter(b=>b.innerText.trim()=='Apply').find(b=>{let p=b;for(let i=0;i<5;i++){p=p.parentElement; if(p.innerText.includes(window.SHIP_PROFILE)&&!/Standard:/.test(p.innerText))return true;}return false;});
ap.click(); await sleep(1500);}
const t=document.body.innerText;
const res={title:document.title.slice(7,40), ship:t.match(/Shipping option[\s\S]{0,40}/)?.[0].replace(/\s+/g,' '), who:idid.checked, how:alt?.checked, tools:[...document.querySelectorAll('input[name=whatTools]')].filter(i=>i.checked).length, partner:/Change\nPrintify/.test(t), changes:t.match(/There (is|are) \d+ unsaved changes?/)?.[0]};
const b=[...document.querySelectorAll('button')].find(b=>/^Publish changes$/.test(b.innerText.trim()));
if(res.partner&&res.who&&res.how&&res.ship.includes(window.SHIP_PROFILE)&&b&&!b.disabled){b.click(); for(let k=0;k<20&&location.pathname.includes('edit');k++) await sleep(500); res.saved=!location.pathname.includes('edit');}
res
