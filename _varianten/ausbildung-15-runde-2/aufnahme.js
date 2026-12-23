/* Aufnahme der Ausbildung-Fassungen: node aufnahme.js <breite> <zielordner> */
const path=require('path'),os=require('os'),fs=require('fs');module.paths.push(path.join(os.homedir(),'Aussen-Pruefung','node_modules'));
const pw=require('playwright');
(async()=>{const [b,ziel]=process.argv.slice(2);fs.mkdirSync(ziel,{recursive:true});
const br=await pw.webkit.launch();const ctx=await br.newContext({viewport:{width:+b,height:+b<500?844:900}});const erg=[];
for(let i=0;i<=15;i++){const nr=String(i).padStart(2,'0');const p=await ctx.newPage();const err=[];p.on('pageerror',e=>err.push(e.message));p.on('console',m=>{if(m.type()==='error')err.push(m.text())});
await p.goto(`http://localhost:8978/haus/Angelina%20Strelow/website/_varianten/ausbildung-15-runde-2/${nr}.html`,{waitUntil:'load'});
await p.addStyleTag({content:'.vschild{display:none!important}.lt{position:absolute!important}'});
const el=await p.$('#ausbildung');const y=await el.evaluate(e=>e.getBoundingClientRect().top+scrollY);const h=await el.evaluate(e=>e.offsetHeight);
for(let v=y-900;v<y+h;v+=300){await p.evaluate(v=>scrollTo(0,v),v);await p.waitForTimeout(120);}await p.evaluate(v=>scrollTo(0,v),y);await p.waitForTimeout(4600);
const info=await p.evaluate(()=>({ueber:document.documentElement.scrollWidth-innerWidth,kaputt:[...document.images].filter(i=>i.complete&&i.getAttribute('src')&&!i.naturalWidth).map(i=>i.getAttribute('src')).slice(0,3)}));
await el.screenshot({path:path.join(ziel,`v${nr}.jpg`),type:'jpeg',quality:70});
erg.push({nr,h,...info,err:err.slice(0,2)});await p.close();}
console.log(JSON.stringify(erg));await br.close();})();
