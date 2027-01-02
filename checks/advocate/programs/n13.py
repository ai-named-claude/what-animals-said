from math import *
def lc(n,k): return lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)
def P(z): return erfc(abs(z)/sqrt(2))
a,b=18,10   # chose yellow: balls in yellow, balls in blue->yellow 11
ll=lambda k,n: k*log(k/n)+(n-k)*log(1-k/n)
def lr(k1,k2,n=21): return 2*(ll(k1,n)+ll(k2,n)-ll(k1+k2,2*n))
for k1,k2 in((18,11),(17,11),(18,12)):
    g=lr(k1,k2); print(k1,k2,'LR',g,'P',P(sqrt(g)), 'Wald',P((log(k1/(21-k1))-log(k2/(21-k2)))/sqrt(1/k1+1/(21-k1)+1/k2+1/(21-k2))))
def fish(a,c,n=21):
    K=a+c; h=lambda k: exp(lc(n,k)+lc(n,K-k)-lc(2*n,K)); R=range(max(0,K-n),min(n,K)+1); p=h(a); return sum(h(k) for k in R if h(k)<=p*(1+1e-9))
n=21; F=[[fish(i,j) for j in range(n+1)] for i in range(n+1)]
B=[exp(lc(n,i)) for i in range(n+1)]
for o in((18,11),(17,11),(18,12)):
    f=F[o[0]][o[1]]; best=0
    for s in range(1,1000):
        p=s/1000; w=[B[i]*p**i*(1-p)**(n-i) for i in range(n+1)]
        best=max(best,sum(w[i]*w[j] for i in range(n+1) for j in range(n+1) if F[i][j]<=f*(1+1e-9)))
    print(o,'Fisher',f,'Boschloo',best)
ids="1 3 5 8 11 15 16 17 18 19 20 23 24 26 27 28 29 31 32 34 35 36 38 39 41 42 44 47 50 51 52 53 54 55 56 58 59 61 62 64 65 71 72 75 98".split(); print(len(ids))
p1,n1,p2,n2=118,217,1467,2419; q=(p1+p2)/(n1+n2); print('before/after',P((p1/n1-p2/n2)/sqrt(q*(1-q)*(1/n1+1/n2))))
print('coin 28/42 two-sided', 2*sum(comb(42,k) for k in range(28,43))/2**42)
