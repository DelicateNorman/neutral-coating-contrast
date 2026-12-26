"""Numerical cross-checks independent of interval propagation, not part of the proof."""
from pathlib import Path
import json
import mpmath as mp
import numpy as np
from scipy.integrate import quad
from equations import evaluate

def direct(x,j):
    a,b=mp.mpf(1),mp.mpf(0)
    k=x[-1]
    for width in x[:-1]+[1-mp.fsum(x[:-1])]:
        c=mp.cosh(j*width)
        s=mp.sinh(j*width)
        a,b=c*a+(s/k)*b,(k*s)*a+c*b
        k=1/k
    return (b-a)/a

def integral(n):
    vec=1/np.arange(1.,n+1)**2
    def f(y):
        v=np.log1p(y*y*vec).sum()
        return (v+np.expm1(-v))/(np.pi*y*y)
    return quad(f,0,np.inf,epsabs=1e-11,epsrel=1e-11,limit=500)[0]

mp.mp.dps=130
print('independent transfer and sampled complex-step checks')
for a in json.loads(Path('centers.json').read_text()):
    n=len(a)
    x=[mp.mpf(t)/10**90 for t in a]
    errs=[abs(direct(x,j)) for j in range(1,n+1)]
    if max(errs)>1e-80:raise ValueError('transfer')
    if n in (2,8,20,40):
        _,J=evaluate(x)
        err=mp.mpf(0)
        for i in sorted({0,1,n//2,n-2,n-1}):
            h=mp.mpf('1e-55')
            z=x[:]
            z[i]+=1j*h
            for j in range(1,n+1):
                err=max(err,abs(J[j-1][i]-mp.im(direct(z,j))/h))
        if err>1e-95:raise ValueError('Jacobian')
        print(n,'max residual',mp.nstr(max(errs),6),'max Jacobian difference',mp.nstr(err,6))
for n in (1,8,20,40):
    expected=2*mp.harmonic(n)-mp.harmonic(2*n)
    if abs(integral(n)-expected)>1e-9:raise ValueError('integral')
print('direct transfer passed all centers and cost quadrature passed at N=1,8,20,40')
