const $=(s,r=document)=>[...r.querySelectorAll(s)];
$('.sg').forEach(g=>{const pv=g.closest('.pv'),set=v=>{pv.dataset.v=v;$('button',g).forEach(b=>{const on=b.dataset.v===v;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)})};
g.addEventListener('click',e=>{const b=e.target.closest('button');if(b)set(b.dataset.v)});set(matchMedia('(max-width:700px)').matches?'p':'d')});
$('video').forEach(v=>new IntersectionObserver(e=>e[0].isIntersecting?play(v):v.pause()).observe(v));
function play(v){if(matchMedia('(prefers-reduced-motion:reduce)').matches)v.controls=true;else v.play().catch(()=>{v.controls=true})}
const mb=document.querySelector('.mb'),root=document.documentElement;
function toc(on){root.classList.toggle('toc',on);mb.setAttribute('aria-expanded',on);mb.textContent=on?'关闭':'目录'}
mb.onclick=()=>toc(!root.classList.contains('toc'));
addEventListener('keydown',e=>{if(e.key==='Escape'&&root.classList.contains('toc')){toc(false);mb.focus()}});
matchMedia('(min-width:901px)').addEventListener('change',e=>{if(e.matches)toc(false)});
const q=document.querySelector('.sb input'),ds=$('aside details'),was=ds.map(d=>d.open);
q.addEventListener('input',()=>{const w=q.value.trim().toLowerCase();let n=0;ds.forEach((d,i)=>{let m=0;$('li',d).forEach(li=>{const ok=li.firstElementChild.dataset.k.toLowerCase().includes(w);li.hidden=!ok;m+=ok});d.hidden=!m;d.open=w?m>0:was[i];n+=m});document.querySelector('.no').hidden=n>0});
