/* Angelina Strelow (übernommen vom Carlton-Europe) · Auswahl im Stil des Hauses: jedes Feld auf jeder Seite einmal aufklappen (Liste, Kalender, Uhrzeit) und eine Wahl treffen.
   node _qa/auswahl.js [webkit|chromium] [breite=1512] [hoehe=900] [seite.html …]      (ohne Seiten: alle, auch en/ und fr/ in Stichproben)
   Geprüft je Feld: das echte Feld nimmt keine Klicks an, der Knopf öffnet die Karte des Hauses, sie liegt ganz im Fenster,
   die Wahl landet im echten Feld und im Knopf. Dazu: kein sichtbares <select>/Datum/Zeit ohne Hülle. Ende: Zahl der Felder und Fehler. */
const path=require('path'); const pw=require(path.join(process.env.HOME,'Desktop/Apps & Tools/Tasty Website Builder/node_modules/playwright'));
const art=process.argv[2]||'webkit', W=+(process.argv[3]||1512), H=+(process.argv[4]||900);
const alle=['index','leistungen','ueber-mich','stimmen','impressum','datenschutz'].map(s=>s+'.html')
const seiten=process.argv.length>5?process.argv.slice(5):alle;
(async()=>{ const b=await pw[art].launch({headless:true}); const ctx=await b.newContext({viewport:{width:W,height:H},isMobile:W<700&&art!=='firefox',hasTouch:W<700}); const p=await ctx.newPage();
 let felder=0, fehler=[]; const js=[]; p.on('pageerror',e=>js.push(e.message));
 for(const s of seiten){ js.length=0;
  await p.goto('http://localhost:8978/haus/Angelina%20Strelow/website/'+s,{waitUntil:'load'}); await p.waitForTimeout(700);
  const melde=t=>fehler.push(s+' · '+t);
  // 1) alles ausserhalb des Buchen-Fensters, 2) das Buchen-Fenster
  for(const runde of ['seite','fenster']){
   if(runde==='fenster'){ await p.evaluate(()=>scrollTo(0,0)); const da=await p.evaluate(()=>{ const k=document.querySelector('[data-buchen]'); if(k) k.click(); return !!k; }); if(!da) continue; await p.waitForTimeout(600); if(!(await p.locator('dialog.buchen[open]').count())){ melde('Buchen-Fenster öffnet nicht'); continue; } }
   const wurzel=runde==='fenster'?'dialog.buchen[open] ':'';
   const nackt=await p.evaluate(w=>[...document.querySelectorAll((w||'main ')+'select,'+(w||'main ')+'input[type=date],'+(w||'main ')+'input[type=time]')].filter(e=>!e.closest('.sr')&&!e.classList.contains('cw-nativ')&&e.getClientRects().length).map(e=>e.tagName+'['+(e.name||e.type)+']'),wurzel);
   if(nackt.length) melde('ohne Hülle: '+nackt.join(', '));
   const n=await p.locator(wurzel+'.cw-knopf').count();
   for(let i=0;i<n;i++){ const k=p.locator(wurzel+'.cw-knopf').nth(i);
    if(!(await k.isVisible())) continue;
    const info=await k.evaluate(e=>{ const f=e.parentElement.querySelector('.cw-nativ'); return {art:f.tagName==='SELECT'?'select':f.type,name:f.name||f.getAttribute('data-name')||'',pe:getComputedStyle(f).pointerEvents,op:getComputedStyle(f).opacity,wert:f.value,text:e.textContent.trim(),opt:f.tagName==='SELECT'?f.options.length:0}; });
    felder++; const wer=info.art+'['+info.name+']';
    if(info.pe!=='none'||info.op!=='0') melde(wer+' echtes Feld nimmt Klicks an oder ist sichtbar');
    await k.scrollIntoViewIfNeeded(); await p.waitForTimeout(120); await k.click(); await p.waitForTimeout(520);
    const pop=p.locator('.cw-pop.cw-pop--auf'); if(await pop.count()!==1){ melde(wer+' Karte öffnet nicht ('+await pop.count()+')'); await p.keyboard.press('Escape'); continue; }
    const r=await pop.locator('.cw-pop__in').boundingBox(); if(!r||r.x<-1||r.y<-1||r.x+r.width>W+1||r.y+r.height>H+1) melde(wer+' Karte ragt aus dem Fenster '+JSON.stringify(r&&{x:Math.round(r.x),y:Math.round(r.y),b:Math.round(r.width),h:Math.round(r.height)}));
    if(info.art==='select'){ if(info.opt<2){ await p.keyboard.press('Escape'); await p.waitForTimeout(350); continue; } const ziel=pop.locator('li[aria-selected="false"]:not([aria-disabled])').first(); const t=(await ziel.textContent()).trim(); await ziel.click(); await p.waitForTimeout(420);
      const nach=await k.evaluate(e=>{ const f=e.parentElement.querySelector('.cw-nativ'); return {t:f.options[f.selectedIndex].textContent.trim(),k:e.querySelector('.cw-wert').textContent.trim()}; }); if(nach.t!==t||nach.k!==t) melde(wer+' Wahl «'+t+'» kam nicht an: Feld «'+nach.t+'», Knopf «'+nach.k+'»'); }
    else if(info.art==='date'){ await pop.locator('[data-schritt="1"]').click(); await p.waitForTimeout(200); const tag=pop.locator('.cw-tag:not([disabled])').nth(14); const d=await tag.getAttribute('data-tag'); await tag.click(); await p.waitForTimeout(520);
      const v=await k.evaluate(e=>e.parentElement.querySelector('.cw-nativ').value); if(v!==d) melde(wer+' Datum '+d+' kam nicht an: '+v);
      if(await p.locator('.cw-pop.cw-pop--auf').count()){ await p.keyboard.press('Escape'); await p.waitForTimeout(350); } }      // nach der Anreise öffnet die Abreise von selbst
    else { await pop.locator('[data-teil=h] .cw-z:not([disabled])').nth(9).click(); await p.waitForTimeout(150); const m=pop.locator('[data-teil=m] .cw-z').nth(1); await m.click(); await p.waitForTimeout(420);
      const v=await k.evaluate(e=>e.parentElement.querySelector('.cw-nativ').value); if(!/^\d\d:\d\d/.test(v)||v===info.wert) melde(wer+' Zeit kam nicht an: '+v); }
    if(await p.locator('.cw-pop.cw-pop--auf').count()){ melde(wer+' Karte bleibt offen'); await p.keyboard.press('Escape'); await p.waitForTimeout(350); }
   }
   if(runde==='fenster'){ await p.locator('dialog.buchen .zu').click({force:true}).catch(()=>{}); await p.waitForTimeout(250); }
  }
  if(js.length) melde('Skriptfehler: '+[...new Set(js)].join(' | '));
 }
 console.log(art,W+'×'+H,seiten.length,'Seiten,',felder,'Felder aufgeklappt.',fehler.length?fehler.length+' Fehler:\n'+fehler.join('\n'):'Kein Fehler.'); await b.close(); process.exit(fehler.length?1:0); })();
