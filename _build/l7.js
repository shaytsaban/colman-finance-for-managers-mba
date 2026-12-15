/* Lesson 7 on (2026-12-15): the decision map of the lesson 6 recap (s-flow6). A student picks a question, answers the map from top to
   bottom, and the path lights up to the method and to the answer of that question. A wrong answer shakes and gives the hint of that
   question. Without a question, a click on a method at the bottom shows its path. Clicks inside the map never advance the slide. */
(function(){
document.querySelectorAll('.pf').forEach(function(pf){
  var Q=[].slice.call(pf.querySelectorAll('.pf-q')),E=[].slice.call(pf.querySelectorAll('.pf-e')),AR=[].slice.call(pf.querySelectorAll('.pf-ar'));
  var SS=[].slice.call(pf.querySelectorAll('.pf-s')),fb=pf.querySelector('.pf-fb'),qt=pf.querySelector('.pf-qt'),res=pf.querySelector('.pf-res'),intro=pf.querySelector('.pf-intro');
  var st=null,a=[null,null,null],timers=[],miss=[0,0,0],CUE=JSON.parse(pf.dataset.cue||'[]');
  var PATH={fv:['fv',null,null],one:['pv','one','fix'],stg:['pv','one','chg'],stn:['pv','many','fix'],ser:['pv','ser',null]};
  function clear(){timers.forEach(clearTimeout);timers=[];}
  function story(){return st?JSON.parse(st.dataset.s):null;}
  function endOf(){if(a[0]==='fv')return 'fv';if(a[1]==='ser')return 'ser';if(a[1]==='one'&&a[2])return a[2]==='fix'?'one':'stg';if(a[1]==='many'&&a[2])return 'stn';return null;}
  function say(t,k){fb.innerHTML=t||'';fb.className='pf-fb'+(k?' '+k:'');}
  function paint(){
    var open=[true,a[0]==='pv',a[0]==='pv'&&(a[1]==='one'||a[1]==='many')],skip=[false,a[0]==='fv',a[0]==='fv'||a[1]==='ser'];
    Q.forEach(function(q,i){q.classList.toggle('open',open[i]);q.classList.toggle('skip',skip[i]);
      q.querySelectorAll('button').forEach(function(b){b.classList.toggle('on',b.dataset.v===a[i]);b.classList.toggle('off',a[i]!=null&&b.dataset.v!==a[i]);b.classList.remove('bad');});});
    var e=endOf();
    AR.forEach(function(x,i){x.classList.toggle('on',a[i]!=null);});
    E.forEach(function(x){x.classList.toggle('on',x.dataset.e===e);x.classList.toggle('off',!!e&&x.dataset.e!==e);});
    pf.querySelectorAll('.pf-d').forEach(function(d){d.classList.toggle('on',d.dataset.e===e);});
    intro.classList.toggle('gone',!!e||!!st);
    var s=story();res.innerHTML=(e&&s)?'<b>בשאלה שבחרתם:</b> '+s.res:'';
  }
  function answer(i,v,btn){
    var s=story();
    if(s&&s.a[i]!==v){btn.classList.remove('bad');void btn.offsetWidth;btn.classList.add('bad');miss[i]++;
      say(miss[i]<2&&CUE[i]?'<b>לא בדיוק. רמז:</b> '+CUE[i]:'<b>לא בדיוק. בשאלה הזו:</b> '+s.h[i],'bad');return;}
    a[i]=v;for(var k=i+1;k<3;k++)a[k]=null;
    if(s)say((s.h[i]?s.h[i]+' ':'')+(endOf()?'<b>הגעתם לדרך הפתרון.</b>':'<b>נכון.</b> לשאלה הבאה במפה.'),'ok');else say('');
    paint();
  }
  pf.addEventListener('click',function(e){if(!e.target.closest('[data-go]'))e.stopPropagation();});
  Q.forEach(function(q,i){q.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){clear();if(!q.classList.contains('open')||q.classList.contains('skip'))return;answer(i,b.dataset.v,b);});});});
  SS.forEach(function(b){b.addEventListener('click',function(){clear();SS.forEach(function(x){x.classList.toggle('on',x===b);});st=b;a=[null,null,null];miss=[0,0,0];
    qt.innerHTML='<b>השאלה:</b> '+b.querySelector('.t').innerHTML;say('ענו על שאלה 1 במפה: מה מחפשים?');paint();});});
  E.forEach(function(x){x.addEventListener('click',function(){clear();if(st){say('קודם עונים על שאלות המפה, מלמעלה למטה.','bad');return;}a=PATH[x.dataset.e].slice();say('');paint();});});
  pf.querySelector('.pf-show').addEventListener('click',function(){clear();var s=story();if(!s){say('קודם בוחרים שאלה מלמעלה.','bad');return;}
    a=[null,null,null];paint();say('');
    s.a.forEach(function(v,i){if(v)timers.push(setTimeout(function(){a[i]=v;paint();say('<b>'+(i+1)+'.</b> '+s.h[i],'ok');},900*(i+1)));});});
  pf.querySelector('.pf-rst').addEventListener('click',function(){clear();st=null;miss=[0,0,0];SS.forEach(function(x){x.classList.remove('on');});a=[null,null,null];qt.innerHTML='';say('');paint();});
  paint();
});
})();
