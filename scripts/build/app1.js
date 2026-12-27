/* ===== bilingual offline app: all data embedded, no network calls ===== */
const LOCS = DATA.meta.locations, INDS = DATA.meta.indicators, AGEL = DATA.meta.ageLabels;
const NF = new Intl.NumberFormat('en-US');
function cfmt(n){ if(n===null) return '—'; const a=Math.abs(n); if(a>=1e9) return (n/1e9).toFixed(2)+(lang==='ar'?' مليار':'B'); if(a>=1e6) return (n/1e6).toFixed(1)+(lang==='ar'?' مليون':'M'); if(a>=1e3) return (n/1e3).toFixed(1)+'k'; return String(Math.round(n)); }
function fmt(n,d){ if(n===null||n===undefined||isNaN(n)) return '—'; const s=NF.format(Number(n).toFixed(d===undefined?0:d)); return '\u2066'+s+'\u2069'; }
function pct(n,d){ if(n===null||isNaN(n)) return '—'; const s=(n>0?'+':'')+Number(n).toFixed(d===undefined?1:d)+'%'; return '\u2066'+s+'\u2069'; }
function lname(id){ const l=LOCS[String(id)]; return l?(lang==='ar'?l.ar:l.en):String(id); }
function iname(id){ const i=INDS[String(id)]; return i?(lang==='ar'?i.ar:i.en):String(id); }
function iso(s){ return String(s).replace(/([-+]?\d[\d,\.]*%?)/g,'\u2066$1\u2069'); }
function agelabel(a){ const x=AGEL[String(a)]; return x?x[0]:String(a); }

const T = {
 ar:{ title:'سكان الأمم المتحدة: مصر والعالم — تحليل بيانات التوقعات السكانية 2024',
  nav:['نظرة عامة','السلاسل الزمنية','المقارنة','المحاكاة','التحليلات المرقّمة','المصادر والمنهج'],
  lang:'اللغة', defaultLang:'اللغة الافتراضية', saved:'محفوظة في هذا المتصفح',
  expl:'شرح مبسّط', what:'ما يقيسه', analogy:'تشبيه من الحياة', src:'من أين جاءت الأرقام', why:'لماذا يهم',
  year:'السنة', value:'القيمة', place:'المكان', indicator:'المؤشر', measured:'مقيس', projected:'إسقاط',
  series:'سلسلة', table:'جدول القيم', download:'تنزيل CSV', run:'تشغيل المحاكاة', result:'النتيجة',
  formula:'الصيغة بالأرقام', reverse:'حساب عكسي من هدف', target:'الهدف', analysis:'تحليل',
  search:'بحث في التحليلات', all:'الكل', assumption:'الافتراض', conclusion:'الاستنتاج', figures:'الأرقام المحسوبة' },
 en:{ title:'UN population: Egypt and the world — an analysis of World Population Prospects 2024',
  nav:['Overview','Series','Comparison','Simulation','Numbered analyses','Sources & method'],
  lang:'Language', defaultLang:'Default language', saved:'saved in this browser',
  expl:'Plain explanation', what:'What it measures', analogy:'Everyday analogy', src:'Where the numbers come from', why:'Why it matters',
  year:'Year', value:'Value', place:'Place', indicator:'Indicator', measured:'measured', projected:'projected',
  series:'Series', table:'Values table', download:'Download CSV', run:'Run simulation', result:'Result',
  formula:'Formula with the numbers', reverse:'Reverse calculation from a target', target:'Target', analysis:'Analysis',
  search:'Search the analyses', all:'All', assumption:'Assumption', conclusion:'Conclusion', figures:'Computed figures' }
};
const EX = {
 overview:{ ar:{what:'هذه الشاشة تعرض أربعة أرقام تحدد حجم مصر واتجاهها: عدد السكان، الخصوبة، العمر المتوقع، ونصيبها من سكان العالم.',analogy:'مثل لوحة عدادات السيارة: السرعة والوقود والحرارة في نظرة واحدة، والتفاصيل في الشاشات التالية.',src:'كل رقم مأخوذ من واجهة بيانات شعبة السكان بالأمم المتحدة (التوقعات السكانية 2024) كما نُزّلت في 26 ديسمبر 2026، والملفات الخام مرفقة في حزمة المصدر.',why:'لأن حجم السكان وتوزيعهم العمري يحددان الطلب على الغذاء والمياه والتعليم والوظائف والإسكان لعقود قادمة.'},
            en:{what:'This screen shows the four numbers that fix Egypt\'s size and direction: population, fertility, life expectancy and share of world population.',analogy:'Like a car dashboard: speed, fuel and temperature in one glance, with the details on the screens behind it.',src:'Every number comes from the UN Population Division Data Portal (World Population Prospects 2024) downloaded on 26 December 2026; the raw files are in the source package.',why:'Because the size and age of a population set the demand for food, water, schooling, jobs and housing for decades.'}},
 chart_pop:{ ar:{what:'خط عدد السكان من 1950 إلى 2100. الخط المتصل تقديرات مبنية على بيانات مقيسة، والخط المتقطع إسقاط.',analogy:'مثل مسار رحلة: الجزء الذي تحرّك فعلاً معروف، والجزء القادم خطة.',src:'المؤشر 49 (إجمالي السكان) من نفس الواجهة؛ الحقل EstimateMethod يحدد أين ينتهي التقدير ويبدأ الإسقاط.',why:'لأن الفارق بين 100 مليون و200 مليون يعني ضعف البنية التحتية المطلوبة.'},
            en:{what:'Population from 1950 to 2100. The solid line is the estimate built on measured data, the dashed line is the projection.',analogy:'Like a journey: the part already travelled is known, the part ahead is a plan.',src:'Indicator 49 (total population) from the same API; the EstimateMethod field marks where estimate ends and projection begins.',why:'Because the difference between 100 million and 200 million means double the infrastructure.'}},
 series:{ ar:{what:'سلسلة سنوية لمؤشر واحد في مكان واحد، مع جدول القيم وزر تنزيلها كملف CSV.',analogy:'مثل رسم بياني لدرجات الحرارة: سنة بسنة، لا متوسط واحد.',src:'السلسلة المختارة من الملفات الخام المنزّلة، بلا تعديل.',why:'لأن الاتجاه قد ينعكس داخل الفترة؛ المتوسط يخفي ذلك والخط يكشفه.'},
          en:{what:'A yearly series for one indicator in one place, with a values table and a CSV download.',analogy:'Like a temperature chart: year by year, not one average.',src:'The chosen series straight from the downloaded raw files, unmodified.',why:'Because a trend can reverse inside the period; an average hides that, a line shows it.'}},
 comparison:{ ar:{what:'مقارنة مكان واحد مع أماكن أخرى في سنة واحدة، وترتيبًا تنازليًا بالقيمة.',analogy:'مثل ترتيب الفرق في الدوري: نفس المقياس لكل فريق في نفس الجولة.',src:'نفس المؤشر ونفس السنة لكل مكان من الواجهة.',why:'لأن المقارنة تكشف ما لا يكشفه رقم واحد: هل مصر شاذة أم طبيعية في محيطها؟'},
              en:{what:'One place against others in a single year, plus a ranking by value.',analogy:'Like a league table: one measure for every team in the same round.',src:'The same indicator and year for every place, from the API.',why:'Because comparison shows what a single number cannot: is Egypt an outlier or typical for its region?'}},
 sim:{ ar:{what:'محاكاة تحسب مسار السكان من مكوّناته (مواليد، وفيات، هجرة) وتقارن الناتج بما تقوله البيانات، ثم تحسب عكسيًا من هدف تختاره.',analogy:'مثل ملء حوض ماء: الصنبور يزيد والمصرف ينقص، والمحاكاة تسأل: كم صنبورًا تحتاج للوصول إلى مستوى معين؟',src:'المدخلات كلها من الواجهة؛ كل ناتج موسوم: مقيس إذا جاء من سلسلة تقديرية، وإسقاط إذا نتج عن حساب.',why:'لأن السؤال العملي ليس "كم سنكون؟" بل "أي مكوّن يجب تغييره وبكم للوصول إلى هدف؟".'},
        en:{what:'A simulation builds population from its components (births, deaths, migration), compares the result with the data, then solves backwards from a target you choose.',analogy:'Like filling a bathtub: the tap adds and the drain removes; the simulation asks how many taps you need to reach a level.',src:'All inputs come from the API; every output is tagged: measured when it comes from an estimate series, projected when the calculation produced it.',why:'Because the practical question is not "how many will we be" but "which component must change, and by how much, to reach a target".'}},
 analyses:{ ar:{what:'كل تحليل مرقّم يعرض مؤشرًا ومكانًا وسنة وأرقامًا محسوبة، ثم الصيغة بالأرقام المعوّضة، ثم الافتراض، ثم استنتاجًا مبنيًا على تلك الأرقام وحدها.',analogy:'مثل ورقة حساب مكتوبة: كل سطر يوضح من أين جاء الرقم وكيف خرجت النتيجة.',src:'الحسابات كلها من السلاسل الخام المنزّلة؛ لا رقم مكتوب يدويًا.',why:'لأن التحليل الذي لا تُرى أرقامه لا يمكن التحقق منه ولا تصحيحه.'},
             en:{what:'Each numbered analysis gives an indicator, a place, a year and the computed figures, then the formula with the numbers substituted, the assumption, and a conclusion drawn from those numbers alone.',analogy:'Like a written calculation sheet: every line shows where a number came from and how the result followed.',src:'All figures are computed from the downloaded raw series; nothing is typed in by hand.',why:'Because an analysis whose numbers you cannot see cannot be checked or corrected.'}},
 sources:{ ar:{what:'مصدر البيانات وسنده القانوني وطريقة الحساب والحدود المعروفة.',analogy:'مثل ملصق المكونات على علبة طعام: ما بداخلها ومن صنعها وتاريخها.',src:'الترخيص كما نشرته شعبة السكان، والاستشهاد كما تطلبه.',why:'لأن معرفة المصدر والترخيص شرط لاستخدام الأرقام في عمل جدّي، ومعرفة الحدود تمنع الاستنتاج الخاطئ.'},
            en:{what:'The data source, its licence, the method used here and the known limits.',analogy:'Like the ingredients label on a food package: what is inside, who made it, and when.',src:'The licence as the Population Division publishes it and the citation it asks for.',why:'Because citing the source and licence is a condition of serious use, and knowing the limits prevents wrong conclusions.'}}
};
let lang = 'ar';
function t(k){ return T[lang][k]; }
function expl(k){ const e=EX[k]&&EX[k][lang]; if(!e) return ''; return '<details><summary>'+t('expl')+'</summary><div class="ex"><p><b>'+t('what')+':</b> '+e.what+'</p><p><b>'+t('analogy')+':</b> '+e.analogy+'</p><p><b>'+t('src')+':</b> '+e.src+'</p><p><b>'+t('why')+':</b> '+e.why+'</p></div></details>'; }

/* ---------- data access ---------- */
function key(ind,loc,v){ return ind+'|'+loc+'|'+(v||0); }
function ser(ind,loc,v,sex,age){ const s=(DATA.series[key(ind,loc,v)]||{})[(sex||3)+','+(age||188)]; if(!s) return []; return Object.keys(s).map(Number).sort((a,b)=>a-b).map(y=>[y,s[y]]); }
function met(ind,loc,v,sex,age){ const s=(DATA.methods[key(ind,loc,v)]||{})[(sex||3)+','+(age||188)]; return s||{}; }
function valAt(ind,loc,y,v,sex,age){ const s=ser(ind,loc,v,sex,age); const f=s.filter(p=>p[0]===y); return f.length?f[0][1]:null; }
function projStart(ind,loc,v,sex,age){ const m=met(ind,loc,v,sex,age); const ys=Object.keys(m).map(Number).sort((a,b)=>a-b); for(const y of ys){ if(m[y]===3) return y; } return null; }

/* ---------- charts (hand-written SVG) ---------- */
function lineChart(lines,opt){
  opt=opt||{}; const W=opt.w||820,H=opt.h||300,ml=64,mr=16,mt=14,mb=34;
  let xs=[],ys=[];
  lines.forEach(l=>l.pts.forEach(p=>{xs.push(p[0]);ys.push(p[1]);}));
  if(!xs.length) return '<p class="sub">—</p>';
  const x0=Math.min.apply(null,xs),x1=Math.max.apply(null,xs);
  let y0=Math.min.apply(null,ys),y1=Math.max.apply(null,ys);
  if(opt.y0!==undefined) y0=opt.y0; if(opt.y1!==undefined) y1=opt.y1;
  const pad=(y1-y0)*0.08||1; y0=y0-pad; y1=y1+pad;
  const X=y=>ml+(x1===x0?0:(y-x0)/(x1-x0))*(W-ml-mr);
  const Y=v=>H-mb-(v-y0)/(y1-y0)*(H-mt-mb);
  let g='';
  for(let i=0;i<=4;i++){ const v=y0+(y1-y0)*i/4; g+='<line x1="'+ml+'" y1="'+Y(v).toFixed(1)+'" x2="'+(W-mr)+'" y2="'+Y(v).toFixed(1)+'" stroke="#e8e8e2"/><text x="'+(ml-6)+'" y="'+(Y(v)+4).toFixed(1)+'" font-size="10" fill="#666" text-anchor="end">'+(opt.compact?cfmt(v):fmt(v,opt.ydec===undefined?0:opt.ydec))+'</text>'; }
  const step=Math.max(1,Math.round((x1-x0)/(opt.xticks||8)/5)*5);
  for(let y=x0;y<=x1;y+=step){ g+='<text x="'+X(y).toFixed(1)+'" y="'+(H-mb+16)+'" font-size="10" fill="#666" text-anchor="middle">'+y+'</text>'; }
  let paths='';
  lines.forEach((l,ix)=>{ const d=l.pts.map((p,i)=>(i?'L':'M')+X(p[0]).toFixed(1)+','+Y(p[1]).toFixed(1)).join(' ');
    paths+='<path d="'+d+'" fill="none" stroke="'+(l.color||['#0b6b5f','#b45309','#2b6cb0','#6b46c1','#9b2c2c'][ix%5])+'" stroke-width="'+(l.width||2)+'"'+(l.dash?' stroke-dasharray="5,4"':'')+'/>'; });
  const leg=lines.map((l,ix)=>'<span><i style="background:'+(l.color||['#0b6b5f','#b45309','#2b6cb0','#6b46c1','#9b2c2c'][ix%5])+'"></i>'+l.label+'</span>').join('');
  return '<div class="legend">'+leg+'</div><svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+paths+'</svg>';
}
function barChart(items,opt){
  opt=opt||{}; const W=opt.w||820,rowH=24,ml=150,mr=70,mt=10;
  const H=mt+items.length*rowH+20; const max=Math.max.apply(null,items.map(i=>Math.abs(i.v)))||1;
  let g='';
  items.forEach((it,i)=>{ const y=mt+i*rowH, w=(Math.abs(it.v)/max)*(W-ml-mr);
    g+='<text x="'+(ml-8)+'" y="'+(y+14)+'" font-size="12" text-anchor="end" fill="#333">'+it.label+'</text>';
    g+='<rect x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="16" fill="'+(it.color||'#0b6b5f')+'" opacity="'+(it.hl?1:0.55)+'"/>';
    g+='<text x="'+(ml+w+6)+'" y="'+(y+13)+'" font-size="11" fill="#333">'+fmt(it.v,opt.dec||0)+'</text>'; });
  return '<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
}
function pyramid(loc,y){
  const rows=[]; for(const a of [7,71,76,67,75,57,62,63,64,69,66,68,60,72,73,58,61,65,74,70,59]){
    const m=valAt(46,loc,y,0,1,a), f=valAt(46,loc,y,0,2,a);
    if(m!==null||f!==null) rows.push([a,m||0,f||0]);
  }
  const W=820,H=rows.length*22+30,cx=W/2,max=Math.max.apply(null,rows.map(r=>Math.max(r[1],r[2])))||1;
  let g='';
  rows.forEach((r,i)=>{ const y=10+i*22, wm=(r[1]/max)*(cx-70), wf=(r[2]/max)*(cx-70);
    g+='<rect x="'+(cx-6-wm)+'" y="'+y+'" width="'+wm+'" height="16" fill="#2b6cb0" opacity=".8"/>';
    g+='<rect x="'+(cx+6)+'" y="'+y+'" width="'+wf+'" height="16" fill="#b45309" opacity=".8"/>';
    g+='<rect x="'+(cx-24)+'" y="'+(y+1)+'" width="48" height="14" fill="#fff" opacity=".9"/><text x="'+cx+'" y="'+(y+12)+'" font-size="10" text-anchor="middle" fill="#333">'+agelabel(r[0])+'</text>'; });
  return '<div class="legend"><span><i style="background:#2b6cb0"></i>'+(lang==='ar'?'ذكور':'Male')+'</span><span><i style="background:#b45309"></i>'+(lang==='ar'?'إناث':'Female')+'</span></div><svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
}
