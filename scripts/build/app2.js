/* ---------- screens ---------- */
function kpi(v,k){ return '<div class="kpi"><div class="v">'+v+'</div><div class="k">'+k+'</div></div>'; }
function screenOverview(){
  const e24=valAt(49,818,2024), w24=valAt(49,900,2024), tfr=valAt(19,818,2024), e0=valAt(61,818,2024), med=valAt(67,818,2024);
  let h='<section class="card"><h2>'+(lang==='ar'?'مصر في أربعة أرقام':'Egypt in four numbers')+'</h2>';
  h+='<div class="kpis">'+kpi(fmt(e24), (lang==='ar'?'سكان مصر 2024':'Egypt population 2024'))+kpi((e24/w24*100).toFixed(2)+'%',(lang==='ar'?'نصيب مصر من سكان العالم':'Share of world population'))+kpi(fmt(tfr,3),(lang==='ar'?'معدل الخصوبة الكلي 2024':'Total fertility rate 2024'))+kpi(fmt(e0,1),(lang==='ar'?'توقع الحياة عند الميلاد':'Life expectancy at birth'))+kpi(fmt(med,1),(lang==='ar'?'العمر الوسيط':'Median age'))+'</div>';
  h+=expl('overview')+'</section>';
  h+='<section class="card"><h2>'+(lang==='ar'?'مسار السكان':'Population path')+'</h2>';
  h+=lineChart([{label:(lang==='ar'?'مصر':'Egypt'),pts:ser(49,818),color:'#0b6b5f'},{label:(lang==='ar'?'شمال أفريقيا':'Northern Africa'),pts:ser(49,912),color:'#b45309'},{label:(lang==='ar'?'أفريقيا':'Africa'),pts:ser(49,903),color:'#2b6cb0'}],{h:300,compact:1,w:820});
  h+=expl('chart_pop')+'</section>';
  h+='<section class="card"><h3>'+(lang==='ar'?'نصيب مصر من سكان العالم (٪)':'Egypt share of world population (%)')+'</h3>'+lineChart([{label:(lang==='ar'?'النصيب':'Share'),pts:ser(49,818).map(p=>{const w=valAt(49,900,p[0]);return [p[0],w?p[1]/w*100:null];}).filter(p=>p[1]!==null),color:'#6b46c1'}],{h:220,ydec:2,xticks:6})+'</section>';
  h+='<section class="card"><div class="grid2"><div><h3>'+(lang==='ar'?'الخصوبة':'Fertility')+'</h3>'+lineChart([{label:(lang==='ar'?'مصر':'Egypt'),pts:ser(19,818)},{label:(lang==='ar'?'شمال أفريقيا':'Northern Africa'),pts:ser(19,912),color:'#b45309'},{label:(lang==='ar'?'العالم':'World'),pts:ser(19,900),color:'#2b6cb0'}],{h:230,ydec:1,xticks:4,w:520})+'</div><div><h3>'+(lang==='ar'?'توقع الحياة':'Life expectancy')+'</h3>'+lineChart([{label:(lang==='ar'?'مصر':'Egypt'),pts:ser(61,818)},{label:(lang==='ar'?'شمال أفريقيا':'Northern Africa'),pts:ser(61,912),color:'#b45309'},{label:(lang==='ar'?'العالم':'World'),pts:ser(61,900),color:'#2b6cb0'}],{h:230,ydec:0,xticks:4,w:520})+'</div></div>';
  h+=expl('series')+'</section>';
  h+='<section class="card"><h3>'+(lang==='ar'?'هرم مصر العمري 2024':'Egypt age pyramid 2024')+'</h3>'+pyramid(818,2024)+expl('series')+'</section>';
  return h;
}
let selLoc=818, selInd=49;
function screenSeries(){
  const locs=Object.keys(LOCS).map(Number).sort((a,b)=>a-b);
  const inds=Object.keys(INDS).map(Number).sort((a,b)=>a-b).filter(i=>ser(i,selLoc).length>0);
  let h='<section class="card"><h2>'+(lang==='ar'?'السلاسل الزمنية':'Time series')+'</h2><div class="controls">';
  h+='<label>'+t('place')+': <select id="sl" onchange="selLoc=+this.value;render()">'+locs.map(l=>'<option value="'+l+'"'+(l===selLoc?' selected':'')+'>'+lname(l)+'</option>').join('')+'</select></label>';
  h+='<label>'+t('indicator')+': <select id="si" onchange="selInd=+this.value;render()">'+inds.map(i=>'<option value="'+i+'"'+(i===selInd?' selected':'')+'>'+iname(i)+'</option>').join('')+'</select></label>';
  h+='<button class="act ghost" onclick="dlCSV()">'+t('download')+'</button></div>';
  const s=ser(selInd,selLoc), ps=projStart(selInd,selLoc);
  const est=s.filter(p=>ps===null||p[0]<ps), pr=s.filter(p=>ps!==null&&p[0]>=ps);
  const lines=[{label:(lang==='ar'?'تقدير':'Estimate'),pts:est,color:'#0b6b5f'}];
  if(pr.length) lines.push({label:(lang==='ar'?'إسقاط':'Projection'),pts:pr,color:'#b45309',dash:1});
  h+=lineChart(lines,{h:320,ydec:(selInd===19?2:0),compact:(selInd!==19)});
  h+='<div class="sub">'+(lang==='ar'?'آخر سنة تقديرية: ':'Last estimated year: ')+(ps?ps-1:'—')+' · '+(lang==='ar'?'أول سنة إسقاط: ':'First projected year: ')+(ps||'—')+'</div>';
  h+=expl('series');
  h+='<h3>'+t('table')+'</h3><div class="scroll"><table><thead><tr><th>'+t('year')+'</th><th>'+t('value')+'</th><th>'+(lang==='ar'?'الطريقة':'Method')+'</th></tr></thead><tbody>';
  const m=met(selInd,selLoc);
  s.slice().reverse().forEach(p=>{ h+='<tr><td>'+p[0]+'</td><td>'+fmt(p[1],2)+'</td><td><span class="tag '+(m[p[0]]===3?'p':'m')+'">'+(m[p[0]]===3?t('projected'):t('measured'))+'</span></td></tr>'; });
  h+='</tbody></table></div></section>';
  return h;
}
function dlCSV(){
  const s=ser(selInd,selLoc), m=met(selInd,selLoc);
  let csv='year,value,method\n'+s.map(p=>p[0]+','+p[1]+','+(m[p[0]]===3?'projection':'estimate')).join('\n');
  const a=document.createElement('a'); a.href='data:text/csv;charset=utf-8,'+encodeURIComponent(csv);
  a.download='unpd_'+selInd+'_'+selLoc+'.csv'; a.click();
}
let cmpInd=19, cmpYear=2024;
function screenComparison(){
  const all=[818,434,729,376,275,400,682,784,414,634,512,48,368,760,422,887,12,504,788,478,706,262,174,792,300,196,900,903,912,922,947];
  const inds=[19,61,67,86,49,54].filter(i=>ser(i,818).length>0);
  let h='<section class="card"><h2>'+(lang==='ar'?'المقارنة':'Comparison')+'</h2><div class="controls">';
  h+='<label>'+t('indicator')+': <select onchange="cmpInd=+this.value;render()">'+inds.map(i=>'<option value="'+i+'"'+(i===cmpInd?' selected':'')+'>'+iname(i)+'</option>').join('')+'</select></label>';
  h+='<label>'+t('year')+': <select onchange="cmpYear=+this.value;render()">'+[1950,2000,2024,2050,2100].map(y=>'<option'+(y===cmpYear?' selected':'')+'>'+y+'</option>').join('')+'</select></label></div>';
  const items=all.map(l=>({id:l,v:valAt(cmpInd,l,cmpYear),label:lname(l)})).filter(x=>x.v!==null).sort((a,b)=>b.v-a.v);
  h+=barChart(items.map((x,i)=>({label:x.label,v:x.v,hl:x.id===818,color:x.id===818?'#0b6b5f':(i%2?'#7aa8a0':'#9dbfb8')})),{dec:(cmpInd===19?2:0)});
  h+=expl('comparison');
  h+='<h3>'+t('table')+'</h3><div class="scroll"><table><thead><tr><th>#</th><th>'+t('place')+'</th><th>'+iname(cmpInd)+' '+cmpYear+'</th></tr></thead><tbody>';
  items.forEach((x,i)=>{ h+='<tr'+(x.id===818?' style="font-weight:700"':'')+'><td>'+(i+1)+'</td><td>'+x.label+'</td><td>'+fmt(x.v,2)+'</td></tr>'; });
  h+='</tbody></table></div></section>';
  return h;
}
