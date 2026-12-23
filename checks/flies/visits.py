import os; OUT=os.environ.get('FLIES','.')      # folder with the extracted flies
import numpy as np,json,sys
from concurrent.futures import ProcessPoolExecutor
import base
F=5
def fill(st):
    """short moments in which both discs turn (one runs down, the other starts) go to the disc that starts"""
    e=np.flatnonzero(np.diff(st))+1; s=np.r_[0,e]; l=np.diff(np.r_[s,len(st)]); st=st.copy()
    for i in range(len(s)-1):
        if st[s[i]]==0 and l[i]<250: st[s[i]:s[i]+l[i]]=st[s[i+1]]
    return st
def visits(r,lo,hi):
    """entry when r<lo, exit when r>hi (no flicker at the edge); returns starts, ends"""
    v=np.zeros(len(r),'i1'); v[r<lo]=1; v[r>hi]=-1; v[np.isnan(r)]=0; i=np.where(v!=0,np.arange(len(r)),0); np.maximum.accumulate(i,out=i); s=v[i]==1
    d=np.diff(np.r_[0,s.astype('i1'),0]); return s,np.flatnonzero(d==1),np.flatnonzero(d==-1)
def share(on,turn,still,blipraw=None):
    """the authors' measure for one disc: of the ends of 'on while turning', the share that ends because the disc stops; and the reverse"""
    a=on&turn; b=on&still; ea=np.flatnonzero(a[:-1]&~a[1:])+1; eb=np.flatnonzero(b[:-1]&~b[1:])+1
    return int(b[ea].sum()),len(ea),int(a[eb].sum()),len(eb)
def one(m):
    x,y,a,b=base.load(m['n']); sa,sb=base.smooth(a),base.smooth(b); st=fill(base.state(sa,sb)); o=dict(n=m['n']); N=len(x)
    tot=np.zeros(8); cyc=[]; ev=[]; au={}
    e=np.flatnonzero(np.diff(st))+1; rs=np.r_[0,e]; rl=np.diff(np.r_[rs,N])
    pairs=[]; i=0
    while i<len(rs)-1:
        if st[rs[i]] and st[rs[i+1]] and rl[i]>600 and rl[i+1]>600: pairs.append(i); i+=2
        else: i+=1
    for k,s,raw in (('disk1',1,a),('disk2',2,b)):
        c=m['roi'][k]; r=np.hypot(x-c[0],y-c[1]); on,vs,ve=visits(r,117,123); T=st==s; S=st==3-s
        tot[0]+=(on&T).sum(); tot[1]+=(on&S).sum()
        vs2=vs[(vs>0)]; ve2=ve[ve<N]
        tot[2]+=T[vs2].sum(); tot[3]+=S[vs2].sum(); tot[4]+=T[ve2].sum(); tot[5]+=S[ve2].sum()
        # starts and stops under a fly: does it leave within 60 s? a spell must be long enough
        for i in range(1,len(rs)):
            t=rs[i]
            if st[t]==0 or st[t-1]==0 or t+300>N or rl[i]<600 or rl[i-1]<600: continue
            if on[t-25:t].all(): ev.append((int(st[t]==s),int((~on[t:t+300]).any())))
        # authors' measure, circle 131, raw and smoothed signal
        with np.errstate(invalid='ignore'): o31=r<=131
        for tag,t in (('raw',raw),('smooth',sa if s==1 else sb)): au.setdefault(tag,[]).append(share(o31,t,~t))
        # blips while the fly is on this disc, or not
        bl=np.flatnonzero(np.diff(raw.astype('i1'))!=0)+1; sm=sa if s==1 else sb; se=set(np.flatnonzero(np.diff(sm.astype('i1'))!=0)+1)
        bb=np.array([t for t in bl if t not in se],int); au.setdefault('blip',[]).append((int(o31[bb].sum()) if len(bb) else 0,len(bb),float(o31.mean())))
        # per 10-minute cycle: turning minus still
        for i in pairs:
            if True:
                A=on[rs[i]:rs[i]+rl[i]].sum(); B=on[rs[i+1]:rs[i+1]+rl[i+1]].sum(); cyc.append((i,int(A) if st[rs[i]]==s else int(B),int(B) if st[rs[i]]==s else int(A)))
    o['tot']=tot.tolist(); o['ev']=ev; o['au']=au
    C={}
    for i,t,u in cyc: q=C.setdefault(i,[0,0]); q[0]+=t; q[1]+=u
    D=np.array([[t-u,t+u] for t,u in C.values()],float); rng=np.random.default_rng(m['n'])
    o['cycles']=len(D)
    if len(D)<10: o['p1']=o['p6']=None; return o
    def flip(block):
        n=len(D); g=np.arange(n)//block; dd=np.bincount(g,weights=D[:,0]); sg=rng.choice([-1,1],size=(4000,len(dd))); return float(((np.abs(sg@dd)>=abs(dd.sum())-1e-9).sum()+1)/4001)
    o['p1']=flip(1); o['p6']=flip(6); o['days']=[float(D[g,0].sum()/max(1,D[g,1].sum())/2+.5) for g in (slice(0,len(D)//2),slice(len(D)//2,None))]; o['dayT']=[float(D[g,1].sum()/F/60) for g in (slice(0,len(D)//2),slice(len(D)//2,None))]
    return o
if __name__=='__main__':
    with ProcessPoolExecutor(12) as ex: R=list(ex.map(one,[m for m in base.M if m['n']!=60]))
    json.dump(R,open(OUT+'/visits.json','w')); print(len(R))
