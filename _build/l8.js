/* Lesson 8 on (redesigned 2026-12-21): "where do we stop?" (.sf). One story at a time on a real time axis, left to right: a box over every period
   (amount and rate), and a round button on every time point between two periods. The student marks the stops and checks. Right stops turn green, a missing
   one shows why it is needed, an extra one why it is not; then the stages appear under the axis, with the sheet columns (rate, nper, pmt, fv). data-bare:
   the boxes start empty, so the story has to be read (the two wordings). data-one: exactly one stop. Clicks never advance the slide. */
(function(){
function fmt(v){return Math.abs(v).toLocaleString('en-US');}
function L(t){return '<bdi dir="ltr">'+t+'</bdi>';}
function plan(c){
  var N=c.f.length,f=c.f.slice(),extra=0;
  if(N>1&&f[N-1]!==f[N-2]&&f[N-2]!==0&&f[N-1]!==0){extra=f[N-1]-f[N-2];f[N-1]=f[N-2];}
  var stops={},why={};
  for(var t=1;t<N;t++){var a=f[t-1],b=f[t],r1=c.r[t-1],r2=c.r[t],w=[];
    if(a!==b){if(a===0)w.push('אחרי זמן '+t+' מתחילים התקבולים');else if(b===0)w.push('אחרי זמן '+t+' התקבולים נפסקים');else w.push('הסכום משתנה מ-'+L(fmt(a))+' ל-'+L(fmt(b)));}
    if(r1!==r2)w.push('הריבית משתנה מ-'+L(r1)+' ל-'+L(r2));
    if(w.length){stops[t]=1;why[t]=w.join(', וגם ');}}
  var cuts=[0].concat(Object.keys(stops).map(Number)).concat([N]),st=[],k=0;
  for(var i=cuts.length-1;i>0;i--){var e=cuts[i],s=cuts[i-1];
    st.push({k:k+1,col:String.fromCharCode(67+k),from:e,to:s,r:c.r[e-1],n:e-s,p:f[e-1],fv:k===0?(extra?(extra>0?'':'-')+fmt(extra):'0'):'=-'+String.fromCharCode(66+k)+'5'});k++;}
  return {N:N,stops:stops,why:why,st:st,extra:extra};
}
document.querySelectorAll('.sf').forEach(function(sf){
  var SC=JSON.parse(sf.dataset.sc),bare=sf.dataset.bare==='1',one=sf.dataset.one==='1',
      SS=[].slice.call(sf.querySelectorAll('.sf-s')),ax=sf.querySelector('.sf-ax'),br=sf.querySelector('.sf-br'),fb=sf.querySelector('.sf-fb'),
      tab=sf.querySelector('.sf-tab'),how=sf.querySelector('.sf-how'),qt=sf.querySelector('.sf-qt'),fill=sf.querySelector('.sf-fill'),cur=0,mine={},mode='',open=false;
  var PAD=2.5;
  function X(t,N){return PAD+t*(100-2*PAD)/N;}
  function say(t,k){fb.innerHTML=t||'';fb.className='sf-fb'+(k?' '+k:'');}
  function clear(){tab.innerHTML='';br.innerHTML='';say('');how.style.display='';sf.classList.remove('done');}
  function draw(){
    var c=SC[cur],P=plan(c),N=P.N,h='<div class="sf-line" style="left:'+PAD+'%;right:'+(PAD-1)+'%"></div>',w=(100-2*PAD)/N,shown=!bare||open;
    for(var i=1;i<=N;i++){
      var v=c.f[i-1],last=i===N&&P.extra;
      h+='<div class="sf-p'+(!shown?' hid':v?'':' none')+(shown&&last?' last':'')+'" style="left:'+X(i-1,N)+'%;width:'+w+'%"><div><span>'+c.u+' '+i+'</span>'
        +(shown?'<b>'+(v?fmt(v):'אין תקבול')+'</b><span>ריבית '+L(c.r[i-1])+'</span>':'<b>?</b>')+'</div></div>';
    }
    for(var t=0;t<=N;t++){
      var x='left:'+X(t,N)+'%';
      if(t===0||t===N){h+='<div class="sf-end" style="'+x+'"><i>'+t+'</i><span>'+(t?'':'היום')+'</span></div>';continue;}
      var cls='sf-g'+(mine[t]?' on':''),tag=mine[t]?'עצירה':'';
      if(mode){if(P.stops[t]&&mine[t]){cls+=' ok';tag='נכון';}else if(P.stops[t]){cls+=' miss';tag='חסר';}else if(mine[t]){cls+=' bad';tag='מיותר';}}
      h+='<button class="'+cls+'" style="'+x+'" data-tm="'+t+'" aria-label="עצירה בזמן '+t+'"><i>'+t+'</i><span>'+tag+'</span></button>';
    }
    ax.innerHTML=h;
    ax.querySelectorAll('.sf-g').forEach(function(b){b.addEventListener('click',function(){
      var t=+b.dataset.tm,v=!mine[t];if(one)mine={};mine[t]=v;mode='';clear();draw();});});
    return P;
  }
  function stages(P){
    br.innerHTML=P.st.map(function(s){return '<div class="sf-st s'+s.k+'" style="left:calc('+X(s.to,P.N)+'% + 3px);width:calc('+(X(s.from,P.N)-X(s.to,P.N))+'% - 6px)"><span>שלב '+s.k+'</span></div>';}).join('');
    function row(name,f){return '<tr><th>'+name+'</th>'+P.st.map(function(s){return '<td>'+f(s)+'</td>';}).join('')+'</tr>';}
    tab.innerHTML='<table><tr><th>בגיליון</th>'+P.st.map(function(s){return '<th class="h">שלב '+s.k+' · עמודה '+L(s.col)+'</th>';}).join('')+'</tr>'
      +row('rate',function(s){return L(s.r);})+row('nper',function(s){return s.n;})+row('pmt',function(s){return s.p?L(fmt(s.p)):'0';})+row('fv',function(s){return L(s.fv);})+'</table>';
    how.style.display='none';sf.classList.add('done');
  }
  function good(P){
    var m=Object.keys(P.stops).length?(one?'<b>נכון: שלב 1 נוחת בזמן '+Object.keys(P.stops)[0]+'.</b> ':'<b>כל הנקודות נכונות.</b> '):'<b>נכון: אין כאן נקודות עצירה.</b> ';
    m+=P.st.length===1?'שלב אחד, עמודה אחת.':'שלב 1 הוא הקטע האחרון על הציר, וממנו הולכים אחורה עד היום.';
    if(P.extra)m+=' התקבול האחרון שונה: לא עוצרים, ההפרש נכנס ל-'+L('fv')+' של שלב 1.';
    say(m,'ok');stages(P);
  }
  /* extra stops share one line, so that a slide full of marks still fits; a different last receipt gets its own reason */
  function extras(P,bad){
    var last=bad.filter(function(t){return t===P.N-1&&P.extra;}),rest=bad.filter(function(t){return last.indexOf(t)<0;});
    function box(h,w){return '<div class="sf-extra"><b>'+h+'</b> '+w+'</div>';}
    return (rest.length?box(rest.length===1?'עצירה מיותרת בזמן '+rest[0]+':':'עצירות מיותרות בזמנים '+rest.join(', ')+':','לא משתנה כלום: אותו סכום ואותה ריבית משני הצדדים.'):'')
      +(last.length?box('עצירה מיותרת בזמן '+last[0]+':','רק התקבול האחרון שונה. לא עוצרים: ההפרש נכנס ל-'+L('fv')+'.'):'');
  }
  function load(i){cur=i;mine={};mode='';open=false;SS.forEach(function(x,j){x.classList.toggle('on',j===i);});qt.innerHTML=SS[i].querySelector('.t').innerHTML;clear();draw();}
  sf.addEventListener('click',function(e){if(!e.target.closest('[data-go]'))e.stopPropagation();});
  SS.forEach(function(b,i){b.addEventListener('click',function(){load(i);});});
  if(fill)fill.addEventListener('click',function(){open=true;draw();});
  sf.querySelector('.sf-chk').addEventListener('click',function(){
    mode='chk';open=true;var P=draw(),miss=[],bad=[];
    for(var t=1;t<P.N;t++){if(!P.stops[t]&&mine[t])bad.push(t);else if(P.stops[t]&&!mine[t])miss.push(t);}
    if(!miss.length&&!bad.length){good(P);return;}
    br.innerHTML='';tab.innerHTML='';how.style.display='none';sf.classList.add('done');
    var m=miss.map(function(t){return '<div class="sf-miss"><b>חסרה עצירה בזמן '+t+':</b> '+P.why[t]+'.</div>';}).join('')
      +extras(P,bad);
    say(m,'bad');});
  sf.querySelector('.sf-show').addEventListener('click',function(){
    var P=plan(SC[cur]);mine={};for(var t in P.stops)mine[t]=true;mode='chk';open=true;draw();
    var w=Object.keys(P.stops).map(function(t){return 'זמן '+t+': '+P.why[t]+'.';}).join(' ');
    say(w?'<b>'+(one?'נקודת העצירה.':'נקודות העצירה.')+'</b> '+w:'<b>אין נקודות עצירה:</b> לא משתנה כלום לאורך הדרך.','ok');stages(P);});
  sf.querySelector('.sf-rst').addEventListener('click',function(){load(cur);});
  load(0);
});
})();
/* Lesson 8 on (2026-12-21): in the staged timelines (.sp7) the stage lines ran through the tick labels; the labels are drawn last, with a halo. */
document.querySelectorAll('.sp7 svg.tl').forEach(function(svg){
  var ax=svg.querySelector('line[stroke-width="2.4"]');if(!ax)return;
  var y=+ax.getAttribute('y1')+(+(svg.querySelector('text[y]')||ax).getAttribute('font-size')||15)+3;
  [].slice.call(svg.querySelectorAll(':scope > text')).forEach(function(t){var d=+t.getAttribute('y')-ax.getAttribute('y1');if(d>12&&d<24){t.classList.add('tk');svg.appendChild(t);}});
});
