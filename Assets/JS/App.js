let LANG="ar";try{LANG=localStorage.getItem("math012lang")||"ar"}catch(e){}
const tr=s=>LANG==="en"&&EN[s]||s;
const escT=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
const trFig=h=>LANG==="en"?h.replace(/>([^<>]*[\u0600-\u06FF][^<>]*)</g,(a,x)=>">"+(EN[x]?escT(EN[x]):x)+"<"):h;
const CH={5:"#ff6a3d",6:"#f2b84b",7:"#6fb3ff",9:"#7ee0a8",10:"#c79bff",11:"#ff8fb1",12:"#5fd4d0",13:"#e8e07a"};
const CHS=[5,6,7,9,10,11,12,13];
const SECS=["Overview","Key formulas","Steps","Graphs","Worked examples","Common mistakes","Don't confuse","Practice"];
let marks=new Set(),st={mode:"lessons",ch:"all",only:"all",q:"",les:"all",hide:"show"};
try{marks=new Set(JSON.parse(localStorage.getItem("math012marks")||"[]"))}catch(e){}
function save(){try{localStorage.setItem("math012marks",JSON.stringify([...marks]))}catch(e){}}
const $=id=>document.getElementById(id);
const esc=s=>String(tr(s)).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
const m=s=>"\\("+esc(s)+"\\)";           // pure latex
const D=s=>"\\["+esc(s.includes(",\\ ")?"\\begin{gathered}"+s.split(",\\ ").join("\\\\")+"\\end{gathered}":s)+"\\]";
const t=s=>esc(s);                        // text with $..$
const BM='<svg viewBox="0 0 24 24"><path d="M6 3h12v18l-6-4.5L6 21z"/></svg>';
function render(el){
  if(!window.renderMathInElement){setTimeout(()=>render(el),120);return}
  renderMathInElement(el,{delimiters:[{left:"\\[",right:"\\]",display:true},{left:"\\(",right:"\\)",display:false},{left:"$",right:"$",display:false}],throwOnError:false,ignoredTags:["script","noscript","style","textarea","pre","option"]});
}
function seg(id,items,key,cb){
  const el=$(id);el.innerHTML=items.map(([v,l])=>`<button type="button" data-v="${v}" aria-pressed="${String(st[key])===String(v)}">${l}</button>`).join("");
  el.onclick=e=>{const b=e.target.closest("button");if(!b)return;st[key]=b.dataset.v;[...el.children].forEach(x=>x.setAttribute("aria-pressed",x===b));cb&&cb();draw()};
}
const TABLE=[["\\theta","\\sin","\\cos","\\tan","\\csc","\\sec","\\cot"],
["0","0","1","0","-","1","-"],
["30^\\circ=\\frac\\pi6","\\frac12","\\frac{\\sqrt3}2","\\frac{\\sqrt3}3","2","\\frac{2\\sqrt3}3","\\sqrt3"],
["45^\\circ=\\frac\\pi4","\\frac{\\sqrt2}2","\\frac{\\sqrt2}2","1","\\sqrt2","\\sqrt2","1"],
["60^\\circ=\\frac\\pi3","\\frac{\\sqrt3}2","\\frac12","\\sqrt3","\\frac{2\\sqrt3}3","2","\\frac{\\sqrt3}3"],
["90^\\circ=\\frac\\pi2","1","0","-","1","-","0"]];
function table(){return `<div class="tw"><table class="vt"><tr>${TABLE[0].map(x=>`<th>${m(x)}</th>`).join("")}</tr>${TABLE.slice(1).map(r=>`<tr>${r.map(x=>`<td>${x==="-"?'<span style="color:var(--mute)">undefined</span>':m(x)}</td>`).join("")}</tr>`).join("")}</table></div>`}
function lesson(l){
  const figs=[...(l.dg||[]),...(l.gs||[])],nd=(l.dg||[]).length;
  const R={
    o:i=>`<p class="cn ar">${t(l.ov[i])}</p>`,
    i:i=>{const r=l.info[i];return `<li><span><b>${esc(r[0])}:</b> ${t(r[1])}${r[2]?` <span class="ar in">${t(r[2])}</span>`:""}</span></li>`},
    k:i=>{const r=l.key[i];return `<div class="fs"><b>${esc(r[0])}</b><div class="fm">${D(r[1])}</div>${r[2]?`<i class="ar">${t(r[2])}</i>`:""}</div>`},
    s:i=>`<li><span>${t(l.steps[i])}</span></li>`,
    f:i=>trFig((l.dg||[])[i]),g:i=>(l.gs||[])[i],
    e:i=>{const e=l.ex[i];return `<div class="we"><p class="wq"><em>Example</em>${t(e.q)}</p>${(e.s&&e.s.length)?`<div class="sol"><span class="sl">Solution</span>${e.s.map(s=>`<div class="ws"><div class="eq">${s[0][0]==="§"?`<span class="tx">${t(s[0].slice(1))}</span>`:m("\\displaystyle "+s[0])}</div>${s[1]?`<div class="cm ar">${t(s[1])}</div>`:""}</div>`).join("")}</div>`:""}${e.a?`<div class="wa">${m("\\boxed{\\displaystyle "+e.a+"}")}</div>`:""}</div>`},
    m:i=>{const x=l.mist[i];return `<div class="mi"><div class="w">✗ ${m(x[0])}</div><div class="r">✓ ${m(x[1])}</div><div class="ar">${t(x[2])}</div></div>`},
    d:i=>{const x=l.diff[i];return `<div class="tip ar"><b>${t(x[0])}</b>${t(x[1])}</div>`},
    T:()=>table()};
  const W={i:x=>`<ol class="stp inf">${x}</ol>`,s:x=>`<ol class="stp">${x}</ol>`,k:x=>`<div class="fsh">${x}</div>`,f:x=>`<div class="pls">${x}</div>`,g:x=>`<div class="pls">${x}</div>`,m:x=>`<div class="mis">${x}</div>`};
  const grp=c=>c==="g"?"f":c;let b=l.intro?`<div class="ovw ar"><b>${LANG==="en"?"Overview":"نظرة عامة"}</b><p>${t(l.intro)}</p></div>`:"",cur=null,buf="";
  const flush=()=>{if(cur!==null)b+=(W[cur]||(x=>x))(buf);buf=""};
  for(const [c,i] of l.flow){const gc=grp(c);if(gc!==cur||!W[gc]){flush();cur=gc}buf+=R[c](i)}
  flush();
  
  const mk=marks.has(l.s);
  return `<details class="les${mk?" mkd":""}" data-s="${l.s}"><summary><span class="lt">${l.s} · ${esc(l.t)}</span><span class="la ar">${t(l.ar)}</span><span class="lr"><button type="button" class="mk" aria-label="Mark for review" aria-pressed="${mk}">${BM}</button><i class="chev"></i></span></summary><div class="lb fl">${b}</div></details>`;
}
const hay=l=>(l.s+" "+JSON.stringify(l,(k,v)=>["dg","gs","flow","g"].includes(k)?undefined:(typeof v==="string"&&EN[v]?v+" "+EN[v]:v))).toLowerCase();
const HAY=Object.fromEntries(L.map(l=>[l.s,hay(l)]));
function lessons(){
  const q=st.q.trim().toLowerCase();
  return L.filter(l=>(st.ch==="all"||l.ch==st.ch)&&(st.mode!=="lessons"||st.only==="all"||marks.has(l.s))&&(st.mode==="practice"||!q||HAY[l.s].includes(q))&&(st.mode!=="practice"||st.les==="all"||l.s===st.les));
}
function group(ls,fn,unit){
  let o="";for(const c of CHS){const g=ls.filter(l=>l.ch==c);if(!g.length)continue;const html=fn(g);if(!html.n)continue;
  o+=`<div class="grp"><h2>Chapter ${c}</h2><span>${html.n} ${unit}${html.n>1?"s":""}</span></div>${html.h}`}
  return o;
}
function shuf(n,seed){const a=[...Array(n).keys()];let s=seed;for(let i=n-1;i>0;i--){s=(s*9301+49297)%233280;const j=Math.floor(s/233280*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function hash(str){let h=7;for(const c of str)h=(h*31+c.charCodeAt(0))%100000;return h}
function qcard(l,x,i){
  const ord=x.a!=null?shuf(x.o.length,hash(x.q)):[...x.o.keys()];
  const ops=x.o.length?`<div class="ops">${ord.map((k,j)=>`<button type="button" class="op" data-k="${k}"><span>${"abcde"[j]}</span><span>${m("\\displaystyle "+x.o[k])}</span></button>`).join("")}</div>`:`<button type="button" class="rev">Show answer</button>`;
  return `<div class="card qc" data-a="${x.a==null?"":x.a}"><div class="meta"><span class="pg">${l.s}</span><span>Q${i+1}</span></div><p class="qq">${t(x.q)}</p>${ops}<div class="qa ar" hidden></div><template>${x.w?t(x.w):""}</template></div>`;
}
function stats(ls,count,unit,f){
  $("n").textContent=count;$("nl").textContent=unit;f=f||(l=>1);
  const per=CHS.map(c=>[c,ls.filter(l=>l.ch==c).reduce((a,l)=>a+f(l),0)]).filter(x=>x[1]);
  $("mix").innerHTML=per.map(([c,k])=>`<i style="flex:${k};background:${CH[c]}"></i>`).join("");
  $("legend").innerHTML=per.map(([c,k])=>`<span class="dot" style="--c:${CH[c]}">Ch ${c} · ${k}</span>`).join("");
}
function draw(){
  const ls=lessons(),out=$("out"),q=st.q.trim().toLowerCase();
  $("revrow").hidden=st.mode!=="lessons";$("hiderow").hidden=st.mode!=="formulas";$("lesrow").hidden=st.mode!=="practice";$("gbar").hidden=st.mode!=="lessons";
  $("clrw").hidden=!marks.size;$("mnote").hidden=!!marks.size;
  document.body.classList.toggle("hf",st.mode==="formulas"&&st.hide==="hide");
  const hint=$("hint");hint.hidden=true;
  if(st.mode==="lessons"){
    $("h1").textContent="Lessons";$("sub").textContent=LANG==="en"?"Every lesson from the lecture notes with an English explanation, formulas, worked examples and common mistakes.":"Every lesson from the lecture notes with an Arabic explanation, formulas, worked examples and common mistakes.";
    stats(ls,ls.length,ls.length===1?"lesson":"lessons");
    out.innerHTML=group(ls,g=>({n:g.length,h:g.map(lesson).join("")}),"lesson")||`<p class="empty">${st.only==="marked"?"No marked lessons yet.":"Nothing matches your search."}</p>`;
    $("gall").textContent="Expand all";
  }else if(st.mode==="formulas"){
    $("h1").textContent="Formulas";$("sub").textContent="Every key formula and rule from the notes. Hide the formulas to test yourself, then tap a card to reveal it.";
    let tot=0;const fl=l=>[...l.info.map(r=>[r[0],r[1],r[2],1]),...l.key].filter(r=>!q||(r.join(" ")+" "+l.t).toLowerCase().includes(q));
    out.innerHTML=group(ls,g=>{const cards=g.flatMap(l=>fl(l).map(r=>`<div class="card fc"><div class="meta"><span class="pg">${l.s}</span><span>${esc(l.t)}</span></div><p class="en">${esc(r[0])}</p>${r[3]?`<div class="tr ti">${t(r[1])}</div>`:`<div class="tr">${D(r[1])}</div>`}${r[2]?`<p class="exar ar">${t(r[2])}</p>`:""}</div>`));tot+=cards.length;return{n:cards.length,h:`<div class="grid">${cards.join("")}</div>`}},"formula")||`<p class="empty">Nothing matches your search.</p>`;
    stats(ls,tot,"formulas",l=>fl(l).length);
    if(st.hide==="hide"){hint.hidden=false;hint.textContent="Formulas hidden. Try to remember each one, then tap the card to reveal it."}
    render(out);
  }else{
    $("h1").textContent="Practice";$("sub").textContent="The multiple-choice and written questions from the lectures. Pick an answer to check it.";
    let tot=0;
    out.innerHTML=group(ls,g=>{const cs=g.flatMap(l=>l.qs.map((x,i)=>[l,x,i]).filter(([l,x])=>!q||(x.q+" "+x.o.join(" ")+" "+l.t).toLowerCase().includes(q)).map(([l,x,i])=>qcard(l,x,i)));tot+=cs.length;return{n:cs.length,h:`<div class="grid">${cs.join("")}</div>`}},"question")||`<p class="empty">No questions here.</p>`;
    stats(ls,tot,"questions",l=>l.qs.length);
    render(out);
  }
}
function setMode(v){st.mode="lessons";draw()}

seg("ch",[["all","All"],...CHS.map(c=>[c,c])],"ch",()=>{st.les="all";lesf()});
function lesf(){seg("lesf",[["all","All"],...L.filter(l=>(st.ch==="all"||l.ch==st.ch)&&l.qs.length).map(l=>[l.s,l.s])],"les")}
lesf();
seg("only",[["all","All"],["marked","Marked"]],"only");
seg("hide",[["show","Show"],["hide","Hide"]],"hide");
$("q").oninput=e=>{st.q=e.target.value;draw()};
let arm=0;$("clr").onclick=()=>{const b=$("clr");if(!arm){arm=1;b.classList.add("arm");b.textContent="Tap again to clear";setTimeout(()=>{arm=0;b.classList.remove("arm");b.textContent="Clear marked"},2500);return}arm=0;marks.clear();save();b.classList.remove("arm");b.textContent="Clear marked";draw()};
$("gall").onclick=()=>{const ds=[...document.querySelectorAll(".les")];const open=$("gall").textContent==="Expand all";ds.forEach(d=>d.open=open);$("gall").textContent=open?"Collapse all":"Expand all"};
$("out").addEventListener("toggle",e=>{const d=e.target;if(d.classList&&d.classList.contains("les")&&d.open&&!d.dataset.r){d.dataset.r=1;render(d)}},true);
$("out").addEventListener("click",e=>{
  const mk=e.target.closest(".mk");
  if(mk){e.preventDefault();e.stopPropagation();const d=mk.closest(".les"),s=d.dataset.s;marks.has(s)?marks.delete(s):marks.add(s);save();const on=marks.has(s);mk.setAttribute("aria-pressed",on);d.classList.toggle("mkd",on);$("clrw").hidden=!marks.size;$("mnote").hidden=!!marks.size;if(st.only==="marked"&&!on)draw();return}
  const go=e.target.closest(".goq");if(go){st.ch=L.find(l=>l.s===go.dataset.l).ch;seg("ch",[["all","All"],...CHS.map(c=>[c,c])],"ch",()=>{st.les="all";lesf()});st.les=go.dataset.l;lesf();st.q="";$("q").value="";setMode("practice");return}
  const fc=e.target.closest(".fc");if(fc&&st.hide==="hide"){fc.classList.toggle("open");return}
  const op=e.target.closest(".op"),rv=e.target.closest(".rev");
  if(op||rv){const c=(op||rv).closest(".qc"),qa=c.querySelector(".qa"),w=c.querySelector("template").innerHTML,a=c.dataset.a;
    if(a===""){if(op){c.querySelectorAll(".op").forEach(x=>x.classList.remove("no"));op.classList.add("no");op.style.borderColor="var(--hover)";op.style.background="var(--hover)"}
      qa.className="qa ar nf";qa.innerHTML="الإجابة النهائية مو مكتوبة في ملفات المحاضرة، فما نقدر نأكد لك الصح. حلّه بنفسك على طريقة الأمثلة اللي في الدرس.";qa.hidden=false;return}
    if(rv){qa.className="qa ar";qa.innerHTML=w;qa.hidden=false;render(qa);return}
    c.querySelectorAll(".op").forEach(x=>{x.classList.remove("ok","no");if(x.dataset.k===a)x.classList.add("ok")});
    if(op&&op.dataset.k!==a)op.classList.add("no");
    qa.className="qa ar";qa.innerHTML=(op&&op.dataset.k===a?"✓ صح! ":"✗ الإجابة الصحيحة باللون الأخضر. ")+w;qa.hidden=false;render(qa)}
});
function setLang(v){LANG=v;try{localStorage.setItem("math012lang",v)}catch(e){}
  document.body.classList.toggle("lng-en",v==="en");$("lang").textContent=v==="en"?"عربي":"English";$("lang").setAttribute("lang",v==="en"?"ar":"en")}
$("lang").onclick=()=>{const open=[...document.querySelectorAll(".les[open]")].map(d=>d.dataset.s);setLang(LANG==="en"?"ar":"en");draw();
  document.querySelectorAll(".les").forEach(d=>{if(open.includes(d.dataset.s))d.open=true})};
setLang(LANG);
st.mode="lessons";draw();
