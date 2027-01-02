# Raj & Gregory 1995, trial 2: does the printed test (df = 8, nine groups) fit the days 1 to 9 without day 10?
T=dict(withdraw=([66,53,52,47,57,50,19,56,10,58],40.37),total=([61,49,57,45,58,51,27,47,15,53],26.66))
def H(r,N): n=10; return 12/(N*(N+1))*sum(n*(x-(N+1)/2)**2 for x in r)
for k,(r,p) in T.items():
    print(k,'all ten days: sum',sum(r),'needed for 100 pig-days',505)
    for d in range(10):
        q=r[:d]+r[d+1:]; print('   without day %2d: sum %d (90 pig-days need 409.5), H %.2f, printed %.2f'%(d+1,sum(q),H(q,90),p))
A=dict(w=([40,30,44,16,35,43,18,12,10],36.34),t=([39,34,42,15,38,43,17,10,10],38.49))
for k,(r,p) in A.items(): print('trial 1',k,sum(r),'need',9*27.5,'H',12/(54*55)*sum(6*(x-27.5)**2 for x in r),p)
