# -*- coding: utf-8 -*-
"""Every numbered analysis is computed here from the raw API series."""
import json
full = json.load(open('/tmp/unpd/full.json'))
meta = json.load(open('/tmp/unpd/meta.json'))
LOCM = {int(k): v for k, v in meta['locations'].items()}; INDM = {int(k): v for k, v in meta['indicators'].items()}; AGEL = meta['age_labels']

def get(ind, loc, sex=3, age=188, var=0):
    d = full.get('%d|%d|%d' % (ind, loc, var), {}).get('%d,%d' % (sex, age), {})
    return {int(y): v for y, v in d.items()}
def V(ind, loc, y, **kw):
    r = get(ind, loc, **kw).get(y); return None if r is None else r[0]
def MT(ind, loc, y, **kw):
    r = get(ind, loc, **kw).get(y); return None if r is None else r[1]
from decimal import Decimal, ROUND_HALF_UP
def f(n, d=0):
    if n is None: return '—'
    v = Decimal(str(n)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return ('{:,.' + str(d) + 'f}').format(v)
def pc(n, d=1): return ('%+.' + str(d) + 'f') % n

ARAB = [818,368,400,414,422,434,478,504,512,275,634,682,706,729,760,788,784,887,12,48,174,262]
LOC_AR = {818:'مصر',900:'العالم',903:'أفريقيا',912:'شمال أفريقيا',922:'غرب آسيا',947:'أفريقيا جنوب الصحراء',434:'ليبيا',729:'السودان',
 376:'إسرائيل',275:'فلسطين',400:'الأردن',682:'السعودية',784:'الإمارات',414:'الكويت',634:'قطر',512:'عُمان',48:'البحرين',368:'العراق',
 760:'سوريا',422:'لبنان',887:'اليمن',12:'الجزائر',504:'المغرب',788:'تونس',478:'موريتانيا',706:'الصومال',262:'جيبوتي',174:'جزر القمر',
 792:'تركيا',300:'اليونان',196:'قبرص'}
IND_AR = {49:'إجمالي السكان',19:'معدل الخصوبة الكلي',61:'توقع الحياة عند الميلاد',55:'معدل المواليد الخام',59:'معدل الوفيات الخام',
 65:'صافي الهجرة',67:'العمر الوسيط',72:'نسبة النوع',86:'نسبة الإعالة الكلية',17:'الخصوبة حسب سن الأم',18:'متوسط سن الإنجاب',
 56:'معدل التكاثر الصافي',57:'عدد المواليد',60:'عدد الوفيات',70:'السكان بالفئات العمرية الواسعة',83:'نسبة إعالة الأطفال',
 84:'نسبة إعالة المسنين',85:'نسبة الدعم المحتمل',51:'معدل التغير السكاني',52:'التغير الطبيعي',24:'وفيات الأطفال دون الخامسة',
 62:'احتمال الوفاة 15-50',63:'احتمال الوفاة 15-60',54:'الكثافة السكانية',50:'التغير السكاني',46:'السكان بالفئات الخمسية',
 75:'توقع الحياة عند الأعمار',77:'الناجون إلى عمر محدد',79:'معدلات الوفيات حسب العمر'}
IND_EN = {k: v[1] for k, v in INDM.items()}
A = []
def add(sec, art, ent, ind, loc, years, figs, formula, ass_ar, ass_en, con_ar, con_en):
    A.append({'id': len(A) + 1, 'sec': sec, 'ind': ind, 'loc': loc, 'year': years,
      'ar': {'title': art, 'indicator': IND_AR.get(ind, str(ind)), 'place': LOC_AR.get(loc, str(loc)),
             'figures': figs, 'formula': formula, 'assumption': ass_ar, 'conclusion': con_ar},
      'en': {'title': ent, 'indicator': IND_EN.get(ind, str(ind)), 'place': LOCM.get(loc, (str(loc),))[0],
             'figures': [[a, c] for a, b, c in figs], 'formula': formula, 'assumption': ass_en, 'conclusion': con_en},
      'method': MT(ind, loc, years) if isinstance(years, int) else None})
def pop(loc, y): return V(49, loc, y)

# ============ S1 population size and growth (Egypt) ============
def s1():
    s='s1'; y0,y1=1950,2024; p0,p1=pop(818,y0),pop(818,y1)
    g=(p1/p0)**(1/(y1-y0))-1
    add(s,'حجم سكان مصر 1950 إلى 2024','Egypt population size 1950 to 2024',49,818,y1,
      [['1950','1950',f(p0)],['2024','2024',f(p1)],['الزيادة','Increase',f(p1-p0)]],
      'g = (P2024/P1950)^(1/74) − 1 = (%s/%s)^(1/74) − 1 = %s%%'%(f(p1),f(p0),pc(g*100,2)),
      'الرقمان من نفس سلسلة تقديرات الأمم المتحدة 2024 والفاصل 74 سنة بالضبط.',
      'Both figures come from the same UN 2024 estimate series, exactly 74 years apart.',
      'تضاعف عدد سكان مصر أكثر من خمس مرات بمعدل نمو سنوي مركّب %s%%.'%pc(g*100,2),
      'Egypt\'s population more than quintupled, a compound growth rate of %s%% a year.'%pc(g*100,2))
    for y in (1960,1970,1980,1990,2000,2010,2020):
        p=pop(818,y); pr=pop(818,y-10); ch=(p/pr-1)*100
        add(s,'نمو سكان مصر في العقد المنتهي %d'%y,'Egypt population growth in the decade to %d'%y,49,818,y,
          [['%d'%(y-10),str(y-10),f(pr)],[str(y),str(y),f(p)]],
          '(P%d − P%d)/P%d × 100 = (%s − %s)/%s × 100 = %s%%'%(y,y-10,y-10,f(p),f(pr),f(pr),pc(ch,2)),
          'الرقمان تقديران لنفس تاريخ المرجع (1 يوليو) بفاصل عشر سنوات.',
          'Both are estimates for the same reference date (1 July), ten years apart.',
          'نمو العقد %s%%؛ أي %s%% سنويًا في المتوسط.'%(pc(ch,2),pc(ch/10,2)),
          'The decade grew %s%%, about %s%% a year on average.'%(pc(ch,2),pc(ch/10,2)))
    for y in (2030,2050,2075,2100):
        p=pop(818,y); b=pop(818,2024)
        add(s,'سكان مصر في %d (إسقاط)'%y,'Egypt population in %d (projection)'%y,49,818,y,
          [['2024','2024',f(b)],[str(y),str(y),f(p)]],
          '(P%d − P2024)/P2024 × 100 = (%s − %s)/%s × 100 = %s%%'%(y,f(p),f(b),f(b),pc((p/b-1)*100,1)),
          'سيناريو الخصوبة المتوسط (Median) وأن الهجرة تتبع مسارها المفترض؛ الرقم إسقاط لا قياس.',
          'Median fertility variant and the assumed migration path; the number is a projection, not a measurement.',
          'في %d يبلغ السكان %s نسمة، %s%% عن 2024.'%(y,f(p),pc((p/b-1)*100,1)),
          'In %d the population is %s, %s%% versus 2024.'%(y,f(p),pc((p/b-1)*100,1)))
    for y in (1950,2000,2024,2050,2100):
        e,w=pop(818,y),pop(900,y); sh=e/w*100
        add(s,'نصيب مصر من سكان العالم %d'%y,'Egypt share of world population %d'%y,49,818,y,
          [['مصر','Egypt',f(e)],['العالم','World',f(w)]],
          'P_Egypt/P_World × 100 = %s/%s × 100 = %.3f%%'%(f(e),f(w),sh),
          'المجموع العالمي من نفس السلسلة، ويشمل كل الأقاليم التي تغطيها التقديرات.',
          'The world total comes from the same series and covers every territory the estimates include.',
          'نصيب مصر %.2f%% من سكان العالم في %d.'%(sh,y),'Egypt holds %.2f%% of world population in %d.'%(sh,y))
    # world growth
    for a,b in ((1950,2024),(2024,2100)):
        p0w,p1w=pop(900,a),pop(900,b); gg=(p1w/p0w)**(1/(b-a))-1
        add(s,'نمو سكان العالم %d إلى %d'%(a,b),'World population growth %d to %d'%(a,b),49,900,b,
          [[str(a),str(a),f(p0w)],[str(b),str(b),f(p1w)]],
          '(P%d/P%d)^(1/%d) − 1 = (%s/%s)^(1/%d) − 1 = %s%%'%(b,a,b-a,f(p1w),f(p0w),b-a,pc(gg*100,2)),
          'المعدل السنوي المركّب يفترض نموًا أُسّيًا منتظمًا بين الطرفين.',
          'The compound rate assumes smooth exponential growth between the two end points.',
          'معدل نمو العالم %s%% سنويًا بين %d و%d.'%(pc(gg*100,2),a,b),
          'World growth averages %s%% a year between %d and %d.'%(pc(gg*100,2),a,b))

# ============ S2 age structure and dependency (Egypt) ============
def s2():
    s='s2'
    for y in (1950,1980,2000,2024,2050,2100):
        tot=pop(818,y); kids=V(70,818,y,age=228); work=V(70,818,y,age=40); old=V(70,818,y,age=45)
        if None in (tot,kids,work,old): continue
        add(s,'الفئات العمرية الواسعة في مصر %d'%y,'Egypt broad age groups in %d'%y,70,818,y,
          [['0-14','0-14',f(kids)],['15-64','15-64',f(work)],['65+','65+',f(old)]],
          'الحصة = الفئة/الإجمالي × 100: أطفال %s/%s = %.1f%%، مسنون %s/%s = %.1f%%'%(f(kids),f(tot),kids/tot*100,f(old),f(tot),old/tot*100),
          'الفئات الثلاث من المؤشر 70 ولا تتداخل، والمجموع يساوي إجمالي السكان.',
          'The three bands come from indicator 70, do not overlap, and sum to the total population.',
          'في %d: الأطفال %.1f%% والمسنون %.1f%% من السكان.'%(y,kids/tot*100,old/tot*100),
          'In %d children are %.1f%% and people 65+ are %.1f%% of the population.'%(y,kids/tot*100,old/tot*100))
        add(s,'نسبة الإعالة في مصر %d'%y,'Egypt dependency ratio in %d'%y,86,818,y,
          [['نسبة الإعالة','Ratio',f(V(86,818,y,age=1015),1)]],
          'DR = (0-14 + 65+)/15-64 × 100 = (%s + %s)/%s × 100 = %.1f'%(f(kids),f(old),f(work),(kids+old)/work*100),
          'أن المؤشر 86 (عمر 1015) يقيس بالضبط (0-14 و65+)/15-64 وأن القيمتين من نفس السلسلة.',
          'Indicator 86 (age id 1015) measures exactly (0-14 and 65+)/15-64 and both come from the same series.',
          'كل 100 شخص في سن العمل يحملون %.1f معالًا في %d.'%((kids+old)/work*100,y),
          'Every 100 people of working age support %.1f dependants in %d.'%((kids+old)/work*100,y))
    # median age
    for y in (1950,2024,2050,2100):
        m=V(67,818,y)
        add(s,'العمر الوسيط في مصر %d'%y,'Egypt median age in %d'%y,67,818,y,[['العمر الوسيط','Median age',f(m,1)]],
          'نصف السكان أصغر من %s سنة ونصفهم أكبر في %d.'%(f(m,1),y),
          'العمر الوسيط محسوب من التوزيع العمري بالسكان لا بعدد السنوات.',
          'The median is computed from the population age distribution, not from calendar years.',
          'العمر الوسيط %s سنة في %d.'%(f(m,1),y),'The median age is %s years in %d.'%(f(m,1),y))
    # pyramid extremes
    for y in (2024,2050):
        for age_id,lab_ar,lab_en in ((7,'0-4','0-4'),(72,'65-69','65-69'),(45,'65+','65+'),(59,'100+','100+')):
            if y==2024 and age_id==59: continue
            v=V(46,818,y,age=age_id)
            if v is None: continue
            tot=pop(818,y)
            add(s,'فئة %s في مصر %d'%(lab_ar,y),'Egypt age band %s in %d'%(lab_en,y),46,818,y,
              [[lab_ar,lab_en,f(v)],['الإجمالي','Total',f(tot)]],
              'الحصة = %s/%s × 100 = %.2f%%'%(f(v),f(tot),v/tot*100),
              'الفئة من المؤشر 46 (فئات خمسية) والإجمالي من المؤشر 49، وكلاهما من نفس السلسلة.',
              'The band comes from indicator 46 (five-year groups) and the total from indicator 49, same series.',
              'فئة %s تمثل %.2f%% من سكان مصر في %d.'%(lab_ar,v/tot*100,y),
              'The %s band is %.2f%% of Egypt\'s population in %d.'%(lab_en,v/tot*100,y))
    # sex ratio
    for y in (1950,2024,2100):
        sr=V(72,818,y); mm=V(49,818,y,sex=1); ff=V(49,818,y,sex=2)
        add(s,'نسبة النوع في مصر %d'%y,'Egypt sex ratio in %d'%y,72,818,y,
          [['ذكور','Male',f(mm)],['إناث','Female',f(ff)]],
          'SR = ذكور/إناث × 100 = %s/%s × 100 = %.1f'%(f(mm),f(ff),mm/ff*100),
          'نسبة النوع تقاس لكل 100 أنثى وأن الجنسين من نفس السنة.',
          'The ratio is per 100 females and both sexes are for the same year.',
          'في %d يوجد %.1f ذكر لكل 100 أنثى.'%(y,mm/ff*100),'In %d there are %.1f males per 100 females.'%(y,mm/ff*100))

# ============ S3 fertility (Egypt) ============
def s3():
    s='s3'
    for y in (1950,1970,1990,2000,2010,2024,2050,2100):
        t=V(19,818,y)
        if t is None: continue
        add(s,'معدل الخصوبة الكلي في مصر %d'%y,'Egypt total fertility rate %d'%y,19,818,y,
          [['معدل الخصوبة','TFR',f(t,3)]],
          'TFR = مجموع معدلات الخصوبة العمرية في سنة %d = %s طفل لكل امرأة.'%(y,f(t,3)),
          'أن معدل الخصوبة الكلي يقيس أطفالًا لكل امرأة على مدى حياتها عند معدلات السنة نفسها.',
          'The TFR counts children per woman over a lifetime at that year\'s age-specific rates.',
          'في %d تنجب المرأة المصرية %s طفلًا في المتوسط.'%(y,f(t,3)),
          'In %d an Egyptian woman bears %s children on average.'%(y,f(t,3)))
    t0,t1=V(19,818,1950),V(19,818,2024)
    add(s,'هبوط الخصوبة في مصر 1950-2024','Egypt fertility decline 1950-2024',19,818,2024,
      [['1950','1950',f(t0,3)],['2024','2024',f(t1,3)]],
      '(TFR2024 − TFR1950)/TFR1950 × 100 = (%s − %s)/%s × 100 = %s%%'%(f(t1,3),f(t0,3),f(t0,3),pc((t1/t0-1)*100,1)),
      'أن المقارنة بين تقديرين لنفس المؤشر ونفس البلد ونفس المصدر.',
      'Both are the same indicator, country and source, 74 years apart.',
      'هبطت الخصوبة %s%% أي %s طفل لكل امرأة.'%(pc((t1/t0-1)*100,1),f(t1-t0,2)),
      'Fertility fell %s%%, i.e. %s children per woman.'%(pc((t1/t0-1)*100,1),f(t1-t0,2)))
    # age specific fertility: peak age
    for y in (1950,2024):
        best=None
        for aid in (67,75,57,62,63,64,69):
            v=V(17,818,y,age=aid)
            if v is None: continue
            if best is None or v>best[1]: best=(aid,v)
        if best:
            lab=AGEL.get(str(best[0]),['?'])[0]
            add(s,'أعلى خصوبة عمرية في مصر %d'%y,'Highest age-specific fertility in Egypt %d'%y,17,818,y,
              [['الفئة','Band',lab],['المعدل','Rate',f(best[1],1)]],
              'أعلى قيمة في المؤشر 17 سنة %d هي %s لكل 1000 امرأة في الفئة %s.'%(y,f(best[1],1),lab),
              'أن معدلات المؤشر 17 لكل 1000 امرأة وأن الفئات الخمسية للفئة العمرية للأم.',
              'Indicator 17 rates are per 1,000 women and bands are five-year maternal age groups.',
              'ذروة الإنجاب في فئة %s بمعدل %s لكل 1000 امرأة سنة %d.'%(lab,f(best[1],1),y),
              'Childbearing peaks in the %s band at %s per 1,000 women in %d.'%(lab,f(best[1],1),y))
    for y in (1950,2024):
        m=V(18,818,y); n=V(56,818,y)
        add(s,'متوسط سن الإنجاب ومعدل التكاثر الصافي %d'%y,'Mean age of childbearing and net reproduction %d'%y,18,818,y,
          [['متوسط السن','Mean age',f(m,2)],['NRR','NRR',f(n,3)]],
          'MAC = %s سنة؛ NRR = %s بنت لكل امرأة.'%(f(m,2),f(n,3)),
          'NRR يقيس البنات اللاتي تنجبهن امرأة وتعشن إلى سن الإنجاب بمعدلات الوفاة السائدة.',
          'The NRR counts daughters per woman surviving to childbearing age at current mortality.',
          'NRR %s يعني أن الجيل القادم %s حجم الحالي.'%(f(n,3),'أكبر من' if n>1 else 'أصغر من'),
          'An NRR of %s means the next generation is %s than this one.'%(f(n,3),'larger' if n>1 else 'smaller'))
    for y in (1950,2000,2024,2050):
        b=V(57,818,y); c=V(55,818,y); p=pop(818,y)
        if None in (b,c,p): continue
        add(s,'المواليد ومعدل المواليد الخام في مصر %d'%y,'Egypt births and crude birth rate %d'%y,55,818,y,
          [['المواليد','Births',f(b)],['معدل المواليد','CBR',f(c,2)],['السكان','Population',f(p)]],
          'CBR = المواليد/منتصف السنة × 1000 = %s/%s × 1000 = %.2f'%(f(b),f(p),b/p*1000),
          'أن المواليد لكل سنة ميلادية والمقام هو منتصف السنة من نفس السلسلة.',
          'Births are calendar-year totals and the denominator is mid-year population from the same series.',
          'معدل المواليد %.2f لكل 1000 في %d.'%(b/p*1000,y),'The crude birth rate is %.2f per 1,000 in %d.'%(b/p*1000,y))

# ============ S4 mortality and life expectancy ============
def s4():
    s='s4'
    for y in (1950,1970,1990,2000,2010,2024,2050,2100):
        e=V(61,818,y)
        if e is None: continue
        em=V(61,818,y,sex=1); ef=V(61,818,y,sex=2)
        add(s,'توقع الحياة عند الميلاد في مصر %d'%y,'Egypt life expectancy at birth %d'%y,61,818,y,
          [['الإجمالي','Total',f(e,2)],['ذكور','Male',f(em,2)],['إناث','Female',f(ef,2)]],
          'e0 = %s سنة؛ الفارق بين الجنسين = %s − %s = %s سنة.'%(f(e,2),f(ef,2),f(em,2),f(ef-em,2)),
          'أن e0 متوسط السنوات المتوقعة عند الميلاد بمعدلات وفيات السنة نفسها.',
          'e0 is the average years lived from birth at that year\'s mortality rates.',
          'متوسط العمر المتوقع %s سنة في %d، والنساء تعيش %s سنة أطول من الرجال.'%(f(e,2),y,f(ef-em,2)),
          'Life expectancy is %s years in %d, women outliving men by %s years.'%(f(e,2),y,f(ef-em,2)))
    e0,e1=V(61,818,1950),V(61,818,2024)
    add(s,'مكسب العمر في مصر 1950-2024','Egypt life-expectancy gain 1950-2024',61,818,2024,
      [['1950','1950',f(e0,2)],['2024','2024',f(e1,2)]],
      'e0(2024) − e0(1950) = %s − %s = %s سنة'%(f(e1,2),f(e0,2),f(e1-e0,2)),
      'المقارنة بين تقديرين لنفس المؤشر ونفس المصدر.',
      'Two estimates of the same indicator from the same source.',
      'ربحت مصر %s سنة من متوسط العمر المتوقع في 74 سنة.'%f(e1-e0,2),
      'Egypt gained %s years of life expectancy in 74 years.'%f(e1-e0,2))
    for y in (1950,2024,2050):
        for ind,lab_ar,lab_en in ((22,'وفيات الرضع','infant mortality'),(24,'وفيات دون الخامسة','under-five mortality')):
            v=V(ind,818,y)
            if v is None: continue
            add(s,'%s في مصر %d'%(lab_ar,y),'Egypt %s %d'%(lab_en,y),ind,818,y,
              [[lab_ar,lab_en,f(v,1)]],
              'المعدل %s لكل 1000 مولود حي في %d.'%(f(v,1),y),
              'المعدل يقاس لكل 1000 مولود حي لنفس السنة.',
              'The rate is per 1,000 live births for the same year.',
              '%s %s لكل 1000 مولود حي في %d.'%(lab_ar,f(v,1),y),'%s is %s per 1,000 live births in %d.'%(lab_en,f(v,1),y))
    for y in (1950,2024):
        c=V(59,818,y); d=V(60,818,y); p=pop(818,y)
        if None in (c,d,p): continue
        add(s,'الوفيات ومعدل الوفيات الخام في مصر %d'%y,'Egypt deaths and crude death rate %d'%y,59,818,y,
          [['الوفيات','Deaths',f(d)],['معدل الوفيات','CDR',f(c,2)]],
          'CDR = الوفيات/منتصف السنة × 1000 = %s/%s × 1000 = %.2f'%(f(d),f(p),d/p*1000),
          'الوفيات لكل سنة ميلادية والمقام منتصف السنة من نفس السلسلة.',
          'Deaths are calendar-year totals and the denominator is mid-year population from the same series.',
          'معدل الوفيات %.2f لكل 1000 في %d.'%(d/p*1000,y),'The crude death rate is %.2f per 1,000 in %d.'%(d/p*1000,y))
    # life table
    for y in (2024,):
        for aid in (7,75,57):
            lx=V(77,818,y,age=aid)
            if lx is None: continue
            lab=AGEL.get(str(aid),['?'])[0]
            add(s,'الناجون إلى الفئة %s في مصر %d'%(lab,y),'Egypt survivors to band %s in %d'%(lab,y),77,818,y,
              [['الناجون','Survivors',f(lx)]],
              'l(x) = %s ناجٍ من أصل 100000 مولود في %d (الفئة %s).'%(f(lx),y,lab),
              'جدول الحياة يفترض 100000 مولود وأن معدلات الوفاة ثابتة عند مستوى السنة.',
              'The life table assumes 100,000 births and mortality fixed at that year\'s level.',
              'من كل 100000 مولود يبقى %s على قيد الحياة عند %s سنة في %d.'%(f(lx),lab,y),
              'Of 100,000 births, %s survive to age band %s in %d.'%(f(lx),lab,y))

# ============ S5 migration ============
def s5():
    s='s5'
    tot=0
    for y in (1950,1970,1990,2000,2010,2024,2050):
        n=V(65,818,y); p=pop(818,y); r=(n/p*1000) if (n is not None and p) else None
        if n is None: continue
        add(s,'صافي الهجرة في مصر %d'%y,'Egypt net migration %d'%y,65,818,y,
          [['صافي الهجرة','Net migration',f(n)],['المعدل المحسوب','Computed rate',f(r,2)]],
          'المعدل = صافي الهجرة/منتصف السكان × 1000 = %s/%s × 1000 = %s (محسوب في التطبيق)'%(f(n),f(p),f(r,2)),
          'القيمة الموجبة تعني قدومًا صافيًا والسلبية مغادرة صافية.',
          'A positive value means net arrival, a negative one net departure.',
          'في %d كان صافي الهجرة %s نسمة.'%(y,f(n)),'In %d net migration was %s people.'%(y,f(n)))
    cum=0
    for y in range(1950,2025):
        v=V(65,818,y)
        if v: cum+=v
    add(s,'صافي الهجرة التراكمي لمصر 1950-2024','Egypt cumulative net migration 1950-2024',65,818,2024,
      [['المجموع','Sum',f(cum)]],
      'Σ(صافي الهجرة 1950..2024) = %s نسمة'%f(cum),
      'أن صافي الهجرة السنوي في المؤشر 65 هو الفرق بين الداخلين والخارجين لسنة واحدة.',
      'Annual net migration in indicator 65 is arrivals minus departures for one year.',
      'تراكم صافي الهجرة %s نسمة على 75 سنة، أي %s%% من سكان 2024.'%(f(cum),f(cum/pop(818,2024)*100,2)),
      'Cumulative net migration is %s over 75 years, %s%% of the 2024 population.'%(f(cum),f(cum/pop(818,2024)*100,2)))
    # identity check: change = natural + migration
    y=2024
    ch=V(50,818,y); nat=V(52,818,y); nm=V(65,818,y)
    if None not in (ch,nat,nm):
        add(s,'مطابقة مكوّنات التغير السكاني لمصر %d'%y,'Egypt population-change identity %d'%y,50,818,y,
          [['التغير الكلي','Total change',f(ch)],['التغير الطبيعي','Natural change',f(nat)],['صافي الهجرة','Net migration',f(nm)]],
          'التغير = المواليد − الوفيات + صافي الهجرة = %s + %s = %s مقابل %s'%(f(nat),f(nm),f(nat+nm),f(ch)),
          'أن المؤشرات 50 و52 و65 تشترك في نفس تعريف الفترة ونفس التقريب.',
          'Indicators 50, 52 and 65 share the same period definition and rounding.',
          'الفرق بين المجموع والتغير المسجل %s نسمة فقط، وهو تقريب لا خطأ منهجي.'%f(nat+nm-ch),
          'The gap between the components and recorded change is only %s, a rounding effect.'%f(nat+nm-ch))
    for loc,lab_ar,lab_en in ((900,'العالم','the world'),(912,'شمال أفريقيا','Northern Africa')):
        v=V(66,818,2024); w=V(66,loc,2024)
        if v is not None and w is not None:
            add(s,'معدل الهجرة في مصر مقابل %s 2024'%lab_ar,'Egypt migration rate versus %s 2024'%lab_en,66,818,2024,
              [['مصر','Egypt',f(v,2)],[lab_ar,lab_en,f(w,2)]],
              'الفرق = %s − %s = %s لكل 1000'%(f(v,2),f(w,2),pc(v-w,2)),
              'المعدلان محسوبان على منتصف سكان كل منطقة في نفس السنة.',
              'Both rates use each area\'s mid-year population in the same year.',
              'معدل الهجرة المصري %s لكل 1000 مقابل %s لـ%s.'%(f(v,2),f(w,2),lab_ar),
              'Egypt\'s migration rate is %s per 1,000 against %s for %s.'%(f(v,2),f(w,2),lab_en))

# ============ S6 projections and variants ============
def s6():
    s='s6'
    for y in (2050,2100):
        med=V(49,818,y); hi=V(49,818,y,var=9); lo=V(49,818,y,var=10)
        if None in (med,hi,lo): continue
        add(s,'نطاق سكان مصر في %d بين السيناريوهات'%y,'Egypt %d population across variants'%y,49,818,y,
          [['متوسط','Median',f(med)],['مرتفع','High',f(hi)],['منخفض','Low',f(lo)]],
          'المدى = المرتفع − المنخفض = %s − %s = %s نسمة (%.1f%% من المتوسط)'%(f(hi),f(lo),f(hi-lo),(hi-lo)/med*100),
          'السيناريوهات تفترض مسارات خصوبة مختلفة مع نفس افتراضات الوفاة والهجرة.',
          'The variants differ only in the fertility path, with the same mortality and migration assumptions.',
          'الفارق بين السيناريوهين %s نسمة في %d، أي %.1f%% من السيناريو المتوسط.'%(f(hi-lo),y,(hi-lo)/med*100),
          'The gap between the high and low variants is %s people in %d, %.1f%% of the median.'%(f(hi-lo),y,(hi-lo)/med*100))
    for v,lab_ar,lab_en in ((11,'خصوبة ثابتة','constant fertility'),(13,'هجرة صفرية','zero migration'),(16,'الزخم','momentum'),(12,'إحلال فوري','instant replacement')):
        for y in (2050,2100):
            a=V(49,818,y,var=v); b=V(49,818,y)
            if a is None or b is None: continue
            add(s,'سكان مصر %d تحت سيناريو %s'%(y,lab_ar),'Egypt %d under %s'%(y,lab_en),49,818,y,
              [[lab_ar,lab_en,f(a)],['متوسط','Median',f(b)]],
              'الفرق = %s − %s = %s نسمة (%s%%)'%(f(a),f(b),f(a-b),pc((a/b-1)*100,1)),
              'السيناريو يغيّر بُعدًا واحدًا فقط عن المسار المتوسط.',
              'The variant changes exactly one dimension of the median path.',
              'تحت %s يكون السكان %s نسمة في %d، %s%% عن المتوسط.'%(lab_ar,f(a),y,pc((a/b-1)*100,1)),
              'Under %s the population is %s in %d, %s%% versus the median.'%(lab_en,f(a),y,pc((a/b-1)*100,1)))
    # peak population year (median)
    d=get(49,818); yrs=sorted(d)
    peak=max(yrs,key=lambda y:d[y][0])
    add(s,'سنة ذروة سكان مصر في السيناريو المتوسط','Egypt peak population year (median variant)',49,818,peak,
      [['الذروة','Peak',f(pop(818,peak))],['السنة','Year',str(peak)]],
      'الذروة = السنة التي تسجل فيها السلسلة أكبر قيمة = %d بقيمة %s نسمة.'%(peak,f(pop(818,peak))),
      'أن السلسلة تغطي 1950-2100 كاملة، فالذروة داخل هذا النطاق لا خارجه.',
      'The series covers 1950-2100 completely, so the peak lies inside that range.',
      'تصل مصر إلى ذروتها عام %d بـ%s نسمة ثم تتراجع.'%(peak,f(pop(818,peak))),
      'Egypt peaks in %d at %s and declines afterwards.'%(peak,f(pop(818,peak))))
    # doubling time from growth rate
    for y in (2024,2050):
        r=V(51,818,y)
        if r is None: continue
        import math as _m
        t=_m.log(2)/_m.log(1+r/100) if r>0 else None
        add(s,'زمن التضاعف السكاني لمصر من معدل %d'%y,'Egypt doubling time from the %d growth rate'%y,51,818,y,
          [['معدل النمو','Growth rate',f(r,2)]],
          't = ln2/ln(1+r) = 0.6931/ln(1+%s/100) = %s سنة'%(f(r,2),f(t,1) if t else '∞'),
          'يفترض استمرار معدل النمو السنوي نفسه دون تغير، وهو افتراض توضيحي لا تنبؤ.',
          'Assumes the annual rate holds unchanged; an illustrative device, not a forecast.',
          'بمعدل %s%% سنويًا يتضاعف السكان كل %s سنة.'%(f(r,2),f(t,1) if t else '∞'),
          'At %s%% a year the population doubles every %s years.'%(f(r,2),f(t,1) if t else '∞'))
    # world vs egypt growth to 2100
    for loc,lab_ar,lab_en in ((900,'العالم','the world'),(912,'شمال أفريقيا','Northern Africa'),(903,'أفريقيا','Africa')):
        a=V(49,loc,2024); b=V(49,loc,2100)
        if None in (a,b): continue
        add(s,'نمو %s 2024-2100'%lab_ar,'%s growth 2024-2100'%lab_en,49,loc,2100,
          [['2024','2024',f(a)],['2100','2100',f(b)]],
          '(P2100 − P2024)/P2024 × 100 = (%s − %s)/%s × 100 = %s%%'%(f(b),f(a),f(a),pc((b/a-1)*100,1)),
          'السيناريو المتوسط لكل منطقة على حدة.',
          'The median variant applies to each area separately.',
          '%s ينمو %s%% حتى 2100.'%(lab_ar,pc((b/a-1)*100,1)),'%s grows %s%% by 2100.'%(lab_en,pc((b/a-1)*100,1)))

# ============ S7 Egypt against the Arab countries ============
def s7():
    s='s7'
    e19=V(19,818,2024)
    ranks=[]
    for loc in ARAB:
        v=V(19,loc,2024)
        if v is not None: ranks.append((loc,v))
    ranks.sort(key=lambda x:-x[1])
    pos=[i for i,(l,v) in enumerate(ranks,1) if l==818][0]
    for loc,v in ranks:
        if loc==818: continue
        add(s,'الخصوبة في %s مقابل مصر 2024'%LOC_AR[loc],'Fertility in %s versus Egypt 2024'%LOCM[loc][0],19,loc,2024,
          [['%s'%LOC_AR[loc],LOCM[loc][0],f(v,3)],['مصر','Egypt',f(e19,3)]],
          'الفرق = %s − %s = %s طفل لكل امرأة'%(f(v,3),f(e19,3),pc(v-e19,2)),
          'المقارنة بين نفس المؤشر ونفس السنة ونفس المصدر لكل بلد.',
          'Same indicator, same year, same source for each country.',
          '%s عند %s مقابل %s لمصر، أي %s طفل.'%(LOC_AR[loc],f(v,3),f(e19,3),pc(v-e19,2)),
          '%s stands at %s against Egypt\'s %s, a difference of %s children.'%(LOCM[loc][0],f(v,3),f(e19,3),pc(v-e19,2)))
    add(s,'ترتيب مصر في الخصوبة بين الدول العربية 2024','Egypt\'s fertility rank among Arab states 2024',19,818,2024,
      [['الترتيب','Rank','%d من %d'%(pos,len(ranks))],['القيمة','Value',f(e19,3)]],
      'الترتيب تنازلي بمعدل الخصوبة: مصر %d من %d بلدًا بقيمة %s.'%(pos,len(ranks),f(e19,3)),
      'الترتيب بين 22 دولة عربية فقط، لا بين كل دول العالم.',
      'The ranking covers the 22 Arab states only, not all countries.',
      'مصر في المرتبة %d عربيًا في الخصوبة 2024.'%pos,'Egypt ranks %d of the Arab states on 2024 fertility.'%pos)
    # population share of the Arab group (computed)
    for y in (1950,2024,2100):
        tot=sum(V(49,l,y) or 0 for l in ARAB); e=pop(818,y)
        add(s,'نصيب مصر من سكان الدول العربية %d'%y,'Egypt share of the 22 Arab states %d'%y,49,818,y,
          [['مصر','Egypt',f(e)],['المجموع العربي','Arab total',f(tot)]],
          'الحصة = %s/%s × 100 = %.2f%%'%(f(e),f(tot),e/tot*100),
          'المجموع محسوب في هذا التطبيق بجمع 22 دولة عضو في جامعة الدول العربية، وليس رقمًا رسميًا من الأمم المتحدة.',
          'The total is computed by this app by summing the 22 Arab League member states; it is not an official UN aggregate.',
          'مصر تمثل %.2f%% من سكان الدول العربية في %d.'%(e/tot*100,y),
          'Egypt is %.2f%% of the 22 Arab states\' combined population in %d.'%(e/tot*100,y))
    # neighbours median age
    for loc in [434,729,376,275,400,682]:
        a=V(67,loc,2024); b=V(67,818,2024)
        if None in (a,b): continue
        add(s,'العمر الوسيط: مصر و%s 2024'%LOC_AR[loc],'Median age: Egypt and %s 2024'%LOCM[loc][0],67,loc,2024,
          [[LOC_AR[loc],LOCM[loc][0],f(a,1)],['مصر','Egypt',f(b,1)]],
          'الفرق = %s − %s = %s سنة'%(f(a,1),f(b,1),pc(a-b,1)),
          'العمر الوسيط لكل بلد محسوب من توزيعه العمري الخاص.',
          'Each country\'s median comes from its own age distribution.',
          '%s وسيطها %s سنة مقابل %s لمصر.'%(LOC_AR[loc],f(a,1),f(b,1)),
          '%s has a median age of %s against Egypt\'s %s.'%(LOCM[loc][0],f(a,1),f(b,1)))
    # density neighbours
    for loc in [682,784,414,275,400,729,434]:
        a=V(54,loc,2024); b=V(54,818,2024)
        if None in (a,b): continue
        add(s,'الكثافة السكانية: مصر و%s 2024'%LOC_AR[loc],'Population density: Egypt and %s 2024'%LOCM[loc][0],54,loc,2024,
          [[LOC_AR[loc],LOCM[loc][0],f(a,1)],['مصر','Egypt',f(b,1)]],
          'الكثافة = السكان/مساحة الأرض: مصر %s نسمة/كم² مقابل %s في %s.'%(f(b,1),f(a,1),LOC_AR[loc]),
          'الكثافة على كامل مساحة البلد، لا على المساحة المأهولة فقط.',
          'Density is over the whole land area, not the inhabited area.',
          'كثافة مصر %s نسمة/كم² مقابل %s في %s.'%(f(b,1),f(a,1),LOC_AR[loc]),
          'Egypt\'s density is %s per km² against %s in %s.'%(f(b,1),f(a,1),LOCM[loc][0]))

# ============ S8 Egypt against regions and the world ============
def s8():
    s='s8'
    for loc,lab_ar,lab_en in ((900,'العالم','the world'),(903,'أفريقيا','Africa'),(912,'شمال أفريقيا','Northern Africa'),(922,'غرب آسيا','Western Asia'),(947,'أفريقيا جنوب الصحراء','Sub-Saharan Africa')):
        for ind,unit in ((19,3),(61,2),(67,1),(86,1)):
            a=V(ind,loc,2024); b=V(ind,818,2024)
            if None in (a,b): continue
            add(s,'%s: مصر مقابل %s 2024'%(IND_AR[ind],lab_ar),'%s: Egypt versus %s 2024'%(IND_EN[ind],lab_en),ind,818,2024,
              [['مصر','Egypt',f(b,unit)],[lab_ar,lab_en,f(a,unit)]],
              'الفرق = %s − %s = %s'%(f(b,unit),f(a,unit),pc(b-a,unit)),
              'الأرقام الإقليمية من نفس السلسلة وتشمل مصر داخل المجموع.',
              'The regional values come from the same series and include Egypt in the aggregate.',
              '%s في مصر %s مقابل %s لـ%s.'%(IND_AR[ind],f(b,unit),f(a,unit),lab_ar),
              '%s in Egypt is %s against %s for %s.'%(IND_EN[ind],f(b,unit),f(a,unit),lab_en))
    # world share change
    a=pop(818,1950)/pop(900,1950)*100; b=pop(818,2024)/pop(900,2024)*100; c=pop(818,2100)/pop(900,2100)*100
    add(s,'مسار نصيب مصر من سكان العالم','Egypt\'s world population share over time',49,818,2024,
      [['1950','1950','%.2f%%'%a],['2024','2024','%.2f%%'%b],['2100','2100','%.2f%%'%c]],
      'الحصة 1950 %.2f%% → 2024 %.2f%% → 2100 %.2f%%'%(a,b,c),
      'الأنصبة محسوبة من نفس السلسلة لكل سنة.',
      'Every share uses the same series for that year.',
      'نصيب مصر من سكان العالم %.2f%% في 2024، و%s حتى 2100.'%(b,'يرتفع' if c>b else 'ينخفض'),
      'Egypt\'s world share is %.2f%% in 2024 and %s by 2100.'%(b,'rises' if c>b else 'falls'))
    for y in (2024,2050):
        for ind,unit in ((19,3),(61,2)):
            v=V(ind,900,y); w=V(ind,912,y)
            if None in (v,w): continue
            add(s,'%s: شمال أفريقيا مقابل العالم %d'%(IND_AR[ind],y),'%s: Northern Africa versus the world %d'%(IND_EN[ind],y),ind,912,y,
              [['شمال أفريقيا','Northern Africa',f(w,unit)],['العالم','World',f(v,unit)]],
              'الفرق = %s − %s = %s'%(f(w,unit),f(v,unit),pc(w-v,unit)),
              'التجميعان من نفس السلسلة وقد يتداخلان جغرافيًا.',
              'Both aggregates come from the same series and may overlap geographically.',
              'شمال أفريقيا %s مقابل العالم %s في %d.'%(f(w,unit),f(v,unit),y),
              'Northern Africa is %s against the world\'s %s in %d.'%(f(w,unit),f(v,unit),y))

# ============ S9 derived indicators ============
def s9():
    s='s9'
    for y in (1950,2024,2050):
        b=V(57,818,y); d=V(60,818,y); p=pop(818,y)
        if None in (b,d,p): continue
        add(s,'الفائض الطبيعي في مصر %d'%y,'Egypt natural increase %d'%y,52,818,y,
          [['المواليد','Births',f(b)],['الوفيات','Deaths',f(d)],['الفائض','Natural increase',f(b-d)]],
          'الفائض = المواليد − الوفيات = %s − %s = %s نسمة، أي %.2f لكل 1000'%(f(b),f(d),f(b-d),(b-d)/p*1000),
          'أن المواليد والوفيات لنفس السنة الميلادية ونفس السلسلة.',
          'Births and deaths are for the same calendar year and series.',
          'الفائض الطبيعي %s نسمة في %d (%.2f لكل 1000).'%(f(b-d),y,(b-d)/p*1000),
          'Natural increase is %s people in %d (%.2f per 1,000).'%(f(b-d),y,(b-d)/p*1000))
    for y in (2024,2050):
        k=V(83,818,y); o=V(84,818,y); t=V(86,818,y,age=1015)
        if None in (k,o,t): continue
        add(s,'تفكيك نسبة الإعالة المصرية %d'%y,'Decomposing Egypt\'s dependency ratio %d'%y,86,818,y,
          [['إعالة الأطفال','Child dependency',f(k,1)],['إعالة المسنين','Old-age dependency',f(o,1)],['الإجمالي','Total',f(t,1)]],
          'الإجمالي = إعالة الأطفال + إعالة المسنين = %s + %s = %s (المسجل %s)'%(f(k,1),f(o,1),f(k+o,1),f(t,1)),
          'أن المؤشرين 83 و84 يقيسان نفس المقام (15-64) المستخدم في 86.',
          'Indicators 83 and 84 use the same 15-64 denominator as 86.',
          'في %d تشكل إعالة الأطفال %.1f%% من نسبة الإعالة الكلية.'%(y,k/t*100 if t else 0),
          'In %d child dependency is %.1f%% of the total dependency ratio.'%(y,k/t*100 if t else 0))
    for y in (2024,2050):
        psr=V(85,818,y)
        if psr is None: continue
        add(s,'نسبة الدعم المحتمل في مصر %d'%y,'Egypt potential support ratio %d'%y,85,818,y,
          [['نسبة الدعم','PSR',f(psr,1)]],
          'PSR = (15-64)/(65+) = %s شخصًا في سن العمل لكل مسنّ.'%f(psr,1),
          'النسبة تقيس العدد النسبي لا التوزيع الفعلي للأعباء.',
          'The ratio counts relative numbers, not the actual distribution of burdens.',
          'في %d يوجد %s شخصًا في سن العمل لكل مسنّ.'%(y,f(psr,1)),
          'In %d there are %s working-age people per person aged 65+.'%(y,f(psr,1)))
    # momentum: pop 2100 under instant replacement vs median
    a=V(49,818,2100,var=12); b=V(49,818,2100)
    if None not in (a,b):
        add(s,'الزخم السكاني في مصر حتى 2100','Egypt population momentum to 2100',49,818,2100,
          [['إحلال فوري','Instant replacement',f(a)],['متوسط','Median',f(b)]],
          'الفرق = %s − %s = %s نسمة (%.1f%%)'%(f(a),f(b),f(a-b),(a-b)/b*100),
          'سيناريو الإحلال الفوري يثبت الخصوبة عند مستوى الإحلال من الآن، فما يتبقى من النمو هو الزخم.',
          'The instant-replacement variant holds fertility at replacement from now on, so the remaining growth is momentum.',
          'حتى مع إحلال فوري تبقى مصر %s%% أكبر في 2100 من السيناريو المتوسط، أي أن الزخم وحده يدفع النمو.'%(pc((a/b-1)*100,1)),
          'Even at instant replacement Egypt would be %s%% the median path in 2100: momentum alone drives growth.'%pc((a/b-1)*100,1))
s1(); s2(); s3(); s4(); s5(); s6(); s7(); s8(); s9()
print('count', len(A))
import collections
print(collections.Counter(a['sec'] for a in A))
json.dump({'items': A}, open('/tmp/unpd/analyses_partial.json','w'), ensure_ascii=False)
