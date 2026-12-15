/* Lesson 8 on (2026-12-15): "where do we stop?" (.sf). A student picks a story, clicks the points on the axis where something changes
   (a series starts or stops, the amount changes, the rate changes), and checks. Right stops turn green; a missing stop shows why it is
   needed, an extra one why it is not. A different last sum is never a stop: the difference goes to the fv of stage 1. "Show me" marks
   every stop and draws the stages, from the end to today, with rate, nper, pmt and fv for each column. Clicks never advance the slide. */
(function(){
function fmt(v){return Math.abs(v).toLocaleString('en-US');}
function L(t){return '<bdi dir="ltr">'+t+'</bdi>';}
document.querySelectorAll('.sf').forEach(function(sf){
  var SC=JSON.parse(sf.dataset.sc),SS=[].slice.call(sf.querySelectorAll('.sf-s')),ax=sf.querySelector('.sf-ax'),fb=sf.querySelector('.sf-fb'),
      tab=sf.querySelector('.sf-tab'),qt=sf.querySelector('.sf-qt'),intro=sf.querySelector('.sf-intro'),cur=null,mine={};
  function plan(c){  // the stops and the stages of a story
    var N=c.f.length,fb2=c.f.slice(),extra=0;
    if(N>1&&fb2[N-1]!==fb2[N-2]&&fb2[N-2]!==0&&fb2[N-1]!==0){extra=fb2[N-1]-fb2[N-2];fb2[N-1]=fb2[N-2];}
    var stops={},why={};
    for(var t=1;t<N;t++){var a=fb2[t-1],b=fb2[t],r1=c.r[t-1],r2=c.r[t],w=[];
      if(a!==b){if(a===0)w.push('בתום '+c.u+' '+(t+1)+' מתחילה סדרה: היא נוחתת תקופה אחת לפני התשלום הראשון');else if(b===0)w.push('בזמן '+t+' הסדרה נעצרת: מתחיל קטע בלי תשלומים, שלב עם pmt של 0');else w.push('הסכום משתנה מ-'+L(fmt(a))+' ל-'+L(fmt(b)));}
      if(r1!==r2)w.push('הריבית משתנה מ-'+L(r1)+' ל-'+L(r2));
      if(w.length){stops[t]=1;why[t]=w.join(', וגם ');}}
    var cuts=[0].concat(Object.keys(stops).map(Number)).concat([N]),st=[],k=0;
    for(var i=cuts.length-1;i>0;i--){var e=cuts[i],s=cuts[i-1],col=String.fromCharCode(67+k);
      st.push({k:k+1,col:col,from:e,to:s,r:c.r[e-1],n:e-s,p:fb2[e-1],fv:k===0?(extra?(extra>0?'':'-')+fmt(extra):'0'):'=-'+String.fromCharCode(66+k)+'5'});k++;}
    return {N:N,stops:stops,why:why,st:st,extra:extra};
  }
  function say(t,k){fb.innerHTML=t||'';fb.className='sf-fb'+(k?' '+k:'');}
  function draw(show){
    var c=SC[cur],P=plan(c),N=P.N,x=function(t){return 4+92*t/N;},h='';
    var runs=[],i=0;while(i<N){var j=i;while(j+1<N&&c.r[j+1]===c.r[i])j++;runs.push([i,j+1,c.r[i]]);i=j+1;}
    runs.forEach(function(r){h+='<div class="sf-rt" style="left:'+x(r[0])+'%;width:'+(x(r[1])-x(r[0]))+'%"><span>'+r[2]+'</span></div>';});
    c.f.forEach(function(v,t){if(v)h+='<div class="sf-am'+(t===N-1&&P.extra?' last':'')+'" style="left:'+x(t+1)+'%">'+fmt(v)+'</div>';});
    h+='<div class="sf-line"></div>';
    for(var t=0;t<=N;t++){var cls='sf-t'+(t===0||t===N?' end':'')+(mine[t]?' on':'');
      if(show!=null&&t>0&&t<N){if(P.stops[t]&&mine[t])cls+=' ok';else if(P.stops[t])cls+=' miss';else if(mine[t])cls+=' bad';}
      h+='<button class="'+cls+'" data-t="'+t+'" style="left:'+x(t)+'%">'+t+'</button>';}
    if(show==='all')P.st.forEach(function(s,q){h+='<div class="sf-stg s'+(q%3)+'" style="left:'+x(s.to)+'%;width:'+(x(s.from)-x(s.to))+'%"><span>שלב '+s.k+'</span></div>';});
    ax.innerHTML=h;
    ax.querySelectorAll('.sf-t').forEach(function(b){b.addEventListener('click',function(){var t=+b.dataset.t;if(t===0||t===N)return;mine[t]=!mine[t];tab.innerHTML='';say('');draw();});});
    return P;
  }
  function table(P,c){
    var h='<table><tr><th>עמודה</th><th>שלב</th><th>מזמן</th><th>rate</th><th>nper</th><th>pmt</th><th>fv</th></tr>';
    P.st.forEach(function(s){h+='<tr><td>'+s.col+'</td><td>שלב '+s.k+'</td><td>'+s.from+' ל-'+s.to+'</td><td>'+s.r+'</td><td>'+s.n+'</td><td>'+(s.p?fmt(s.p):'0')+'</td><td dir="ltr">'+s.fv+'</td></tr>';});
    tab.innerHTML=h+'</table>'+(P.extra?'<p>הסכום האחרון שונה: לא עוצרים. ההפרש נכנס ל-fv של שלב 1.</p>':'');
  }
  sf.addEventListener('click',function(e){if(!e.target.closest('[data-go]'))e.stopPropagation();});
  SS.forEach(function(b,i){b.addEventListener('click',function(){SS.forEach(function(x){x.classList.toggle('on',x===b);});cur=i;mine={};tab.innerHTML='';
    intro.classList.add('gone');qt.innerHTML='<b>השאלה:</b> '+b.querySelector('.t').innerHTML;draw();say('לחצו על כל נקודה על הציר שבה משהו משתנה, ואז ״בדיקה״. זמן 0 והסוף אינם נקודות עצירה.');});});
  sf.querySelector('.sf-chk').addEventListener('click',function(){if(cur==null){say('קודם בוחרים שאלה מימין.','bad');return;}
    var P=draw('chk'),c=SC[cur],miss=[],bad=[],ok=0;
    for(var t=1;t<P.N;t++){if(P.stops[t]&&mine[t])ok++;else if(P.stops[t])miss.push(t);else if(mine[t])bad.push(t);}
    if(!miss.length&&!bad.length){say(ok?'<b>כל נקודות העצירה נכונות.</b> הנה השלבים, מהסוף להיום.':'<b>נכון: אין כאן נקודות עצירה.</b> שלב אחד, עמודה אחת.','ok');table(P,c);draw('all');return;}
    var m='';if(miss.length)m+='<b>חסרה נקודה:</b> '+miss.map(function(t){return 'בזמן '+t+': '+P.why[t]+'.';}).join(' ')+' ';
    if(bad.length)m+='<b>מיותרת:</b> '+bad.map(function(t){var c2=SC[cur].f;return 'בזמן '+t+(t===P.N-1&&P.extra?' הסכום האחרון שונה, אבל לא עוצרים: ההפרש נכנס ל-fv.':(P.stops[t-1]&&c2[t-1]!==c2[t-2]&&c2[t-1]!==0)?' מגיע התשלום הראשון של הסדרה החדשה. היא נוחתת תקופה אחת לפניו: עוצרים בזמן '+(t-1)+'.':' לא משתנה כלום: אותו סכום ואותה ריבית משני הצדדים.');}).join(' ');
    say(m,'bad');});
  sf.querySelector('.sf-show').addEventListener('click',function(){if(cur==null){say('קודם בוחרים שאלה מימין.','bad');return;}
    var P=plan(SC[cur]);mine={};for(var t in P.stops)mine[t]=true;draw('all');table(P,SC[cur]);
    say(Object.keys(P.stops).length?'<b>נקודות העצירה:</b> '+Object.keys(P.stops).map(function(t){return 'זמן '+t+' ('+P.why[t]+')';}).join('; ')+'.':'<b>אין נקודות עצירה:</b> שלב אחד.','ok');});
  sf.querySelector('.sf-rst').addEventListener('click',function(){cur=null;mine={};SS.forEach(function(x){x.classList.remove('on');});ax.innerHTML='';tab.innerHTML='';qt.innerHTML='';say('');intro.classList.remove('gone');});
});
})();
