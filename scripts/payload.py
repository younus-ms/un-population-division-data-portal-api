import json
full=json.load(open('/tmp/unpd/full.json')); meta=json.load(open('/tmp/unpd/meta.json'))
exec(open('/tmp/unpd/analyses.py').read().split('A = []')[0].split("full = json.load")[0]) if False else None
LOC_AR = {818:'مصر',900:'العالم',903:'أفريقيا',912:'شمال أفريقيا',922:'غرب آسيا',947:'أفريقيا جنوب الصحراء',434:'ليبيا',729:'السودان',
 376:'إسرائيل',275:'فلسطين',400:'الأردن',682:'السعودية',784:'الإمارات',414:'الكويت',634:'قطر',512:'عُمان',48:'البحرين',368:'العراق',
 760:'سوريا',422:'لبنان',887:'اليمن',12:'الجزائر',504:'المغرب',788:'تونس',478:'موريتانيا',706:'الصومال',262:'جيبوتي',174:'جزر القمر',
 792:'تركيا',300:'اليونان',196:'قبرص'}
IND_AR = {49:'إجمالي السكان',19:'معدل الخصوبة الكلي',61:'توقع الحياة عند الميلاد',55:'معدل المواليد الخام',59:'معدل الوفيات الخام',
 65:'صافي الهجرة',67:'العمر الوسيط',72:'نسبة النوع',86:'نسبة الإعاة الكلية',17:'الخصوبة حسب سن الأم',18:'متوسط سن الإنجاب',
 56:'معدل التكاثر الصافي',57:'عدد المواليد',60:'عدد الوفيات',70:'السكان بالفئات العمرية الواسعة',83:'إعالة الأطفال',
 84:'إعالة المسنين',85:'نسبة الدعم المحتمل',51:'معدل التغير السكاني',52:'التغير الطبيعي',24:'وفيات دون الخامسة',
 62:'احتمال الوفاة 15-50',63:'احتمال الوفاة 15-60',54:'الكثافة السكانية',50:'التغير السكاني',46:'السكان بالفئات الخمسية',
 75:'توقع الحياة عند الأعمار',77:'الناجون',79:'معدلات الوفيات حسب العمر',86:'نسبة الإعالة الكلية'}
FOCUS=[818,900,912,922,903,947,434,729,376,275,400,682]
CORE=[49,19,61,55,59,65,67,72,86,54]
EXTRA=[57,60,70,83,84,85,17,18,56,24,51,52,50,62,63]
AGEY=[1950,1980,2000,2024,2050,2075,2100]
series={}; methods={}
WHITE={70:[228,40,45],86:[1015,1016],83:[1015],84:[1015],85:[1015],77:[7,75,57]}
def take(key, sample):
    d=full.get(key)
    if not d: return
    out={}; meth={}
    ind=int(key.split('|')[0])
    w=WHITE.get(ind)
    for sa,yd in d.items():
        if w and int(sa.split(',')[1]) not in w: continue
        yrs=sorted(int(y) for y in yd)
        keep=[y for y in yrs if (not sample or y%5==0)]
        out[sa]={str(y):round(yd[str(y)][0],4) for y in keep}
        meth[sa]={str(y):yd[str(y)][1] for y in keep}
    series[key]=out; methods[key]=meth
for ind in CORE:
    for loc in LOC_AR:
        take('%d|%d|0'%(ind,loc), loc not in FOCUS)
for ind in EXTRA:
    for loc in FOCUS: take('%d|%d|0'%(ind,loc), False)
for ind in (46,77):
    for loc in (818,900,912,922,903):
        k='%d|%d|0'%(ind,loc); d=full.get(k)
        if not d: continue
        out={}; meth={}
        for sa,yd in d.items():
            keep=[y for y in AGEY if str(y) in yd]
            out[sa]={str(y):round(yd[str(y)][0],4) for y in keep}
            meth[sa]={str(y):yd[str(y)][1] for y in keep}
        if out: series[k]=out; methods[k]=meth
for loc in (818,900,912):
    for v in (9,10,11,13,16,12): take('49|%d|%d'%(loc,v), False)
for loc in (818,900,912):
    for v in (9,10): take('19|%d|%d'%(loc,v), False)
for v in (9,10,11): take('19|818|%d'%v, False)
for v in (9,10): take('61|818|%d'%v, False)
locs={str(k):{'ar':v,'en':meta['locations'][str(k)][0],'iso3':meta['locations'][str(k)][1]} for k in LOC_AR}
inds={str(k):{'ar':IND_AR.get(k,meta['indicators'][str(k)][1]),'en':meta['indicators'][str(k)][1]} for k in set(int(k.split('|')[0]) for k in series)}
pay={'meta':{'locations':locs,'indicators':inds,'ageLabels':meta['age_labels'],
     'source':{'name':'World Population Prospects 2024','citation':'United Nations, Department of Economic and Social Affairs, Population Division (2024). World Population Prospects: The 2024 Revision, custom data acquired via website.','url':'https://population.un.org/wpp/','api':'https://population.un.org/dataportalapi/','licence':'Creative Commons license CC BY 3.0 IGO'}},
     'series':series,'methods':methods}
json.dump(pay, open('/tmp/unpd/payload.json','w'), ensure_ascii=False)
import os
print('payload MB', round(os.path.getsize('/tmp/unpd/payload.json')/1e6,2), 'series', len(series))
