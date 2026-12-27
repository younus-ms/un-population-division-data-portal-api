# independent verifier: own CSV parser, no code shared with the app or with prep.py
import os, json, re, glob
RAW='/tmp/unpd/raw'
data={}
for path in glob.glob(RAW+'/*.csv'):
    m=re.search(r'ind(\d+)_loc(\d+)_(M|v(\d+))_(\d+)_(\d+)\.csv', path)
    if not m: continue
    ind=int(m.group(1)); loc=int(m.group(2)); var=0 if m.group(3)=='M' else int(m.group(4))
    with open(path, encoding='utf-8-sig') as fh:
        lines=[l.rstrip('\n') for l in fh if l.strip()]
    head=lines[1].split('|')
    ci={n:i for i,n in enumerate(head)}
    for l in lines[2:]:
        p=l.split('|')
        if len(p)<=ci['Value']: continue
        key=(ind,loc,var)
        data.setdefault(key,{})[(int(p[ci['SexId']]),int(p[ci['AgeId']]))]=data.setdefault(key,{}).get((int(p[ci['SexId']]),int(p[ci['AgeId']])),{})
        data[key][(int(p[ci['SexId']]),int(p[ci['AgeId']]))][int(p[ci['TimeLabel']])]=float(p[ci['Value']])
def V(ind,loc,y,var=0,sex=3,age=188):
    return data.get((ind,loc,var),{}).get((sex,age),{}).get(y)
from decimal import Decimal, ROUND_HALF_UP
def F(n,d=0):
    q=Decimal(1).scaleb(-d)
    v=Decimal(str(n)).quantize(q, rounding=ROUND_HALF_UP)
    return '{:,}'.format(v) if d==0 else ('{:,.'+str(d)+'f}').format(v)
an=json.load(open('/tmp/unpd/analyses_partial.json'))['items']
byid={a['id']:a for a in an}
cases=[]
def case(aid, ind, loc, y, dec=0, label=''):
    v=V(ind,loc,y)
    if v is None: return
    a=byid.get(aid)
    if not a: return
    cases.append({'id':aid,'ind':ind,'loc':loc,'year':y,'expected':F(v,dec),'label':label})
# pick analyses whose figures contain a direct single value for (ind,loc,year)
targets=[(49,818,2024),(49,818,1950),(49,818,2000),(49,818,2030),(49,818,2050),(49,818,2100),
 (49,900,2024),(49,900,2100),(49,912,2024),(49,682,2024),(49,784,2024),(49,434,2024),
 (19,818,1950),(19,818,2024),(19,818,2050),(19,682,2024),(19,784,2024),(19,368,2024),
 (61,818,1950),(61,818,2024),(61,900,2024),(61,912,2024),(67,818,2024),(67,434,2024),
 (86,818,2024),(86,818,2050),(54,682,2024),(54,818,2024),(65,818,2024),(57,818,2024),
 (60,818,2024),(55,818,2024),(59,818,2024),(18,818,2024),(72,818,2024)]
def dec_for(ind):
    return 3 if ind in (19,56) else 2 if ind==18 else (2 if ind in (61,55,59,54,62,63) else (1 if ind in (67,86,72,85) else 0))
used=set()
for ind,loc,y in targets:
    v=V(ind,loc,y)
    if v is None: continue
    exp=F(v,dec_for(ind))
    cand=[a for a in an if a['ind']==ind and a['loc']==loc and a['year']==y and a['id'] not in used and any(str(f[2]).replace('−','-')==exp for f in a['ar']['figures']) or exp in a['ar']['formula']]
    if not cand:
        cand=[a for a in an if a['ind']==ind and a['loc']==loc and a['id'] not in used]
    if not cand: continue
    a=cand[0]; used.add(a['id'])
    cases.append({'id':a['id'],'ind':ind,'loc':loc,'year':y,'expected':exp,'label':'analysis %d'%a['id']})
# also verify a few numbers that appear on the series screen (select-driven)
extra=[(49,818,1950),(19,818,2024),(61,900,2024),(49,682,2024)]
for ind,loc,y in extra:
    v=V(ind,loc,y)
    dec=3 if ind in (19,) else (2 if ind==61 else 0)
    cases.append({'id':None,'ind':ind,'loc':loc,'year':y,'expected':F(v,dec),'label':'series screen'})
json.dump({'cases':cases,'n':len(cases)}, open('/tmp/unpd/verify_cases.json','w'))
print('cases',len(cases))
for c in cases[:5]: print(c)
