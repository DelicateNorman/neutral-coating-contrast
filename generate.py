"""Propose centers by high-precision Newton iteration. Separate verifier required."""
from fractions import Fraction as F
from math import comb
import mpmath as mp
from equations import evaluate
import json,sys

def initial(n):
    # Peel alternating shears from the even/odd parts of prod(1+z/j).
    p=[F(1)]
    for j in range(1,n+1):
        p=[a+b/j for a,b in zip(p+[F(0)],[F(0)]+p)]
    g=[]
    for m in reversed(range(1,n+1)):
        t=p[m]/p[m-1]
        g.append(t)
        for i in range(m,0,-2):p[i]-=t*p[i-1]
    h=[mp.mpf(z.numerator)/z.denominator for z in reversed(g)]
    s=sum(h)/2
    K=s+mp.sqrt(s*s-1) if s>1 else mp.mpf('1.75')
    return [q/(2*s) for q in h[:-1]]+[K]

def propose(n):
    mp.mp.dps=130
    v=initial(n)
    for _ in range(15):
        y,J=evaluate(v)
        step=mp.lu_solve(mp.matrix(J),mp.matrix(y))
        v=[a-b for a,b in zip(v,step)]
        if max(map(abs,step))<mp.mpf('1e-85'):break
    assert max(map(abs,step))<mp.mpf('1e-85') and min(v)>0 and sum(v[:-1])<1
    print(n,mp.nstr(v[-1],18),flush=True)
    return [str(int(mp.nint(a*10**90))) for a in v]

if __name__=='__main__':
    out=[]
    for n in [2,3,4,6,8,10,12,16,20,24,32,40]:
        out.append(propose(n))
    with open('centers.json','w') as f:json.dump(out,f,indent=1)
