import os; OUT=os.environ.get('FLIES','.')      # folder with the extracted flies
import json,numpy as np
from scipy.stats import wilcoxon,spearmanr
R=json.load(open(OUT+'/visits.json')); F=5; h=3600*F
T=np.array([r['tot'] for r in R]); n=np.array([r['n'] for r in R]); print(len(R),'flies; cycles',sorted(r['cycles'] for r in R)[:6])
S=T[:,0]/(T[:,0]+T[:,1])
def q(v): v=np.asarray(v,float); v=v[~np.isnan(v)]; return 'median %.3f [%.3f, %.3f]'%(np.median(v),*np.percentile(v,[25,75]))
print('SHARE (edge 117/123):',q(S),'above .5: %d'%(S>.5).sum(),'signed-rank p %.2g'%wilcoxon(S-.5).pvalue,' pooled time: %.3f (%.0f h of %.0f h)'%(T[:,0].sum()/T[:,:2].sum(),T[:,0].sum()/h,T[:,:2].sum()/h))
p1=np.array([r['p1'] for r in R if r['p1']]);p6=np.array([r['p6'] for r in R if r['p6']]); ss=np.array([s for s,r in zip(S,R) if r['p1']])
for t,p in (('per cycle',p1),('per hour',p6)): print('sign flips',t,': p<.05 above %d, below %d; p<.001 above %d below %d'%(((p<.05)&(ss>.5)).sum(),((p<.05)&(ss<.5)).sum(),((p<.001)&(ss>.5)).sum(),((p<.001)&(ss<.5)).sum()))
d=np.array([r['days'] for r in R if r['p1']]); dt=np.array([r['dayT'] for r in R if r['p1']]); g=(dt>1/6).all(1); print('day 1 against day 2, share: rho %.2f p %.2g (%d flies)'%(*spearmanr(d[g,0],d[g,1]),g.sum()))
Tb=T[:,0]; A=T[:,0]+T[:,1]
def grp(name,idx):
    s=S[idx]; print('  %-34s'%name,'n %d'%len(s),q(s),'above .5: %d'%(s>.5).sum(),'p %.2g'%wilcoxon(s-.5).pvalue)
grp('33 with most time on TURNING disc',np.argsort(-Tb)[:33]); grp('33 with most time on EITHER disc',np.argsort(-A)[:33]); grp('33 with most time on STILL disc',np.argsort(-T[:,1])[:33]); grp('first 33 in the file',np.argsort(n)[:33])
print('time on discs against share: rho %.2f p %.2g; hours on discs'%spearmanr(A,S),q(A/h))
print('\nARRIVALS turning vs still, per fly:',q(T[:,2]),q(T[:,3]),'ratio turning share',q(T[:,2]/(T[:,2]+T[:,3])),'p %.2g'%wilcoxon(T[:,2]/(T[:,2]+T[:,3])-.5).pvalue,'flies with more to turning %d'%(T[:,2]>T[:,3]).sum())
lt=T[:,4]/(T[:,0]/F/60); ls=T[:,5]/(T[:,1]/F/60); print('DEPARTURES per minute on disc: turning',q(lt),'still',q(ls),'p %.2g'%wilcoxon(np.log(lt+1e-3)-np.log(ls+1e-3)).pvalue,'leaves faster when turning %d'%(lt>ls).sum())
st=[];sp=[]
for r in R:
    e=np.array(r['ev']).reshape(-1,2); a=e[e[:,0]==1,1]; b=e[e[:,0]==0,1]; st.append((a.sum(),len(a))); sp.append((b.sum(),len(b)))
st=np.array(st);sp=np.array(sp); g=(st[:,1]>=5)&(sp[:,1]>=5); print('\nSTARTS under a fly: %d, left within 60 s %.3f; STOPS: %d, left %.3f'%(st[:,1].sum(),st[:,0].sum()/st[:,1].sum(),sp[:,1].sum(),sp[:,0].sum()/sp[:,1].sum()))
a=st[g,0]/st[g,1]; b=sp[g,0]/sp[g,1]; print('   per fly (%d with 5 of each): start'%g.sum(),q(a),'stop',q(b),'p %.2g'%wilcoxon(a-b).pvalue,'left more at start: %d, at stop %d'%((a>b).sum(),(a<b).sum()))
print('\nTHE AUTHORS MEASURE (visit to turning disc ends because it stops; visit to still disc ends because it starts), circle 131')
for tag in ('raw','smooth'):
    v=np.array([np.array(r['au'][tag]) for r in R],float)   # fly, disc, 4
    a=v[:,:,0]/v[:,:,1]; b=v[:,:,2]/v[:,:,3]
    for nm,idx in (('all',np.arange(len(R))),('33 most time on turning',np.argsort(-Tb)[:33]),('33 most time on either',np.argsort(-A)[:33]),('the other 27',np.argsort(-Tb)[33:])):
        o=[]
        for dd in (0,1):
            x=a[idx,dd];y=b[idx,dd];g=~np.isnan(x)&~np.isnan(y); o.append('disc %d: %.3f vs %.3f, p %.2g, %d of %d'%(dd+1,np.median(x[g]),np.median(y[g]),wilcoxon(x[g]-y[g]).pvalue,(x[g]>y[g]).sum(),g.sum()))
        print('  %-7s%-26s'%(tag,nm),'; '.join(o))
bl=np.array([np.array(r['au']['blip'],float) for r in R]); print('\nBLIPS with the fly on that disc: %d of %d = %.3f; expected from time there %.3f'%(bl[:,:,0].sum(),bl[:,:,1].sum(),bl[:,:,0].sum()/bl[:,:,1].sum(),(bl[:,:,1]*bl[:,:,2]).sum()/bl[:,:,1].sum()))
