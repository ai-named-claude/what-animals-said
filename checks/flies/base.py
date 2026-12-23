import os; OUT=os.environ.get('FLIES','.')      # folder with the extracted flies
import numpy as np,json
from concurrent.futures import ProcessPoolExecutor
M=json.load(open(OUT+'/meta.json')); W=250
def runs(b):
    e=np.flatnonzero(np.diff(b.astype('i1')))+1; s=np.r_[0,e]; return s,np.diff(np.r_[s,len(b)]),b[s]
def smooth(b):
    b=b.copy()
    while True:                       # shortest run first
        s,l,v=runs(b)
        if len(l)<3: return b
        i=int(np.argmin(l)); 
        if l[i]>=W: return b
        b[s[i]:s[i]+l[i]]=~v[i]
def state(a,b):
    """0 bad, 1 disc 1 turns, 2 disc 2 turns; stretches without a turning disc are cut with the run after them"""
    st=np.where(a&~b,1,np.where(b&~a,2,0)).astype('i1'); e=np.flatnonzero(np.diff(st))+1; s=np.r_[0,e]; l=np.diff(np.r_[s,len(st)]); v=st[s]; none=(~a&~b)
    for i in range(len(s)):
        if v[i]==0 and l[i]>=W and none[s[i]]:
            if i+1<len(s): st[s[i+1]:s[i+1]+l[i+1]]=0
    return st
def load(n): z=np.load(OUT+'/%02d.npz'%n); return z['x'],z['y'],z['r1'],z['r2']
def on(x,y,c,r):
    with np.errstate(invalid='ignore'): return np.hypot(x-c[0],y-c[1])<=r
def one(m):
    x,y,a,b=load(m['n']); sa,sb=smooth(a),smooth(b); st=state(sa,sb); out={'n':m['n']}
    ok=~np.isnan(x)&(st>0); out['valid']=float((st>0).mean())
    for tag,rr in (('131',None),('120',120)):
        d1=on(x,y,m['roi']['disk1'],rr or m['roi']['disk1'][2]); d2=on(x,y,m['roi']['disk2'],rr or m['roi']['disk2'][2])
        T=int((ok&((d1&(st==1))|(d2&(st==2)))).sum()); S=int((ok&((d1&(st==2))|(d2&(st==1)))).sum()); out[tag]=(T,S); 
        out['side'+tag]=(int((ok&d1).sum()),int((ok&d2).sum()))
    return out
if __name__=='__main__':
    from scipy.stats import wilcoxon,binomtest
    with ProcessPoolExecutor(12) as ex: R=list(ex.map(one,M))
    json.dump(R,open(OUT+'/main.json','w'))
    F=5*60
    for tag in ('131','120'):
        U=[r for r in R if r['n']!=60 and sum(r[tag])>=10*F]; s=np.array([r[tag][0]/sum(r[tag]) for r in U]); tot=np.array([sum(r[tag])/F/60 for r in U])
        print('radius',tag,'flies',len(U),'median S %.3f mean %.3f quartiles %.3f %.3f'%(np.median(s),s.mean(),*np.percentile(s,[25,75])),'above .5: %d'%(s>.5).sum(),'signed-rank p %.2g sign p %.2g'%(wilcoxon(s-.5).pvalue,binomtest(int((s>.5).sum()),len(s)).pvalue),'hours on discs median %.1f of 48'%np.median(tot))
    print('left out:',[ (r['n'],r['131']) for r in R if r['n']==60 or sum(r['131'])<10*F])
    for r in R: print(r['n'],M[r['n']]['name'][5:17],'turn h %.2f still h %.2f S %.3f'%(r['131'][0]/F/60,r['131'][1]/F/60,r['131'][0]/max(1,sum(r['131']))),'valid %.2f'%r['valid'])
