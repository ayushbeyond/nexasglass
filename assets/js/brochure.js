/* Brochure pages: frame finish picker and wind-load slider. */
(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
$$('.fnl button').forEach(b=>b.onclick=()=>{$$('.fnl button').forEach(x=>x.setAttribute('aria-pressed',x===b));$$('.fv').forEach(v=>{const on=v.dataset.f===b.dataset.f;v.classList.toggle('on',on);if(on)v.querySelector('img').loading='eager'})});
const r=$('#wv');if(r){
  const W=[[33,750],[39,1000],[44,1200],[47,1500],[50,1600],[55,2000]],l=$('#wl');
  const set=()=>{const [s,p]=W[r.value];$('#wS').textContent=s;$('#wK').textContent=Math.round(s*3.6);$('#wP').textContent=p.toLocaleString('en-IN');r.setAttribute('aria-valuetext',s+' metres per second');
    const a=p/2000*44,c=(x,d)=>`M${x} 40Q${x+d*2} 205 ${x} 370`;$('#wa').setAttribute('d',c(250,a));$('#wb').setAttribute('d',c(410,a*.13));
    let o='';for(let i=0;i<11;i++){const y=52+i*31,n=60+s*1.7+(i*37%50),x=16+(i*53%60);o+=`<path d="M${x} ${y}q${n/4} -7 ${n/2} 0t${n/2} 0"/>`}l.innerHTML=o;l.style.setProperty('--sp',(2.6-s/28)+'s')};
  r.oninput=set;set()}
})();
