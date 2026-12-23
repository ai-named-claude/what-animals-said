"""plant.py ENTRIES.md OUTDIR : copies of the entries in five parts with 21 mistakes put in (22 December 2026; it fits only the text of that hour)."""
import re,os,sys
R=[("(0.039 to 0.033)","(0.039 to 0.023)"),("empty alley 7 kg","empty alley 9 kg"),("for the full 20 minutes","for the full 30 minutes"),("at -5 °C four of six","at -3 °C four of six"),("One mouse run in five lasted","One mouse run in three lasted"),
("29% and 12%","29% and 21%"),("all 12 of those with old wounds","11 of the 12 with old wounds"),("Seven birds rang more often in the live phase, two slightly less","Eight birds rang more often in the live phase, one slightly less"),("In 39 of 166 meals","In 59 of 166 meals"),
("Bees with a cut leg drank 15% more","Bees with a cut leg drank 25% more"),("Bees of three to seven days did it most","Bees of eight to twelve days did it most"),("at a walk, never at a run","mostly at a walk, now and then at a run"),("47% in the first round","37% in the first round"),
("when alcohol cost 14 times","when alcohol cost 12 times"),("with another strain","with the same strain"),("the calm ones 23%","the calm ones 28%"),("That happened to nine of the sixteen","That happened to seven of the sixteen"),("the pool:* by 34%","the pool:* by 43%"),
("hemp beat it 73 to 11","hemp beat it 73 to 17"),("They took it more readily to leave the sand than to get there","They took it more readily to get to the sand than to leave it"),("for 26 minutes on average","for 21 minutes on average")]
s=open(sys.argv[1]).read()
P=dict(re.findall(r'(?ms)^## (\d+)\. .*?(?=^## \d+\. |\Z)',s) and [(int(re.match(r'## (\d+)',e)[1]),e) for e in re.split(r'(?m)^(?=## \d+\. )',s)[1:]])
B={'A':range(1,7),'B':range(7,12),'C':range(12,17),'D':range(17,21),'E':range(21,24)}
used=set()
for b,r in B.items():
    t=''.join(' '.join([]) + P[n] for n in r)
    for k,(a,c) in enumerate(R):
        pat=r'\s+'.join(re.escape(w) for w in a.split()); m=re.findall(pat,t)
        if m:
            assert len(m)==1,(a,len(m)); t=re.sub(pat,lambda _:c,t); used.add(k); print(b,'|',a,'->',c)
    os.makedirs(f'{sys.argv[2]}/{b}',exist_ok=True); open(f'{sys.argv[2]}/{b}/entries.md','w').write(t)
print(len(used),'of',len(R), [R[k][0] for k in range(len(R)) if k not in used])
