import os; OUT=os.environ.get('FLIES','.')      # folder with the extracted flies
import numpy as np,json
from concurrent.futures import ProcessPoolExecutor
from scipy.stats import wilcoxon
import base,visits
def centre(x,y,g,c0):
    """turning centre from pairs of frames of carried flies: p' = R p + t, robust least squares"""
    i=np.flatnonzero(g); 
    if len(i)<400: return None
    p=np.c_[x[i]-c0[0],y[i]-c0[1]].astype(float); q=np.c_[x[i+1]-c0[0],y[i+1]-c0[1]].astype(float); w=np.ones(len(i),bool)
    for _ in range(12):
        P=p[w];Q=q[w]; A=np.zeros((2*len(P),4)); A[0::2]=np.c_[P[:,0],-P[:,1],np.ones(len(P)),np.zeros(len(P))]; A[1::2]=np.c_[P[:,1],P[:,0],np.zeros(len(P)),np.ones(len(P))]
        s=np.linalg.lstsq(A,Q.ravel(),rcond=None)[0]; R=np.array([[s[0],-s[1]],[s[1],s[0]]]); e=np.hypot(*(q-(p@R.T+s[2:])).T); w=e<max(3,np.percentile(e,60))
    c=np.linalg.solve(np.eye(2)-R,s[2:]); return c[0]+c0[0],c[1]+c0[1],float(np.degrees(np.arctan2(s[1],s[0]))),float(np.hypot(s[0],s[1])),float(np.median(e))
def one(m):
    x,y,a,b=base.load(m['n']); st=visits.fill(base.state(base.smooth(a),base.smooth(b))); out=[]
    for d,k in ((1,'disk1'),(2,'disk2')):
        c0=m['roi'][k]; r=np.hypot(x-c0[0],y-c0[1]); th=np.arctan2(y-c0[1],x-c0[0]); dth=np.zeros(len(x)); dth[:-1]=np.degrees(np.angle(np.exp(1j*(th[1:]-th[:-1]))))
        nx=np.r_[r[1:],np.nan]
        with np.errstate(invalid='ignore'): g=(st==d)&(r>30)&(r<112)&(dth>125)&(dth<178)&(np.abs(nx-r)<12)
        c=centre(x,y,g,c0)
        if c is None: out.append(None); continue
        on,_,_=visits.visits(r,117,123); R=np.hypot(x-c[0],y-c[1]); dR=np.full(len(x),np.nan); dR[:-1]=np.abs(np.diff(R)); z=on&np.r_[on[1:],False]&(R>20)&~np.isnan(dR)
        T=z&(st==d)&(dth>100); S=z&(st==3-d)
        w1=[float((dR[T]>u).mean()) if T.sum()>300 else np.nan for u in (1,2,3)]; w0=[float((dR[S]>u).mean()) if S.sum()>300 else np.nan for u in (1,2,3)]
        # minutes in which the fly walked: change of radius over 60 s
        def far(Z):
            f=[]; 
            for s in range(0,len(R)-300,300):
                if Z[s:s+299].mean()>.95: seg=R[s:s+300]; seg=np.nanmedian(seg[:len(seg)//15*15].reshape(-1,15),axis=1); run=np.maximum.accumulate(seg); f.append(float((run-seg).max()))   # greatest move INWARD within the minute
            return f
        out.append(dict(c=[round(v,2) for v in c],off=round(float(np.hypot(c[0]-c0[0],c[1]-c0[1])),1),turn=w1,still=w0,med=[float(np.median(dR[T])) if T.sum()>300 else np.nan,float(np.median(dR[S])) if S.sum()>300 else np.nan],nT=int(T.sum()),nS=int(S.sum()),farT=far(z&(st==d)),farS=far(z&(st==3-d))))
    return out
if __name__=='__main__':
    MM=[m for m in base.M if m['n']!=60]
    with ProcessPoolExecutor(12) as ex: C=list(ex.map(one,MM))
    V=json.load(open(OUT+'/visits.json')); T=np.array([v['tot'] for v in V]); S=T[:,0]/(T[:,0]+T[:,1]); p=np.array([v['p6'] for v in V])
    G={'all':np.ones(60,bool),'favour':(S>.5)&(p<.05),'neither':p>=.05,'avoid':(S<.5)&(p<.05)}
    for nm,g in G.items():
        a=[];b=[];fT=[];fS=[]; na=0
        for i in np.flatnonzero(g):
            t=[v for q in C[i] if q for v in q['farT']]; s=[v for q in C[i] if q for v in q['farS']]
            if len(t)>=10 and len(s)>=10: fT.append(np.mean(np.array(t)>6)); fS.append(np.mean(np.array(s)>6)); na+=1
        if na>4: print('%-8s whole minutes on a disc in which the fly moved more than 1 mm INWARD: turning %.2f, still %.2f (medians, %d flies), more when turning %d, p %.2g'%(nm,np.median(fT),np.median(fS),na,sum(u>v for u,v in zip(fT,fS)),wilcoxon(np.array(fT)-np.array(fS)).pvalue))
        else: print(nm,'too few whole minutes:',na)
    json.dump(C,open(OUT+'/freeze_in.json','w'))
