"""Second, separate way to the headline numbers: once per second, no smoothing of visits, disc state from a rolling majority."""
import os; OUT=os.environ.get('FLIES','.')      # folder with the extracted flies
import numpy as np,json,sys
from multiprocessing import get_context
M=[m for m in json.load(open(OUT+'/meta.json')) if m['n']!=60]
def job(m):
    z=np.load(OUT+'/%02d.npz'%m['n']); n=len(z['x'])//5; X=z['x'][:5*n:5]; Y=z['y'][:5*n:5]
    maj=lambda v:np.convolve(v[:5*n:5].astype(float),np.ones(61),'same')>30.5
    A=maj(z['r1']);B=maj(z['r2']); xy=A^B
    p1=np.hypot(X-m['roi']['disk1'][0],Y-m['roi']['disk1'][1])<120; p2=np.hypot(X-m['roi']['disk2'][0],Y-m['roi']['disk2'][1])<120
    # drop seconds within 310 s of a stretch (>60 s) in which no disc turned
    none=np.convolve((~A&~B).astype(float),np.ones(61),'same')>=60; bad=np.convolve(none.astype(float),np.ones(1241),'same')>0; use=xy&~bad
    t=int((use&((p1&A)|(p2&B))).sum()); s=int((use&((p1&B)|(p2&A))).sum())
    any_=p1|p2; idx=np.flatnonzero(any_); c=[0,0]
    if len(idx):
        prev=np.r_[-10**9,idx[:-1]]
        for i in idx[(idx-prev)>60]:
            if i and use[i]: c[0 if (p1[i] and A[i]) or (p2[i] and B[i]) else 1]+=1
    ev=[0,0,0,0]; ch=np.flatnonzero(A[1:]!=A[:-1])+1
    for i in ch:
        if i<10 or i+61>n or bad[i]: continue
        for p,D in ((p1,A),(p2,B)):
            if p[i-5:i].all():
                on=D[min(i+20,n-1)]; k=0 if on else 2; ev[k+1]+=1; ev[k]+=int((~p[i:i+61]).any())
    half=n//2; h=[]
    for sl in (slice(0,half),slice(half,None)):
        u=use[sl]; tt=(u&((p1[sl]&A[sl])|(p2[sl]&B[sl]))).sum(); ss=(u&((p1[sl]&B[sl])|(p2[sl]&A[sl]))).sum(); h.append(tt/max(1,tt+ss))
    return t,s,c,ev,h
if __name__=='__main__':
    with get_context('fork').Pool(12) as P: R=P.map(job,M)
    S=np.array([r[0]/(r[0]+r[1]) for r in R]); C=np.array([r[2] for r in R]); E=np.array([r[3] for r in R]).sum(0); H=np.array([r[4] for r in R])
    rk=lambda v:np.argsort(np.argsort(v)); print('share: median %.3f, above .5: %d of %d'%(np.median(S),(S>.5).sum(),len(S)))
    print('next disc after 60 s away: to the turning one %d of %d = %.3f; median fly %.3f'%(C[:,0].sum(),C.sum(),C[:,0].sum()/C.sum(),np.median(C[:,0]/C.sum(1))))
    print('starts: left within 60 s %d of %d = %.3f; stops %d of %d = %.3f'%(E[0],E[1],E[0]/E[1],E[2],E[3],E[2]/E[3])); print('first half against second half, rank correlation %.2f'%np.corrcoef(rk(H[:,0]),rk(H[:,1]))[0,1])
