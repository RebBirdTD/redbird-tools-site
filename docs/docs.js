const $=(s,r=document)=>[...r.querySelectorAll(s)];
$('.sg').forEach(g=>{const pv=g.closest('.pv'),set=v=>{pv.dataset.v=v;$('button',g).forEach(b=>{const on=b.dataset.v===v;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)})};
g.addEventListener('click',e=>{const b=e.target.closest('button');if(b)set(b.dataset.v)});set(matchMedia('(max-width:700px)').matches?'p':'d')});
$('video').forEach(v=>new IntersectionObserver(e=>e[0].isIntersecting?play(v):v.pause()).observe(v));
function play(v){if(matchMedia('(prefers-reduced-motion:reduce)').matches)v.controls=true;else v.play().catch(()=>{v.controls=true})}
const mb=document.querySelector('.mb'),root=document.documentElement;
function toc(on){root.classList.toggle('toc',on);mb.setAttribute('aria-expanded',on)}
mb.onclick=()=>toc(!root.classList.contains('toc'));
addEventListener('keydown',e=>{if(e.key==='Escape'&&root.classList.contains('toc')){toc(false);mb.focus()}});
matchMedia('(min-width:901px)').addEventListener('change',e=>{if(e.matches)toc(false)});
const q=document.querySelector('.sb input'),nav=q.closest('nav'),pages=$('.pages>li'),has=(l,w)=>l.dataset.k.toLowerCase().includes(w);
q.addEventListener('input',()=>{const w=q.value.trim().toLowerCase();let n=0;nav.classList.toggle('q',!!w);pages.forEach(l=>{const me=has(l,w);let m=0;$('li',l).forEach(s=>{const ok=!w||has(s,w);s.hidden=!ok;m+=ok});l.hidden=!(me||m);n+=me||m});document.querySelector('.no').hidden=n>0});
$('aside a').forEach(a=>a.addEventListener('click',()=>toc(false)));$('.here a').forEach(a=>a.addEventListener('click',()=>a.closest('details').open=false));
const ss=$('main section'),as=$('.pages .cur ul a');
function spy(){let i=0;ss.forEach((s,k)=>{if(s.getBoundingClientRect().top<160)i=k});if(innerHeight+scrollY>=root.scrollHeight-4&&scrollY>0)i=ss.length-1;as.forEach((a,k)=>{a.classList.toggle('at',k===i);k===i?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current')})}
addEventListener('scroll',()=>requestAnimationFrame(spy),{passive:true});spy();
$('.copy button').forEach(b=>b.onclick=async()=>{const c=b.previousElementSibling;try{await navigator.clipboard.writeText(c.textContent);b.textContent='已复制'}catch{getSelection().selectAllChildren(c);b.textContent='请手动复制'}setTimeout(()=>b.textContent='复制',2000)});
