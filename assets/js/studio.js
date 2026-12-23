/* Studio page: look-through pane, light wall, brick library, wall builder. */
(()=>{
const NX=window.NX,$=(s,e=document)=>e.querySelector(s),$$=(s,e=document)=>[...e.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,B=NX.bricks,url=i=>NX.R+'assets/bricks/'+i+'.webp';

/* ---- Look through: one pane of glass, drawn by a small shader over the photo ---- */
(()=>{
  const st=$('#lt');if(!st)return;const img=$('img',st),rg=$('#ltR'),cv=document.createElement('canvas');
  const fr=`precision highp float;uniform vec2 R,I;uniform float X,W,M,D;uniform sampler2D T;
  vec3 S(vec2 p){float s=max(R.x/I.x,R.y/I.y);vec2 q=(p-R*.5)/(I*s)+.5;return texture2D(T,clamp(q,.001,.999)).rgb;}
  float H(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
  void main(){vec2 p=vec2(gl_FragCoord.x,R.y-gl_FragCoord.y);float l=p.x-(X-W*.5),r=W-l;vec3 c=S(p);
  if(l<0.||r<0.){float d=l<0.?-l:-r;c*=1.-.34*exp(-d/(20.*D));gl_FragColor=vec4(c,1.);return;}
  if(M<.5){float w=30.*D,k=floor(l/w),f=fract(l/w)-.5;float cx=X-W*.5+(k+.5)*w;c=S(vec2(cx-f*w*3.4,p.y));c*=.86+.3*sqrt(max(0.,1.-4.*f*f));c+=.2*smoothstep(.07,.0,abs(f+.28));c*=1.-.45*smoothstep(.44,.5,abs(f));}
  else if(M<1.5){vec3 a=vec3(0.);float o=H(p)*6.283;for(int i=0;i<28;i++){float t=(float(i)+.5)/28.,n=o+float(i)*2.39996;a+=S(p+vec2(cos(n),sin(n))*sqrt(t)*46.*D);}c=mix(a/28.,vec3(.93,.95,.93),.17);}
  else if(M<2.5){float n=l/W,h=n*.42+p.y/R.y*.3+X/R.x*1.25+.06*sin(p.y/R.y*7.+n*4.);vec3 t=vec3(.62,.52,.72)+vec3(.38,.34,.28)*cos(6.283*(h+vec3(.02,.4,.72)));vec3 g=S(p+vec2(6.*D,0.));float u=dot(g,vec3(.3,.59,.11));c=mix(mix(g,vec3(u),.45)*t*1.75,t*(.25+u*.75),.34);c=mix(vec3(dot(c,vec3(.3,.59,.11))),c,.62)*1.06;c+=.09*smoothstep(.012,0.,abs(fract(n*3.)-.02));}
  else if(M<3.5){float w=104.*D;vec2 g=vec2(l,p.y)/w,f=fract(g)-.5;vec2 m=(floor(g)+.5)*w+vec2(X-W*.5,0.);float e=max(abs(f.x),abs(f.y));vec2 v=f+.022*vec2(sin(f.y*13.+m.x),sin(f.x*13.+m.y));c=S(m-v*w*1.15);c=mix(c,S(m-v*w*1.35+3.*D),.5);c*=.92+.34*(1.-smoothstep(.0,.42,e));c=mix(c,vec3(.8,.9,.85),.34*smoothstep(.36,.43,e));c=mix(c,vec3(.62,.64,.6),smoothstep(.465,.475,e));}
  else{vec3 m=S(vec2(2.*X-p.x+W*.35,p.y));c=m*vec3(.5,.52,.51)+S(p)*.07;c+=.05*smoothstep(.12,0.,abs((l-p.y*.35)/W-.25));}
  float e=min(l,r);c=mix(c,vec3(.36,.68,.58),.85*smoothstep(3.5*D,1.*D,e));c+=.3*smoothstep(1.5*D,0.,abs(l-5.*D));gl_FragColor=vec4(c,1.);}`;
  let g,U={},x=.3,tx=.62,mode=0,raf=0,live=false;
  const FN=NX.fin;
  const text=()=>{$('#ltT').textContent=FN[mode][1];const a=$('#ltA');a.href=NX.R+'products/'+FN[mode][2]+'/';a.textContent='About '+FN[mode][3]};
  $$('.fin button').forEach((b,i)=>b.onclick=()=>{mode=i;$$('.fin button').forEach(y=>y.setAttribute('aria-pressed',y===b));text();kick()});
  function setup(){
    g=cv.getContext('webgl',{antialias:false,powerPreference:'low-power'});if(!g)return false;
    const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw g.getShaderInfoLog(o);return o};
    const P=g.createProgram();g.attachShader(P,sh(g.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));g.attachShader(P,sh(g.FRAGMENT_SHADER,fr));g.linkProgram(P);g.useProgram(P);
    g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(P,0,'a');const L=g.getAttribLocation(P,'a');g.enableVertexAttribArray(L);g.vertexAttribPointer(L,2,g.FLOAT,false,0,0);
    ['R','I','X','W','M','D'].forEach(n=>U[n]=g.getUniformLocation(P,n));
    g.bindTexture(g.TEXTURE_2D,g.createTexture());[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]].forEach(a=>g.texParameteri(g.TEXTURE_2D,...a));
    g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,img);cv.setAttribute('aria-hidden','true');st.appendChild(cv);live=true;return true}
  function frame(){raf=0;if(!live)return;const d=Math.min(devicePixelRatio||1,2),w=st.clientWidth,h=st.clientHeight;if(cv.width!==Math.round(w*d)||cv.height!==Math.round(h*d)){cv.width=Math.round(w*d);cv.height=Math.round(h*d);g.viewport(0,0,cv.width,cv.height)}
    x+=(tx-x)*(calm?1:.14);let pw=Math.min(w*.56,Math.max(210,w*.32));if(mode===3)pw=Math.round(pw/104)*104;
    g.uniform2f(U.R,cv.width,cv.height);g.uniform2f(U.I,img.naturalWidth,img.naturalHeight);g.uniform1f(U.X,x*cv.width);g.uniform1f(U.W,pw*d);g.uniform1f(U.M,mode);g.uniform1f(U.D,d);g.drawArrays(g.TRIANGLES,0,3);
    if(Math.abs(tx-x)>.0004)kick()}
  const kick=()=>{if(!raf)raf=requestAnimationFrame(frame)};
  const mv=e=>{const r=st.getBoundingClientRect();tx=Math.min(1,Math.max(0,(e.clientX-r.left)/r.width));rg.value=tx*100;kick()};
  let dn=false;st.addEventListener('pointerdown',e=>{dn=true;mv(e)});addEventListener('pointerup',()=>dn=false);addEventListener('pointercancel',()=>dn=false);
  st.addEventListener('pointermove',e=>{if(dn||e.pointerType==='mouse')mv(e)});
  rg.oninput=()=>{tx=rg.value/100;kick()};addEventListener('resize',kick);
  new IntersectionObserver((s,o)=>{if(!s[0].isIntersecting)return;o.disconnect();img.loading='eager';const go=()=>{try{setup()&&kick()}catch(e){live=false}};(img.decode?img.decode():Promise.resolve()).then(go,()=>{img.complete&&img.naturalWidth?go():img.addEventListener('load',go,{once:true})})},{rootMargin:'300px'}).observe(st);
  text();
})();

/* ---- Light wall ---- */
(()=>{
  const box=$('#lb');if(!box)return;const im=$$('.lw img',box),gl=$('.glow',box);let lx=0,ly=0,tx=0,ty=0,auto=true,t0=0,last,raf=0,idle,pos=[],wd=0;
  const meas=()=>{const r=box.getBoundingClientRect();wd=r.width;pos=im.map(i=>{const b=i.getBoundingClientRect();return[b.left-r.left+b.width/2,b.top-r.top+b.height/2]})};
  const put=()=>{gl.style.transform=`translate(${lx}px,${ly}px)`;let b=0,bd=1e9;im.forEach((i,k)=>{const d=Math.hypot(pos[k][0]-lx,pos[k][1]-ly),q=Math.max(0,1-d/(wd<700?190:330));i.style.setProperty('--b',(.4+q*1).toFixed(2));i.style.setProperty('--s',(.55+q*.7).toFixed(2));if(d<bd){bd=d;b=k}});
    const id=im[b].dataset.id;if(id!==last){last=id;$('#lbN').innerHTML=`<b>${B[id][0]}</b>, ${B[id][1]}, ${B[id][2].toFixed(2)} kg`}};
  const loop=n=>{if(auto){const t=(n-t0)/1000;tx=wd*(.5+.42*Math.sin(t*.35));ty=box.offsetHeight*(.45+.16*Math.sin(t*.7))}lx+=(tx-lx)*.1;ly+=(ty-ly)*.1;put();raf=requestAnimationFrame(loop)};
  box.addEventListener('pointermove',e=>{const r=box.getBoundingClientRect();tx=e.clientX-r.left;ty=e.clientY-r.top;auto=false;clearTimeout(idle);idle=setTimeout(()=>{auto=true;t0=performance.now()-Math.asin(Math.max(-1,Math.min(1,(tx/wd-.5)/.42)))/.35*1000},3500)});
  addEventListener('resize',meas);
  new IntersectionObserver(s=>{if(s[0].isIntersecting){meas();if(!lx){lx=wd*.4;ly=box.offsetHeight*.45}if(calm)put();else if(!raf)raf=requestAnimationFrame(loop)}else{cancelAnimationFrame(raf);raf=0}},{rootMargin:'60px'}).observe(box);
  im.forEach(i=>i.addEventListener('load',meas));
})();

/* ---- Library filters ---- */
(()=>{
  const lib=$('#lib');if(!lib)return;const F={f:'all',c:'all'},all=$('#libAll');
  const run=()=>{let n=0;const on=F.f!=='all'||F.c!=='all';$$('.bk',lib).forEach(b=>{const ok=(F.f==='all'||b.dataset.f===F.f)&&(F.c==='all'||b.dataset.c===F.c);b.hidden=!ok;n+=ok});if(on)lib.classList.add('all');all.hidden=lib.classList.contains('all');$('#libC').textContent=n?n+(n===1?' brick':' bricks'):'No bricks match. Try another colour or format.'};
  $$('.fg').forEach(g=>$$('button',g).forEach(b=>b.onclick=()=>{F[g.dataset.k]=b.dataset.v;$$('button',g).forEach(x=>x.setAttribute('aria-pressed',x===b));run()}));
  all.onclick=()=>{lib.classList.add('all');all.hidden=true};
})();

/* ---- Wall builder ---- */
(()=>{
  const wall=$('#wall');if(!wall)return;const S=Object.keys(B).filter(i=>B[i][3]==='solid'),ix=i=>S.indexOf(i);let C=12,R=6,sel=0,c=[],pc=12,down=false;
  const pal=$('#pal');pal.innerHTML=S.map((i,k)=>`<button type="button" data-k="${k}" aria-label="${B[i][0]}" title="${B[i][0]}"><img src="${url(i)}" alt="" width="30" height="46" loading="lazy"></button>`).join('');
  const tot=()=>{const m={};let n=0,k=0;c.forEach(v=>{if(v<0)return;m[v]=(m[v]||0)+1;n++;k+=B[S[v]][2]});const w=C*.11,h=R*.21;$('#wN').textContent=n;$('#wK').textContent=Math.round(k);$('#wA').textContent=(w*h).toFixed(2);$('#wD').textContent=`${C} × ${R} bricks, about ${w.toFixed(2)} × ${h.toFixed(2)} m`;
    const o=Object.keys(m).sort((a,b)=>m[b]-m[a]);$('#bom').innerHTML=o.map(v=>`<tr><td>${B[S[v]][0]}</td><td>${m[v]} pcs</td><td>${(m[v]*B[S[v]][2]).toFixed(1)} kg</td></tr>`).join('')||'<tr><td>Paint some bricks to see the quantities.</td></tr>';return{m,n,k,w,h,o}};
  const dr=i=>{wall.children[i].style.backgroundImage=c[i]<0?'none':`url("${url(S[c[i]])}")`};
  const all=()=>{c.forEach((_,i)=>dr(i));$$('button',pal).forEach((b,k)=>b.setAttribute('aria-pressed',k===sel));$('#wS').textContent=B[S[sel]][0];tot()};
  const build=()=>{const o=c.slice(),n=Array(C*R).fill(-1);if(o.length)for(let r=0;r<R;r++)for(let k=0;k<Math.min(C,pc);k++)if(o[r*pc+k]!==undefined)n[r*C+k]=o[r*pc+k];c=n;pc=C;wall.style.gridTemplateColumns=`repeat(${C},minmax(0,1fr))`;wall.innerHTML=c.map((_,i)=>`<button type="button" class="cell" data-i="${i}" tabindex="${i?-1:0}" aria-label="Row ${Math.floor(i/C)+1}, column ${i%C+1}"></button>`).join('');all()};
  const paint=i=>{if(c[i]===sel)return;c[i]=sel;dr(i);tot()};
  pal.onclick=e=>{const b=e.target.closest('button');if(b){sel=+b.dataset.k;all()}};
  wall.addEventListener('pointerdown',e=>{const t=e.target.closest('.cell');if(t){down=true;paint(+t.dataset.i);e.preventDefault()}});
  wall.addEventListener('pointermove',e=>{if(!down)return;const t=document.elementFromPoint(e.clientX,e.clientY)?.closest?.('.cell');if(t)paint(+t.dataset.i)});
  addEventListener('pointerup',()=>down=false);addEventListener('pointercancel',()=>down=false);
  wall.addEventListener('keydown',e=>{const t=e.target.closest('.cell');if(!t)return;const i=+t.dataset.i,mv={ArrowRight:1,ArrowLeft:-1,ArrowDown:C,ArrowUp:-C}[e.key];if(mv){e.preventDefault();const n=wall.children[i+mv];if(n){t.tabIndex=-1;n.tabIndex=0;n.focus()}}else if(e.key==='Enter'||e.key===' '){e.preventDefault();paint(i)}});
  $('#wC').oninput=e=>{C=+e.target.value;build()};$('#wR').oninput=e=>{R=+e.target.value;build()};
  const seq=["cloud-dark-blue","rock-blue","cloud-blue","aqua-green","super-clear","clear-yellow","rock-yellow","clear-orange","rock-orange","clear-red","rock-red"].map(ix);
  const quiet=["super-clear","clear-rock","cloud-white","super-clear","aqua-green"].map(ix),amber=["clear-orange","rock-orange","clear-yellow","super-clear","rock-yellow"].map(ix);
  const rnd=p=>{let s=11;c=c.map(()=>{s=(s*9301+49297)%233280;return p[Math.floor(s/233280*p.length)]});all()};
  const PT={amber:()=>rnd(amber),quiet:()=>rnd(quiet),fade:()=>{c=c.map((_,i)=>{const k=i%C,r=Math.floor(i/C);return seq[Math.min(10,Math.max(0,Math.round(k/(C-1)*10+((r*7+k*3)%3-1)*.6)))]});all()},stripe:()=>{const o=ix(sel===ix('super-clear')?'midnight-black':'super-clear');c=c.map((_,i)=>Math.floor(i/C)%2?sel:o);all()},fill:()=>{c.fill(sel);all()},clear:()=>{c.fill(-1);all()}};
  $$('[data-pt]').forEach(b=>b.onclick=()=>PT[b.dataset.pt]());
  $('#wAdd').onclick=()=>{const t=tot();if(!t.n)return NX.toast('Paint at least one brick first');NX.setNote('Custom wall',`${C} × ${R}, ${t.n} bricks, about ${Math.round(t.k)} kg`,`Custom wall, ${C} × ${R} bricks (about ${t.w.toFixed(2)} × ${t.h.toFixed(2)} m), ${t.n} bricks, about ${Math.round(t.k)} kg of glass:\n`+t.o.map(v=>`- ${B[S[v]][0]}: ${t.m[v]} pcs`).join('\n'));NX.toast('Wall added to your enquiry');NX.goTo($('#enquire'))};
  /* share or save the wall as a picture */
  $('#wPic').onclick=async()=>{
    const t=tot();if(!t.n)return NX.toast('Paint at least one brick first');
    await document.fonts.load('60px Forum').catch(()=>{});
    const P=70,cw=(1200-P*2)/C,ch=cw*2,H=Math.round(ch*R+P*2+190),v=document.createElement('canvas');v.width=1200;v.height=H;const x=v.getContext('2d');x.fillStyle='#0C1A17';x.fillRect(0,0,1200,H);
    const im={};await Promise.all(t.o.map(k=>new Promise(r=>{const i=new Image();i.onload=i.onerror=()=>{im[k]=i;r()};i.src=url(S[k])})));
    c.forEach((k,i)=>{const X=P+i%C*cw,Y=P+Math.floor(i/C)*ch;x.fillStyle='#1C332E';x.fillRect(X+1.5,Y+1.5,cw-3,ch-3);const m=im[k];if(!m||!m.naturalWidth)return;const w=cw*1.1,h=ch*1.06;x.save();x.beginPath();x.rect(X+1.5,Y+1.5,cw-3,ch-3);x.clip();x.drawImage(m,X+(cw-w)/2,Y+(ch-h)/2,w,h);x.restore()});
    x.fillStyle='#F2F6F4';x.font='58px Forum';x.fillText('My glass wall',P,H-128);x.font='28px Jost';x.fillStyle='#A5B8B1';x.fillText(`${C} × ${R} bricks, about ${t.w.toFixed(2)} × ${t.h.toFixed(2)} m, ${Math.round(t.k)} kg`,P,H-78);x.textAlign='right';x.fillText('Nexas Glass',1200-P,H-78);
    const bl=await new Promise(r=>v.toBlob(r,'image/png')),fl=new File([bl],'my-nexas-wall.png',{type:'image/png'});
    if(matchMedia('(pointer:coarse)').matches&&navigator.canShare&&navigator.canShare({files:[fl]})){try{await navigator.share({files:[fl],title:'My Nexas glass wall'})}catch(e){}return}
    const a=document.createElement('a');a.href=URL.createObjectURL(bl);a.download=fl.name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),4000);NX.toast('Wall saved as a picture')};
  build();PT.amber();
})();
})();
