"""bees_laplace.py data.txt included|all : the authors' model for entry 1 with the Laplace approximation (the default of R's glmer), written from scratch. Needs numpy, scipy and bees.py beside it.
Gives their printed values: log-likelihood -108.15, AIC 230.29, variances 0.013 and 7.02, correlation -1.00 (32 bees), AIC 386.95 (41 bees). By the reader who took the authors' side, January 2027."""
import sys, io, contextlib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); N=sys.argv[2]
sys.argv = ['bees.py', sys.argv[1]]
with contextlib.redirect_stdout(io.StringIO()): import bees as B
import numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln
from scipy.stats import norm
def lap(q, D, inter=True):
    q=list(q); g=q.pop(3) if inter else 0.
    a,b,t,l0,l1,zr=q; c,k0,n0,k1,n1=D
    s0=np.exp(np.clip(l0,-8,4)); s1=np.exp(np.clip(l1,-8,4)); r=np.tanh(zr)
    L=np.array([[s0,0],[s1*r,s1*np.sqrt(max(0,1-r*r))]])
    Z=np.array([[1,0],[1,1.]])  # obs unheated: b0 ; heated: b0+b1
    M=Z@L
    K=np.stack([k0,k1],1); N_=np.stack([n0,n1],1); eta0=np.stack([a+b*c,a+b*c+t+g*c],1)
    u=np.zeros((len(c),2)); 
    def obj(u):
        e=eta0+u@M.T; return (K*e-N_*np.logaddexp(0,e)).sum(1)-.5*(u*u).sum(1)
    f=obj(u)
    for it in range(60):
        e=eta0+u@M.T; p=1/(1+np.exp(-e)); gr=(K-N_*p)@M-u; W=N_*p*(1-p)
        H=np.einsum('ni,ij,ik->njk',W,M,M)+np.eye(2); st=np.linalg.solve(H,gr[:,:,None])[:,:,0]
        s=np.ones(len(c)); 
        for h in range(30):
            un=u+s[:,None]*st; fn=obj(un); bad=fn<f-1e-12
            if not bad.any(): break
            s[bad]/=2
        u=un; 
        if np.abs(fn-f).max()<1e-11: f=fn; break
        f=fn
    e=eta0+u@M.T; p=1/(1+np.exp(-e)); W=N_*p*(1-p); H=np.einsum('ni,ij,ik->njk',W,M,M)+np.eye(2)
    con=(gammaln(N_+1)-gammaln(K+1)-gammaln(N_-K+1)).sum(1)
    return -(f+con-.5*np.log(np.linalg.det(H))).sum()
B_=B.SETS[N]; D=B.data(B_)
best=None
for inter in (True,False):
    res=[]
    for st in ((3,-1.5,-.5,-.5,-2,1,-2),(3,-1.5,-.5,-.5,-2,1,0),(4,-1.5,1,-1.2,-1,.9,-1)):
        x=list(st) if inter else list(st[:3]+st[4:])
        m=minimize(lap,x,args=(D,inter),method='Nelder-Mead',options=dict(maxiter=8000,maxfev=8000,xatol=1e-5,fatol=1e-7,adaptive=True))
        m=minimize(lap,m.x,args=(D,inter),method='Nelder-Mead',options=dict(maxiter=8000,maxfev=8000,xatol=1e-5,fatol=1e-7,adaptive=True)); res.append(m)
    m=min(res,key=lambda z:z.fun); print(N,inter,'Laplace logLik %.2f AIC %.2f'%(-m.fun,2*m.fun+2*len(m.x)),np.round(m.x,3),[round(-z.fun,2) for z in res],flush=True)
    if inter:
        h=1e-3; n=len(m.x); E=np.eye(n)*h
        F=lambda d: lap(m.x+d,D,True)
        idx=[0,1,2,3]
        Hs=np.array([[(F(E[i]+E[j])-F(E[i]-E[j])-F(E[j]-E[i])+F(-E[i]-E[j]))/4/h/h for j in idx] for i in idx]); z=m.x[3]/np.sqrt(np.linalg.inv(Hs)[3,3]); print('   g z %.3f P %.4f var0 %.4f var1 %.3f rho %.3f'%(z,2*norm.sf(abs(z)),np.exp(2*m.x[4]),np.exp(2*m.x[5]),np.tanh(m.x[6])))
        keep=m
    else: print('   LR %.2f'%(2*(m.fun-keep.fun)))
