import re,glob,collections,statistics,os
den=collections.defaultdict(list); rate=collections.defaultdict(list); leg=[]
for p in sorted(glob.glob('t1_*.log')):
    n=os.path.basename(p)
    m=re.match(r't1_Easy_(\d+_\d+)_fit_c(\d+)_(\d)',n); st=m.group(1).replace('_','-')
    txt=open(p,encoding='utf-8').read().splitlines()
    end=[l for l in txt if '\tEND\t' in l][0]
    es=int(re.search(r'enemyShots (\d+)',end).group(1)); hits=[l for l in txt if '\tHIT\t' in l]
    shot_hits=sum(1 for h in hits if h.split('\t')[2]=='shot')
    rate[st].append((es, len(hits), shot_hits))
    for l in txt:
        f=l.split('\t')
        if len(f)>5 and f[1]=='SEG':
            mm=re.search(r'shots (\d+) conc ([\d.]+)/(\d+)',l)
            if mm: den[st].append((float(mm.group(2)),int(mm.group(3)),int(mm.group(1)),float(f[3].split()[1])))
    if st=='1-10' and 'cleared False' in end:
        lh=[h for h in hits if 'LEGIONPHASE' in h]
        leg.append((n, len(lh), sum(1 for h in lh if h.split('\t')[2]=='shot'), sum(int(h.split('\t')[3]) for h in lh), len(hits)))
for st in ['1-5','1-10','2-5','2-10','5-10','10-10']:
    r=rate[st]; d=den[st]
    if not r: continue
    print(st,'runs',len(r),'enemyShots/run %.0f'%statistics.mean(x[0] for x in r),'hits/run %.1f'%statistics.mean(x[1] for x in r),'shotHits/run %.1f'%statistics.mean(x[2] for x in r),'hitRate %.2f%%'%(sum(x[2] for x in r)/max(1,sum(x[0] for x in r))*100),'conc avg %.1f max %d'%(statistics.mean(x[0] for x in d), max(x[1] for x in d)),'shots/sec %.1f'%(sum(x[2] for x in d)/sum(x[3] for x in d)))
print('1-10 losses (run, legionHits, legionShotHits, legionDmg, totalHits):')
for x in leg: print(x)
