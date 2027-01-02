# worlds drawn from the authors' own model at its best fit (41 bees): how often are heated shares as split as the real ones?
import sys, io, contextlib
sys.path.insert(0,'/w'); src=open('/w/laplace.py').read().split("B_=B.SETS[N]")[0]; sys.argv=['x','all']; exec(src)
rng=np.random.default_rng(1)
for name,q in (('all',[1.942,-1.609,-.121,-.973,-.146,.662,-.188]),('included',[2.377,-1.545,-.063,-1.316,-2.182,.975,-14.029])):
    c,k0,n0,k1,n1=B.data(B.SETS[name]); a,b,t,g,l0,l1,z=q; s0,s1,r=np.exp(l0),np.exp(l1),np.tanh(z)
    real=(k1/n1); print(name,'real: zeros',(k1==0).sum(),'between 0 and .3:',((real>0)&(real<.3)).sum())
    R=[]
    for _ in range(20000):
        x,y=rng.standard_normal((2,len(c))); u0=s0*x; u1=s1*(r*x+np.sqrt(1-r*r)*y); p=1/(1+np.exp(-(a+b*c+t+g*c+u0+u1))); k=rng.binomial(n1.astype(int),p); s=k/n1; R.append(((k==0).sum(),((s>0)&(s<.3)).sum()))
    R=np.array(R); print('  model: mean zeros %.2f, mean between %.2f, P(zeros >= real and none between) %.4f, P(none between) %.4f'%(R[:,0].mean(),R[:,1].mean(),((R[:,0]>=(k1==0).sum())&(R[:,1]==0)).mean(),(R[:,1]==0).mean()))
# permutation trend, exact one-sided and two-sided
import itertools
from math import comb
from collections import Counter
for name in ('included','all'):
    S=B.SETS[name]; n=Counter(b['c'] for b in S); z=Counter(b['c'] for b in S if b[1][0]==0); m=sum(z.values()); T=sum(k*v for k,v in z.items()); tot=comb(len(S),m); dist=Counter()
    for v in itertools.product(*[range(m+1)]*4):
        if sum(v)==m: dist[sum(a*b for a,b in zip((10,20,30,40),v))]+=np.prod([comb(n[a],b) for a,b in zip((10,20,30,40),v)],dtype=float)
    mu=sum(k*v for k,v in dist.items())/tot; print(name,'T',T,'mean %.2f'%mu,'one-sided %.4f two-sided %.4f'%(sum(v for k,v in dist.items() if k>=T)/tot,sum(v for k,v in dist.items() if abs(k-mu)>=abs(T-mu)-1e-9)/tot))
