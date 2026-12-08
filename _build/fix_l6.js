/* Lesson 6 on (Shay, 2026-12-08): the explanation of each step (״הצעד הבא״, a hint, a check) sat at the bottom of the question column.
   Where that column also holds a timeline, a note or a multiple choice question, the explanation was squeezed to two lines and the notes
   covered it. In those slides it now sits under the sheet, at the sheet's full width, and the sheet gives up its empty rows. */
(function(){
 document.querySelectorAll('.qx').forEach(function(b){const q=b.querySelector('.qr'),x=q&&q.querySelector('.xfbs'),dst=b.querySelector('.xw .xfb');
  if(!x||!dst||!q.querySelector('.band,.card.tlw,.mc'))return;
  const fb=x.querySelector('.xl-fb');if(fb){fb.style.maxHeight='';dst.appendChild(fb);}x.remove();b.classList.add('fbdown');});
 const s=document.querySelector('.slide.on');if(s&&s.querySelector('.xl-wrap')&&window.__fitSheets)window.__fitSheets(s);
})();
