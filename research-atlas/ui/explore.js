
const modes=[['passages','Search the Tamil'],['themes','Combine themes'],['findings','Explore the findings']];
let indexPromise;
function loadWords(){
 if(!indexPromise){
  const bytes=Uint8Array.from(atob(window.TAMIL_INDEX),c=>c.charCodeAt(0));
  indexPromise=new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).json();
 }
 return indexPromise;
}
function bookSelector(){return '<label>Corpus group<select id="scope"><option value="">All corpus groups</option>'+options('')+'</select></label>'}
function collectionMap(){
 const groups=shelves.map(([name,keys])=>{const entries=keys.split(' '),units=entries.reduce((n,b)=>n+(A.census.books[b]?.units||0),0);return {name,entries,units}});
 const max=Math.max(...groups.map(g=>g.units));
 return '<section class="collectionmap"><h2>Browse by collection</h2><p>Expand a collection to browse its indexed units. Bar lengths show relative collection size in the published research snapshot.</p>'+groups.map(g=>'<details><summary><span>'+safe(g.name)+'</span><span class="volbar" aria-hidden="true"><i style="width:'+100*g.units/max+'%"></i></span><b>'+g.units.toLocaleString('en-US')+'</b></summary><div>'+g.entries.map(b=>'<a href="'+path('units',b)+'">'+safe(bookName(b))+' <small>'+safe(labels[b])+'</small></a>').join('')+'</div></details>').join('')+'</section>';
}
function explore(id,book=''){
 const mode=modes.some(([k])=>k===id)?id:'passages';
 main.innerHTML=shell('<div class="folio atlasfront"><div class="atlashead"><div><div class="kicker">தமிழ் · Tamil Research Atlas</div><h1>Explore the corpus</h1><p>Begin with a word, trace an idea across books, or examine a published interpretation.</p></div><div class="ledger"><b>'+window.TAMIL_UNIT_COUNT.toLocaleString('en-US')+'</b> indexed Tamil passages<span>'+register.size+' corpus groups in the research snapshot</span></div></div><nav class="atlasmodes" aria-label="Ways to explore">'+modes.map(([k,n])=>'<a href="'+path('explore',k)+'" '+(mode===k?'aria-current="page"':'')+'>'+n+'</a>').join('')+'</nav><section id="workspace"></section><details class="guided"><summary>Read a guided example</summary>'+editions.map(e=>'<p><a href="'+path('desk',e.id)+'">'+e.title+'</a></p>').join('')+guide.map((g,i)=>'<p><a href="'+path('trail',i+'.0')+'">'+safe(g[1])+'</a></p>').join('')+'</details></div>');
 const panel=main.querySelector('#workspace');if(mode==='passages')wordPanel(panel,book);else if(mode==='themes')themePanel(panel);else findingsPanel(panel);
}
function wordPanel(panel,book){
 panel.innerHTML='<h2>Which passages use these words?</h2><p>Search the Tamil of each indexed unit. Enter one or more word fragments to find passages containing all of them, in any order. Inflected forms can share a fragment.</p><form class="findtools"><label>Tamil words<input id="words" type="search" lang="ta" placeholder="உடம்பு"></label>'+bookSelector()+'<button>Find passages</button></form><div class="seedwords">Try '+['மருந்து','உடம்பு','மூச்சு','அணு','அன்பு','அண்டம்'].map(w=>'<button type="button" lang="ta">'+w+'</button>').join(' ')+'</div><div id="hits" aria-live="polite"></div>'+collectionMap();
 const field=panel.querySelector('#words'),scope=panel.querySelector('#scope'),hits=panel.querySelector('#hits');
 if(register.has(book))scope.value=book;
 let current=0;
 async function search(){
  const ticket=++current,query=field.value.trim().normalize('NFC'),fragments=query.split(/\s+/).filter(Boolean);
  if(fragments.some(f=>!/^\p{Script=Tamil}+$/u.test(f))){hits.textContent='Enter Tamil word fragments here. The findings index also accepts English.';return}
  if(!fragments.length&&!scope.value){hits.textContent='Enter a word or choose a corpus group to browse its passages.';return}
  hits.textContent='Searching the corpus…';
  try{
   const [records,terms,urls]=await loadWords();if(ticket!==current)return;
   let selected=null;const surfaces=new Map();
   for(const f of fragments){const found=new Set();for(const word in terms)if(word.includes(f))for(const ix of terms[word]){found.add(ix);const forms=surfaces.get(ix)||[];if(forms.length<5&&!forms.includes(word)){forms.push(word);surfaces.set(ix,forms)}}selected=selected===null?found:new Set([...selected].filter(ix=>found.has(ix)))}
   const matches=[];records.forEach(([id,src],ix)=>{if((!scope.value||id.split(':')[0]===scope.value)&&(!selected||selected.has(ix)))matches.push([id,src,surfaces.get(ix)||[]])});
   let page=0;function show(){
    const start=page*25;hits.innerHTML='<h3>'+matches.length.toLocaleString('en-US')+' matching passages</h3>'+(matches.length?'<p>Showing '+(start+1)+'–'+Math.min(start+25,matches.length)+'. Edition links open the source volume. Passage IDs identify the unit in the research corpus.</p>':'<p>Try a shorter stem or widen the collection. A missing word can still have a conceptual parallel.</p>')+'<ul class="hitlist">'+matches.slice(start,start+25).map(([id,src,forms])=>'<li><span>'+safe(pretty(id))+'<small>'+safe(id)+'</small><strong lang="ta">'+safe(forms.join(' · '))+'</strong></span>'+(urls[src]?'<a href="'+safe(urls[src])+'">Tamil edition</a>':'<span>Edition unlinked</span>')+'</li>').join('')+'</ul><div class="pagebuttons">'+(page?'<button id="prevhits">Previous 25</button>':'')+(start+25<matches.length?'<button id="nexthits">Next 25</button>':'')+'</div>';
    const prev=hits.querySelector('#prevhits'),next=hits.querySelector('#nexthits');if(prev)prev.onclick=()=>{page--;show()};if(next)next.onclick=()=>{page++;show()};
   }show();
  }catch{hits.textContent='The embedded concordance could not be opened in this browser. Use a current browser with gzip decompression support.'}
 }
 panel.querySelector('form').onsubmit=e=>{e.preventDefault();search()};scope.onchange=search;panel.querySelectorAll('.seedwords button').forEach(b=>b.onclick=()=>{field.value=b.textContent;search()});
 search();
}
function themePanel(panel){
 panel.innerHTML='<h2>Where do ideas occur together?</h2><p>Select any combination of the six themes tested in the published scan. Counts show units containing search terms from every selected theme, including units that also match other themes.</p><fieldset class="themechecks"><legend>Themes</legend>'+lensRows.map(r=>'<label><input type="checkbox" value="'+r.mask+'"> '+safe(lensNames[r.lenses[0]])+'</label>').join('')+'</fieldset><div class="findtools">'+bookSelector()+'</div><div id="cross" aria-live="polite"></div>';
 const controls=[...panel.querySelectorAll('input')],scope=panel.querySelector('#scope'),out=panel.querySelector('#cross');
 function render(){const mask=controls.reduce((a,c)=>c.checked?a|Number(c.value):a,0);const r=A.combinations.combinations.find(x=>x.mask===mask);
 if(!r){out.innerHTML='<p>Select at least one theme. All 63 combinations can be explored.</p>';return}
 function count(spec){return scope.value?(spec.by_book[scope.value]||0):spec.inclusive}
 const ids=Object.entries(A.combinations.multi_lens_unit_ids_by_exact_mask).filter(([m])=>(Number(m)&mask)===mask).flatMap(([,list])=>list).filter(id=>!scope.value||id.startsWith(scope.value+':'));
 out.innerHTML='<h3>'+r.lenses.map(k=>safe(lensNames[k])).join(' + ')+'</h3><div class="crossstats"><div><b>'+count(r.registered)+'</b>with the registered vocabulary</div><div><b>'+count(r.short_seeds_removed)+'</b>after removing three ambiguous stems</div></div><p>These are lexical leads. A word can carry a different sense in a hymn, a debate or a medical maxim.</p>'+(ids.length?'<details><summary>Inspect '+ids.length+' multi-theme candidate IDs from the registered scan</summary><ul>'+ids.map(i=>'<li>'+safe(i)+'</li>').join('')+'</ul></details>':'')+'<a href="#methods/combinations">Read the permutation results and limits</a>'}
 controls.forEach(c=>c.onchange=render);scope.onchange=render;render();
}
function findingsPanel(panel){
 const items=[
 ...A.inquiries.map(q=>({type:'Open question',name:q.question,copy:q.topic+' · '+pretty(q.verse),body:q.anchor+' '+q.missing+' '+q.next_test,url:A.verses[q.verse]?.source_url})),
 ...A.readings.map(r=>({type:'Passage reading',name:pretty(r.id),copy:r.essence,body:r.anchor+' '+r.limit,url:path('texts',r.book)})),
 ...A.comparisons.map(e=>({type:title(e.status)+' comparison',name:pretty(e.s)+' · '+pretty(e.o),copy:e.comparison,body:e.anchor+' '+e.limit,url:edgeLink(e)})),
 ...A.reports.map(r=>({type:'Research report',name:r.title,copy:r.group,body:'',url:path('methods',r.id)}))];
 const kinds=[...new Set(items.map(i=>i.type))];
 panel.innerHTML='<h2>What has been read, proposed or left open?</h2><p>Search the recorded work by topic, Tamil phrase, author or passage. Open questions include the missing evidence and the next test.</p><div class="findtools"><label>Search the findings<input type="search" id="findwork" placeholder="Try breath, caste or measurement"></label><label>Kind of evidence<select id="kind"><option value="">All kinds</option>'+kinds.map(k=>'<option>'+safe(k)+'</option>').join('')+'</select></label></div><div id="worklist"></div>';
 const q=panel.querySelector('#findwork'),kind=panel.querySelector('#kind'),out=panel.querySelector('#worklist');
 function render(){const visible=items.filter(i=>(!kind.value||kind.value===i.type)&&matchesReading([i.name,i.copy,i.body].join(' '),q.value));out.innerHTML='<p role="status">'+visible.length+' records</p>'+kinds.map(k=>{const group=visible.filter(i=>i.type===k);return group.length?'<section><h3>'+safe(k)+' ('+group.length+')</h3>'+group.map(i=>'<details class="result"><summary>'+safe(i.name)+'</summary><p>'+safe(i.copy)+'</p><p>'+safe(i.body)+'</p><a href="'+safe(i.url)+'">'+(i.type==='Open question'?'Open Tamil edition':'Read the record')+'</a></details>').join('')+'</section>':''}).join('')}
 q.oninput=render;kind.onchange=render;render();
}
window.addEventListener('hashchange',route);route();
