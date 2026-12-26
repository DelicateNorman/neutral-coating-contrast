"""Real-ball contraction and cost checks for alternating reciprocal layers."""
from flint import arb as R,arb_mat,ctx
from equations import evaluate
from pathlib import Path
import sys,json
ctx.prec=580

def need(x):
    if not x:raise ValueError("invalid or inconclusive certificate")

def check(a):
    need(type(a) is list and 2<=len(a)<=40)
    n=len(a)
    need(all(type(t) is str and t.isascii() and t.isdigit() and 1<=len(t)<=94 and t[0]!='0' for t in a))
    x=[R(int(t))/10**90 for t in a]
    r=R(1)/10**48
    box=[v+R(0,r.upper()) for v in x]
    need(all(v>0 for v in box) and sum(box[:-1])<1 and box[-1]>1)
    y,D=evaluate(x)
    _,J=evaluate(box)
    try:inv=arb_mat(D).inv()
    except (ValueError,ZeroDivisionError):raise ValueError("center singular")
    E=arb_mat([[int(i==j) for j in range(n)] for i in range(n)])-inv*arb_mat(J)
    b=inv*arb_mat([[t] for t in y])
    for i in range(n):
        q=sum(abs(E[i,j]) for j in range(n))
        need(abs(b[i,0])+q*r<r)
    K=box[-1]
    S=(K+1/K)/2
    lower=2*sum(R(1)/j for j in range(1,n+1))-sum(R(1)/j for j in range(1,2*n+1))
    need(lower<S)
    if n==40:need(S-lower<R(2)/100)
    return K,S-lower

def bound():
    c=R(27)/10
    d=4/(3*c*c)
    C=2/((1-d)*(1-d*d))
    value=c.log()+((C*d).cosh()-1)*((c*R.pi()/2).log()+45/R.pi()**4)
    need(value<R(121)/100)
    return value

if __name__=="__main__":
    data=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'centers.json').read_text())
    need(type(data) is list and all(type(q) is list for q in data))
    need([len(a) for a in data]==[2,3,4,6,8,10,12,16,20,24,32,40])
    print("upper additive estimate",bound().str(18))
    print("order, high conductivity, certified trial cost minus lower bound")
    for a in data:
        K,gap=check(a)
        print(len(a),K.str(16),gap.str(14))
