"""카드별 위력 계수 자동 보정. BattleSimRunner.Match 가 쓴 Logs/arenago_card_wr.csv 를 읽어 tune.json 을 갱신한다.
목표 승률은 등급이 오를수록 높다 (일반 50 · 희귀 52 · 영웅 54 · 전설 57). 표본이 적은 카드는 건드리지 않는다.
사용: python autotune.py <card_wr.csv 경로>   (한 번 = 한 걸음. 수렴할 때까지 gen_data → Generate → Match 와 번갈아 돌린다)"""
import csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TUNE = os.path.join(HERE, 'tune.json')
TARGET = {0: 50.0, 1: 52.0, 2: 54.0, 3: 57.0}
tune = json.load(open(TUNE, encoding='utf-8')) if os.path.exists(TUNE) else {}
worst = 0.0; n = 0
for code, rank, seen, wr in csv.reader(open(sys.argv[1], encoding='utf-8')):
    seen, wr, rank = int(seen), float(wr), int(rank)
    if seen < 200: continue
    err = wr - TARGET[rank]; worst = max(worst, abs(err)); n += 1
    f = max(0.7, min(1.4, 1.0 - err / 100.0 * 1.6))           # 승률이 높으면 약하게, 낮으면 강하게
    tune[code] = round(max(0.1, min(12.0, tune.get(code, 1.0) * f)), 3)
json.dump(tune, open(TUNE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
print('카드 %d장 보정, 목표와 최대 오차 %.1f%%p' % (n, worst))
