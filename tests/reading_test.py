import random, math
from payoff import months
PCTS=[2.5,3,3.5,4,4.5,5,5.5,6,7,8,9,10,11,12,13,14,15,17,20,25,33,50]
APRS=[0,10,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30]
MS=[3,4,5,6,7,8,9,10,11,12,14,15,16,18,20,21,24,27,30,36,42,48,60]
T1={(a,p):months(10000,a,100*p)[0] for a in APRS for p in PCTS}
def need(a,n):
    r=a/1200
    return 100*(r/(1-(1+r)**-n) if r else 1/n)
T3={(a,n):need(a,n) for a in APRS for n in MS}
def row(apr): return min(APRS,key=lambda a:(abs(a-apr),-a))
def read_months(B,apr,P,rnd):
    a=row(apr); pct=100*P/B
    lo=max([p for p in PCTS if p<=pct],default=None); hi=min([p for p in PCTS if p>=pct],default=None)
    if lo is None or T1[(a,lo)] is None: return None
    if hi is None: return T1[(a,lo)]
    if lo==hi: v=T1[(a,lo)]
    else:
        if T1[(a,hi)] is None: return None
        f=(pct-lo)/(hi-lo); v=T1[(a,lo)]+f*(T1[(a,hi)]-T1[(a,lo)])
    return rnd(v)
def read_need(B,apr,n):
    a=row(apr)
    lo=max([m for m in MS if m<=n]); hi=min([m for m in MS if m>=n])
    v=T3[(a,lo)] if lo==hi else T3[(a,lo)]+(n-lo)/(hi-lo)*(T3[(a,hi)]-T3[(a,lo)])
    return round(B*v/100/10)*10
random.seed(1); errs={'nearest':[], 'up':[]}; nerr=[]; verdict_bad=0; N=3000
for _ in range(N):
    B=random.randint(1500,30000); apr=random.uniform(14,30); pct=random.uniform(2.6,45); P=B*pct/100
    ex=months(B,apr,P)[0]
    if ex is None: continue
    for k,f in [('nearest',lambda v: int(math.floor(v+0.5))),('up',math.ceil)]:
        g=read_months(B,apr,P,f)
        if g: errs[k].append(g-ex)
    n=random.choice([m for m in range(3,49)])
    if n in MS or True:
        nd=read_need(B,apr,n); exn=need(apr,n)*B/100
        nerr.append(100*(nd-exn)/exn)
        # verdict: target n months at payment P -> yes if read months <= n
        g=read_months(B,apr,P,lambda v:int(math.floor(v+0.5)))
        if g and ((g<=n)!=(ex<=n)): verdict_bad+=1
import statistics as st
for k,v in errs.items():
    print(k, 'mean',round(st.mean(v),2),'exact%',round(100*sum(e==0 for e in v)/len(v)),'within1%',round(100*sum(abs(e)<=1 for e in v)/len(v)),'min',min(v),'max',max(v))
print('need%err mean',round(st.mean(nerr),2),'max abs',round(max(map(abs,nerr)),1))
print('wrong verdicts (nearest):',verdict_bad,'of',N)
