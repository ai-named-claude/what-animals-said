from math import erfc, sqrt
from itertools import product, combinations
cow = [2121, 2127, 1120, 1115, 2104, 1058, 2131, 3117, 3119, 2029]
b1=[50,14,32,32,14,32,23,23,23,23]; feed=[59,23,23,14,32,23,23,32,41,32]; sp=[14,14,0,7,0,7,7,0,0,23]; b2=[41,23,23,41,7,23,14,14,14,23]
def lr(a,b):
    O=E=V=0
    for t in sorted(set(a+b)):
        n1=sum(x>=t for x in a); n2=sum(x>=t for x in b); d1=a.count(t); d=d1+b.count(t); n=n1+n2
        O+=d1; E+=d*n1/n; V+=d*(n1/n)*(n2/n)*(n-d)/(n-1) if n>1 else 0
    c=(O-E)**2/V; return c, erfc(sqrt(c/2))
for nm,a,b in (('b1-space',b1,sp),('b2-space (no censoring)',b2,sp),('feed-space',feed,sp),('b1-feed',b1,feed),('b2-feed',b2,feed)):
    d=[x-y for x,y in zip(a,b)]; s=abs(sum(d)); p=sum(abs(sum(e*x for e,x in zip(z,d)))>=s for z in product((1,-1),repeat=10))/1024
    print(nm,'logrank two groups chi2 %.2f raw P %.4f'%lr(a,b),'| paired exact raw P %.4f'%p,'x6 = %.3f'%min(1,6*p),'mean diff %.1f'%(sum(d)/10), 'higher',sum(x>0 for x in d),'equal',sum(x==0 for x in d))
print('mean b1-feed',sum(b1)/10,sum(feed)/10, 'nonzero space',sum(x>0 for x in sp),'above 7',sum(x>7 for x in sp))
