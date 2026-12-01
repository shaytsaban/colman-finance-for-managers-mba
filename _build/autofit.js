/* Lesson 5 on (2026-11-29, Shay: use every slide's real estate): autofit, copied from the 432348 kit. Loaded only for LESSON >= 5, so taught decks rebuild byte-identical. */
/* ---------- autofit (Shay, 2026-11-24: "large parts of the slides stay empty"): the body of a content slide is scaled up, at most
   1.4 times, until it reaches the footer. It is measured with every reveal shown and every answer explanation open, so nothing
   overflows later. Slides are laid out even while hidden, so all of them are fitted at load, and again once the fonts are in. ---------- */
(function(){
 function fitOne(s){const w=s.querySelector(':scope > .afit');if(!w)return;
  const cs=getComputedStyle(s),cw=s.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
  const limit=(s.querySelector('.ft')?720-36:716)-8,top=()=>s.getBoundingClientRect().top;
  const k0=(s.getBoundingClientRect().height/720)||1;
  const bottom=()=>(w.getBoundingClientRect().bottom-top())/k0;
  const set=z=>{w.style.zoom=z;w.style.width=(cw/z)+'px';};
  /* YVC lesson 7: a zoom that makes any table cell clip its number (110,000 shown as 10,000) is too much: the width shrinks as the zoom grows */
  const cells=[...w.querySelectorAll('td,th')],clipped=()=>cells.some(c=>c.offsetParent&&c.scrollWidth>c.clientWidth);
  const ok=()=>bottom()<=limit&&!clipped();
  const hid=[...s.querySelectorAll('.st:not(.show)')];hid.forEach(e=>e.classList.add('show'));s.classList.add('afm');set(1);
  /* the 3% step back is taken only when a clipped number set the limit: an overflow under a pixel still cuts a number */
  if(ok()){let lo=1,hi=1.4,byClip=false;for(let i=0;i<10;i++){const m=(lo+hi)/2;set(m);if(ok())lo=m;else{hi=m;byClip=bottom()<=limit;}}set(byClip?Math.max(1,lo*.97):lo);}
  s.classList.remove('afm');hid.forEach(e=>e.classList.remove('show'));}
 const all=()=>document.querySelectorAll('.slide').forEach(fitOne);
 all();addEventListener('load',()=>{all();setTimeout(all,600);});if(document.fonts&&document.fonts.ready)document.fonts.ready.then(all);
 /* YVC lesson 7: the embedded faces load only when first used, so a bold number measured before its face arrived came out 1px too narrow.
    Every face is loaded up front, and the slides are fitted again whenever a face finishes loading. */
 if(document.fonts){Promise.all([...document.fonts].map(f=>f.load().catch(()=>{}))).then(all);document.fonts.addEventListener('loadingdone',all);}
 window.__autofit=all;
})();
/* Lesson 5 on: a live sheet no longer stretches its columns across the whole area (Shay: "לצמצם מרווחים אופקיים בין עמודות").
   Columns widen at most 1.15 times their set width; the bigger type and the wider question column use the room instead. */
(function(){const f0=window.__fitSheets;if(!f0)return;
 window.__fitSheets=function(slide){f0(slide);slide.querySelectorAll('.xl-wrap').forEach(w=>{const tb=w.querySelector('table');if(!tb||!tb.tHead)return;
  [...tb.tHead.rows[0].cells].slice(1).forEach(th=>{const w0=+th.dataset.w0;if(w0&&parseFloat(th.style.width)>w0*1.15)th.style.width=Math.floor(w0*1.15)+'px';});
  /* the frozen first row sits right under the column letters: its offset is measured again, after the larger type has loaded (a gap let scrolled rows show through, class of 1.12.2026) */
  const hh=tb.tHead.offsetHeight+'px';tb.querySelectorAll('td.frz,th.frz').forEach(c=>{c.style.top=hh;});});};
 const s=document.querySelector('.slide.on');if(s&&s.querySelector('.xl-wrap'))window.__fitSheets(s);})();
