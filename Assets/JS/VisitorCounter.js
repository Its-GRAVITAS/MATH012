// Visitors of this site only: GoatCounter counts every visit under the path /MATH012/ (see index.html)
(function(){
  var el=document.getElementById('visits'),u='https://its-gravitas.goatcounter.com/counter/%2FMATH012%2F.json';
  function get(q){
    return fetch(u+q).then(function(r){return r.ok?r.json():(r.status===404?{count:'0'}:null)}).then(function(d){return d&&d.count?d.count:null});
  }
  function show(){
    var t=new Date(),day=t.getUTCFullYear()+'-'+String(t.getUTCMonth()+1).padStart(2,'0')+'-'+String(t.getUTCDate()).padStart(2,'0');
    Promise.all([get('?start='+day),get('')]).then(function(v){
      el.textContent=(v[0]!=null?v[0]:'—')+' today · '+(v[1]!=null?v[1]:'—')+' visitors in total';
    }).catch(function(){});
  }
  show();
})();
