/* ---------- simulations ---------- */
function tag(m){ return '<span class="tag '+(m==='p'?'p':'m')+'">'+(m==='p'?t('projected'):t('measured'))+'</span>'; }
function simOut(rows){ return '<table><thead><tr><th>'+(lang==='ar'?'المخرج':'Output')+'</th><th>'+t('value')+'</th><th>'+(lang==='ar'?'الوسم':'Tag')+'</th></tr></thead><tbody>'+rows.map(r=>'<tr><td>'+r[0]+'</td><td>'+r[1]+'</td><td>'+tag(r[2])+'</td></tr>').join('')+'</tbody></table>'; }
function sim1(){
  const P0=valAt(49,818,2000); let B=0,D=0,NM=0;
  for(let y=2000;y<2024;y++){ B+=valAt(57,818,y)||0; D+=valAt(60,818,y)||0; NM+=valAt(65,818,y)||0; }
  const pred=P0+B-D+NM, act=valAt(49,818,2024), err=(pred-act)/act*100;
  let h='<section class="card"><h3>'+(lang==='ar'?'محاكاة 1: بناء 2024 من مكوّنات 2000-2023':'Simulation 1: build 2024 from the 2000-2023 components')+'</h3>';
  h+='<p class="sub">'+(lang==='ar'?'المدخلات من سلسلة المواليد والوفيات وصافي الهجرة؛ الناتج حساب، والمقارنة مع الرقم المنشور.':'Inputs from the births, deaths and net-migration series; the result is a calculation, compared with the published figure.')+'</p>';
  h+='<div class="fig fml">P(2024) = P(2000) + ΣB − ΣD + ΣNM = '+fmt(P0)+' + '+fmt(B)+' − '+fmt(D)+' + '+fmt(NM)+' = '+fmt(pred)+'</div>';
  h+=simOut([[ (lang==='ar'?'المواليد 2000-2023':'Births 2000-2023'),fmt(B),'m'],[(lang==='ar'?'الوفيات 2000-2023':'Deaths 2000-2023'),fmt(D),'m'],[(lang==='ar'?'صافي الهجرة':'Net migration'),fmt(NM),'m'],[(lang==='ar'?'السكان المحسوبون 2024':'Computed 2024 population'),fmt(pred),'p'],[(lang==='ar'?'الرقم المنشور 2024':'Published 2024 figure'),fmt(act),'m'],[(lang==='ar'?'الفرق':'Gap'),pct(err,3),'p']]);
  h+='<div class="warn">'+(lang==='ar'?'ملاحظة صدق: الواجهة توسم السنوات من 2018 كإسقاط، لذلك تختلط في هذا الفحص مكوّنات تقديرية بمكوّنات إسقاطية؛ الفرق الصغير لا يعني أن الحساب أفضل من المصدر.':'Honesty note: the API labels years from 2018 as projections, so this check mixes estimated and projected components; a small gap does not mean the calculation beats the source.')+'</div>';
  return h+'</section>';
}
let t2Target=160000000;
function sim2(){
  const P24=valAt(49,818,2024), cbr=valAt(55,818,2024), cdr=valAt(59,818,2024), nm=valAt(65,818,2024);
  let P=P24, Pn=P24;
  for(let y=2024;y<2050;y++){ P=P+P*cbr/1000-P*cdr/1000+nm; Pn=Pn+Pn*cbr/1000-Pn*cdr/1000; }
  const src=valAt(49,818,2050), req=(t2Target-Pn)/26;
  let h='<section class="card"><h3>'+(lang==='ar'?'محاكاة 2: معدلات 2024 ثابتة حتى 2050':'Simulation 2: 2024 rates held constant to 2050')+'</h3>';
  h+='<div class="controls"><label>'+t('target')+' ('+(lang==='ar'?'سكان 2050':'population 2050')+'): <input type="number" id="s2t" value="'+t2Target+'" step="1000000" onchange="t2Target=+this.value;render()"></label></div>';
  h+='<div class="fml">P(t+1) = P(t) + P(t)×CBR/1000 − P(t)×CDR/1000 + NM = '+fmt(P24)+' + '+fmt(P24*cbr/1000)+' − '+fmt(P24*cdr/1000)+' + '+fmt(nm)+' … (26 '+(lang==='ar'?'خطوة':'steps')+')</div>';
  h+=simOut([[(lang==='ar'?'معدل المواليد الخام 2024':'CBR 2024'),fmt(cbr,3),'m'],[(lang==='ar'?'معدل الوفيات الخام 2024':'CDR 2024'),fmt(cdr,3),'m'],[(lang==='ar'?'صافي الهجرة السنوي 2024':'Net migration 2024'),fmt(nm),'m'],[(lang==='ar'?'سكان 2050 بالمحاكاة':'Simulated 2050 population'),fmt(P),'p'],[(lang==='ar'?'سكان 2050 في السيناريو المتوسط':'Source median 2050'),fmt(src),'p'],[(lang==='ar'?'الفرق عن المصدر':'Gap versus source'),pct((P-src)/src*100,1),'p']]);
  h+='<h4>'+t('reverse')+'</h4><div class="fml">NM = (T − P2050(NM=0))/26 = ('+fmt(t2Target)+' − '+fmt(Pn)+')/26 = '+fmt(req)+'</div>';
  h+=simOut([[(lang==='ar'?'سكان 2050 بدون هجرة':'2050 with zero migration'),fmt(Pn),'p'],[(lang==='ar'?'صافي الهجرة السنوي المطلوب':'Required annual net migration'),fmt(req),'p']]);
  h+='<p class="sub">'+(lang==='ar'?'الافتراض: بقاء معدلي المواليد والوفيات عند مستوى 2024؛ الرقم المطلوب موجب يعني استقبال صافٍ سنوي.':'Assumption: birth and death rates stay at their 2024 level; a positive required figure means net annual intake.')+'</p>';
  return h+'</section>';
}
let t3Target=150000000;
function sim3(){
  const pl=valAt(49,818,2050,10), pm=valAt(49,818,2050,0), ph=valAt(49,818,2050,9);
  const tl=valAt(19,818,2050,10), tm=valAt(19,818,2050,0);
  const T=t3Target; let w, tfr, band;
  if(T<=pm){ w=(T-pl)/(pm-pl); tfr=tl+w*(tm-tl); band=(lang==='ar'?'بين السيناريو المنخفض والمتوسط':'between the low and median variants'); }
  else { w=(T-pm)/(ph-pm); tfr=tm+w*(valAt(19,818,2050,9)-tm); band=(lang==='ar'?'بين المتوسط والمرتفع':'between the median and high variants'); }
  let h='<section class="card"><h3>'+(lang==='ar'?'محاكاة 3: الخصوبة المطلوبة لهدف سكاني في 2050':'Simulation 3: fertility implied by a 2050 population target')+'</h3>';
  h+='<div class="controls"><label>'+t('target')+' 2050: <input type="number" id="s3t" value="'+T+'" step="1000000" onchange="t3Target=+this.value;render()"></label></div>';
  h+='<div class="fml">w = (T − P_low)/(P_median − P_low) = ('+fmt(T)+' − '+fmt(pl)+')/('+fmt(pm)+' − '+fmt(pl)+') = '+w.toFixed(4)+'<br>TFR = TFR_low + w×(TFR_median − TFR_low) = '+fmt(tl,3)+' + '+w.toFixed(4)+'×('+fmt(tm,3)+' − '+fmt(tl,3)+') = '+tfr.toFixed(3)+'</div>';
  h+=simOut([[(lang==='ar'?'سكان 2050 منخفض':'Low variant 2050'),fmt(pl),'p'],[(lang==='ar'?'سكان 2050 متوسط':'Median 2050'),fmt(pm),'p'],[(lang==='ar'?'سكان 2050 مرتفع':'High 2050'),fmt(ph),'p'],[(lang==='ar'?'خصوبة 2050 منخفضة':'Low-variant TFR 2050'),fmt(tl,3),'p'],[(lang==='ar'?'خصوبة 2050 متوسطة':'Median TFR 2050'),fmt(tm,3),'p'],[(lang==='ar'?'الخصوبة المستنتجة':'Implied TFR'),tfr.toFixed(3),'p']]);
  h+='<p class="sub">'+(lang==='ar'?'الافتراض: استجابة السكان للخصوبة خطية داخل مروحة السيناريوهات ('+band+')؛ هذا تقريب لا نموذج سكاني كامل.':'Assumption: population responds linearly to fertility inside the variant fan ('+band+'); an approximation, not a full cohort model.')+'</p>';
  return h+'</section>';
}
let t4Tfr=2.1, t4Year=2040;
function sim4(){
  const s=ser(19,818).filter(p=>p[0]>=2024);
  let yr=null;
  for(let i=1;i<s.length;i++){ if(s[i-1][1]>t4Tfr && s[i][1]<=t4Tfr){ const a=s[i-1],b=s[i]; yr=a[0]+(a[1]-t4Tfr)/(a[1]-b[1]); break; } }
  const now=valAt(19,818,2024), need=(t4Tfr-now)/(t4Year-2024);
  let h='<section class="card"><h3>'+(lang==='ar'?'محاكاة 4: متى تصل الخصوبة إلى هدف، وبأي وتيرة؟':'Simulation 4: when does fertility reach a target, and at what pace?')+'</h3>';
  h+='<div class="controls"><label>TFR '+t('target')+': <input type="number" id="s4t" value="'+t4Tfr+'" step="0.05" onchange="t4Tfr=+this.value;render()"></label><label>'+(lang==='ar'?'سنة الوصول':'reach by year')+': <input type="number" id="s4y" value="'+t4Year+'" step="1" onchange="t4Year=+this.value;render()"></label></div>';
  h+='<div class="fml">'+(lang==='ar'?'سنة العبور':'Crossing year')+' = y1 + (TFR(y1) − T)/(TFR(y1) − TFR(y2)) = '+(yr?yr.toFixed(1):'—')+'<br>'+(lang==='ar'?'التغير السنوي المطلوب':'Required annual change')+' = (T − TFR2024)/(Y − 2024) = ('+t4Tfr+' − '+fmt(now,3)+')/('+t4Year+' − 2024) = '+need.toFixed(4)+'</div>';
  h+=simOut([[(lang==='ar'?'خصوبة 2024':'TFR 2024'),fmt(now,3),'m'],[(lang==='ar'?'سنة الوصول في السيناريو المتوسط':'Crossing year on the median path'),yr?yr.toFixed(1):'—','p'],[(lang==='ar'?'التغير السنوي المطلوب للوصول في ':'Required annual change to reach by ')+t4Year,need.toFixed(4),'p'],[(lang==='ar'?'إجمالي التغير المطلوب':'Total change required'),(t4Tfr-now).toFixed(3),'p']]);
  h+='<p class="sub">'+(lang==='ar'?'الافتراض: تغير خطي منتظم في الخصوبة بين 2024 والسنة المستهدفة؛ الانخفاض السريع في البداية ثم التباطؤ يعطي مسارًا مختلفًا.':'Assumption: a steady linear change in fertility between 2024 and the target year; a fast-then-slow path would give a different route.')+'</p>';
  return h+'</section>';
}
function screenSim(){
  return '<section class="card"><h2>'+(lang==='ar'?'المحاكاة':'Simulation')+'</h2><p class="sub">'+(lang==='ar'?'أربع محاكيات، كل واحدة تطبع صيغتها بالأرقام، وتوسم كل مخرج، وتحسب عكسيًا من هدف.':'Four simulations; each prints its formula with the numbers, tags every output and solves backwards from a target.')+'</p>'+expl('sim')+'</section>'+sim1()+sim2()+sim3()+sim4();
}
