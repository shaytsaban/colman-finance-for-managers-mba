/* Lesson 6 on (Shay, 2026-12-08): the explanation of each step (״הצעד הבא״, a hint, a check) sat at the bottom of the question column.
   Where that column also holds a timeline, a note or a multiple choice question, the explanation was squeezed to two lines and the notes
   covered it. In those slides it now sits under the sheet, at the sheet's full width, and the sheet gives up its empty rows. */
(function(){
 document.querySelectorAll('.qx').forEach(function(b){const q=b.querySelector('.qr'),x=q&&q.querySelector('.xfbs'),dst=b.querySelector('.xw .xfb');
  if(!x||!dst||!q.querySelector('.band,.card.tlw,.mc'))return;
  const fb=x.querySelector('.xl-fb');if(fb){fb.style.maxHeight='';dst.appendChild(fb);}x.remove();b.classList.add('fbdown');});
 const s=document.querySelector('.slide.on');if(s&&s.querySelector('.xl-wrap')&&window.__fitSheets)window.__fitSheets(s);
})();
/* Lesson 6 on (Shay, 2026-12-08): in a stage sheet the fv row of a later stage holds the value carried back (=-C5+100000), not the function FV.
   The cell note said that the function FV belongs there, which misled. For such a cell the note of the step itself is shown. */
(function(){
 const FN={rate:'RATE',nper:'NPER',pmt:'PMT',pv:'PV',fv:'FV'};
 document.addEventListener('pointerup',function(){setTimeout(function(){
  const tip=document.querySelector('.ctip');if(!tip)return;const ca=tip.querySelector('.ca');const qx=tip.closest('.qx');if(!ca||!qx)return;
  const a=ca.textContent.trim(),m=/^([A-Z]+)(\d+)$/.exec(a);if(!m)return;let c;try{c=JSON.parse(qx.dataset.cfg);}catch(_){return;}
  const st=(c.steps||[]).find(function(x){return x.cells&&a in x.cells;});if(!st)return;const f=String(st.cells[a]);if(!/^=/.test(f))return;
  const lab=qx.querySelector('.sheet td[data-a="B'+m[2]+'"]'),k=lab&&lab.textContent.trim();
  if(!FN[k]||f.toUpperCase().indexOf('='+FN[k]+'(')===0)return;
  tip.innerHTML='<span class="ca">'+a+'</span>'+st.note;
 },90);},false);
})();
/* Lesson 6 on (Shay, 2026-12-08, his drawing on slide 14 in class): in a stage sheet an arrow carries the value of a stage (its pv, row 5)
   to the next stage, where it becomes the sum at the end of that stage (fv, row 6). The arrow appears once that cell holds a value. */
(function(){
 const NS='http://www.w3.org/2000/svg';
 function cell(g,a){return g.querySelector('td[data-a="'+a+'"]');}
 function draw(w){
  const g=w.querySelector('.xl-g');if(!g||!w.offsetWidth)return;
  const b5=cell(g,'B5'),b6=cell(g,'B6');if(!b5||!b6||b5.textContent.trim()!=='pv'||b6.textContent.trim()!=='fv')return;
  const R=w.getBoundingClientRect(),k=R.width/w.offsetWidth||1;
  const box=function(td){const r=td.getBoundingClientRect();return{l:(r.left-R.left)/k-w.clientLeft+w.scrollLeft,t:(r.top-R.top)/k-w.clientTop+w.scrollTop,w:r.width/k,h:r.height/k};};
  let h='';
  for(let c=4;c<14;c++){
   const L=String.fromCharCode(64+c),P=String.fromCharCode(63+c),f=cell(g,L+'6'),p=cell(g,P+'5'),hd=cell(g,L+'1');
   if(!f||!p||!hd||hd.textContent.trim().indexOf('שלב')!==0)break;
   if(!f.textContent.trim())continue;
   const a=box(p),b=box(f),bx=a.l,yB=b.t,sx=bx+40,sy=yB-4,cx=bx-4,cy=yB-4,tx=bx-22,ty=yB+8;
   const dx=tx-cx,dy=ty-cy,n=Math.hypot(dx,dy)||1,ux=dx/n,uy=dy/n,qx=tx-12*ux,qy=ty-12*uy;
   h+='<path d="M'+sx+' '+sy+' Q'+cx+' '+cy+' '+qx+' '+qy+'" fill="none" stroke="#6d4df2" stroke-width="2.8" stroke-linecap="round"/>'
     +'<polygon points="'+tx+','+ty+' '+(qx-6*uy)+','+(qy+6*ux)+' '+(qx+6*uy)+','+(qy-6*ux)+'" fill="#6d4df2"/>';
  }
  let s=w.querySelector(':scope>svg.carry');
  if(!h){if(s)s.remove();return;}
  if(!s){s=document.createElementNS(NS,'svg');s.setAttribute('class','carry');s.setAttribute('aria-hidden','true');w.appendChild(s);}
  s.setAttribute('width',g.offsetWidth);s.setAttribute('height',g.offsetHeight);s.innerHTML=h;
 }
 const Q=new Set();let raf=0;
 function later(w){Q.add(w);if(!raf)raf=requestAnimationFrame(function(){raf=0;Q.forEach(draw);Q.clear();});}
 document.querySelectorAll('.qx .xl-wrap').forEach(function(w){const g=w.querySelector('.xl-g');if(!g)return;
  new MutationObserver(function(){later(w);}).observe(g.tBodies[0]||g,{subtree:true,childList:true,characterData:true});
  if(window.ResizeObserver)new ResizeObserver(function(){later(w);}).observe(g);
  later(w);});
})();
