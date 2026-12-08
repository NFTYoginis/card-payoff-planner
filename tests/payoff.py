import math
def months(B,apr,P):
    r=apr/1200; n=0; tot=0
    while B>0.005:
        i=B*r
        if P<=i: return None,None
        B=B+i-min(P,B+i); tot+=i; n+=1
        if n>1200: return None,None
    return n,tot
def multi(cards,total,order):
    # cards: dict name->(bal,apr,min); pay mins, extra to order
    c={k:list(v) for k,v in cards.items()}; m=0; done={}; interest=0
    while any(v[0]>0.005 for v in c.values()):
        m+=1
        for k,v in c.items():
            i=v[0]*v[1]/1200; v[0]+=i; interest+=i
        left=total
        for k,v in c.items():
            if v[0]>0: p=min(v[2],v[0]); v[0]-=p; left-=p
        for k in order:
            v=c[k]
            if v[0]>0 and left>0: p=min(left,v[0]); v[0]-=p; left-=p
        for k,v in c.items():
            if v[0]<=0.005 and k not in done: done[k]=m
        if m>1200: return None
    return done,m,round(interest)
if __name__=="__main__":
    import sys
    pcts=[2,3,4,5,6,8,10,12,15,20,25,33,50]
    aprs=[0,10,15,18,20,22,24,26,28,30]
    print("APR | "+" | ".join(f"{p}%" for p in pcts))
    for a in aprs:
        print(f"{a}% | "+" | ".join(str(months(10000,a,100*p)[0] or "never") for p in pcts))
    print()
    for a in aprs:
        print(f"{a}% | "+" | ".join((str(round(100*months(10000,a,100*p)[1]/10000)) if months(10000,a,100*p)[0] else "-") for p in pcts))
