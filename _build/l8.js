/* Lesson 8 on (2026-12-21): "where do we stop?" (.sf). A full question, one step at a time, stage by stage from the end back to today.
   The axis: every sum stands on its point in time, every rate sits in the arc between two points. For each stage the student marks the first
   receipt of the segment, defines pmt, nper, rate and fv, and marks where PV lands. The rule the drawing must keep: PV lands ONE PERIOD BEFORE THE
   FIRST RECEIPT, so the arrow of a series runs from its first receipt one period back (never from its end). Only a single sum, the fv that waits at
   the end of the segment, travels nper periods back. Clicks never advance the slide. */
(function(){
function num(v){return Math.abs(v).toLocaleString('en-US');}
function sgn(v){return (v<0?'-':'')+num(v);}
function mon(v){return v.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});}
function L(t){return '<bdi dir="ltr">'+t+'</bdi>';}
function per(n){return n===1?'תקופה אחת':n+' תקופות';}
var COL=['#5b3be0','#0f7a6e','#c4421f'],BG=['#ece7ff','#dcf3ef','#fde5de'],T0=80,TW=1030;
function plan(c){
  var N=c.f.length,f=c.f.slice(),extra=0;
  if(N>1&&f[N-1]!==f[N-2]&&f[N-2]!==0&&f[N-1]!==0){extra=f[N-1]-f[N-2];f[N-1]=f[N-2];}
  var cuts=[0];for(var t=1;t<N;t++)if(f[t-1]!==f[t]||c.r[t-1]!==c.r[t])cuts.push(t);cuts.push(N);
  var st=[],k=0,v=extra;
  for(var i=cuts.length-1;i>0;i--){var e=cuts[i],s=cuts[i-1],r=parseFloat(c.r[e-1])/100,n=e-s,d=Math.pow(1+r,-n),wait=v;
    v=f[e-1]*(1-d)/r+v*d;
    st.push({k:k+1,col:String.fromCharCode(67+k),from:e,to:s,n:n,p:f[e-1],r:c.r[e-1],wait:wait,pv:v,
      fv:k===0?(extra?sgn(extra):'0'):'=-'+String.fromCharCode(66+k)+'5'});k++;}
  return {N:N,f:f,st:st,extra:extra};
}
function uniq(list){var o=[];list.forEach(function(x){if(o.indexOf(String(x))<0)o.push(String(x));});return o;}
function pick(right,wrong,turn){var o=uniq([right].concat(wrong)).slice(0,3),k=turn%o.length;return o.slice(k).concat(o.slice(0,k));}

document.querySelectorAll('.sf:not(.cl)').forEach(function(sf){
  var SC=JSON.parse(sf.dataset.sc),bare=sf.dataset.bare==='1',SS=[].slice.call(sf.querySelectorAll('.sf-s')),qt=sf.querySelector('.sf-qt'),
      ax=sf.querySelector('.sf-ax'),qp=sf.querySelector('.sf-qp'),tb=sf.querySelector('.sf-tab'),show=sf.querySelector('.sf-show'),
      cur=0,P,c,si,qi,got,bad,wait,fin,shown;
  function keys(){return P.st[si].p?['first','pmt','nper','rate','fv','land']:['pmt','nper','rate','fv','land'];}
  function question(){
    var s=P.st[si],key=keys()[qi],turn=cur+si+qi,e=s.from,f1=s.to+1,p=num(s.p);
    if(key==='first')return {mark:f1,
      h:si===0?(P.st.length===1||bare?'באיזה זמן מתקבל התקבול הראשון בסדרה? סמנו אותו על הציר.':'מתחילים מהסוף, מזמן '+e+', והולכים אחורה כל עוד הסכום והריבית לא משתנים.'+(P.extra?' התקבול האחרון שונה, אבל הוא חלק מאותה סדרה: בהפרש נטפל ב-'+L('fv')+'.':'')+' באיזה זמן התקבול הראשון בקטע הזה? סמנו על הציר.')
        :'ממשיכים אחורה מזמן '+e+', כל עוד הסכום והריבית לא משתנים. באיזה זמן התקבול הראשון בקטע הזה? סמנו על הציר.',
      why:'הקטע: '+(f1===e?'תקבול אחד, בזמן '+e:'התקבולים מזמן '+f1+' עד זמן '+e)+'.'};
    if(key==='pmt')return {name:'pmt',right:p,
      h:s.p?'כמה מתקבל בכל '+c.u+' בקטע המסומן? זה ה-'+L('pmt')+'.':'ממשיכים אחורה מזמן '+e+', עד התקבול הקודם או עד היום. איזה תקבול יש בכל '+c.u+' בקטע הזה? זה ה-'+L('pmt')+'.',
      opts:pick(p,(si===0&&P.extra?[num(c.f[P.N-1])]:[]).concat(P.f.map(num),['0',num(s.p*2),num(s.p*s.n)]),turn),
      why:s.p?'אותו סכום חוזר בכל '+c.u+'.':'אין תקבולים בקטע הזה.',
      no:si===0&&P.extra?L('pmt')+' הוא הסכום שחוזר בכל '+c.u+'. את ההפרש של התקבול האחרון נוסיף ב-'+L('fv')+'.':'קראו את הסכום שכתוב מתחת לנקודות הזמן של הקטע.'};
    if(key==='nper')return {name:'nper',right:String(s.n),
      h:s.p?'כמה תקבולים יש בקטע, מזמן '+f1+' עד זמן '+e+'? זה ה-'+L('nper')+'.':'כמה תקופות רצופות בלי תקבול יש עד זמן '+e+'? זה ה-'+L('nper')+'.',
      opts:pick(s.n,[s.n+1,s.n>1?s.n-1:s.n+2],turn),why:s.p?'סופרים את התקבולים, כולל הראשון והאחרון.':'במילים אחרות: '+(s.n===1?'מביאים':'')+(s.n===1?' את התוצאה של שלב '+si+' עוד תקופה אחת אחורה.':per(s.n)+' נוספות אחורה מביאים את התוצאה של שלב '+si+'.'),
      no:s.p?'ספרו את הסכומים על הציר, כולל זה שבזמן '+f1+' וזה שבזמן '+e+'.':'ספרו את הקשתות מזמן '+e+' אחורה, עד התקבול הקודם או עד היום.'};
    if(key==='rate'){var o=c.r.filter(function(x){return x!==s.r;}),v=parseFloat(s.r);return {name:'rate',right:s.r,
      h:'מה הריבית ל'+c.u+' בקטע הזה? היא כתובה בקשתות המודגשות. זה ה-'+L('rate')+'.',opts:pick(s.r,o.concat([v/2+'%',v*2+'%']),turn),
      why:'אותה ריבית בכל הקשתות של הקטע.',no:'הסתכלו רק על הקשתות המודגשות.'};}
    if(key==='fv'){
      if(si===0)return {name:'fv',right:s.fv,h:'כמה מתקבל בזמן '+e+' מעבר ל-'+L('pmt')+'? זה ה-'+L('fv')+'.',
        opts:pick(s.fv,[num(c.f[P.N-1]),'0',num(s.p*s.n)],turn),
        why:P.extra?L(num(c.f[P.N-1]))+' פחות '+L(p)+' שכבר ב-'+L('pmt')+'.':'התקבול האחרון זהה לאחרים, ואין סכום נוסף.',
        no:P.extra?'חלק מהתקבול האחרון כבר נספר ב-'+L('pmt')+'. ב-'+L('fv')+' נכנס רק ההפרש.':'התקבול בזמן '+e+' כבר נספר ב-'+L('pmt')+'.'};
      var b=String.fromCharCode(66+si)+'5';
      return {name:'fv',right:'=-'+b,h:'בזמן '+e+' מחכה השווי משלב '+si+': '+L(mon(s.wait))+' ש״ח. מה כותבים ב-'+L('fv')+'?',opts:pick('=-'+b,['='+b,'0'],turn),
        why:'מפנים לתא ה-'+L('pv')+' של שלב '+si+', והמינוס הופך אותו לחיובי.',no:'הסכום הזה נמצא בתא '+L(b)+', והפונקציה הציגה אותו שם במינוס. צריך להפוך את הסימן.'};}
    var more=s.to===0?' הגענו להיום.':' השלב הבא ממשיך מכאן.';
    return {mark:s.to,h:s.p?L('PV')+' מביאה את כל הקטע לנקודת זמן אחת. לאיזו? סמנו אותה על הציר.':'מביאים את '+L(mon(s.wait))+' ש״ח מזמן '+e+' אחורה, '+per(s.n)+'. לאיזה זמן מגיעים? סמנו על הציר.',
      why:(s.p?'התקבול הראשון בזמן '+f1+', ו-'+L('PV')+' נוחתת תקופה אחת לפניו: בזמן '+s.to+'.'+(s.wait?' גם הסכום שב-'+L('fv')+' מגיע לאותה נקודה, '+per(s.n)+' אחורה.':'')
        :'סכום יחיד חוזר '+per(s.n)+' אחורה, מזמן '+e+' לזמן '+s.to+'.')+more};
  }
  function wrongMark(t){
    var s=P.st[si],f1=s.to+1;
    if(keys()[qi]==='first'){
      if(bare&&c.hint)return c.hint;
      if(t===0)return 'זמן 0 הוא היום. התקבולים מגיעים בתום תקופה.';
      if(t>s.from)return 'הקטע הזה כבר טופל. ממשיכים מזמן '+s.from+' אחורה.';
      if(P.extra&&t===P.N)return 'גם התקבול האחרון כולל את הסכום הקבוע, ורק ההפרש נכנס ל-'+L('fv')+'. אפשר ללכת עוד אחורה.';
      if(t>=f1)return 'גם בזמן '+(t-1)+' מתקבל אותו סכום, באותה ריבית. אפשר ללכת עוד אחורה.';
      if(!P.f[t-1])return 'בזמן '+t+' אין תקבול.';
      if(P.f[s.to-1]!==s.p)return 'בדרך לשם הסכום משתנה, ולכן זה כבר קטע אחר.';
      return 'בדרך לשם הריבית משתנה, ולכן זה כבר קטע אחר.';}
    if(!s.p)return 'ספרו '+per(s.n)+' אחורה, מזמן '+s.from+'.';
    if(t===f1)return 'בזמן '+f1+' מתקבל התקבול הראשון. '+L('PV')+' נוחתת תקופה אחת לפניו.';
    if(t===s.from)return 'זה התקבול האחרון. מה שקובע הוא התקבול הראשון, בזמן '+f1+': '+L('PV')+' נוחתת תקופה אחת לפניו.';
    return 'מצאו את התקבול הראשון בקטע, בזמן '+f1+'. '+L('PV')+' נוחתת תקופה אחת לפניו.';
  }
  function X(t){return T0+t*TW/P.N;}
  function tx(x,y,t,cls,fill){return '<text x="'+x+'" y="'+y+'"'+(cls?' class="'+cls+'"':'')+(fill?' style="fill:'+fill+'"':'')+'>'+t+'</text>';}
  function chip(x,y,w,t,cls,col){return '<g class="'+cls+'"><rect x="'+(x-w/2)+'" y="'+y+'" width="'+w+'" height="28" rx="8"'+(col?' style="fill:'+col+';stroke:'+col+'"':'')+'/>'+tx(x,y+20,t)+'</g>';}
  function arrow(x1,y1,x2,y2,cy,col){  // a curve that ends pointing up or down into x2,y2
    return '<path class="arc" pathLength="1" d="M'+x1+' '+y1+' C '+(x1-14)+' '+cy+', '+(x2+14)+' '+cy+', '+x2+' '+(y2+10)+'" style="stroke:'+col+'"/>'
      +'<path d="M'+x2+' '+y2+' l -8 13 l 16 0 z" style="fill:'+col+'"/>';}
  function draw(){
    var w=TW/P.N,h='<svg viewBox="0 0 1180 238">',AY=62,cw=Math.min(w-10,92);
    for(var t=1;t<=P.N;t++){   // the rate of each period, in the arc between its two points
      var own=-1;P.st.forEach(function(s,i){if(t>s.to&&t<=s.from)own=i;});
      var lit=own>-1&&got[own]&&got[own].nper,a=X(t-1)+15,b=X(t)-15;
      h+='<path class="ra" d="M'+a+' '+(AY-12)+' Q '+((a+b)/2)+' '+(-14)+' '+b+' '+(AY-12)+'"'+(lit?' style="stroke:'+COL[own]+';stroke-width:4"':'')+'/>'+tx((a+b)/2,AY-15,c.r[t-1],'rt',lit?COL[own]:'');}
    h+='<line class="ln" x1="'+X(0)+'" y1="'+AY+'" x2="'+(X(P.N)+34)+'" y2="'+AY+'"/>';
    var ask=!fin&&!wait&&question().mark!==undefined;
    for(t=0;t<=P.N;t++){var hit=P.st.some(function(s,i){return got[i]&&got[i].land&&s.to===t;});
      h+='<g class="pt'+(ask?' ask':'')+(hit?' hit':'')+(bad===t?' bad':'')+'" data-t="'+t+'">'+(ask?'<rect x="'+(X(t)-w/2+2)+'" y="'+(AY-24)+'" width="'+(w-4)+'" height="78" fill="transparent"/>':'')
        +'<circle cx="'+X(t)+'" cy="'+AY+'" r="16"/>'+tx(X(t),AY+6,t)+'</g>';}
    h+=tx(X(0),AY+43,'היום','today');
    for(t=1;t<=P.N;t++){var o=-1;P.st.forEach(function(s,i){if(t>s.to&&t<=s.from)o=i;});var on=o>-1&&got[o]&&(got[o].first||got[o].pmt),v=c.f[t-1];
      h+=chip(X(t),AY+24,cw,shown?(v?num(v):'אין'):'?','am'+(shown&&v?'':' none')+(on&&v?' on':''),on&&v?BG[o]:'');}
    P.st.forEach(function(s,i){var g=got[i]||{},col=COL[i],xs=X(s.to),x1=X(s.to+1),xe=X(s.from),RY=158;
      if(s.p&&g.first)h+='<path class="br" d="M'+(x1-cw/2)+' '+(AY+57)+' v 7 H '+(xe+cw/2)+' v -7" style="stroke:'+col+'"/>';
      if(i===0&&P.extra&&g.fv)h+=chip(xe,RY,104,num(P.extra),'wt','#5b3be0')+tx(xe,RY+48,'ההפרש','lb',col)
        +'<text x="1176" y="'+(RY-11)+'" class="sp">'+num(c.f[P.N-1])+' = <tspan class="a">pmt '+num(s.p)+'</tspan> + <tspan class="b">fv '+num(P.extra)+'</tspan></text>';
      if(g.land){
        if(s.p){var ay=RY+14,tip=xs+60;   // from the FIRST receipt, one period back
          h+='<path class="arc one" pathLength="1" d="M'+x1+' '+(AY+66)+' C '+x1+' '+(ay+2)+', '+(x1-4)+' '+ay+', '+(tip+11)+' '+ay+'" style="stroke:'+col+'"/><path d="M'+tip+' '+ay+' l 14 -9 l 0 18 z" style="fill:'+col+'"/>';
          if((s.n-1)*w>(s.wait?350:270))h+=tx(x1+14,ay+5,'תקופה אחת לפני התקבול הראשון','lb lft',col);}
        if(s.wait)h+=arrow(xe-(s.wait&&i===0?30:20),RY+30,xs,RY+30,RY+62,col)+tx((xe+xs)/2,RY+74,'סכום יחיד: '+per(s.n)+' אחורה','lb',col);
        h+=chip(xs,RY,112,mon(s.pv),'wt'+(s.to===0?' fin':''),col);}
    });
    ax.innerHTML=h+'</svg>';
    ax.querySelectorAll('.pt.ask').forEach(function(g){g.addEventListener('click',function(){answer(+g.getAttribute('data-t'));});});
  }
  function table(){
    var k=fin||wait?'':question().name,h='<table><tr><th class="rn">1</th><th class="h">בגיליון</th>'+P.st.map(function(s){return '<th class="h">'+(P.st.length>1?'שלב '+s.k+'<br>':'')+'עמודה '+s.col+'</th>';}).join('')+'</tr>';
    ['rate','nper','pmt','pv','fv'].forEach(function(r,j){
      h+='<tr><th class="rn">'+(j+2)+'</th><th>'+r+'</th>'+P.st.map(function(s,i){var g=got[i]||{},ok=r==='pv'?g.land:g[r],v={rate:s.r,nper:s.n,pmt:num(s.p),pv:'-'+mon(s.pv),fv:s.fv}[r];
        return '<td data-c="'+r+i+'"'+(i===si&&k===r?' class="now"':'')+'>'+(ok?L(v):'<span class="q">?</span>')+'</td>';}).join('')+'</tr>';});
    tb.innerHTML=h+'</table>';
    // the result of a stage goes down into the fv of the next one, with its sign flipped
    var T=tb.querySelector('table'),a='';
    P.st.forEach(function(s,i){if(!i||!(got[i]||{}).fv)return;
      var p=tb.querySelector('[data-c="pv'+(i-1)+'"]'),q=tb.querySelector('[data-c="fv'+i+'"]'),x=T.offsetLeft+p.offsetLeft,y1=T.offsetTop+p.offsetTop+p.offsetHeight/2,y2=T.offsetTop+q.offsetTop+q.offsetHeight/2,m=(y1+y2)/2,col=COL[i-1];
      a+='<path d="M'+(p.offsetWidth>125?(x+20)+' '+y1+' Q '+(x+2)+' '+y1+' '+x+' '+m:(x+13)+' '+(y1+9)+' L '+x+' '+m+' Q '+(x-2)+' '+y2)+(p.offsetWidth>125?' T ':' ')+(x-16)+' '+y2+'" style="stroke:'+col+'"/><path d="M'+(x-25)+' '+y2+' l 11 -6 l 0 12 z" style="fill:'+col+';stroke:none"/>'
        +'<circle cx="'+x+'" cy="'+m+'" r="9" style="fill:'+col+'"/><path d="M'+(x-4.5)+' '+m+' h 9" style="stroke:#fff;stroke-width:2.6"/>';});
    if(a)tb.insertAdjacentHTML('beforeend','<svg class="flip" aria-hidden="true">'+a+'</svg>');
  }
  function panel(msg){
    var s=P.st[si],hd=P.st.length>1?'שלב '+s.k+' מתוך '+P.st.length+' · ':'',h;
    show.disabled=!!(fin||wait);
    if(fin)h='<div class="sf-hd">התשובה</div><div class="sf-q">שווי התקבולים היום: <b class="res">'+L(mon(s.pv))+'</b> ש״ח</div>'+msg+(c.learn?'<div class="sf-ln"><b>מה לומדים:</b> '+c.learn+'</div>':'');
    else if(wait)h='<div class="sf-hd">'+hd+'סיימנו את השלב</div><div class="sf-q">השווי בזמן '+s.to+': <b class="res">'+L(mon(s.pv))+'</b> ש״ח</div>'+msg+'<div><button class="sf-next">לשלב '+(si+2)+'</button></div>';
    else{var Q=question();h='<div class="sf-hd">'+hd+'צעד '+(qi+1)+' מתוך '+keys().length+'</div>'+(msg&&bad===null?msg:'')+'<div class="sf-q">'+Q.h+'</div>'
        +(Q.opts?'<div class="sf-opts">'+Q.opts.map(function(o){return '<button class="sf-o'+(bad===o?' bad':'')+'" data-v="'+o+'">'+L(o)+'</button>';}).join('')+'</div>':'')+(msg&&bad!==null?msg:'');}
    qp.innerHTML=h;
    qp.querySelectorAll('.sf-o').forEach(function(b){b.addEventListener('click',function(){answer(b.getAttribute('data-v'));});});
    var nx=qp.querySelector('.sf-next');if(nx)nx.addEventListener('click',function(){si++;qi=0;wait=false;render('');});
  }
  function render(msg){draw();table();panel(msg||'');}
  function answer(v){
    var Q=question(),key=keys()[qi],mark=Q.mark!==undefined;
    if(v!==(mark?Q.mark:Q.right)){bad=v;render('<div class="sf-fb bad"><b>עוד לא.</b> '+(mark?wrongMark(v):Q.no)+'</div>');return;}
    bad=null;(got[si]=got[si]||{})[key]=1;shown=true;
    if(key==='land'){if(si+1<P.st.length)wait=true;else fin=true;}else qi++;
    render('<div class="sf-fb ok"><b>נכון'+(mark?'':', '+L(Q.name+': '+Q.right))+'.</b> '+Q.why+'</div>');
  }
  function load(i){cur=i;c=SC[i];P=plan(c);si=qi=0;got={};bad=null;wait=fin=false;shown=!bare;
    SS.forEach(function(x,j){x.classList.toggle('on',j===i);});qt.innerHTML=SS[i].querySelector('.t').innerHTML;render('');}
  sf.addEventListener('click',function(e){if(!e.target.closest('[data-go]'))e.stopPropagation();});
  SS.forEach(function(b,i){b.addEventListener('click',function(){load(i);});});
  show.addEventListener('click',function(){var Q=question();answer(Q.mark!==undefined?Q.mark:Q.right);});
  sf.querySelector('.sf-rst').addEventListener('click',function(){load(cur);});
  load(0);
});
})();
