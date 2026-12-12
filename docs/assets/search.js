const script=document.querySelector('script[src$="/assets/search.js"]');
const base=script?script.src.replace(/assets\/search\.js$/, ''):location.href.replace(/[^/]*$/, '');
const overlay=document.getElementById('search-overlay');
const input=document.getElementById('search-input');
const results=document.getElementById('search-results');
let items=[];
fetch(base+'search.json').then(r=>r.json()).then(d=>items=d).catch(()=>{});
function openSearch(){overlay.hidden=false;input.focus();}
function closeSearch(){overlay.hidden=true;input.value='';results.innerHTML='';}
document.getElementById('search-button')?.addEventListener('click',openSearch);
document.getElementById('hero-search')?.addEventListener('click',openSearch);
document.getElementById('search-close')?.addEventListener('click',closeSearch);
overlay?.addEventListener('click',e=>{if(e.target===overlay)closeSearch();});
document.addEventListener('keydown',e=>{
  if(e.key==='/'&&!overlay.hidden===false){e.preventDefault();openSearch();}
  if(e.key==='Escape')closeSearch();
});
input?.addEventListener('input',()=>{
  const q=input.value.trim().toLowerCase();
  if(!q){results.innerHTML='<small style="display:block;padding:12px">টপিকের নাম বা বিভাগ লিখুন</small>';return;}
  const matches=items.filter(x=>(x.title+' '+x.category).toLowerCase().includes(q)).slice(0,12);
  results.innerHTML=matches.map(x=>`<a href="${base}${x.url}"><span>${x.title}</span><small>${x.category}</small></a>`).join('')||'<small style="display:block;padding:12px">কোনো ফলাফল পাওয়া যায়নি</small>';
});
document.getElementById('menu-button')?.addEventListener('click',()=>document.getElementById('sidebar').classList.toggle('open'));
