"""원작 룬 · 증강 CSV → 새 수치(라운드 평균 18초 기준)로 변환해 스킬 CSV 와 표를 만든다.
실행: python gen_skills.py   (출력: ../../스킬/스킬_룬.csv, 스킬_증강.csv, 표 조각 _md_*.txt)
변환 규칙은 기획서 · 스킬 목록의 「재구성 규칙」과 같다. 규칙을 바꾸면 이 파일만 고친다.
"""
import io, re
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, '..', '..', '레퍼런스', 'Arenago 분석')
OUT = os.path.join(HERE, '..', '..', '스킬')
os.makedirs(OUT, exist_ok=True)

# 원작 라운드(시뮬 평균 8.4s)와 새 라운드(평균 18s)의 1라운드 이벤트 수. 기본 타수 1.0/s, 치명 10%→15%, 회피 5%→8%
ORIG = dict(L=8.4, hit=8.4, behit=8.4, crit=0.8, dodge=0.4, back=1.5, fwd=1.5)
NEW = dict(L=18.0, hit=23.0, behit=23.0, crit=4.0, dodge=2.0, back=3.5, fwd=3.5)   # 시뮬 실측 보정 (타수 1.3/s · 치명 15% · 승자는 밀기 5~8회)
RANK = ['일반', '희귀', '영웅', '전설']
AUG_LABEL = '증강'
RANK_TARGET = [12, 14, 18, 24]      # 라운드 끝 시점 누적 목표 보너스(%)
STAT = ['공격력', '공격 속도', '치명타 확률', '회피율']
ACT = ['상시', '주기', '라운드 시작', '타격', '피격', '치명타', '회피', '마지막 칸', '상대 마지막 칸',
       '라운드 패배', '라운드 승리', '낙하 직전', '한 칸 밀림', '한 칸 밂']


def read(name, has_within):
    rows = list(csv.reader(open(os.path.join(REF, name), encoding='utf8')))[2:]
    out = []
    for r in rows:
        if not r or not r[0].strip().isdigit() or not r[1]:
            continue
        d = dict(id=int(r[0]), name=r[1], en=r[2], ap=float(r[3]), asp=float(r[4]),
                 cr=float(r[5]), dg=float(r[6]), cool=float(r[7]), dur=float(r[8]))
        o = 10 if has_within else 9
        d.update(desc=r[o], rank=int(r[o + 1]), rtype=int(r[o + 2]), eff=int(r[o + 3]),
                 stat=int(r[o + 4]), act=int(r[o + 5]))
        out.append(d)
    return out


def trig_count(world, act, c):
    if act == 0: return None
    if act == 1: return math.floor(world['L'] / c) if c else 0
    if act in (2, 7, 8, 9, 10, 11): return 1
    if act == 3: return math.floor(world['hit'] / c) if c else 0
    if act == 4: return math.floor(world['behit'] / c) if c else 0
    if act == 5: return math.floor(world['crit'] / c) if c else 0
    if act == 6: return math.floor(world['dodge'] / c) if c else 0
    if act == 12: return world['back']
    if act == 13: return world['fwd']
    return 1


def new_count(act, c):
    """트리거 횟수 N 을 새 이벤트 빈도에 맞춰 보정."""
    if act in (3, 4): return int(min(max(c, 2), 4))     # 타격 · 피격: 2~4회마다 (라운드당 4.5~9회)
    if act == 5: return 1                               # 치명타: 매번 (라운드당 ~2.7회)
    if act == 6: return 1                               # 회피: 매번
    if act == 1: return 2 if c <= 3 else 3              # 주기: 2초 또는 3초
    return c


def build(rows, kind):
    res = []
    for d in rows:
        act, c = d['act'], d['cool']
        o_trig = trig_count(ORIG, act, c)
        o_vals = [d['ap'], d['asp'], d['cr'], d['dg']]
        o_total = None if o_trig is None else [round(v * o_trig, 2) for v in o_vals]
        nc = new_count(act, c)
        n_trig = trig_count(NEW, act, nc)
        # 누적형 스탯 스킬(주기 · 횟수 · 이벤트 + 버프): 라운드 끝 총합이 계급 목표가 되도록 1회분 재산정
        accumulates = act in (1, 3, 4, 5, 6, 12, 13) and d['rtype'] == 0 and d['stat'] in (0, 1, 2, 3)
        nv = list(o_vals)
        if accumulates and n_trig:
            tgt = RANK_TARGET[d['rank']] * (0.5 if d['eff'] == 1 else 1)   # 라운드 간 유지형은 누적되므로 절반
            per = max(1.0, round(tgt / n_trig * 2) / 2)
            nv = [per if v else 0 for v in o_vals]
        nd = d['dur']
        if act == 2 and nd > 0:
            nd = round(nd * 1.6 * 2) / 2
        res.append(dict(d, kind=kind, n_cool=nc, n_vals=nv, n_dur=nd, n_trig=n_trig,
                        o_trig=o_trig, o_total=o_total, accumulates=accumulates))
    return res


def ko(v):
    return '%g' % v


def stat_text(vals):
    return ', '.join(f'{nm} +{ko(v)}%' for v, nm in zip(vals, STAT) if v)


SPECIAL = {
    ('rune', 6):  '라운드 시작 {cool}초 후 상대 공격 속도 -8% (라운드 끝까지)',
    ('rune', 7):  '치명타 {n}회마다 상대 0.5초 기절 (스택마다 +0.1초, 최대 4회) — 기절이 걸리면 칸 하나 더 민다',
    ('rune', 9):  '라운드 시작 {dur}초 동안 무적 (상대 공격은 헛스윙 연출)',
    ('rune', 17): '라운드 패배 시 다음 라운드 공격력 +15% 공격 속도 +7% 치명타 · 회피 +5% (그 라운드 끝에 원복)',
    ('rune', 20): '낙하 직전(마지막 칸에서 밀릴 때) 1회 부활, 3초간 모든 능력치 +50%. 라운드 시작 14초 이내에만',
    ('rune', 24): '마지막 칸일 때 3초 무적 (라운드당 1회)',
    ('rune', 26): '한 라운드에 타격 12회 성공 시 모든 능력치 +5% (라운드가 끝나도 유지, 라운드당 1회)',
    ('rune', 25): '라운드 승리 시 공격력 +15% (라운드가 끝나도 유지)',
    ('rune', 27): '마지막 칸일 때 공격 속도 +60%',
    ('rune', 28): '라운드 승리 시 공격 속도 +25% (라운드가 끝나도 유지)',
    ('rune', 29): '라운드 패배 시 치명타 확률 +17% (라운드가 끝나도 유지)',
    ('rune', 22): '라운드마다 회피율 +3% (+0.5%씩 가속, 라운드가 끝나도 유지)',
    ('rune', 18): '라운드 시작 시 공격 속도 +5~10% 랜덤 (라운드 끝까지)',
    ('aug', 0):  '라운드 시작 시 알파카가 침을 뱉어 공격력 45% 피해 + {dur}초 동안 상대 회피율 -100%',
    ('aug', 1):  '타격 {n}회마다 내 능력치 중 랜덤 1개 +{v}%',
    ('aug', 2):  '치명타 {n}회마다 곰이 달려들어 공격력의 100% 피해',
    ('aug', 3):  '한 칸 밀 때마다 공격력 · 치명타 · 회피 +3% (원작 +6% — 승자 눈덩이라 하향)',
    ('aug', 5):  '피격 {n}회마다 상대 0.6초 스턴',
    ('aug', 6):  '공격력 +25% (원작 +50% 는 정적 효과 중 독주라 하향)',
    ('aug', 7):  '상대가 마지막 칸이면 무조건 낙하 (무적 제외) — 죽음 토템 연출',
    ('aug', 8):  '라운드 시작 시 {dur}초 동안 치명타 확률 +100%',
    ('aug', 9):  '타격 {n}회마다 쇠똥구리가 똥을 던져 1초간 상대 공격 속도 -35%, 추가 1초 스턴',
    ('aug', 10): '공격력 · 공격 속도 +15%, 2칸 밀린 상태로 시작 (양쪽이 쓰면 직전 라운드 승자만 1칸)',
    ('aug', 13): '라운드 시작 {cool}초 후 모든 능력치 +25% (라운드 끝에 원복) — 늑대 하울링 연출',
    ('aug', 14): '한 칸 밀릴 때마다 공격 속도 · 치명타 · 회피 +5%',
    ('aug', 15): '회피율 +25% (원작 +40% 하향)',
    ('rune', 23): '{cool}초마다 상대 회피율 -2% (라운드 끝에 원복)',
    ('aug', 17): '치명타 {n}회마다 상대 공격력 -3% (라운드 끝에 원복)',
    ('aug', 18): '피격 6회째 공격력 +25% 공격 속도 +5% (라운드당 1회, 라운드 끝에 원복)',
    ('aug', 20): '라운드 시작 시 2초 기절 후 공격 속도 +40% (라운드 끝에 원복)',
    ('aug', 21): '타격 {n}회마다 상대 공격력 -3% (라운드 끝에 원복)',
    ('aug', 23): '한 칸 밀릴 때마다 내 능력치 중 랜덤 1개 +5%',
    ('aug', 24): '회피 {n}회마다 코카트리스가 돌진, 공격력 15% 피해 + 0.5초 기절',
    ('aug', 25): '치명타 {n}회마다 프로곤이 물방울 발사, 공격력 15% 피해 + 한 칸 넉백',
    ('aug', 26): '타격 {n}회마다 영웅 하이에나가 바람을 일으켜 공격력 20% 피해 + 내 공격 속도 +5%',
    ('aug', 27): '피격 {n}회마다 거미가 거미줄 발사 — 상대 공격 속도 -5% 회피 -3% (라운드 끝에 원복)',
    ('aug', 28): '{cool}초마다 토템 드래곤이 3초간 화염 방사, 매초 공격력 20% 누적 피해',
    ('aug', 30): '피격 {n}회마다 상대 공격 속도 -15% (라운드 끝에 원복)',
}


def describe(d):
    key = ('rune' if d['kind'] == 'rune' else 'aug', d['id'])
    act, nv = d['act'], d['n_vals']
    vtxt = ko(max(nv)) if any(nv) else '0'
    if key in SPECIAL:
        return SPECIAL[key].format(cool=ko(d['n_cool']), n=ko(d['n_cool']), v=vtxt, dur=ko(d['n_dur']))
    st = stat_text(nv)
    carry = ' (라운드가 끝나도 유지)' if d['eff'] == 1 else ''
    if act == 0: return st
    if act == 1: return f'{ko(d["n_cool"])}초마다 {st}{carry}'
    if act == 2:
        t = f'라운드 시작 {ko(d["n_cool"])}초 후 ' if d['n_cool'] else '라운드 시작 시 '
        return t + st + (f' ({ko(d["n_dur"])}초 동안)' if d['n_dur'] > 0 else '')
    if act == 3: return f'타격 {ko(d["n_cool"])}회마다 {st}{carry}'
    if act == 4: return f'피격 {ko(d["n_cool"])}회마다 {st}{carry}'
    if act == 5: return f'치명타 {ko(d["n_cool"])}회마다 {st}{carry}'
    if act == 6: return f'회피 {ko(d["n_cool"])}회마다 {st}{carry}'
    if act == 12: return f'한 칸 밀릴 때마다 {st}'
    if act == 13: return f'한 칸 밀 때마다 {st}'
    return d['desc']


def write(rows, name):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['Id', 'Name', 'EnglishName', 'Rank', 'Trigger', 'Count_or_Cooltime', 'Duration',
                    'AtkPwr', 'AtkSpd', 'Crit', 'Dodge', 'Carry', 'ExpectedTriggersPerRound', 'Description'])
        for d in rows:
            w.writerow([d['id'], d['name'], d['en'], (AUG_LABEL if d['kind']=='aug' else RANK[d['rank']]), ACT[d['act']], ko(d['n_cool']),
                        ko(d['n_dur']), *[ko(v) for v in d['n_vals']], int(d['eff'] == 1),
                        '' if d['n_trig'] is None else ko(round(d['n_trig'], 1)), d['desc_new']])


def md(rows):
    out = ['| # | 이름 | 계급 | 발동 | 새 효과 | 발동/라운드 | 원작 |', '|---|---|---|---|---|---|---|']
    for d in rows:
        nt = '상시' if d['n_trig'] is None else ko(round(d['n_trig'], 1))
        out.append(f"| {d['id']} | {d['name']} | {AUG_LABEL if d['kind']=='aug' else RANK[d['rank']]} | {ACT[d['act']]} | {d['desc_new']} | {nt} | {d['desc']} |")
    return '\n'.join(out)


if __name__ == '__main__':
    runes = build(read('Rune.csv', True), 'rune')
    augs = build(read('Augment.csv', False), 'aug')
    for d in runes + augs:
        d['desc_new'] = describe(d)
    write(runes, '스킬_룬.csv'); write(augs, '스킬_증강.csv')
    for nm, rows in (('룬', runes), ('증강', augs)):
        trig = [d for d in rows if d['o_trig'] is not None]
        dead = [d['name'] for d in trig if d['o_trig'] == 0]
        weak = [d['name'] for d in trig if d['o_total'] and 0 < max(d['o_total']) < 3]
        print(f'## {nm} {len(rows)}개, 발동형 {len(trig)}개, 원작 한 라운드 0회 발동 {len(dead)}: {dead}')
        print(f'   누적 총합 3% 미만(체감 불가) {len(weak)}: {weak}')
        nt = [d['n_trig'] for d in rows if d['n_trig'] is not None]
        print(f'   새 발동/라운드 min {min(nt):.1f} avg {sum(nt)/len(nt):.1f}, 3회 미만 {sum(1 for x in nt if x < 3)}개')
    open(os.path.join(HERE, '_md_rune.txt'), 'w', encoding='utf8').write(md(runes))
    open(os.path.join(HERE, '_md_aug.txt'), 'w', encoding='utf8').write(md(augs))


# ---- Unity_GameFramework(DataLoader) 형식 내보내기 ---------------------------------------------
# 1행 열 이름, 2행 자료형, 3행~ 데이터. 표 이름 = 파일 이름. enum 은 _Enum.csv (열 하나 = enum 하나).
def _project_root():
    # PC 마다 다른 경로는 볼트의 "Dogfight 경로.md" 한 곳에서 읽는다.
    note = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Dogfight 경로.md")
    m = re.search(r"^코드 프로젝트 경로:[ \t]*(\S.*?)[ \t]*$", io.open(note, encoding="utf-8-sig").read(), re.M)
    if not m:
        raise SystemExit("경로가 비어 있다: " + os.path.normpath(note))
    return m.group(1).strip("`\"")


FW_DIR = os.environ.get('ARENAGO_DATA_DIR') or os.path.join(_project_root(), '_DataExporter', 'GameData')
TRIG_ENUM = ['Passive', 'Interval', 'RoundStart', 'Hit', 'BeHit', 'Crit', 'Dodge', 'LastTile', 'OppLastTile',
             'Defeat', 'Victory', 'FallNear', 'PushedBack', 'PushedForward']          # ACT 와 같은 순서
RANK_ENUM = ['Normal', 'Magic', 'Hero', 'Legend']
KIND_ENUM = ['Rune', 'Augment']
TAG_ENUM = ['None', 'Herbivore', 'Predator', 'Reptile', 'Arthropod']
TAGS = {  # 룬 태그 (기획서 · 룬 태그 표). 증강은 None
    'Herbivore': ['Rabbit', 'Deer', 'Moose', 'Sheep', 'Alpaca', 'Bighorn', 'Hippo', 'Rhinoceros', 'Mammoth', 'Buffalo'],
    'Predator': ['Bear', 'Hyena', 'Diwolf', 'Mandrel', 'Boar', 'Pig', 'Raccoon'],
    'Reptile': ['Cobra', 'Lizard', 'Crocodile', 'LandTurtle', 'Toad'],
    'Arthropod': ['Mantis', 'Locusts', 'DungBeetle', 'Spider', 'Centipede', 'Scorpion'],
}
TAG_OF = {n: t for t, ns in TAGS.items() for n in ns}


# 원작 수치를 그대로 스탯으로 읽으면 안 되는 스킬. 값 = (공격력, 공격속도, 치명타, 회피, 피해%, 라운드당 1회, 횟수/쿨 덮어쓰기)
OVERRIDE = {
    # 소환형: 원작이 AtkPwr 칸에 '피해 %' 를 넣었다. 스탯이 아니라 추가 피해로 모델링
    'AlpacaSpitting':       (0, 0, 0, 0, 45, False, None),
    'BearBeard':            (0, 0, 0, 0, 100, False, None),
    'CockatriceFeathers':   (0, 0, 0, 0, 15, False, None),
    'FrogonEye':            (0, 0, 0, 0, 15, False, None),
    'HyenaLeather':         (0, 2, 0, 0, 20, False, None),
    'TotemDragonSculpture': (0, 0, 0, 0, 60, False, None),   # 3초 × 매초 20%
    # 설명과 수치가 어긋난 것 (설명을 따른다)
    'HeartOfDiwolf':        (25, 25, 25, 25, 0, False, None),
    'LeatherKnot':          (0, 0, 0, 25, 0, False, None),
    'DeadlyPosionSting':    (25, 0, 0, 0, 0, False, None),
    'RoughShell':           (0, 40, 0, 0, 0, False, None),
    # 임계치형: 라운드당 1회
    'RatToy':               (25, 5, 0, 0, 0, True, 6),
    'Rhinoceros':           (5, 5, 5, 5, 0, True, 12),
    'Scorpion':             (15, 0, 0, 0, 0, True, None),
    # 능력치 '랜덤 1개' 는 평균을 위해 4로 나눈다
    'BlessingsOfNature':    (3, 0, 3, 3, 0, False, None),   # 승자가 밀 때마다 쌓여 눈덩이가 된다 → 절반
    'AntEgg':               (0.75, 0.75, 0.75, 0.75, 0, False, None),
    'StoneAmule':           (1.25, 1.25, 1.25, 1.25, 0, False, None),
}


def write_framework(runes, augs):
    os.makedirs(FW_DIR, exist_ok=True)
    def w(name, rows):
        with open(os.path.join(FW_DIR, name + '.csv'), 'w', encoding='utf-8', newline='') as f:
            csv.writer(f).writerows(rows)
    rows = [['Id', 'Code', 'Name', 'Kind', 'Rank', 'Trigger', 'Count', 'Duration', 'AtkPwr', 'AtkSpd', 'Crit', 'Dodge',
             'Damage', 'Once', 'Carry', 'DebuffsOpponent', 'Tag', 'ExpectedTriggers', 'Desc'],
            ['int!', 'string!', 'string!', 'SkillKindType', 'RankType', 'TriggerType', 'float', 'float', 'float', 'float',
             'float', 'float', 'float', 'bool', 'bool', 'bool', 'TagType', 'float', 'string']]
    i = 0
    for d in runes + augs:
        i += 1
        rank = RANK_ENUM[d['rank']] if d['kind'] == 'rune' else 'Normal'
        vals = d['n_vals']
        debuff = '상대' in d['desc_new']
        if debuff: vals = [0, 0, 0, 0]
        dmg, once, cnt = 0, False, d['n_cool']
        if d['en'] in OVERRIDE:
            o = OVERRIDE[d['en']]; vals = list(o[:4]); dmg, once = o[4], o[5]
            if o[6] is not None: cnt = o[6]
        rows.append([i, d['en'], d['name'], 'Rune' if d['kind'] == 'rune' else 'Augment', rank, TRIG_ENUM[d['act']],
                     ko(cnt), ko(d['n_dur']), *[ko(v) for v in vals], ko(dmg), int(once), int(d['eff'] == 1), int(debuff),
                     TAG_OF.get(d['en'], 'None') if d['kind'] == 'rune' else 'None',
                     '' if d['n_trig'] is None else ('1' if once else ko(round(d['n_trig'], 1))), d['desc_new']])
    w('SkillData', rows)
    w('RuleData', [
        ['Id', 'Code', 'FallAt', 'PushMargin', 'RoundCap', 'FrenzyAt', 'FrenzyScale', 'WinsToTake', 'MaxRounds',
         'DraftTime', 'MaxAugments', 'TileCount', 'BaseAtk', 'BaseSpd', 'BaseCrit', 'BaseDodge', 'MaxDodge', 'MaxCrit', 'MaxSpdMult'],
        ['int!', 'string!', 'int', 'float', 'float', 'float', 'float', 'int', 'int', 'float', 'int', 'int', 'float', 'float', 'float', 'float', 'float', 'float', 'float'],
        [1, 'Default', 6, 1.3, 30, 18, 0.6, 3, 5, 12, 3, 9, 100, 1.3, 0.15, 0.08, 0.4, 0.8, 2.5]])
    cols = [['SkillKindType'] + KIND_ENUM, ['RankType'] + RANK_ENUM, ['TriggerType'] + TRIG_ENUM, ['TagType'] + TAG_ENUM]
    n = max(len(c) for c in cols)
    w('_Enum', [[c[r] if r < len(c) else '' for c in cols] for r in range(n)])
    print('framework csv ->', FW_DIR, len(rows) - 2, 'skills')


if __name__ == '__main__':
    _r = build(read('Rune.csv', True), 'rune'); _a = build(read('Augment.csv', False), 'aug')
    for _d in _r + _a: _d['desc_new'] = describe(_d)
    write_framework(_r, _a)
