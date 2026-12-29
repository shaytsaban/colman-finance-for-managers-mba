/* Lesson 9: an optional extension opens over the slide (or over the pencil board), and closes back to the same place. */
(function(){
 let ov=null;const close=()=>{if(ov){ov.remove();ov=null;}};
 function open(id){const t=document.getElementById('x-'+id);if(!t)return;close();ov=document.createElement('div');ov.className='xov';
  ov.innerHTML='<div class="xhd"><b>הרחבה, לא חובה</b><button class="xcl">✕ חזרה לשיעור</button></div>';
  const p=document.createElement('div');p.className=document.getElementById('stage').className+' xpan';p.appendChild(t.content.cloneNode(true));ov.appendChild(p);document.body.appendChild(ov);
  const s=p.querySelector('.slide');s.classList.add('on');s.querySelectorAll('.st').forEach(e=>e.classList.add('show'));
  const k=Math.min((innerWidth-40)/1280,(innerHeight-44-64)/720);p.style.cssText='position:absolute;left:50%;top:52px;margin:0;width:1280px;height:720px;transform-origin:0 0;transform:scale('+k+') translateX(-50%)';if(window.__autofit)window.__autofit();}
 window.__ext={open,close,on:()=>!!ov};
 window.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-xt]');if(b){e.preventDefault();e.stopImmediatePropagation();b.blur();open(b.dataset.xt);return;}
  if(ov&&(e.target.closest('.xcl')||e.target===ov||e.target.closest('[data-go]'))){if(!e.target.closest('[data-go]'))e.stopImmediatePropagation();close();}},true);
 window.addEventListener('keydown',e=>{if(!ov)return;if(['Escape','ArrowLeft','ArrowRight',' ','PageDown','PageUp','Enter'].includes(e.key)){e.preventDefault();e.stopImmediatePropagation();close();}},true);
 window.addEventListener('hashchange',close);
})();
/* Lesson 9: a long question beside its axis is drawn a little smaller, so that nothing falls under the footer (autofit.js only enlarges). */
(function(){const fit=()=>document.querySelectorAll('.slide').forEach(s=>{const w=s.querySelector(':scope > .afit');
  if(w&&(+w.style.zoom||1)<=1){const hid=[...s.querySelectorAll('.st:not(.show)')];hid.forEach(e=>e.classList.add('show'));const cs=getComputedStyle(s),cw=s.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight),k=(s.getBoundingClientRect().height/720)||1;
   const b=()=>(w.getBoundingClientRect().bottom-s.getBoundingClientRect().top)/k;for(let z=1;z>.8&&b()>678;){z-=.01;w.style.zoom=z;w.style.width=(cw/z)+'px';}hid.forEach(e=>e.classList.remove('show'));}
  const q=s.querySelector('.act.qx .qr');if(!q)return;
  const hid=[...s.querySelectorAll('.st:not(.show)')];hid.forEach(e=>e.classList.add('show'));q.style.zoom=1;
  const k=(s.getBoundingClientRect().height/720)||1,b=()=>(Math.max(...[...q.children].map(c=>c.getBoundingClientRect().bottom))-s.getBoundingClientRect().top)/k;
  for(let z=1;z>.7&&b()>682;z-=.02)q.style.zoom=z;hid.forEach(e=>e.classList.remove('show'));});
 fit();addEventListener('load',()=>{fit();setTimeout(fit,900);});if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>setTimeout(fit,50));window.__fit9=fit;})();
