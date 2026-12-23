import os; OUT=os.environ.get('FLIES','.')      # folder with the extracted flies
import h5py,numpy as np,sys,os,json
from concurrent.futures import ProcessPoolExecutor
P=sys.argv[1]                               # doubleCaro_61_48h.mat
def one(n):
    f=h5py.File(P,'r'); refs=f['#subsystem#/MCOS'][()].ravel(); b=2+103*n
    D=f[refs[b+97]]; I=f[refs[b+100]]; C=f[refs[b+101]]; assert 'rot1' in D and 'rigID' in I and 'mm2pix' in C
    t0=[float(f[refs[b+1+k]][()].ravel()[0]) for k in range(96)]
    cat=lambda k:np.concatenate([f[r][()].ravel() for r in D[k][()].ravel()])
    fc=[int(f[r][()].ravel()[0]) for r in D['frameCount'][()].ravel()]
    x,y,q,r1,r2=[cat(k) for k in ('x','y','qual','rot1','rot2')]
    S=lambda o:''.join(map(chr,o[()].ravel()))
    roi={k:[float(C['rois'][k][a][()].ravel()[0]) for a in ('x','y','rmax')] for k in ('disk1','disk2','food','arena')}
    m=dict(n=n,name=S(I['fullName']),rig=S(I['rigID']),m1=S(I['motorDir1']) if 'motorDir1' in I else None,temp=float(I['temperature'][()].ravel()[0]),hum=float(I['humidity'][()].ravel()[0]),
      roi=roi,mm=float(C['mm2pix'][()].ravel()[0]),t0=t0,fc=fc,lens=[len(v) for v in (x,y,q,r1,r2)])
    np.savez(OUT+'/%02d.npz'%n,x=x.astype('f4'),y=y.astype('f4'),r1=r1.astype(bool),r2=r2.astype(bool)); return m
if __name__=='__main__':
    with ProcessPoolExecutor(8) as ex: M=list(ex.map(one,range(61)))
    json.dump(M,open(OUT+'/meta.json','w'))
    for m in M: print(m['n'],m['name'],m['rig'],m['m1'],m['temp'],m['roi']['disk1'],m['roi']['disk2'],round(m['mm'],2),sum(m['fc']),set(m['lens']),min(m['fc']),max(np.diff(m['t0']))/6e4,min(np.diff(m['t0']))/6e4)
