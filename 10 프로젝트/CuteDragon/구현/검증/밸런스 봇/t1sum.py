import re, glob, os, csv, statistics, collections

D = os.path.dirname(os.path.abspath(__file__))

def dec(s):
    return re.sub(r'U([0-9a-f]{4})', lambda m: chr(int(m.group(1), 16)), s)

spec = {}
rows = list(csv.reader(open(os.path.join(D, 'spec.tsv'), encoding='utf-8'), delimiter='\t'))
for r in rows[1:]:
    spec[(r[0], r[2], r[3], r[4])] = (float(r[7]), float(r[8]))

groups = collections.OrderedDict()
for p in sorted(glob.glob(os.path.join(D, 'runs', 't1_*.log'))):
    name = os.path.basename(p)[3:-4]
    m = re.match(r'(Easy|Hard|Hell)_(\d+)_(\d+)_(fit|strong)_c(\d+)_(\d+)', name)
    d, z, n, g, c, k = m.groups()
    txt = open(p, encoding='utf-8').read().splitlines()
    end = [l for l in txt if '\tEND\t' in l]
    if not end:
        continue
    e = end[0]
    t = float(e.split('\t')[0])
    cleared = 'cleared True' in e
    wave = int(re.search(r'wave (\d+)', e).group(1))
    legion = 0.0
    for l in txt:
        f = l.split('\t')
        if len(f) > 3 and f[1] == 'SEG' and f[2] == 'F9999':
            legion = float(f[3].split()[1])
    hp = re.search(r'hpLost (\d+)\tmaxHp (\d+)', e)
    sp = re.search(r'skillPicks (\d+)\tother (\d+)', e)
    cp = re.search(r'cp (\d+)/(\d+)', txt[0]); atk = re.search(r'atk ([\d.]+) hp (\d+)', txt[0])
    lhp = re.search(r'legionMaxHp (\d+)', '\n'.join(txt))
    hits = [l.split('\t')[2] for l in txt if '\tHIT\t' in l]
    body = sum(1 for h in hits if h.startswith('body'))
    key = (d, '%s-%s' % (z, n), g, int(c))
    groups.setdefault(key, []).append((t, legion, cleared, wave, int(hp.group(1)), int(hp.group(2)), sp.group(1) if sp else '?', sp.group(2) if sp else '?', cp.group(0) if cp else '-', atk.group(0) if atk else '-', lhp.group(1) if lhp else '-', '%d/%d' % (body, len(hits))))

print('난이도\t스테이지\t성장\t완성도\t판수\t이김\t판분(평균)\t군단장초\t진 웨이브\t잃은체력/최대\t스킬장\t명세분\t명세군단장초\t전투력\t공격·체력\t군단장체력\t몸/전체피격')
for (d, s, g, c), lst in groups.items():
    wins = sum(1 for x in lst if x[2])
    mins = statistics.mean(x[0] for x in lst) / 60
    leg = [x[1] for x in lst if x[1] > 0]
    lost = ','.join(str(x[3]) for x in lst if not x[2]) or '-'
    hp = ','.join('%d/%d' % (x[4], x[5]) for x in lst)
    sp = ','.join(x[6] for x in lst)
    sm, sl = spec.get((d, s, '맞게' if g == 'fit' else '세게', '%d%%' % c), (0, 0))
    print('%s\t%s\t%s\t%d%%\t%d\t%d\t%.1f\t%s\t%s\t%s\t%s\t%.1f\t%.0f' % (d, s, '맞게' if g == 'fit' else '세게', c, len(lst), wins, mins,
          '%.0f' % statistics.mean(leg) if leg else '-', lost, hp, sp, sm, sl) + '	' + lst[0][8] + '	' + lst[0][9] + '	' + lst[0][10] + '	' + ','.join(x[11] for x in lst))
