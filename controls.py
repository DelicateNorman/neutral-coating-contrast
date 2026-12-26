"""Known-invalid centers, including in-domain perturbations of the 40-layer witness."""
from pathlib import Path
import json
from verify import check
data=json.loads(Path('centers.json').read_text())
a=data[-1]
tests=[[],a[:1],a+a,['0']+a[1:],[' '+a[0]]+a[1:],['-'+a[0]]+a[1:],
       [1]+a[1:],['1'*95]+a[1:],['０']+a[1:],['0'+a[0]]+a[1:],
       [str(10**90)]+a[1:],a[:-1]+[str(10**90)],a[1::-1]+a[2:]]
for i in [0,-1]:
    for s in (-1,1):
        b=a[:]
        b[i]=str(int(a[i])+s*10**46)
        tests.append(b)
for test in tests:
    try:check(test)
    except ValueError:continue
    raise ValueError('accepted invalid center')
print('rejected',len(tests),'negative controls')
