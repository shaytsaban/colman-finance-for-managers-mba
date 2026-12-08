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
