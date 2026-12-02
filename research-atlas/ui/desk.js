
const register=new Map(A.readings.map(r=>[r.book,r]));
const editions=[
 {id:'within',title:'Where does the sacred live?',short:'The divine within',lead:'Two poets turn inward. One finds a reason to care for the body. The other finds a reason to question caste. What changes in the world when the divine is found within?',pair:['tirumanthiram','siddhar'],word:'உடம்பு',gloss:'body',caption:'In Tirumanthiram 725 the body changes, in the speaker’s eyes, from something despised to a dwelling worth tending.',conclusion:'Read the final action in each passage. In one, it is care for the body. In the other, it is the undoing of a social distinction. The shared inward turn leads to two different obligations.',third:'prabandham',follow:'A third poet addresses his own mind and asks it to bow at a temple. How does a place change what inward devotion means?'},
 {id:'medicine',title:'What counts as medicine?',short:'The meaning of medicine',lead:'A physician investigates. A lover looks kindly. A king is asked to feed people. What does it mean to offer a remedy in each of these settings?',pair:['kural','ainthinai_ezhupathu'],word:'மருந்து',gloss:'medicine',caption:'In Ainthinai Ezhupathu 5, the remedy the speaker asks for is a look of kindness.',conclusion:'The maxim orders a sequence of inquiry. The lyric makes another person’s attention the remedy. Reading the speaker and the addressee changes what a medical vocabulary can support.',third:'manimekalai',follow:'In Manimekalai the remedy is food. Follow the begging bowl into a conversation about what a king can do for people in prison.'}
];
const bookName=id=>books[id]||title(id);
function passageCard(book){
 const r=register.get(book);
 return '<article class="passage"><small>'+safe(r.genre)+'</small><h3>'+safe(bookName(book))+'</h3><div class="refid">'+safe(r.id)+'</div><blockquote lang="ta">'+safe(r.anchor)+'</blockquote><p>'+safe(r.essence)+'</p><details><summary>How far does this reading go?</summary><p>'+safe(r.limit)+'</p></details><div class="passlinks"><a href="'+safe(r.source_url)+'">Tamil edition</a><a href="'+path('coverage',book)+'">Corpus counts</a></div></article>';
}
function desk(id){
 const e=editions.find(x=>x.id===id)||editions[0];
 main.innerHTML=shell('<div class="folio"><nav class="ednav" aria-label="Featured inquiries">'+editions.map(x=>'<a '+(e===x?'aria-current="page"':'')+' href="'+path('desk',x.id)+'">'+safe(x.short)+'</a>').join('')+'</nav><div class="opener"><div><div class="kicker">A comparative reading</div><h1>'+e.title+'</h1><p>'+e.lead+'</p></div><figure><span lang="ta">'+e.word+'</span><em>'+e.gloss+'</em><figcaption>'+e.caption+'</figcaption></figure></div><section><div class="spreadhead"><h2>Read the passages together</h2><a href="'+path('parallel',e.pair.join('~'))+'">Choose another pairing</a></div><div class="twopages">'+e.pair.map(passageCard).join('')+'</div></section><section class="turn"><h2>What connects them?</h2><p>'+e.conclusion+'</p><p>'+e.follow+'</p><a href="'+path('parallel',[e.pair[0],e.third].join('~'))+'">Bring '+safe(bookName(e.third))+' into the comparison</a></section><div class="edfoot"><a href="#texts">Browse all '+register.size+' texts</a><a href="#evidence">Explore the science comparisons</a><a href="#methods/readers">How the Tamil readers were evaluated</a></div></div>');
}
function options(selected){return A.readings.map(r=>'<option value="'+safe(r.book)+'" '+(r.book===selected?'selected':'')+'>'+safe(bookName(r.book))+'</option>').join('')}
function parallel(id){
 const names=id.split('~'), pair=names.length===2&&names.every(x=>register.has(x))?names:editions[0].pair;
 main.innerHTML=shell('<div class="folio"><a href="#desk">Reading desk</a><h1>Facing pages</h1><p class="standfirst">Choose two passages. Read the Tamil phrases first, then compare who speaks, what changes and what each reading can support.</p><div class="twopages">'+pair.map((b,i)=>'<section><label class="picklabel">'+(i?'Second':'First')+' text <select data-side="'+i+'">'+options(b)+'</select></label>'+passageCard(b)+'</section>').join('')+'</div><p><a href="#texts">Search for another passage</a></p></div>');
 main.querySelectorAll('[data-side]').forEach(s=>s.onchange=()=>{const next=pair.slice();next[Number(s.dataset.side)]=s.value;location.hash=path('parallel',next.join('~'))});
}
const shelves=[
 ['Sangam anthologies & idylls','ainkurunuru akananuru kalittokai kuruntokai natrinai paripadal patitruppattu pattupattu purananuru'],
 ['The eighteen shorter works','acharakkovai ainthinai_aimpathu ainthinai_ezhupathu elathi iniyavai_narpathu innaa_narpathu kainnilai kalavazhi_narpathu kar_narpathu kural muthumozhikkanchi naladiyar nanmanikkadigai pazhamozhi_nanooru sirupanchamoolam thinaimalai_nootraimpathu thinaimozhi_aimpathu thirikadugam'],
 ['Epics','civaka_cintamani kundalakesi manimekalai naga_kumara_kaviyam neelakesi silappathikaram soolamani udayana_kumara_kaviyam valayapathi yasodhara_kaviyam'],
 ['Siddhar & devotional collections','siddhar tirumanthiram thirumurai thiruppugazh tiruvasagam prabandham'],
 ['Grammar & other wisdom texts','tholkappiyam avvaiyar']
];
const tamilNames='ஆசாரக்கோவை ஐங்குறுநூறு ஐந்திணைஐம்பது ஐந்திணைஎழுபது அகநானூறு ஔவையார் சீவகசிந்தாமணி ஏலாதி இனியவைநாற்பது இன்னாநாற்பது கைந்நிலை களவழிநாற்பது கலித்தொகை கார்நாற்பது குண்டலகேசி திருக்குறள் குறுந்தொகை மணிமேகலை முதுமொழிக்காஞ்சி நாககுமாரகாவியம் நாலடியார் நான்மணிக்கடிகை நற்றிணை நீலகேசி பரிபாடல் பதிற்றுப்பத்து பத்துப்பாட்டு பழமொழிநானூறு பிரபந்தம் புறநானூறு சித்தர் சிலப்பதிகாரம் சிறுபஞ்சமூலம் சூளாமணி திணைமாலைநூற்றைம்பது திணைமொழிஐம்பது திரிகடுகம் திருமுறை திருப்புகழ் தொல்காப்பியம் திருமந்திரம் திருவாசகம் உதயணகுமாரகாவியம் வளையாபதி யசோதரகாவியம்'.split(' ');
const labels=Object.fromEntries('acharakkovai ainkurunuru ainthinai_aimpathu ainthinai_ezhupathu akananuru avvaiyar civaka_cintamani elathi iniyavai_narpathu innaa_narpathu kainnilai kalavazhi_narpathu kalittokai kar_narpathu kundalakesi kural kuruntokai manimekalai muthumozhikkanchi naga_kumara_kaviyam naladiyar nanmanikkadigai natrinai neelakesi paripadal patitruppattu pattupattu pazhamozhi_nanooru prabandham purananuru siddhar silappathikaram sirupanchamoolam soolamani thinaimalai_nootraimpathu thinaimozhi_aimpathu thirikadugam thirumurai thiruppugazh tholkappiyam tirumanthiram tiruvasagam udayana_kumara_kaviyam valayapathi yasodhara_kaviyam'.split(' ').map((k,i)=>[k,tamilNames[i]]));
function matchesReading(text, input){
 const query=input.trim().normalize().toLowerCase();
 const index=text.normalize().toLowerCase();
 if(index.includes(query))return true;
 // A final short u may drop before a case suffix, as in உடம்பு / உடம்பினுக்.
 return /^[\u0B80-\u0BFF]{4,}ு$/u.test(query)&&index.includes(query.slice(0,-1));
}
function textIndex(id){
 const selected=register.get(id);
 if(selected){
 const connected=A.comparisons.filter(e=>[e.s,e.o].some(n=>n.startsWith(id+':')));
 main.innerHTML=shell('<div class="folio"><a href="#texts">Text index</a><h1>'+safe(bookName(id))+'</h1><p class="bookta" lang="ta">'+safe(labels[id]||'')+'</p><div class="booklayout">'+passageCard(id)+'<section><h2>Connections in the atlas</h2><p>'+connected.length+' published comparisons involve this corpus group.</p>'+connected.map(edgeRow).join('')+'<a href="'+path('parallel',[id,id==='siddhar'?'tirumanthiram':'siddhar'].join('~'))+'">Compare passages side by side</a></section></div></div>');return}
 main.innerHTML=shell('<div class="folio"><div class="kicker">Tamil Research Atlas</div><h1>Text index</h1><p class="standfirst">Find a text by collection, or search the Tamil phrases and English notes in the '+register.size+' selected readings. Each entry opens its edition and its published connections.</p><div class="findtools"><label>Search the readings<input id="findtext" type="search" placeholder="Try உடம்பு, medicine or Sivavakkiyam"></label><label>Collection<select id="shelf"><option value="">All collections</option>'+shelves.map(([s])=>'<option>'+safe(s)+'</option>').join('')+'</select></label></div><p id="foundtotal" role="status"></p><div id="foundbooks"></div></div>');
 const q=main.querySelector('#findtext'),filter=main.querySelector('#shelf');
 function render(){const groups=shelves.map(([s,ids])=>[s,ids.split(' ').map(b=>register.get(b)).filter(r=>r&&(!filter.value||filter.value===s)&&matchesReading([r.id,bookName(r.book),labels[r.book],r.genre,r.anchor,r.essence,r.limit].join(' '),q.value))]);const total=groups.reduce((n,g)=>n+g[1].length,0);main.querySelector('#foundtotal').textContent=total+' of '+register.size+' readings';main.querySelector('#foundbooks').innerHTML=total?groups.filter(g=>g[1].length).map(([s,rs])=>'<section class="shelf"><h2>'+safe(s)+'</h2><div>'+rs.map(r=>'<a href="'+path('texts',r.book)+'"><strong>'+safe(bookName(r.book))+'</strong><span lang="ta">'+safe(labels[r.book]||r.anchor)+'</span></a>').join('')+'</div></section>').join(''):'<p>Try a shorter phrase or choose all collections.</p>'}
 q.oninput=render;filter.onchange=render;render();
}

