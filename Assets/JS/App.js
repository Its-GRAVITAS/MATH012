// MATH012 Study: lessons view, search, chapter filter, bookmarks and language switch.
// L (lessons) comes from LessonsData.js and EN (English translations) from EnglishTranslations.js.

let LANG="ar";try{LANG=localStorage.getItem("math012lang")==="en"?"en":"ar"}catch(e){}
const tr=s=>LANG==="en"&&EN[s]||s;
const escT=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
// Translate the Arabic text inside a diagram: its text nodes and its aria-label
const NB=x=>x.replace(/[\u2066\u2069]/g,"");  // captions carry invisible direction marks; look translations up without them
const trFig=h=>LANG==="en"?h.replace(/>([^<>]*[؀-ۿ][^<>]*)</g,(a,x)=>">"+(EN[NB(x)]?escT(EN[NB(x)]):x)+"<").replace(/aria-label="([^"]*[؀-ۿ][^"]*)"/g,(a,x)=>`aria-label="${EN[NB(x)]?esc(EN[NB(x)]):x}"`):h;
const CHS=[5,6,7,9,10,11,12,13];
let marks=new Set(),st={ch:"all",only:"all",q:""},expanded=false;
try{const v=JSON.parse(localStorage.getItem("math012marks")||"[]");if(Array.isArray(v))marks=new Set(v.filter(x=>typeof x==="string"))}catch(e){}
function save(){try{localStorage.setItem("math012marks",JSON.stringify([...marks]))}catch(e){}}
const $=id=>document.getElementById(id);
const esc=s=>String(tr(s)).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;").replace(/'/g,"&#39;");
const m=s=>"\\("+esc(s)+"\\)";           // pure latex
// A key formula made of several parts (separated by ",\ " or ",\quad" or ";\quad") shows one part per line, so it fits on a phone
const D=s=>{const parts=s.split(/[,;]\\(?:quad|\s)\s*/);return "\\["+esc(parts.length>1?"\\begin{gathered}"+parts.join("\\\\")+"\\end{gathered}":s)+"\\]"};
// In Arabic text, keep each run of math/English (like "(−3/5, −4/5)" or "x = 2") in its own left-to-right island,
// or the browser lays its numbers out right-to-left and they come out reversed. Math between $..$ is left alone.
const RUN=/[A-Za-z0-9\u0370-\u03FF\[|√−+(⟨][^\u0600-\u06FF،$]*/g;
function iso(s){
  if(LANG!=="ar"||!/[\u0600-\u06FF]/.test(s))return s;
  return s.split(/(\$[^$]*\$)/).map((p,i)=>i%2?p:p.replace(RUN,r=>{
    let c=r,h="",tl="";const n=(x,ch)=>x.split(ch).length-1;
    while(c&&(" .,;:(،".includes(c.slice(-1))||(c.slice(-1)===")"&&n(c,")")>n(c,"(")))){tl=c.slice(-1)+tl;c=c.slice(0,-1)}
    while(c&&c[0]==="("&&n(c,"(")>n(c,")")){h+="(";c=c.slice(1)}
    return /[A-Za-z0-9\u0370-\u03FF]/.test(c)?h+"\u2066"+c+"\u2069"+tl:r})).join("");
}
const t=s=>escT(iso(tr(s))).replace(/"/g,"&quot;").replace(/'/g,"&#39;"); // text with $..$
const LA=()=>LANG==="ar"?' lang="ar"':""; // Arabic text is marked as Arabic for screen readers
const BM='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 3h12v18l-6-4.5L6 21z"/></svg>';

// Render the math with KaTeX. If KaTeX never loads, stop trying after about 6 seconds and keep the plain text.
function render(el,tries=0){
  if(!window.renderMathInElement){if(tries<50)setTimeout(()=>render(el,tries+1),120);return}
  fit(el);
  renderMathInElement(el,{delimiters:[{left:"\\[",right:"\\]",display:true},{left:"\\(",right:"\\)",display:false},{left:"$",right:"$",display:false}],throwOnError:false,ignoredTags:["script","noscript","style","textarea","pre","option"]});
  markScroll(el);
  // the math fonts finish loading after this, and they change the width: check again once they are in
  if(document.fonts)document.fonts.ready.then(()=>{fit(el);markScroll(el)});
}
// On a small screen a diagram shrinks, so its labels would be tiny: keep them at least 10px tall (at most 1.6× their size)
function fit(root){
  root.querySelectorAll("svg.dg,svg.plot").forEach(svg=>{
    const vb=svg.viewBox.baseVal,w=svg.getBoundingClientRect().width;if(!vb||!vb.width||!w)return;
    const k=w/vb.width;
    svg.querySelectorAll("text").forEach(tx=>{
      if(!tx.dataset.fs)tx.dataset.fs=parseFloat(getComputedStyle(tx).fontSize)||12;
      const base=+tx.dataset.fs,need=Math.min(Math.max(base,10/k),base*1.6);
      tx.style.fontSize=need>base+0.1?need+"px":"";
      // a bigger label must still fit inside the drawing, or it gets cut at the edge
      if(tx.style.fontSize){try{const b=tx.getBBox(),over=Math.max(vb.x-b.x,b.x+b.width-(vb.x+vb.width),0);
        if(over>0){const f=Math.max(base,need*(1-over/b.width));tx.style.fontSize=f>base+0.1?f+"px":""}}catch(e){}}
    });
    // axis numbers that would run into each other on a narrow screen: show every other one
    try{const tk=[...svg.querySelectorAll("text.tk")];tk.forEach(e=>e.style.visibility="");
      const rows={};tk.forEach(e=>{const k=e.getAttribute("y");(rows[k]=rows[k]||[]).push(e)});
      Object.values(rows).forEach(r=>{if(r.length<3)return;r.sort((a,b)=>a.getBBox().x-b.getBBox().x);let last=null;
        r.forEach(e=>{const b=e.getBBox();if(last&&b.x<last.x+last.width+6)e.style.visibility="hidden";else last=b})});
      const cols={};tk.forEach(e=>{const k=e.getAttribute("x");(cols[k]=cols[k]||[]).push(e)});
      Object.values(cols).forEach(r=>{if(r.length<3)return;r.sort((a,b)=>a.getBBox().y-b.getBBox().y);let last=null;
        r.forEach(e=>{const b=e.getBBox();if(last&&b.y<last.y+last.height-1)e.style.visibility="hidden";else last=b})})}catch(e){}
  });
}
// Anything that is wider than the screen (the values table, a long matrix) scrolls sideways: show that it does
function markScroll(root){
  root.querySelectorAll(".tw,.ws .eq,.fs .fm,.mi>div,.tf").forEach(e=>e.classList.toggle("scrolls",e.scrollWidth>e.clientWidth+2));
}
document.addEventListener("scroll",e=>{const x=e.target;if(x.classList&&x.classList.contains("scrolls"))x.classList.toggle("end",x.scrollLeft+x.clientWidth>=x.scrollWidth-2)},true);
let rz;addEventListener("resize",()=>{clearTimeout(rz);rz=setTimeout(()=>document.querySelectorAll(".les[open]").forEach(d=>{fit(d);markScroll(d)}),150)});
function seg(id,items,key){
  const el=$(id);el.innerHTML=items.map(([v,l])=>`<button type="button" data-v="${v}" aria-pressed="${String(st[key])===String(v)}">${l}</button>`).join("");
  el.onclick=e=>{const b=e.target.closest("button");if(!b)return;st[key]=b.dataset.v;[...el.children].forEach(x=>x.setAttribute("aria-pressed",x===b));draw()};
}
const TABLE=[["\\theta","\\sin","\\cos","\\tan","\\csc","\\sec","\\cot"],
["0","0","1","0","-","1","-"],
["30^\\circ=\\frac\\pi6","\\frac12","\\frac{\\sqrt3}2","\\frac{\\sqrt3}3","2","\\frac{2\\sqrt3}3","\\sqrt3"],
["45^\\circ=\\frac\\pi4","\\frac{\\sqrt2}2","\\frac{\\sqrt2}2","1","\\sqrt2","\\sqrt2","1"],
["60^\\circ=\\frac\\pi3","\\frac{\\sqrt3}2","\\frac12","\\sqrt3","\\frac{2\\sqrt3}3","2","\\frac{\\sqrt3}3"],
["90^\\circ=\\frac\\pi2","1","0","-","1","-","0"]];
function table(){return `<p class="swipe">Swipe the table sideways to see every column →</p><div class="tw"><table class="vt"><tr>${TABLE[0].map(x=>`<th>${m(x)}</th>`).join("")}</tr>${TABLE.slice(1).map(r=>`<tr>${r.map(x=>`<td>${x==="-"?'<span class="und">undefined</span>':m(x)}</td>`).join("")}</tr>`).join("")}</table></div>`}
function lesson(l){
  const R={
    o:i=>`<p class="cn ar"${LA()}>${t(l.ov[i])}</p>`,
    i:i=>{const r=l.info[i];return `<li><span><b>${esc(r[0])}:</b> ${t(r[1])}${r[2]?` <span class="ar in"${LA()}>${t(r[2])}</span>`:""}</span></li>`},
    k:i=>{const r=l.key[i];return `<div class="fs"><b>${esc(r[0])}</b><div class="fm">${D(r[1])}</div>${r[2]?`<i class="ar"${LA()}>${t(r[2])}</i>`:""}</div>`},
    s:i=>`<li><span${LA()}>${t(l.steps[i])}</span></li>`,
    f:i=>trFig((l.dg||[])[i]),g:i=>(l.gs||[])[i],
    e:i=>{const e=l.ex[i];return `<div class="we"><p class="wq"><em>Example</em>${t(e.q)}</p>${(e.s&&e.s.length)?`<div class="sol"><span class="sl">Solution</span>${e.s.map(s=>`<div class="ws"><div class="eq">${s[0][0]==="§"?`<span class="tx">${t(s[0].slice(1))}</span>`:m("\\displaystyle "+s[0])}</div>${s[1]?`<div class="cm ar"${LA()}>${t(s[1])}</div>`:""}</div>`).join("")}</div>`:""}${e.a?`<div class="wa">${m("\\boxed{\\displaystyle "+e.a+"}")}</div>`:""}</div>`},
    m:i=>{const x=l.mist[i];return `<div class="mi"><div class="w">✗ ${m(x[0])}</div><div class="r">✓ ${m(x[1])}</div><div class="ar"${LA()}>${t(x[2])}</div></div>`},
    d:i=>{const x=l.diff[i];return `<div class="tip ar"${LA()}><b>${t(x[0])}</b>${t(x[1])}</div>`},
    T:()=>table()};
  const W={i:x=>`<ol class="stp inf">${x}</ol>`,s:x=>`<ol class="stp">${x}</ol>`,k:x=>`<div class="fsh">${x}</div>`,f:x=>`<div class="pls">${x}</div>`,m:x=>`<div class="mis">${x}</div>`};
  const grp=c=>c==="g"?"f":c;let b=l.intro?`<div class="ovw ar"${LA()}><b>${LANG==="en"?"Overview":"نظرة عامة"}</b><p>${t(l.intro)}</p></div>`:"",cur=null,buf="";
  const flush=()=>{if(cur!==null)b+=(W[cur]||(x=>x))(buf);buf=""};
  for(const [c,i] of l.flow){const gc=grp(c);if(gc!==cur||!W[gc]){flush();cur=gc}buf+=R[c](i)}
  flush();
  const mk=marks.has(l.s);
  return `<details class="les${mk?" mkd":""}" data-s="${esc(l.s)}"><summary><span class="lt">${esc(l.s)} · ${esc(l.t)}</span><span class="la ar" lang="ar">${esc(l.ar)}</span><span class="lr"><button type="button" class="mk" aria-label="Mark for review" aria-pressed="${mk}">${BM}</button><i class="chev" aria-hidden="true"></i></span></summary><div class="lb fl">${b}</div></details>`;
}

// Search looks only at the text a student reads (Arabic and English), not at field names or LaTeX commands
const plain=s=>s.replace(/\\[a-zA-Z]+/g," ").replace(/[${}^_\\]/g," ");
function hay(l){
  const out=[l.s,l.t,l.ar];
  const walk=o=>{if(typeof o==="string"){out.push(o);if(EN[o])out.push(EN[o])}else if(Array.isArray(o))o.forEach(walk)};
  ["intro","ov","info","key","steps","mist","diff"].forEach(k=>walk(l[k]));
  (l.ex||[]).forEach(e=>{walk(e.q);walk(e.a);walk(e.s)});
  (l.dg||[]).forEach(h=>(h.match(/>[^<>]+</g)||[]).forEach(x=>walk(x.slice(1,-1))));
  return plain(out.filter(Boolean).join(" ")).replace(/\s+/g," ").toLowerCase();
}
const HAY=Object.fromEntries(L.map(l=>[l.s,hay(l)]));
function lessons(){
  const q=plain(st.q).trim().replace(/\s+/g," ").toLowerCase();
  return L.filter(l=>(st.ch==="all"||l.ch==st.ch)&&(st.only==="all"||marks.has(l.s))&&(!q||HAY[l.s].includes(q)));
}
function group(ls){
  let o="";for(const c of CHS){const g=ls.filter(l=>l.ch==c);if(!g.length)continue;
  o+=`<div class="grp"><h2>Chapter ${c}</h2><span>${g.length} lesson${g.length>1?"s":""}</span></div>${g.map(lesson).join("")}`}
  return o;
}
function stats(ls){
  $("n").textContent=ls.length;$("nl").textContent=ls.length===1?"lesson":"lessons";
  const per=CHS.map(c=>[c,ls.filter(l=>l.ch==c).length]).filter(x=>x[1]);
  $("mix").innerHTML=per.map(([c,k])=>`<i class="c${c}" style="flex:${k}"></i>`).join("");
  $("legend").innerHTML=per.map(([c,k])=>`<span class="dot c${c}">Ch ${c} · ${k}</span>`).join("");
}
// The Summary page: for each lesson the formulas to know, what to understand, and what comes in the exam
let VIEW="lessons";try{VIEW=localStorage.getItem("math012view")==="summary"?"summary":"lessons"}catch(e){}
function summary(){
  const X=LANG==="ar"?"في الاختبار":"In the exam";
  // consecutive formulas share one grid, consecutive diagrams one row; diagrams come from the full lesson
  const body=(s,fl)=>{const l=L.find(x=>x.s===s)||{};let h="",run=null,buf=[];
    const out=()=>{if(buf.length)h+=run==="f"?`<div class="fsh">${buf.join("")}</div>`:`<div class="pls">${buf.join("")}</div>`;buf=[];run=null;};
    fl.forEach(([k,a,b])=>{
      if(k==="f"||k==="d"){if(run!==k)out();run=k;
        buf.push(k==="f"?`<div class="fs"><b>${esc(a)}</b><div class="fm">${D(b)}</div></div>`:(a==="f"?trFig((l.dg||[])[b]):(l.gs||[])[b])||"");return;}
      out();h+=k==="p"?`<p class="ov ar"${LA()}>${t(a)}</p>`:`<div class="tip ar"${LA()}><b>${X}</b>${t(a)}</div>`;});
    out();return h;};
  return S.filter(c=>st.ch==="all"||c.ch==st.ch).map(c=>`<div class="grp"><h2>Chapter ${c.ch} · ${esc(c.t)}</h2><span>${c.parts.length} lesson${c.parts.length>1?"s":""}</span></div>`+
    c.parts.map(p=>`<section class="sp"><h3><span>${esc(p.s)}</span>${esc(p.t)}</h3>${body(p.s,p.flow)}</section>`).join("")).join("");
}
function draw(){
  const sm=VIEW==="summary";
  [...$("mode").children].forEach(b=>b.setAttribute("aria-pressed",b.dataset.v===VIEW));
  $("revrow").hidden=sm;$("srow").hidden=sm;$("gbar").hidden=sm;
  $("h1").textContent=sm?"Summary":"Lessons";
  if(sm){
    const n=S.filter(c=>st.ch==="all"||c.ch==st.ch).reduce((a,c)=>a+c.parts.length,0);
    $("sub").textContent=`The whole course on one page: the formulas to know, what to understand, and the kinds of questions that come in the exam, all from the lecture notes.`;
    $("n").textContent=n;$("nl").textContent=n===1?"lesson":"lessons";
    const per=CHS.map(c=>[c,(S.find(x=>x.ch==c)||{parts:[]}).parts.length]).filter(x=>x[1]&&(st.ch==="all"||x[0]==st.ch));
    $("mix").innerHTML=per.map(([c,k])=>`<i class="c${c}" style="flex:${k}"></i>`).join("");
    $("legend").innerHTML=per.map(([c,k])=>`<span class="dot c${c}">Ch ${c} · ${k}</span>`).join("");
    const out=$("out");out.innerHTML=summary();render(out);return;
  }
  const ls=lessons(),out=$("out");
  $("clrw").hidden=!marks.size;$("mnote").hidden=!!marks.size;
  $("sub").textContent=`Every lesson from the lecture notes with ${LANG==="en"?"an English":"an Arabic"} explanation, formulas, worked examples and common mistakes.`;
  stats(ls);
  out.innerHTML=group(ls)||`<p class="empty">${st.only==="marked"?"No marked lessons yet.":"Nothing matches your search."}</p>`;
  expanded=false;$("gall").textContent="Expand all";
}

seg("ch",[["all","All"],...CHS.map(c=>[c,c])],"ch");
seg("only",[["all","All"],["marked","Marked"]],"only");
$("q").oninput=e=>{st.q=e.target.value;draw()};
let arm=0;$("clr").onclick=()=>{const b=$("clr");if(!arm){arm=1;b.classList.add("arm");b.textContent="Tap again to clear";setTimeout(()=>{arm=0;b.classList.remove("arm");b.textContent="Clear all marked"},2500);return}arm=0;marks.clear();save();b.classList.remove("arm");b.textContent="Clear all marked";draw()};
// Expand all opens only the lessons shown now (the chosen chapter, filter and search)
$("gall").onclick=()=>{expanded=!expanded;document.querySelectorAll(".les").forEach(d=>d.open=expanded);$("gall").textContent=expanded?"Collapse all":"Expand all"};
$("out").addEventListener("toggle",e=>{const d=e.target;if(d.classList&&d.classList.contains("les")&&d.open&&!d.dataset.r){d.dataset.r=1;render(d)}},true);
$("out").addEventListener("click",e=>{
  const mk=e.target.closest(".mk");
  if(mk){e.preventDefault();e.stopPropagation();const d=mk.closest(".les"),s=d.dataset.s;marks.has(s)?marks.delete(s):marks.add(s);save();const on=marks.has(s);mk.setAttribute("aria-pressed",on);d.classList.toggle("mkd",on);$("clrw").hidden=!marks.size;$("mnote").hidden=!!marks.size;if(st.only==="marked"&&!on)draw()}
});
function setLang(v){LANG=v;try{localStorage.setItem("math012lang",v)}catch(e){}
  document.body.classList.toggle("lng-en",v==="en");$("lang").textContent=v==="en"?"عربي":"English";$("lang").setAttribute("lang",v==="en"?"ar":"en")}
$("lang").onclick=()=>{const open=[...document.querySelectorAll(".les[open]")].map(d=>d.dataset.s);setLang(LANG==="en"?"ar":"en");draw();
  document.querySelectorAll(".les").forEach(d=>{if(open.includes(d.dataset.s))d.open=true})};
$("mode").onclick=e=>{const b=e.target.closest("button");if(!b||b.dataset.v===VIEW)return;VIEW=b.dataset.v;try{localStorage.setItem("math012view",VIEW)}catch(e){}draw();scrollTo(0,0)};
setLang(LANG);
draw();
