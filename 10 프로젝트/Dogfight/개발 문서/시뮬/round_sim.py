"""Arenago 라운드 길이 시뮬. 실행: python -I round_sim.py
모델(추정 포함): 7칸, 중앙 시작. 매초 한 번 그 1초 딜을 비교해 우세 쪽이 깃발을 MoveStep 칸 민다.
깃발이 ±FALL 에 닿으면 밀린 쪽 낙하(라운드 패). 시간이 끝나면 마지막 일격으로 깃발 위치/딜 합으로 승부.
"""
import random, statistics as st, sys

def fighter(rng, growth_hi):
    return dict(
        power=rng.lognormvariate(0, 0.10),        # 매칭 전력 편차
        spd=rng.uniform(1.0, 1.6),                # 초당 타수
        crit=rng.uniform(0.05, 0.25),
        grow=rng.uniform(0.0, growth_hi),          # 초당 누적 성장(스택형)
        open=rng.uniform(0.0, 0.25),               # 라운드 초반 버프(오프닝형)
    )

def dmg_sec(f, t, rng, frenzy):
    mult = f['power'] * (1 + f['grow'] * t) * (1 + (f['open'] if t < 5 else 0)) * (1 + frenzy * t)
    n = 0; x = rng.random()
    # 타수: 평균 spd 의 포아송 근사(베르누이 3분할)
    hits = sum(1 for _ in range(4) if rng.random() < f['spd'] / 4)
    d = 0.0
    for _ in range(hits):
        d += 100 * (2.0 if rng.random() < f['crit'] else 1.0)
    return d * mult

def play(T, rng, step=1, growth_hi=0.03, fall=4, overdrive=None, frenzy=0.0, margin=1.05):
    A, B = fighter(rng, growth_hi), fighter(rng, growth_hi)
    pos = 0.0; side_hist = []; leads = 0; last = 0; ta = tb = 0
    for t in range(T):
        da, db = dmg_sec(A, t, rng, frenzy), dmg_sec(B, t, rng, frenzy)
        ta += da; tb += db
        s = step * (overdrive if overdrive and t >= T * 0.66 else 1)
        if da > db * margin: pos += s
        elif db > da * margin: pos -= s
        sign = (pos > 0) - (pos < 0)
        if sign and last and sign != last: leads += 1
        if sign: last = sign
        if abs(pos) >= fall:
            return dict(ko=True, dur=t + 1, leads=leads, winner='A' if pos > 0 else 'B')
    w = 'A' if (pos > 0 or (pos == 0 and ta > tb)) else 'B'
    return dict(ko=False, dur=T, leads=leads, winner=w)

def run(T, n=4000, **kw):
    rng = random.Random(7)
    r = [play(T, rng, **kw) for _ in range(n)]
    return dict(T=T,
        ko=sum(x['ko'] for x in r) / n,
        dur=st.mean(x['dur'] for x in r),
        leads=st.mean(x['leads'] for x in r),
        strong=sum(1 for x in r if x['winner'] == 'A') / n)

if __name__ == '__main__':
    print('== 기본(오버드라이브 없음) ==')
    print('T   KO율  평균길이  역전  ')
    for T in (10, 15, 20, 24, 28, 32, 40, 50):
        m = run(T); print(f"{T:>2}  {m['ko']:.0%}   {m['dur']:5.1f}s    {m['leads']:.2f}")
    print('== 막판 오버드라이브 x2 (마지막 1/3 구간 한 번에 2칸) ==')
    for T in (20, 24, 28, 32):
        m = run(T, overdrive=2); print(f"{T:>2}  {m['ko']:.0%}   {m['dur']:5.1f}s    {m['leads']:.2f}")
