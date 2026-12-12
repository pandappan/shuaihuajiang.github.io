"""Run in any directory. Requires numpy and matplotlib."""
import os, csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
os.chdir(Path(__file__).resolve().parent)
plt.rcParams.update({'font.size':13,'svg.fonttype':'path','svg.hashsalt':'at2'})
def solve(n):
    h = 6/n
    a, b = 1/h+h/3, -1/h+h/6
    K = np.zeros((n+1,n+1))
    for i in range(n):
        K[i:i+2,i:i+2] += [[a,b],[b,a]]
    d = np.zeros(n+1)
    d[[0,-1]] = [1,np.exp(-6)]
    d[1:-1] = np.linalg.solve(K[1:-1,1:-1], -(K@d)[1:-1])
    x = np.linspace(0,6,n+1)
    t = .5+np.array([-1,1])/np.sqrt(12)
    z = x[:-1,None]+h*t
    err = np.interp(z,x,d)-np.exp(-z)
    return x,d,np.sqrt(h/2*np.sum(err**2))
rows=[]
for n in (6,12,24,48):
    x,d,e=solve(n)
    rows.append([n,6/n,d[n//6],e])
with open('results.csv','w') as f:
    w=csv.writer(f)
    w.writerow(['N','h_over_ell','d_at_one','L2_gauss'])
    w.writerows(rows)
for k in ['cover','profile','error']:
    cover=k=='cover'
    fg,bg=('#ecfaf7','#102f45') if cover else ('#18384d','#f3f8f8')
    fig,ax=plt.subplots(figsize=(10.8,4.68) if cover else (5.6,4),layout='constrained')
    fig.set_facecolor(bg);ax.set_facecolor(bg)
    if k=='error':
        h=np.array(rows)[:,1]
        ax.loglog(h,np.array(rows)[:,3],'o-',color='#097773',lw=2,label='FEM')
        ax.loglog(h,h*h*.03,'--',color='#ce602c',label=r'$0.03 h_*^2$')
        ax.set(xlabel=r'$h_* = h / \ell$',ylabel=r'$L^2$ error')
    else:
        z=np.linspace(0,6,500)
        ax.plot(z,np.exp(-z),lw=3,color='#75efd3' if cover else '#097773',label=r'$\exp(-\xi)$')
        for n,c in [(6,'#ffb96a' if cover else '#c1572e'),(12,'#9cc8ff')][:2 if cover else 1]:
            x,d,_=solve(n)
            ax.plot(x,d,'o--',color=c,label=f'FEM   N = {n}')
        ax.set(xlabel=r'$\xi = x / \ell$',ylabel=r'$d$')
    ax.tick_params(colors=fg)
    for a in [ax.xaxis.label,ax.yaxis.label]:a.set_color(fg)
    for sp in ax.spines.values():sp.set_visible(False)
    ax.grid(color=fg,alpha=.14);ax.legend(frameon=False,labelcolor=fg)
    fig.savefig(k+'.svg',metadata={'Date':None})
