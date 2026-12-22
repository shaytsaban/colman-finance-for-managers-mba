  // lesson 8 on (22.12.2026): the arrow follows the solution of the sheet: pv to fv (the way back), fv to pv (the way forward), pv to pv (a loan that goes on)
  const qx8=w.closest('.qx');if(!qx8.__carry){let c8={};try{c8=JSON.parse(qx8.dataset.cfg);}catch(_){}qx8.__carry=[];
   (c8.steps||[]).forEach(function(x){Object.keys(x.cells||{}).forEach(function(t){const m=/^=-?([A-Z])([56])(?!\d)/.exec(String(x.cells[t])),q=/^([A-Z])([56])$/.exec(t);
    if(m&&q&&q[1].charCodeAt(0)===m[1].charCodeAt(0)+1)qx8.__carry.push([m[1]+m[2],t,q[2]-m[2]]);});});}
  qx8.__carry.forEach(function(v){
   const p=cell(g,v[0]),f=cell(g,v[1]);if(!f||!p||!f.textContent.trim())return;
   const a=box(p),b=box(f),bx=a.l,d=v[2],yB=d>0?b.t:d<0?a.t:a.t+a.h,e=d>0?-4:d<0?4:-3,sx=bx+40,sy=yB+e,cx=bx-4,cy=yB+e,tx=bx-22,ty=d?yB-2*e:yB-3;
   const dx=tx-cx,dy=ty-cy,n=Math.hypot(dx,dy)||1,ux=dx/n,uy=dy/n,qx=tx-12*ux,qy=ty-12*uy;
   h+='<path d="M'+sx+' '+sy+' Q'+cx+' '+cy+' '+qx+' '+qy+'" fill="none" stroke="#6d4df2" stroke-width="2.8" stroke-linecap="round"/>'
     +'<polygon points="'+tx+','+ty+' '+(qx-6*uy)+','+(qy+6*ux)+' '+(qx+6*uy)+','+(qy-6*ux)+'" fill="#6d4df2"/>';
  });
