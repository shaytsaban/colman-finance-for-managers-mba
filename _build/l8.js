/* Lesson 8 on (guided version, 2026-12-21): "where do we stop?" (.sf). One story, one question at a time, stage by stage from the end back to today.
   For each stage the student defines pmt, nper, rate and fv (three choices each), then marks on the time axis where the stage lands; an arrow jumps
   back to that time and says why. The period boxes and the sheet columns fill as the answers come in. Clicks never advance the slide. */
(function(){
function num(v){return Math.abs(v).toLocaleString('en-US');}
function sgn(v){return (v<0?'-':'')+num(v);}
function L(t){return '<bdi dir="ltr">'+t+'</bdi>';}
function esc(t){return String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;');}
var COL=['#6d4df2','#0f7a6e','#c4421f'];
function plan(c){
  var N=c.f.length,f=c.f.slice(),extra=0;
  if(N>1&&f[N-1]!==f[N-2]&&f[N-2]!==0&&f[N-1]!==0){extra=f[N-1]-f[N-2];f[N-1]=f[N-2];}
  var cuts=[0];for(var t=1;t<N;t++)if(f[t-1]!==f[t]||c.r[t-1]!==c.r[t])cuts.push(t);cuts.push(N);
  var st=[],k=0;
  for(var i=cuts.length-1;i>0;i--){var e=cuts[i],s=cuts[i-1];st.push({k:k+1,col:String.fromCharCode(67+k),from:e,to:s,n:e-s,p:f[e-1],r:c.r[e-1],
    fv:k===0?(extra?sgn(extra):'0'):'=-'+String.fromCharCode(66+k)+'5'});k++;}
  var v=extra;st.forEach(function(s){var r=parseFloat(s.r)/100,d=Math.pow(1+r,-s.n);v=s.p*(1-d)/r+v*d;});
  return {N:N,f:f,st:st,extra:extra,pv:v};
}
function uniq(list){var o=[];list.forEach(function(x){if(x!==null&&x!==undefined&&o.indexOf(String(x))<0)o.push(String(x));});return o;}
function pick(right,wrong,turn){var o=uniq([right].concat(wrong)).slice(0,3),k=turn%o.length;return o.slice(k).concat(o.slice(0,k));}
function other(c,r){var u=uniq(c.r).filter(function(x){return x!==r;});var v=parseFloat(r);return u.concat([(v/2)+'%',(v*2)+'%']);}

document.querySelectorAll('.sf').forEach(function(sf){
  var SC=JSON.parse(sf.dataset.sc),SS=[].slice.call(sf.querySelectorAll('.sf-s')),qt=sf.querySelector('.sf-qt'),ax=sf.querySelector('.sf-ax'),
      qp=sf.querySelector('.sf-qp'),tb=sf.querySelector('.sf-tab'),cur=0,P,c,si=0,qi=0,done=[],got={},note=null,finished=false;
  var KEYS=['pmt','nper','rate','fv','land'];
  function u(){return c.u;}
  function when(t){return t===0?'היום (זמן 0)':'זמן '+t;}
  function question(){
    var s=P.st[si],key=KEYS[qi],turn=cur+si+qi,amounts=uniq(P.f.concat([0]).map(String));
    if(key==='pmt'){
      var last=si===0&&P.extra?c.f[P.N-1]:null;
      return {h:'מה הסכום הקבוע בקטע ש'+(si===0?'מסתיים בסוף הציר':'מסתיים בזמן '+s.from)+'? זהו ה-'+L('pmt')+' של שלב '+s.k+'.',right:s.p?num(s.p):'0',
        opts:pick(s.p?num(s.p):'0',(last?[num(last)]:[]).concat(P.f.map(function(x){return x?num(x):'0';}),['0',num(s.p*2||1000)]),turn),
        why:s.p?'בכל '+u()+' בקטע הזה מתקבלים '+L(num(s.p))+'.'+(last?' התקבול האחרון שונה, וההפרש יטופל ב-'+L('fv')+'.':''):'בקטע הזה אין תקבולים, ולכן '+L('pmt')+' הוא '+L('0')+'.',
        no:last?'התקבול האחרון השונה לא נכנס ל-'+L('pmt')+'. '+L('pmt')+' הוא הסכום שחוזר בכל '+u()+'.':'קראו שוב בסיפור מה קורה ב'+u()+' שמסתיימת בזמן '+s.from+'.'};
    }
    if(key==='nper')return {h:'כמה תקופות נמשך הקטע הזה? זהו ה-'+L('nper')+'.',right:String(s.n),
        opts:pick(s.n,[s.n+1,s.from!==s.n?s.from:s.n-1,s.n+2],turn),
        why:'הקטע הוא '+s.n+' תקופות, מ'+u()+' '+(s.to+1)+' עד '+u()+' '+s.from+'.',
        no:'ספרו רק את התקופות של הקטע: אותו סכום ואותה ריבית, עד הזמן '+s.from+'.'};
    if(key==='rate')return {h:'מה הריבית לתקופה בקטע הזה? זהו ה-'+L('rate')+'.',right:s.r,opts:pick(s.r,other(c,s.r),turn),
        why:'בקטע הזה הריבית לתקופה היא '+L(s.r)+'.',no:'קראו מה הריבית בתקופות '+(s.to+1)+' עד '+s.from+'.'};
    if(key==='fv'){
      if(si===0){var r=s.fv;return {h:'מה כותבים ב-'+L('fv')+' בשלב 1, הסכום הנוסף שבסוף הקטע?',right:r,
          opts:pick(r,[P.extra?num(c.f[P.N-1]):'=-C5','0',s.p?num(s.p):'1,000'],turn),
          why:P.extra?'התקבול האחרון הוא '+L(num(c.f[P.N-1]))+'. מתוכו '+L(num(s.p))+' כבר ב-'+L('pmt')+', וההפרש '+L(sgn(P.extra))+' ב-'+L('fv')+'.':'אין סכום נוסף בסוף הקטע, ולכן '+L('0')+'.',
          no:P.extra?L('fv')+' הוא רק ההפרש מהסכום הקבוע, לא כל התקבול האחרון.':'בסוף הקטע אין תקבול שונה ואין שלב קודם.'};}
      var b=String.fromCharCode(66+si)+'5';return {h:'מה כותבים ב-'+L('fv')+' בשלב '+s.k+'? השלב הקודם נחת בדיוק בזמן '+s.from+'.',right:'=-'+b,
          opts:pick('=-'+b,['='+b,'0'],turn),why:'ה-'+L('pv')+' של השלב הקודם יושב בזמן '+s.from+', וכאן הוא הופך לסכום עתידי, בסימן הפוך.',
          no:'בסוף הקטע הזה מחכה מה שחישבנו בשלב הקודם. באקסל ה-'+L('pv')+' יוצא עם סימן הפוך.'};
    }
    return {h:'עכשיו '+L('PV')+' מביאה את שלב '+s.k+' אחורה. לאיזה זמן מגיעים? לחצו על הזמן בציר.',land:s.to,
        why:(s.to===0?'הגענו להיום.':(s.p&&(!P.f[s.to-1]))?'התשלום הראשון של הקטע מגיע בזמן '+(s.to+1)+', ו-'+L('PV')+' נוחתת תקופה אחת לפניו.':
             P.f[s.to-1]!==P.f[s.to]?'בזמן '+s.to+' הסכום משתנה, ולכן כאן השלב נגמר ומתחיל הבא.':'בזמן '+s.to+' הריבית משתנה, ולכן כאן השלב נגמר.')};
  }
  function wrongLand(s,t){
    if(t===s.to+1)return 'בזמן '+t+' מגיע התקבול הראשון של הקטע. '+L('PV')+' נוחתת תקופה אחת לפניו.';
    if(t===s.from)return 'משם מתחילים. '+L('PV')+' הולכת אחורה, לכיוון היום.';
    return L('nper')+' של השלב הוא '+s.n+', והוא מתחיל בזמן '+s.from+'. הולכים '+s.n+' תקופות אחורה.';
  }
  function x(t){return 55+t*(1070/P.N);}
  function draw(){
    var w=1070/P.N,h='<svg viewBox="0 0 1180 212" preserveAspectRatio="xMidYMid meet">';
    for(var t=1;t<=P.N;t++){
      var sn=-1,st=null;P.st.forEach(function(s,i){if(t>s.to&&t<=s.from){sn=i;st=s;}});
      var g=got[sn]||{},showAmt=g.nper||(g.pmt&&t===st.from),x0=x(t-1)+3,wd=w-6,mid=x(t-1)+w/2,last=t===P.N&&P.extra;
      var amt=showAmt?(c.f[t-1]?num(c.f[t-1]):'0'):'?';
      h+='<g><rect x="'+x0+'" y="4" width="'+wd+'" height="72" rx="10" class="bx'+(sn===si&&!finished?' cur':'')+(showAmt?' on':'')+'" style="stroke:'+(showAmt?COL[sn%3]:'')+'"/>'
        +'<text x="'+mid+'" y="22" class="u">'+c.u+' '+t+'</text><text x="'+mid+'" y="50" class="a'+(showAmt?'':' q')+(last&&showAmt?' last':'')+'">'+amt+'</text>'
        +'<text x="'+mid+'" y="69" class="r">'+(g.rate?esc(c.r[t-1]):'')+'</text></g>';
    }
    h+='<line x1="'+x(0)+'" y1="100" x2="'+x(P.N)+'" y2="100" class="ln"/>';
    done.forEach(function(s,i){var a=x(s.from),b=x(s.to),col=COL[i%3],my=190;
      h+='<path class="arc" pathLength="1" d="M'+a+' 120 C '+(a-30)+' '+my+', '+(b+30)+' '+my+', '+b+' 126" style="stroke:'+col+'"/>'
        +'<path d="M'+b+' 119 l -8 15 l 16 0 z" style="fill:'+col+'"/>'
        +'<text x="'+((a+b)/2)+'" y="200" class="al" style="fill:'+col+'">שלב '+s.k+': '+s.n+' תקופות אחורה</text>';});
    var land=!finished&&KEYS[qi]==='land';
    for(var t=0;t<=P.N;t++){var landed=done.some(function(s){return s.to===t;});
      h+='<g class="pt'+(land&&t<=P.st[si].from?' ask':'')+(landed?' hit':'')+(note&&note.t===t?' bad':'')+'" data-t="'+t+'"><circle cx="'+x(t)+'" cy="100" r="18"/><text x="'+x(t)+'" y="106">'+t+'</text>'
        +(t===0?'<text x="'+(x(t)-38)+'" y="106" class="today">היום</text>':'')+'</g>';}
    ax.innerHTML=h+'</svg>';
    ax.querySelectorAll('.pt.ask').forEach(function(g){g.addEventListener('click',function(){answer(+g.getAttribute('data-t'));});});
  }
  function table(){
    var h='<table><tr><th class="h">בגיליון</th>'+P.st.map(function(s){return '<th class="h">שלב '+s.k+' · עמודה '+s.col+'</th>';}).join('')+'</tr>';
    [['rate','rate'],['nper','nper'],['pmt','pmt'],['fv','fv'],['land','נוחתים בזמן']].forEach(function(row){
      h+='<tr><th>'+row[1]+'</th>'+P.st.map(function(s,i){var g=got[i]||{},val={rate:s.r,nper:s.n,pmt:s.p?num(s.p):'0',fv:s.fv,land:s.to}[row[0]];
        return '<td'+(i===si&&KEYS[qi]===row[0]&&!finished?' class="now"':'')+'>'+(g[row[0]]?L(val):'<span class="q">?</span>')+'</td>';}).join('')+'</tr>';});
    tb.innerHTML=h+'</table>';
  }
  function panel(msg){
    if(finished){qp.innerHTML='<div class="sf-hd">סיימנו</div><div class="sf-q">'+L(num(Math.round(P.pv*100)/100).replace(/^(\d[\d,]*)(\.\d)?$/,function(m,a,b){return a+(b?b+'0':'.00');}))+' ש״ח: זה השווי היום.</div>'
        +(msg||'')+'<div class="sf-acts"><button class="sf-rst">שוב מההתחלה</button></div>';}
    else{var Q=question(),s=P.st[si];
      qp.innerHTML='<div class="sf-hd">שלב '+s.k+' מתוך '+P.st.length+' · שאלה '+(qi+1)+' מתוך 5'+(si===0&&qi===0?' · מתחילים מהסוף וחוזרים להיום':'')+'</div><div class="sf-q">'+Q.h+'</div>'
        +(Q.land!==undefined?'':'<div class="sf-opts">'+Q.opts.map(function(o){return '<button class="sf-o" data-v="'+esc(o)+'">'+L(esc(o))+'</button>';}).join('')+'</div>')
        +(msg||'')+'<div class="sf-acts"><button class="sf-show">הראו לי</button><button class="sf-rst">מתחילים מחדש</button></div>';
      qp.querySelectorAll('.sf-o').forEach(function(b){b.addEventListener('click',function(){answer(b.getAttribute('data-v'));});});}
    var sh=qp.querySelector('.sf-show');if(sh)sh.addEventListener('click',function(){var Q=question();answer(Q.land!==undefined?Q.land:Q.right);});
    qp.querySelector('.sf-rst').addEventListener('click',function(){load(cur);});
  }
  function render(msg){draw();table();panel(msg);}
  function answer(v){
    var Q=question(),s=P.st[si],key=KEYS[qi],ok=Q.land!==undefined?v===Q.land:String(v)===String(Q.right);
    if(!ok){note=Q.land!==undefined?{t:v}:null;render('<div class="sf-fb bad"><b>עוד לא.</b> '+(Q.land!==undefined?wrongLand(s,v):Q.no)+'</div>');
      if(Q.land===undefined)qp.querySelectorAll('.sf-o').forEach(function(b){if(b.getAttribute('data-v')===String(v))b.classList.add('bad');});return;}
    note=null;(got[si]=got[si]||{})[key]=1;
    var msg='<div class="sf-fb ok"><b>נכון.</b> '+Q.why+'</div>';
    if(key==='land'){done.push(s);if(si+1<P.st.length){si++;qi=0;}else finished=true;}else qi++;
    render(msg);
  }
  function load(i){cur=i;c=SC[i];P=plan(c);si=0;qi=0;done=[];got={};note=null;finished=false;
    SS.forEach(function(x,j){x.classList.toggle('on',j===i);});qt.innerHTML=SS[i].querySelector('.t').innerHTML;render();}
  sf.addEventListener('click',function(e){if(!e.target.closest('[data-go]'))e.stopPropagation();});
  SS.forEach(function(b,i){b.addEventListener('click',function(){load(i);});});
  load(0);
});
})();
