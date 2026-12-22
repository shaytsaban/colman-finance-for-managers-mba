/* Lesson 8 on (22.12.2026): closing a choice between alternatives, step by step (.cl): receiving or paying, what is compared, the higher or the
   lower, and which alternative. The present values are given with the sign the sheet shows; the absolute values appear once they are chosen. */
(function(){
function L(t){return '<bdi dir="ltr">'+t+'</bdi>';}
document.querySelectorAll('.cl').forEach(function(cl){
  var SC=JSON.parse(cl.dataset.sc),SS=[].slice.call(cl.querySelectorAll('.sf-s')),qt=cl.querySelector('.sf-qt'),tb=cl.querySelector('.cl-t'),qp=cl.querySelector('.cl-p'),show=cl.querySelector('.sf-show'),cur=0,c,k;
  function Q(i){var g=c.side==='get',w=c.alts[c.win];return [
    {q:'הכסף בשאלה נכנס או יוצא?',o:['מקבלים כסף','משלמים כסף'],r:g?0:1,no:'קראו שוב: מי משלם למי?',ok:g?'מקבלים כסף':'משלמים כסף'},
    {q:'מה משווים בין החלופות?',o:['את ה-pv, עם הסימן','את הערך המוחלט'],r:1,no:'הסימן מראה רק את כיוון הכסף ברישום של Excel. משווים את המספרים בלי הסימן.',ok:'משווים ערך מוחלט'},
    {q:'באיזה ערך מוחלט בוחרים?',o:['בגבוה','בנמוך'],r:g?0:1,no:c.why,ok:g?'בוחרים בגבוה':'בוחרים בנמוך'},
    {q:'ולכן, איזו חלופה?',o:c.alts.map(function(a){return a.n;}),r:c.win,no:'השוו שוב את העמודה ״ערך מוחלט״.',ok:w.n}][i];}
  function draw(msg){
    tb.innerHTML='<table><tr><th>החלופה</th><th>'+L('pv')+' בגיליון</th><th>ערך מוחלט</th></tr>'+c.alts.map(function(a,i){
      return '<tr'+(k>3&&i===c.win?' class="win"':'')+'><td>'+a.n+(k>3&&i===c.win?' ✓':'')+'</td><td>'+L(a.v)+'</td><td>'+(k>1?'<b>'+L(a.a)+'</b>':'<span class="q">?</span>')+'</td></tr>';}).join('')+'</table>';
    var h='';for(var i=0;i<Math.min(k,4);i++)h+='<div class="cl-d"><span>'+(i+1)+'</span>'+Q(i).ok+'</div>';
    h='<div class="cl-ds">'+h+'</div>';
    if(k<4){var x=Q(k);h+='<div class="cl-q">'+(k+1)+'. '+x.q+'</div><div class="sf-opts">'+x.o.map(function(t,i){return '<button class="sf-o" data-v="'+i+'">'+t+'</button>';}).join('')+'</div>'+(msg||'');}
    else{var g=c.side==='get',w=c.alts[c.win],o=c.alts[1-c.win];
      h+='<div class="sf-fb ok cl-v"><b>'+w.n+'.</b> '+(g?'מקבלים כסף, ולכן בוחרים בערך המוחלט הגבוה: ':'משלמים כסף, ולכן בוחרים בערך המוחלט הנמוך: ')+L(w.a)+' מול '+L(o.a)+'.</div><div class="sf-ln"><b>למה?</b> '+c.why+(c.note?' '+c.note:'')+'</div>';}
    qp.innerHTML=h;show.disabled=k>3;
    qp.querySelectorAll('.sf-o').forEach(function(b){b.addEventListener('click',function(){answer(+b.getAttribute('data-v'),b);});});}
  function answer(v){var x=Q(k);if(v!==x.r){draw('<div class="sf-fb bad"><b>עוד לא.</b> '+x.no+'</div>');qp.querySelectorAll('.sf-o')[v].classList.add('bad');return;}k++;draw('');}
  function load(i){cur=i;c=SC[i];k=0;SS.forEach(function(x,j){x.classList.toggle('on',j===i);});qt.innerHTML=SS[i].querySelector('.t').innerHTML;draw('');}
  cl.addEventListener('click',function(e){if(!e.target.closest('[data-go]'))e.stopPropagation();});
  SS.forEach(function(b,i){b.addEventListener('click',function(){load(i);});});
  show.addEventListener('click',function(){if(k<4)answer(Q(k).r);});
  cl.querySelector('.sf-rst').addEventListener('click',function(){load(cur);});
  load(0);
});
})();
/* A question that ends in a choice (cfg.pick) has more rows: the rows are lower, the empty row 7 is a thin gap, and the button of a partial solution
   gives way, so rows 8 and 9 stay in view beside the explanation. On every sheet, the cell of the current step is scrolled back into view after the
   sheet gives up height to its explanation. */
(function(){
 document.querySelectorAll('.xlq').forEach(function(b){var c={};try{c=JSON.parse(b.dataset.cfg);}catch(_){}if(c.pick)b.classList.add('pickq');});
 var f0=window.__fitSheets;if(!f0)return;
 window.__fitSheets=function(s){f0(s);s.querySelectorAll('.xl-wrap').forEach(function(w){var a=w.querySelector('td.act');if(!a||w.scrollHeight<=w.clientHeight+1)return;
  var wr=w.getBoundingClientRect(),k=wr.height/w.offsetHeight||1,d=(a.getBoundingClientRect().bottom-wr.top)/k-w.clientHeight;if(d>0)w.scrollTop+=d+2;});};
 var on=document.querySelector('.slide.on');if(on&&on.querySelector('.xl-wrap'))window.__fitSheets(on);
})();
