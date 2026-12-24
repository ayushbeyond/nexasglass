/* Shared by every page: smooth scroll, header, menu, enquiry basket, role tabs, panel estimator, form. */
(()=>{
const NX=window.NX,$=(s,e=document)=>e.querySelector(s),$$=(s,e=document)=>[...e.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const wa=t=>'https://wa.me/'+NX.wa+'?text='+encodeURIComponent(t);
let lenis=null;
if(!calm&&window.Lenis){lenis=new Lenis({autoRaf:true,lerp:.105,anchors:true});NX.lenis=lenis}
const goTo=el=>lenis?lenis.scrollTo(el):el.scrollIntoView();
const toast=m=>{const t=$('#toast');t.textContent=m;t.classList.add('on');clearTimeout(t._t);t._t=setTimeout(()=>t.classList.remove('on'),2400)};

/* header hides going down, returns going up */
const hd=$('.hd');let ly=scrollY;
const onS=()=>{const y=scrollY;hd.classList.toggle('solid',y>innerHeight*.6);if(Math.abs(y-ly)>6){hd.classList.toggle('up',y>ly&&y>200);ly=y}};
addEventListener('scroll',onS,{passive:true});onS();
hd.addEventListener('focusin',()=>hd.classList.remove('up'));

/* menu */
const mn=$('.mn'),mb=$('.mb');
const menu=o=>{mn.hidden=!o;mb.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':'';lenis&&(o?lenis.stop():lenis.start());(o?$('button',mn):mb).focus()};
mb.onclick=()=>menu(true);$('.mt button',mn).onclick=()=>menu(false);
$$('a',mn).forEach(a=>a.addEventListener('click',()=>{if(!mn.hidden)menu(false)}));
addEventListener('keydown',e=>{if(mn.hidden)return;if(e.key==='Escape')menu(false);
  if(e.key==='Tab'){const f=$$('a,button',mn),a=document.activeElement;if(e.shiftKey&&a===f[0]){e.preventDefault();f.at(-1).focus()}else if(!e.shiftKey&&a===f.at(-1)){e.preventDefault();f[0].focus()}}});

/* enquiry basket, kept across pages; Studio and Corporate each have their own */
const K='nexas-enquiry-'+NX.kind;let B={products:[],bricks:[],notes:[]};
try{const s=JSON.parse(localStorage.getItem(K));if(s&&s.products&&s.bricks&&s.notes)B=s}catch(e){}
B.bricks=B.bricks.filter(x=>NX.bricks[x]);
const save=()=>{try{localStorage.setItem(K,JSON.stringify(B))}catch(e){}draw()};
const flip=(l,v,on)=>{const i=l.indexOf(v);on??=i<0;if(on&&i<0)l.push(v);if(!on&&i>=0)l.splice(i,1);return on};
const setNote=(kind,sum,text)=>{B.notes=B.notes.filter(n=>n.kind!==kind);B.notes.push({kind,sum,text});save()};
NX.setNote=setNote;NX.toast=toast;NX.goTo=goTo;
function draw(){
  const n=B.products.length+B.bricks.length+B.notes.length;
  $$('.cnt').forEach(c=>{c.textContent=n||'';c.hidden=!n});
  $$('[data-add]').forEach(b=>{const on=B.products.includes(b.dataset.add);b.setAttribute('aria-pressed',on);if(b.closest('#sl'))return;if(b.classList.contains('add')||b.classList.contains('b'))b.textContent=on?'Added to enquiry':'Add to enquiry'});
  $$('[data-brick]').forEach(b=>{const on=B.bricks.includes(b.dataset.brick);b.setAttribute('aria-pressed',on);b.textContent=on?'Shortlisted':'Shortlist'});
  const u=$('#sl');if(!u)return;
  u.innerHTML=B.bricks.map(i=>`<li><img src="${NX.R}assets/bricks/${i}.webp" alt="" width="28" height="42"><span>${NX.bricks[i][0]}<small>${NX.bricks[i][1]}</small></span><button type="button" data-rb="${i}">Remove</button></li>`).join('')+B.products.filter(p=>!$$('.ch [data-add]').some(c=>c.dataset.add===p)).map(p=>`<li><span>${p}</span><button type="button" data-add="${p}">Remove</button></li>`).join('')+B.notes.map(o=>`<li><span>${o.kind}<small>${o.sum}</small></span><button type="button" data-rn="${o.kind}">Remove</button></li>`).join('');
  $('#slw').hidden=!u.children.length;
}
document.addEventListener('click',e=>{const t=e.target.closest('[data-add],[data-brick],[data-rb],[data-rn],[data-role-go]');if(!t)return;const d=t.dataset;
  if(d.add){const on=flip(B.products,d.add);save();if(!t.closest('.ch'))toast(on?d.add+' added to your enquiry':d.add+' removed')}
  else if(d.brick){const on=flip(B.bricks,d.brick);save();toast(NX.bricks[d.brick][0]+(on?' shortlisted':' removed'))}
  else if(d.rb){flip(B.bricks,d.rb,false);save()}
  else if(d.rn){B.notes=B.notes.filter(n=>n.kind!==d.rn);save()}
  else if(d.roleGo)$('#fR').value=d.roleGo;
});

/* WhatsApp links */
$$('[data-wa]').forEach(a=>{a.href=wa(a.dataset.wa);a.target='_blank';a.rel='noopener'});

/* tabs */
$$('[role=tablist]').forEach(l=>{const T=$$('[role=tab]',l);
  const pick=t=>{T.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;$('#'+x.getAttribute('aria-controls')).hidden=!on});dispatchEvent(new Event('resize'))};
  T.forEach((t,i)=>{t.onclick=()=>pick(t);t.onkeydown=e=>{const k={ArrowRight:1,ArrowLeft:-1}[e.key];if(k){const n=T[(i+k+T.length)%T.length];pick(n);n.focus()}}});
  addEventListener('hashchange',()=>{const t=T.find(x=>'#'+x.dataset.hash===location.hash);t&&pick(t)});const t=T.find(x=>'#'+x.dataset.hash===location.hash);t&&pick(t)});

/* swipe rails */
$$('.rnav').forEach(n=>{const r=$('#'+n.dataset.for);$$('button',n).forEach((b,i)=>b.onclick=()=>r.scrollBy({left:(i?1:-1)*r.firstElementChild.offsetWidth*1.1,behavior:calm?'auto':'smooth'}))});

/* panel estimator: 2.5 kg per m² for every mm of glass */
if($('#eT')){
  const TH={Toughened:[5,6,8,10,12,15,19],Laminated:['5+0.76+5','6+1.52+6','8+1.52+8','10+1.52+10','12+1.52+12'],DGU:['5+12+5','6+12+6','6+16+6','8+12+8'],Decorative:[4,5,6,8,10,12]};
  let ty='Toughened',txt='';const nf=(n,d=1)=>n.toLocaleString('en-IN',{maximumFractionDigits:d});
  const mm=v=>{const a=String(v).split('+');return a.length>1?+a[0]+ +a[2]:+v};
  const fill=()=>{const s=$('#eT');s.innerHTML=TH[ty].map(v=>`<option>${v}</option>`).join('');s.value=ty==='Toughened'?12:ty==='Decorative'?6:TH[ty][1];$('#eTl').textContent=/T|De/.test(ty)?'Thickness (mm)':'Build-up (mm)'};
  const calc=()=>{const [w,h]=['#eW','#eH'].map(s=>Math.max(0,+$(s).value||0)),q=Math.max(0,Math.round(+$('#eQ').value||0)),t=$('#eT').value,a1=w*h/1e6,a=a1*q,k1=a1*mm(t)*2.5;
    $('#rA').textContent=nf(a);$('#rK').textContent=nf(k1*q,0);$('#rF').textContent=nf(a*10.7639)+' sq ft';$('#rP').textContent=nf(k1)+' kg per panel';
    txt=`${q} panel${q===1?'':'s'} of ${t} mm ${ty==='DGU'?'DGU':ty.toLowerCase()+' glass'}, ${w} × ${h} mm (${nf(a)} m², approx. ${nf(k1*q,0)} kg)`;$('#eWa').href=wa('Hi Nexas Glass, please quote for '+txt+'.')};
  $$('#eY button').forEach(b=>b.onclick=()=>{$$('#eY button').forEach(x=>x.setAttribute('aria-pressed',x===b));ty=b.dataset.v;fill();calc()});
  ['#eW','#eH','#eQ','#eT'].forEach(s=>$(s).addEventListener('input',calc));fill();calc();
  $('#eAdd').onclick=()=>{setNote('Panel estimate',txt,'Panel estimate: '+txt);toast('Estimate added to your enquiry');goTo($('#enquire'))};
}

/* enquiry form */
const f=$('#ef');
if(f)f.onsubmit=e=>{e.preventDefault();const n=$('#fN'),bad=!n.value.trim();$('#fE').hidden=!bad;n.setAttribute('aria-invalid',bad);if(bad){n.focus();return}
  const L=['Hi Nexas Glass, I would like to enquire about a project.','','Name: '+n.value.trim()],v=(i,l)=>{const x=$(i).value.trim();if(x)L.push(l+': '+x)};
  v('#fC','Company');v('#fR','Role');v('#fL','Project location');if(B.products.length)L.push('Interested in: '+B.products.join(', '));
  v('#fQ','Size or quantity');v('#fT','Timeline');
  if(B.bricks.length)L.push('','Shortlisted bricks:',...B.bricks.map(i=>`- ${NX.bricks[i][0]} (${NX.bricks[i][1]})`));
  B.notes.forEach(o=>L.push('',o.text));const m=$('#fM').value.trim();if(m)L.push('',m);
  const t=L.join('\n');$('#okT').textContent=t;$('#okA').href=wa(t);$('#ok').hidden=false;window.open(wa(t),'_blank','noopener')};
if($('#okC'))$('#okC').onclick=async()=>{try{await navigator.clipboard.writeText($('#okT').textContent);toast('Message copied')}catch(e){const r=document.createRange();r.selectNodeContents($('#okT'));getSelection().removeAllRanges();getSelection().addRange(r);toast('Text selected. Copy it from here')}};

/* phone bar steps aside while the form is on screen */
const bar=$('.bar'),eq=$('#enquire');if(bar&&eq)new IntersectionObserver(s=>bar.classList.toggle('off',s[0].isIntersecting)).observe(eq);
draw();
})();
