"""Unity_GameFramework(DataLoader) 형식 표를 전부 만든다. 실행: python gen_data.py
- 카드(SkillData): 원작 룬 30 · 증강 31 을 gen_skills 규칙으로 변환 + 영웅 시그니처 5장. 종류 = 시그니처 · 공통 · 유틸
- HeroData · EquipData · DungeonData · RuleData · _Enum
수치(성장 곡선 · 라운드 시간)는 아래 RULE 한 곳에서 고친다. 고친 뒤 Unity 에서 Data Generate → BattleSimRunner.Match 로 잰다.
"""
import csv, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_skills as g

FW = g.FW_DIR
UTILITY_WORDS = ('기절', '스턴', '무적', '부활', '낙하', '상대', '넉백', '둔화', '소환')

# 자동 보정 계수: autotune.py 가 시뮬 카드 승률로 갱신한다. 카드마다 위력에 곱해진다 (기본 1.0)
TUNE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tune.json')
TUNE = json.load(open(TUNE_FILE, encoding='utf-8')) if os.path.exists(TUNE_FILE) else {}

# ---- 규칙 (성장 · 시간) -------------------------------------------------------------------------
RULE = dict(
    FallAt=6, PushMargin=1.3, RoundCap=30, FrenzyAt=18, FrenzyScale=0.6, WinsToTake=3, MaxRounds=5, DraftTime=12,
    MaxAugments=3, TileCount=9, BaseAtk=100, BaseSpd=1.3, BaseCrit=0.15, BaseDodge=0.08, MaxDodge=0.4, MaxCrit=0.8, MaxSpdMult=2.5,
    RoundCaps='26,26,26,28,30', FrenzyAts='14,13,12,10,8', RoundPower='1,1.6,2.6,4.2,7', LevelMult='1,1.6,2.4', Comeback=0.12,
    ChainStep=0.05, ChainMax=5, ChainWindow=1.5, CardSlots=6, StarterCount=2, MaxCardLevel=3,
)
RULE_TYPES = dict(RoundCaps='floatArray', FrenzyAts='floatArray', RoundPower='floatArray', LevelMult='floatArray',
                  FallAt='int', WinsToTake='int', MaxRounds='int', MaxAugments='int', TileCount='int', ChainMax='int',
                  CardSlots='int', StarterCount='int', MaxCardLevel='int')

# ---- 영웅 5 + 시그니처 카드 (전용 장비 1종 = 인게임 스킬카드) ---------------------------------------
# (Code, 이름, 스타일, 시그니처 Code, 이름, 트리거, 횟수/쿨, 피해%, 설명, AtkMul, SpdMul, CritAdd, DodgeAdd)
HEROES = [
    ('Blade', '검투사', '검 · 근접 연타', 'SigBlade', '연속 베기', 'Hit', 3, 75, '타격 3회마다 연속 베기: 공격력 75% 추가 피해', 1.00, 1.00, 0, 0),
    ('Ranger', '궁수', '활 · 빠른 사격', 'SigArrow', '관통 화살', 'Hit', 2, 52, '타격 2회마다 관통 화살: 공격력 52% 추가 피해', 0.92, 1.15, 0, 0),
    ('Mage', '마법사', '지팡이 · 주기 폭발', 'SigFireball', '화염구', 'Interval', 3, 100, '3초마다 화염구: 공격력 100% 폭발 피해', 1.00, 1.00, 0, 0),
    ('Guardian', '수호자', '방패 · 반격', 'SigCounter', '반격', 'BeHit', 3, 72, '피격 3회마다 반격: 공격력 72% 피해', 0.95, 0.95, 0, 3),
    ('Assassin', '암살자', '단검 · 급소', 'SigStab', '급소 찌르기', 'Crit', 1, 100, '치명타마다 급소 찌르기: 공격력 100% 추가 피해', 1.00, 1.05, 10, 0),
]

# ---- 공통 장비 4칸 × 3등급. 슬롯마다 한 스탯에 몰린다 ----------------------------------------------
SLOTS = [('Helmet', '투구', 'Crit'), ('Armor', '갑옷', 'Dodge'), ('Gloves', '장갑', 'AtkPwr'), ('Boots', '신발', 'AtkSpd')]
GRADES = [('Normal', '낡은', 3, 100), ('Hero', '강화', 6, 400), ('Legend', '전설의', 10, 1500)]

DUNGEONS = [  # (Code, 이름, 상대 전 스탯 보너스 %, 클리어 골드, 패배 골드)
    ('Meadow', '초원', 0, 120, 30), ('Forest', '숲', 4, 200, 50), ('Canyon', '협곡', 9, 320, 80),
    ('Volcano', '화산', 14, 500, 120), ('Abyss', '심연', 19, 800, 200),
]


# ---- 카드 예산 (정규화) ---------------------------------------------------------------------------
# 원작 수치를 그대로 쓰면 전스탯 카드가 레벨 · 라운드 위력과 곱해져 폭주한다. 카드마다 한 라운드(레벨 1 · 위력 ×1)에서 주는 총량을 등급별로 맞춘다.
STAT_T = dict(Normal=12, Magic=14, Hero=18, Legend=30)         # 누적형: 라운드 끝 스탯 합(%). 유지형(Carry)은 절반
DMG_T = dict(Normal=400, Magic=470, Hero=600, Legend=1000)      # 추가 피해형: 라운드 총 피해(공격력 %). 발동 1회분 = 총량 / 기대 발동 수
STUN_T = dict(Normal=2.5, Magic=3.0, Hero=4.0, Legend=6.0)     # 기절형: 라운드 총 기절 시간(초)
ACC = {'Interval', 'Hit', 'BeHit', 'Crit', 'Dodge', 'PushedBack', 'PushedForward'}
EFFECT = {  # 코드 -> 구현된 특수 효과 (Stun 초 / Invuln 초 / Fall / Revive)
    'Moose': dict(Stun=0.5), 'DeadlyPosionBag': dict(Stun=0.6), 'DungBeetleTreasure': dict(Stun=1.0), 'CockatriceFeathers': dict(Stun=0.5),
    'DungBeetle': dict(Invuln=3), 'Hippo': dict(Invuln=3), 'Centipede': dict(Revive=1), 'DeathTotem': dict(Stun=1),
}
DEBUFF_FIX = {'SpiderTail': [0, 5, 0, 3]}                      # 설명과 원작 수치의 스탯이 어긋난 상대 약화


def fm(v):
    return ('%.2f' % v).rstrip('0').rstrip('.') if abs(v) < 10 else '%d' % round(v)


def autodesc(c):
    """최종 수치에서 카드 설명을 만든다 (원작 문구의 숫자가 정규화로 어긋나므로)."""
    n, dur = c['cnt'], c['dur']
    when = {
        'Passive': '상시', 'Interval': '%s초마다' % fm(n), 'Hit': '타격 %s회마다' % fm(n), 'BeHit': '피격 %s회마다' % fm(n), 'Crit': '치명타 %s회마다' % fm(n),
        'Dodge': '회피 %s회마다' % fm(n), 'LastTile': '마지막 칸에 몰리면', 'OppLastTile': '상대가 마지막 칸이면', 'Defeat': '라운드 패배 시 다음 라운드',
        'Victory': '라운드 승리 시', 'FallNear': '낙하 직전', 'PushedBack': '한 칸 밀릴 때마다', 'PushedForward': '한 칸 밀 때마다',
        'RoundStart': ('라운드 시작 %s초 후' % fm(n)) if n > 0 else '라운드 시작 시',
    }[c['trig']]
    if c['trig'] in ('Crit', 'Dodge') and n == 1: when = {'Crit': '치명타마다', 'Dodge': '회피할 때마다'}[c['trig']]
    names = ['공격력', '공격 속도', '치명타 확률', '회피율']; eff = []
    for nm, v in zip(names, c['vals']):
        if v: eff.append(('상대 %s -%s%%' % (nm, fm(abs(v)))) if c['debuff'] else '%s +%s%%' % (nm, fm(v)))
    if c['dmg']: eff.append('공격력 %s%% 추가 피해' % fm(c['dmg']))
    if c['Stun']: eff.append('상대 %s초 기절' % fm(c['Stun']))
    if c['Invuln']: eff.append('%s초 무적' % fm(c['Invuln']))
    if c['Fall']: eff.append('상대를 낙하시킴 (무적 제외)')
    if c['Revive']: eff.append('낙하 대신 부활, 3초간 모든 능력치 대폭 상승')
    tail = ''
    if c['trig'] == 'RoundStart' and dur > 0 and c['Invuln'] == 0 and not c['dmg']: tail = ' (%s초 동안)' % fm(dur)
    flags = []
    if c['once']: flags.append('라운드당 1회')
    if c['carry'] and c['vals'] != [0, 0, 0, 0]: flags.append('라운드가 끝나도 유지')
    elif c['vals'] != [0, 0, 0, 0] and c['trig'] != 'Passive': flags.append('라운드 끝에 원복')
    return when + ' ' + ', '.join(eff) + tail + (' (' + ', '.join(flags) + ')' if flags else '')


def _norm(c):
    c.update(Stun=0, Invuln=0, Fall=0, Revive=0); c.update(EFFECT.get(c['code'], {}))
    n = c['exp'] if c['exp'] != '' else None
    rank = c['rank']; vals = c['vals']; ssum = sum(abs(v) for v in vals)
    if c['dmg'] > 0:                                           # 추가 피해형: 스탯은 쓰지 않는다
        c['dmg'] = round(DMG_T[rank] / max(1, n or 1)); c['vals'] = [0, 0, 0, 0]; return c
    if c['Stun'] > 0:                                          # 기절형: 시간을 예산에 맞춘다
        c['Stun'] = round(STUN_T[rank] / max(1, n or 1), 2); c['vals'] = [0, 0, 0, 0]; return c
    if ssum > 0 and not c['Invuln'] and not c['Revive']:
        T = STAT_T[rank] * (0.5 if c['carry'] else 1) * (0.8 if c['debuff'] else 1)
        if c['trig'] in ACC and n: scale = T / n / ssum        # 발동 1회분 합 = 총량 / 기대 횟수
        else:
            cap = T * 1.5; scale = min(1.0, cap / ssum)        # 한 번 터지는 버프는 상한만 둔다
        c['vals'] = [round(v * scale, 2) for v in vals]
    return c


def norm(c):
    c = _norm(c); c['desc'] = autodesc(c); return c


def cards():
    runes = g.build(g.read('Rune.csv', True), 'rune'); augs = g.build(g.read('Augment.csv', False), 'aug')
    out = []
    for d in runes + augs:
        d['desc_new'] = g.describe(d)
        vals = d['n_vals']; dmg, once, cnt = 0, False, d['n_cool']
        debuff = '상대' in d['desc_new']
        if debuff: vals = list(DEBUFF_FIX.get(d['en'], vals))
        if d['en'] in g.OVERRIDE:
            o = g.OVERRIDE[d['en']]; vals = list(o[:4]); dmg, once = o[4], o[5]
            if o[6] is not None: cnt = o[6]
        util = dmg > 0 or debuff or any(w in d['desc_new'] for w in UTILITY_WORDS)
        # 한 방짜리 효과는 밀기(초당 1칸)에 막혀 보정으로 못 올린다 -> 반복 발동 · 라운드 내내 유지로 바꾼다
        if d['en'] == 'AlpacaSpitting': cnt = 6; d['act'] = 1; d['n_trig'] = 3
        if d['en'] in ('DeerMeat', 'FeatherCharm', 'RoughShell'): d['n_dur'] = 12
        if d['en'] == 'Mammoth': cnt = 1; d['act'] = 12; d['n_trig'] = 4
        if d['en'] == 'DeathTotem': cnt = 8; d['act'] = 1; d['n_trig'] = 2.5  # 원안(상대가 마지막 칸일 때 낙하)은 이미 지는 판에서만 터져 약했다
        out.append(norm(dict(code=d['en'], name=d['name'], kind='Utility' if util else 'Common',
                        rank=g.RANK_ENUM[d['rank']] if d['kind'] == 'rune' else 'Normal', trig=g.TRIG_ENUM[d['act']],
                        cnt=cnt, dur=d['n_dur'], vals=vals, dmg=dmg, once=once, carry=int(d['eff'] == 1), debuff=int(debuff),
                        tag=g.TAG_OF.get(d['en'], 'None') if d['kind'] == 'rune' else 'None',
                        exp=1 if once else ('' if d['n_trig'] is None else round(d['n_trig'], 1)), desc=d['desc_new'])))
    return out


def w(name, rows):
    os.makedirs(FW, exist_ok=True)
    with open(os.path.join(FW, name + '.csv'), 'w', encoding='utf-8', newline='') as f:
        csv.writer(f).writerows(rows)


def main():
    k = g.ko
    rows = [['Id', 'Code', 'Name', 'Kind', 'Rank', 'Trigger', 'Count', 'Duration', 'AtkPwr', 'AtkSpd', 'Crit', 'Dodge', 'Damage', 'Once', 'Stun', 'Invuln', 'Fall', 'Revive', 'Tune',
             'Carry', 'DebuffsOpponent', 'Tag', 'ExpectedTriggers', 'Desc'],
            ['int!', 'string!', 'string!', 'CardKindType', 'RankType', 'TriggerType', 'float', 'float', 'float', 'float', 'float', 'float',
             'float', 'bool', 'float', 'float', 'bool', 'bool', 'float', 'bool', 'bool', 'TagType', 'float', 'string']]
    i = 0
    for h in HEROES:
        i += 1
        rows.append([i, h[3], h[4], 'Signature', 'Hero', h[5], h[6], 0, 0, 0, 0, 0, h[7], 0, 0, 0, 0, 0, 1, 0, 0, 'None', '', h[8]])
    for c in cards():
        i += 1
        rows.append([i, c['code'], c['name'], c['kind'], c['rank'], c['trig'], k(c['cnt']), k(c['dur']), *[k(v) for v in c['vals']],
                     k(c['dmg']), int(c['once']), k(c['Stun']), k(c['Invuln']), c['Fall'], c['Revive'], TUNE.get(c['code'], 1.0), c['carry'], c['debuff'], c['tag'], c['exp'], c['desc']])
    w('SkillData', rows)
    cols = list(RULE)
    w('RuleData', [['Id', 'Code'] + cols, ['int!', 'string!'] + [RULE_TYPES.get(c, 'float') for c in cols], [1, 'Default'] + [RULE[c] for c in cols]])
    w('HeroData', [['Id', 'Code', 'Name', 'Style', 'Signature', 'AtkMul', 'SpdMul', 'CritAdd', 'DodgeAdd'],
                   ['int!', 'string!', 'string!', 'string', 'string!', 'float', 'float', 'float', 'float']] +
      [[n + 1, h[0], h[1], h[2], h[3], h[9], h[10], h[11], h[12]] for n, h in enumerate(HEROES)])
    eq = [['Id', 'Code', 'Name', 'Slot', 'Rank', 'AtkPwr', 'AtkSpd', 'Crit', 'Dodge', 'Price'],
          ['int!', 'string!', 'string!', 'EquipSlotType', 'RankType', 'float', 'float', 'float', 'float', 'int']]
    n = 0
    for s, sname, stat in SLOTS:
        for gr, gname, base, price in GRADES:
            n += 1
            v = {'AtkPwr': 0, 'AtkSpd': 0, 'Crit': 0, 'Dodge': 0}; v[stat] = base
            eq.append([n, s + gr, gname + ' ' + sname, s, gr, v['AtkPwr'], v['AtkSpd'], v['Crit'], v['Dodge'], price])
    w('EquipData', eq)
    w('DungeonData', [['Id', 'Code', 'Name', 'EnemyBonus', 'WinGold', 'LoseGold'], ['int!', 'string!', 'string!', 'float', 'int', 'int']] +
      [[n + 1, *d] for n, d in enumerate(DUNGEONS)])
    enums = [['CardKindType', 'Signature', 'Common', 'Utility'], ['RankType'] + g.RANK_ENUM, ['TriggerType'] + g.TRIG_ENUM,
             ['TagType'] + g.TAG_ENUM, ['EquipSlotType'] + [s[0] for s in SLOTS]]
    m = max(len(c) for c in enums)
    w('_Enum', [[c[r] if r < len(c) else '' for c in enums] for r in range(m)])
    kinds = {}
    for c in cards(): kinds[c['kind']] = kinds.get(c['kind'], 0) + 1
    print('data ->', FW, '| cards', i, '(시그니처 5 +', kinds, ') | heroes 5 | equip', n, '| dungeons', len(DUNGEONS))


if __name__ == '__main__':
    main()
