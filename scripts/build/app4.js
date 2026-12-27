/* ---------- analyses ---------- */
const SECS={s1:['حجم السكان والنمو','Population size and growth'],s2:['البنية العمرية والإعالة','Age structure and dependency'],s3:['الخصوبة','Fertility'],s4:['الوفيات وتوقع الحياة','Mortality and life expectancy'],s5:['الهجرة','Migration'],s6:['الإسقاطات والسيناريوهات','Projections and variants'],s7:['مصر والدول العربية','Egypt and the Arab states'],s8:['مصر والأقاليم والعالم','Egypt, regions and the world'],s9:['مؤشرات مشتقة','Derived indicators']};
let anQ='';
function screenAnalyses(){
  const items=ANALYSES.items;
  let h='<section class="card"><h2>'+(lang==='ar'?'التحليلات المرقّمة':'Numbered analyses')+' ('+items.length+')</h2>';
  h+='<div class="controls"><input type="search" placeholder="'+t('search')+'" value="'+anQ+'" oninput="anQ=this.value;render()" style="min-width:260px"></div>'+expl('analyses')+'</section>';
  const secs=Object.keys(SECS);
  secs.forEach(sc=>{
    const list=items.filter(a=>a.sec===sc && (!anQ || (a[lang].title+' '+a[lang].conclusion+' '+a[lang].formula).toLowerCase().indexOf(anQ.toLowerCase())>=0));
    if(!list.length) return;
    h+='<section class="card"><h2>'+(lang==='ar'?SECS[sc][0]:SECS[sc][1])+' ('+list.length+')</h2>';
    list.forEach(a=>{ const o=a[lang];
      h+='<div class="an"><div><span class="no">#'+a.id+'</span> <b>'+iso(o.title)+'</b></div>';
      h+='<div class="sub">'+t('indicator')+': '+o.indicator+' · '+t('place')+': '+o.place+' · '+t('year')+': '+a.year+' · <span class="tag '+(a.method===3?'p':'m')+'">'+(a.method===3?t('projected'):(a.method===2?t('measured'):'—'))+'</span></div>';
      const vi=(lang==='ar'?2:1);
      h+='<table><thead><tr><th>'+t('figures')+'</th><th>'+t('value')+'</th></tr></thead><tbody>'+o.figures.map(f=>'<tr><td>'+iso(f[0])+'</td><td>'+iso(f[vi])+'</td></tr>').join('')+'</tbody></table>';
      h+='<div class="fml">'+iso(o.formula)+'</div>';
      h+='<div><span class="lb">'+t('assumption')+':</span> '+iso(o.assumption)+'</div>';
      h+='<div><span class="lb">'+t('conclusion')+':</span> '+iso(o.conclusion)+'</div></div>';
    });
    h+='</section>';
  });
  return h;
}
/* ---------- sources ---------- */
function screenSources(){
  const S=DATA.meta.source;
  const nSeries=Object.keys(DATA.series).length;
  let h='<section class="card"><h2>'+(lang==='ar'?'المصدر والمنهج':'Source and method')+'</h2>';
  h+='<p><b>'+(lang==='ar'?'المصدر:':'Source:')+'</b> '+S.name+' — <span dir="ltr">'+S.api+'</span></p>';
  h+='<p><b>'+(lang==='ar'?'الاستشهاد المطلوب:':'Required citation:')+'</b> <span dir="ltr">'+S.citation+'</span></p>';
  h+='<p><b>'+(lang==='ar'?'الترخيص كما نُشر:':'Licence as published:')+'</b> <span dir="ltr">'+S.licence+'</span></p>';
  h+='<p><b>'+(lang==='ar'?'تاريخ التنزيل:':'Downloaded:')+'</b> 2026-12-26 · <b>'+(lang==='ar'?'الملفات الخام:':'Raw files:')+'</b> 629 CSV · <b>'+(lang==='ar'?'السلاسل المدمجة:':'Embedded series:')+'</b> '+nSeries+'</p>';
  h+='<p class="sub">'+(lang==='ar'?'الواجهة تتطلب رمز Bearer؛ استُخدم رمز صادر بالبريد إلى  عبر نموذج Generate Token في البوابة. لا يجري التطبيق أي اتصال شبكي عند التشغيل.':'The API requires a Bearer token; the token was issued by email to  through the portal\'s Generate Token form. The app makes no network call at run time.')+'</p>';
  h+='<h3>'+(lang==='ar'?'نقاط البيانات التي يجب معرفتها':'Data points you must know')+'</h3><ul>';
  h+=['<b>2018 '+(lang==='ar'?'حد الإسقاط في الواجهة':'projection boundary in the API')+':</b> '+(lang==='ar'?'حقل EstimateMethod يوسم السنوات من 2018 كإسقاط لمصر، مع أن تقديرات 2024 تصل رسميًا إلى 2023. التطبيق يتبع الحقل كما هو ويقول ذلك.':'The EstimateMethod field labels years from 2018 as Projection for Egypt, although the 2024 estimates nominally run to 2023. The app follows the field as published and says so.'),
      '<b>'+(lang==='ar'?'الأعداد الكسرية':'Fractional totals')+':</b> '+(lang==='ar'?'إجمالي الجنسين يظهر بكسور (مثل 116,538,257.5) لأنه متوسط الذكور والإناث، وليس خطأ تقريب.':'Both-sexes totals carry fractions (e.g. 116,538,257.5) because they average male and female, not a rounding error.'),
      '<b>'+(lang==='ar'?'لا يوجد تجميع "الإقليم العربي" في المصدر':'No "Arab region" aggregate in the source')+':</b> '+(lang==='ar'?'كل رقم عربي إقليمي في هذا التطبيق محسوب بجمع 22 دولة عضو في جامعة الدول العربية، وموسوم كذلك، وليس رقمًا رسميًا.':'Every Arab-region figure here is computed by summing the 22 Arab League member states, is labelled as such, and is not an official figure.'),
      '<b>'+(lang==='ar'?'سلاسل ناقصة':'Missing series')+':</b> '+(lang==='ar'?'بعض المؤشرات غير متاحة لكل الأماكن (مثل 66 و84 و85)؛ التحليلات التي تحتاجها لم تُنشأ بدلًا من تقديرها.':'Some indicators are not available for every place (e.g. 66, 84, 85); analyses that need them were not created rather than estimated.'),
      '<b>'+(lang==='ar'?'البنية العمرية الخمسية':'Five-year age structure')+':</b> '+(lang==='ar'?'متاحة هنا لخمسة أماكن فقط وسبع سنوات (1950، 1980، 2000، 2024، 2050، 2075، 2100).':'Available here for five places only and seven years (1950, 1980, 2000, 2024, 2050, 2075, 2100).')].map(x=>'<li>'+x+'</li>').join('');
  h+='</ul>';
  h+='<h3>'+(lang==='ar'?'المنهج':'Method')+'</h3><p class="sub">'+(lang==='ar'?'نُزّلت كل سلسلة من نقطة data/indicators/{indicator}/locations/{location}/start/{y1}/end/{y2} بصيغة CSV، ثم حُوّلت إلى JSON بلا تعديل للقيم. كل تحليل يُحسب في وقت البناء من هذه الملفات، ويُدمج نصه وأرقامه في هذا الملف. المحاكاة تُحسب داخل المتصفح من نفس الأرقام.':'Each series was downloaded from data/indicators/{indicator}/locations/{location}/start/{y1}/end/{y2} as CSV, then converted to JSON without changing any value. Every analysis is computed at build time from those files and its text and figures are embedded in this file. The simulations are computed in the browser from the same numbers.')+'</p>';
  h+=expl('sources')+'</section>';
  return h;
}
/* ---------- router ---------- */
let screen=0;
const SCREENS=[screenOverview,screenSeries,screenComparison,screenSim,screenAnalyses,screenSources];
function setLang(l){ lang=l; localStorage.setItem('unpd-lang',l); document.documentElement.lang=l; document.documentElement.dir=(l==='ar'?'rtl':'ltr'); render(); }
function render(){
  document.getElementById('ttl').textContent=t('title');
  document.getElementById('langlbl').textContent=t('lang')+':';
  document.getElementById('btn-ar').className=(lang==='ar'?'on':''); document.getElementById('btn-en').className=(lang==='en'?'on':'');
  document.getElementById('nav').innerHTML=T[lang].nav.map((n,i)=>'<button class="'+(i===screen?'on':'')+'" onclick="screen='+i+';render();window.scrollTo(0,0)">'+n+'</button>').join('');
  document.getElementById('view').innerHTML=SCREENS[screen]();
  document.getElementById('foot').textContent=(lang==='ar'?'بيانات شعبة السكان بالأمم المتحدة، التوقعات السكانية 2024، CC BY 3.0 IGO. هذا الملف يعمل بلا إنترنت.':'UN Population Division data, World Population Prospects 2024, CC BY 3.0 IGO. This file works offline.');
}
(function init(){
  const saved=localStorage.getItem('unpd-lang');
  lang=saved||'ar';
  document.documentElement.lang=lang; document.documentElement.dir=(lang==='ar'?'rtl':'ltr');
  render();
})();
