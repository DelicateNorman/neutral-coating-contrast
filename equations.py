"""Outward propagation of normalized radial flux and its derivatives.
Variables: first n-1 log widths (core first), then high conductivity.
"""
def evaluate(x):
    n=len(x)
    lengths=x[:-1]+[1-sum(x[:-1])]
    K=x[-1]
    values=[]
    jac=[]
    for j in range(1,n+1):
        steps=[]
        y=0
        for i,h in enumerate(lengths):
            k=K if i%2==0 else 1/K
            t=(j*h).tanh() if hasattr(j*h,"tanh") else tanh(j*h)
            d=1+y*t/k
            dy=(1-t*t)/(d*d)
            dh=j*(1-t*t)*(k-y*y/k)/(d*d)
            dk=(t+2*y*t*t/k+y*y*t/(k*k))/(d*d)
            steps.append((dy,dh,dk*(1 if i%2==0 else -k*k)))
            y=(y+k*t)/d
        values.append(y-1)
        weights=[]
        drift=0
        chain=1
        for dy,dh,dk in reversed(steps):
            weights.append(dh*chain)
            drift+=chain*dk
            chain*=dy
        weights.reverse()
        jac.append([s-weights[-1] for s in weights[:-1]]+[drift])
    return values,jac

def tanh(x):
    import mpmath
    return mpmath.tanh(x)
