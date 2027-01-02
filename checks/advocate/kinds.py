"""kinds.py: what was wrong with the 144 criticisms that fell or were too strong? Sorted by me (one reader, no second opinion), by line number in the .psv files.
A = the authors raise the same doubt or say the same thing themselves, and I told it as mine.  B = I left out their answer, their reason or a fact that speaks for them.
C = the charge itself was wrong, or more than I could show. Where two fit, the first of A, B, C that is the main point of the field "why"."""
A={'1-12':[13,14,27,29],'2-8':[5,16,20,24,29,31,37],'9-19':[17,20,21,22,24,27,35,37],'14-21':[2,11,26,38],'26-30':[1,5,6,8,9,18,19,21,23,25,52],'22-25':[2,4,7,8,9,10,22,28,39,40,41]}
B={'1-12':[3,4,15,19,20,31,35,38,39,41],'2-8':[4,18,19,21,23,28,32,34,40],'9-19':[1,3,10,26,31,32,36,38],'14-21':[1,6,7,21,24,36],'26-30':[13,15,32,33,35,42,46,47,50,53],'22-25':[3,6,12,17,21,25,27,32,34,35,37]}
C={'1-12':[7,9,25,26,30,33],'2-8':[2,6,8,10,11,12,14,17,26,27,39,42],'9-19':[4,8,9,11,16,19,25,33,39],'14-21':[8,14,15,16,17,18,25,29,34,35],'26-30':[3,11,17,22,28,34],'22-25':[11,20]}
import os; here=os.path.dirname(os.path.abspath(__file__)); tot=dict(A=0,B=0,C=0); all_=dict(falls=0,weaker=0,stands=0)
for k in A:
    rows=[[x.strip() for x in l.rstrip('\n').split('|')] for l in open(f'{here}/entries-{k}.psv',encoding='utf-8')]; v={i+1:r[1].lower() for i,r in enumerate(rows) if len(r)>5 and r[1].lower() in all_}
    for x in v.values(): all_[x]+=1
    got=sorted(A[k]+B[k]+C[k]); need=sorted(i for i,x in v.items() if x!='stands'); assert got==need,(k,set(got)^set(need))
    for n,d in (('A',A),('B',B),('C',C)): tot[n]+=len(d[k])
    print(k,len(need),'not fair:','A',len(A[k]),'B',len(B[k]),'C',len(C[k]))
print(all_,sum(all_.values()),tot,sum(tot.values()))
