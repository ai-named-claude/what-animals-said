from math import sqrt, exp, gamma, pi, erfc
import random
def tp(t,df):   # two-sided, Simpson
    f=lambda x: gamma((df+1)/2)/(sqrt(df*pi)*gamma(df/2))*(1+x*x/df)**(-(df+1)/2)
    n=4000; h=abs(t)/n; s=f(0)+f(abs(t))+sum((4 if i%2 else 2)*f(i*h) for i in range(1,n)); return 1-2*s*h/3
k=(613-45)/1800
G={'saline (printed .19)':[72,163,279,329,343,368,455],'acid (.003)':[370,384,404,452,467,476,501,613],'lidocaine after saline (.51)':[239,325,329,349,373,389,396],'lidocaine after acid (.005)':[53,57,74,92,198,270,320]}
V={}
for n,y in G.items():
    v=[(329-a)/k for a in y]; m=sum(v)/len(v); s=sqrt(sum((x-m)**2 for x in v)/(len(v)-1)); se=s/sqrt(len(v)); V[n]=v
    print(n,len(v),[round(x) for x in v],'mean %.0f se %.0f t %.2f two-sided P %.4f one-sided %.4f'%(m,se,m/se,tp(m/se,len(v)-1),tp(m/se,len(v)-1)/2))
b1=[50,14,32,32,14,32,23,23,23,23]; feed=[59,23,23,14,32,23,23,32,41,32]; d=[a-b for a,b in zip(b1,feed)]; random.seed(0)
B=sorted(sum(random.choices(d,k=10))/10 for _ in range(20000)); print('brush minus feed',d,sum(d)/10,'boot 95%%: %.1f to %.1f'%(B[500],B[19499]))
# two-part test, day 0 against sham: zeros 4/12 against 3/12, and P .0074 among those that came back
from statistics import NormalDist as N
z=N().inv_cdf(1-.0074/2); o=[(3,9),(4,8)]; e0=3.5; e1=8.5; c=sum((a-e0)**2/e0+(b-e1)**2/e1 for a,b in o); print('two-part chi2 %.2f + %.2f, P = %.3f'%(c,z*z,exp(-(c+z*z)/2)))
print('hens: share of crossings on the normal ration', sum([18,17,16,13,13,13,12,12])/160)
