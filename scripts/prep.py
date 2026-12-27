import os, re, json, csv, collections
RAW='/tmp/unpd/raw'
pat=re.compile(r'ind(\d+)_loc(\d+)_(M|v(\d+))_(\d+)_(\d+)\.csv')
# full store: series[(ind,loc,variant)] = { (sexId, ageId): {year: (value, estTypeId)} }
store=collections.defaultdict(dict)
meta_loc={}; meta_ind={}; age_lab={}
est_types=collections.Counter()
for f in sorted(os.listdir(RAW)):
    m=pat.match(f)
    if not m: continue
    ind=int(m.group(1)); loc=int(m.group(2)); var=0 if m.group(3)=='M' else int(m.group(4))
    txt=open(os.path.join(RAW,f),encoding='utf-8-sig').read().split('\n')
    rows=[r for r in txt if r.strip()]
    if not rows: continue
    hdr=rows[1].split('|')
    ix={k:i for i,k in enumerate(hdr)}
    for r in rows[2:]:
        p=r.split('|')
        if len(p)<len(hdr): continue
        try:
            y=int(p[ix['TimeLabel']]); v=float(p[ix['Value']])
        except: continue
        sex=int(p[ix['SexId']]); age=int(p[ix['AgeId']]); et=int(p[ix['EstimateMethodId']])
        key=(ind,loc,var)
        store[key].setdefault((sex,age),{})[y]=(v,et)
        meta_loc[loc]=(p[ix['Location']],p[ix['Iso3']])
        meta_ind[ind]=(p[ix['Indicator']],p[ix['IndicatorDisplayName']],p[ix['Source']])
        age_lab[age]=(p[ix['AgeLabel']],p[ix['AgeStart']],p[ix['AgeEnd']])
        est_types[p[ix['EstimateMethod']]]+=1
print('series',len(store),'locations',len(meta_loc),'indicators',len(meta_ind))
print('est types',dict(est_types))
json.dump({'locations':meta_loc,'indicators':meta_ind,'age_labels':age_lab}, open('/tmp/unpd/meta.json','w'), ensure_ascii=False)
# dump full store as pickle-ish json for analysis stage (compact: nested dicts with int keys -> str)
full={}
for (ind,loc,var),bysexage in store.items():
    k='%d|%d|%d'%(ind,loc,var)
    full[k]={ '%d,%d'%sa: {str(y): [v[0],v[1]] for y,v in yd.items()} for sa,yd in bysexage.items()}
json.dump(full, open('/tmp/unpd/full.json','w'))
print('full.json MB', round(os.path.getsize('/tmp/unpd/full.json')/1e6,2))
