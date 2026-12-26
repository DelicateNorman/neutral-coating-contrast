"""Diagnostic plot for the independently certified trial centers."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import json
a=json.load(open("centers.json"))
n=np.array(list(map(len,a)))
x=np.array([int(t)/10**90 for t in a[n.tolist().index(8)]])
y=np.r_[0,np.cumsum(x[:-1]),1]
k=np.array([int(v[-1])/10**90 for v in a])
h=np.r_[0,np.cumsum(1/np.arange(1.,81))]
gap=(k+1/k)/2-2*h[n]+h[2*n]
ink,teal,rust='#16304a','#00796b','#af4b2f'
fig,(ax,b)=plt.subplots(1,2,figsize=(9.2,3.26),layout='constrained')
for p in (ax,b):
    p.spines[['top','right']].set_visible(False)
    p.spines[['left','bottom']].set_color('#9cadba')
    p.tick_params(colors=ink)
    p.xaxis.label.set_color(ink)
    p.yaxis.label.set_color(ink)
    p.set_axisbelow(True)
    p.grid(axis='y',color='#e6ebef')
for j in range(8):
    ax.fill_between(y[j:j+2],0,1 if j%2==0 else -1,color=teal if j%2==0 else rust)
ax.set_xlim(0,1)
ax.set_ylim(-1.24,1.24)
ax.set_yticks([-1,0,1],['1/K','1','K'])
ax.set_xlabel(r'Log radius $\log r$')
ax.set_ylabel('Conductivity (log scale)')
ax.set_title('Eight-layer coating',loc='left',weight='bold',color=ink)
b.plot(n,gap,'o-',markersize=5,color=teal)
b.set_yscale('log')
b.set_yticks([.02,.05,.1,.2],['0.02','0.05','0.10','0.20'])
b.minorticks_off()
b.set_xticks([2,8,16,24,32,40])
b.set_xlabel('Cancelled orders N')
b.set_ylabel('Trial cost above lower bound')
b.set_title('Verified examples',loc='left',weight='bold',color=ink)
b.annotate('0.01653',(40,gap[-1]),(39,.035),ha='right',arrowprops=dict(arrowstyle='-',color=ink),color=ink)
fig.savefig('coating.png',dpi=225)
