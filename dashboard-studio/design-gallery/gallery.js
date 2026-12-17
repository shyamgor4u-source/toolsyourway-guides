/* Original ToolsYourWay design review UI. No network requests or framework installation required. */
(function(){
'use strict';
const all=window.CONCEPTS||[], ids=new Set(all.map(e=>e.id)), $=id=>document.getElementById(id);
let state={platform:'All',search:'',favourites:false,selected:[],company:'',logo:'',logoName:''},openId=null,priorFocus=null;
try{let saved=JSON.parse(localStorage.getItem('tyw-dashboard-review')||'{}');state.company=typeof saved.company==='string'?saved.company.slice(0,28):'';state.selected=Array.isArray(saved.selected)?saved.selected.filter(x=>ids.has(x)):[];}catch(_){}
function esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
function persist(){try{localStorage.setItem('tyw-dashboard-review',JSON.stringify({company:state.company,selected:state.selected}));}catch(_){}}
function art(e){let s=e.svg.replace('>YOUR COMPANY</text>','>'+esc((state.company||'Your company').toUpperCase())+'</text>');if(state.logo)s=s.replace(/<text[^>]*>LOGO<\/text>/,'<image x="1292" y="29" width="100" height="36" preserveAspectRatio="xMidYMid meet" href="'+state.logo+'"/>');return s;}
function favButton(e){return '<button class="btn smallbtn fav" data-fav="'+e.id+'" aria-pressed="'+state.selected.includes(e.id)+'">'+(state.selected.includes(e.id)?'Shortlisted':'Shortlist')+' '+e.id+'</button>';}
function filtered(){return all.filter(e=>(state.platform==='All'||e.platform===state.platform)&&(!state.favourites||state.selected.includes(e.id))&&((e.name+' '+e.role+' '+e.platform+' '+e.pattern+' '+(e.pattern==='control'?'dark':'')+' '+e.referenceName).toLowerCase().includes(state.search.toLowerCase())));}
function render(){
 const visible=filtered();$('gallery').innerHTML=visible.length?visible.map(e=>'<article class="card" data-id="'+e.id+'"><button class="artbutton" data-open="'+e.id+'" aria-label="Open '+esc(e.id+' '+e.name)+'">'+art(e)+'</button><div class="cardbody"><div class="meta"><span class="id">'+e.id+'</span><span class="platform">'+e.platform+'</span></div><h2>'+esc(e.name)+'</h2><p class="role">'+esc(e.role)+' / '+esc(e.pattern)+'</p><div class="actions"><button class="btn smallbtn primary" data-open="'+e.id+'">Inspect concept</button>'+favButton(e)+'</div><div class="ref">Published reference: <a href="'+esc(e.referenceUrl)+'" target="_blank" rel="noopener noreferrer">'+esc(e.publisher+' - '+e.referenceName)+'</a></div></div></article>').join(''):'<div class="empty"><h2>No matching concepts</h2><p>Try a different role, platform or shortlist filter.</p><button id="clearFilters" class="btn">Clear filters</button></div>';
 $('visibleCount').textContent=visible.length+' concepts shown / 30 total';$('selectedCount').textContent=state.selected.length+' selected';
 document.querySelectorAll('[data-platform]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.platform===state.platform));$('favourites').setAttribute('aria-pressed',state.favourites);
 if(openId)renderDetail();
}
function renderDetail(){let e=all.find(x=>x.id===openId);if(!e)return;$('detailId').textContent=e.id+' / '+e.platform;$('detailTitle').textContent=e.name;$('detailArt').innerHTML=art(e);$('detailFoot').innerHTML='<div class="actions">'+favButton(e)+' <a class="btn smallbtn" href="'+esc(e.referenceUrl)+'" target="_blank" rel="noopener noreferrer">Open real example</a></div><p><strong>Best fit:</strong> '+esc(e.role)+'. <strong>Pattern:</strong> '+esc(e.pattern)+'.</p><p class="small">Original design concept, illustrative figures. Native implementation, metric definitions and account access need confirmation after your design choice.</p>';}
document.addEventListener('click',ev=>{
 let b=ev.target.closest('[data-open],[data-fav],[data-platform]');
 if(b&&b.dataset.open){priorFocus=document.activeElement;openId=b.dataset.open;renderDetail();$('detail').showModal();$('close').focus();}
 if(b&&b.dataset.fav){let id=b.dataset.fav;state.selected=state.selected.includes(id)?state.selected.filter(x=>x!==id):[...state.selected,id];persist();render();}
 if(b&&b.dataset.platform){state.platform=b.dataset.platform;render();}
 if(ev.target.id==='clearFilters'){state.platform='All';state.search='';state.favourites=false;$('search').value='';render();}
});
$('close').addEventListener('click',()=>{$('detail').close();});
$('detail').addEventListener('close',()=>{openId=null;if(priorFocus&&document.contains(priorFocus))priorFocus.focus();});
$('search').addEventListener('input',e=>{state.search=e.target.value;render();});
$('favourites').addEventListener('click',()=>{state.favourites=!state.favourites;render();});
$('company').value=state.company;$('company').addEventListener('input',e=>{state.company=e.target.value.slice(0,28);persist();render();});
$('chooseLogo').addEventListener('click',()=>$('logo').click());
$('logo').addEventListener('change',e=>{let f=e.target.files[0];if(!f)return;if(!['image/png','image/jpeg'].includes(f.type)||f.size>1048576){$('message').textContent='Choose a PNG or JPG no larger than 1 MB.';return;}let reader=new FileReader();reader.onload=()=>{state.logo=reader.result;state.logoName=f.name;$('logoNote').textContent=f.name+' - local preview';$('clearLogo').hidden=false;$('message').textContent='Logo applied to concept previews. PDF files keep the placeholder brand.';render();};reader.readAsDataURL(f);});
$('clearLogo').addEventListener('click',()=>{state.logo='';state.logoName='';$('logo').value='';$('clearLogo').hidden=true;$('logoNote').textContent='Local preview only. Maximum 1 MB.';$('message').textContent='Logo removed.';render();});
$('export').addEventListener('click',()=>{if(!state.selected.length){$('message').textContent='Shortlist at least one concept before exporting.';return;}let data={product:'ToolsYourWay Excel Dashboard Studio',version:'0.1.0-design-review',companyName:state.company||null,logoFileName:state.logoName||null,approvalStatus:'Shortlist only; no implementation or publication approval',selected:all.filter(e=>state.selected.includes(e.id)).map(e=>({id:e.id,platform:e.platform,name:e.name,referenceUrl:e.referenceUrl}))};let url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}));let a=document.createElement('a');a.href=url;a.download='ToolsYourWay-dashboard-shortlist.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);$('message').textContent='Shortlist exported. Share the JSON or reply with the selected IDs in chat.';});
$('reset').addEventListener('click',()=>{state={platform:'All',search:'',favourites:false,selected:[],company:'',logo:'',logoName:''};persist();$('company').value='';$('search').value='';$('logo').value='';$('clearLogo').hidden=true;$('logoNote').textContent='Local preview only. Maximum 1 MB.';$('message').textContent='Review reset.';render();});
window.TYWGallery={getState:()=>JSON.parse(JSON.stringify({...state,logo:!!state.logo})),getVisibleIds:()=>filtered().map(e=>e.id),render};
render();
})();
