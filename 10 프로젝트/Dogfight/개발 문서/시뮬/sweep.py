import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round_sim as r
print("fall margin  T | KO율 평균길이 역전")
for fall in (4,5,6,7):
    for margin in (1.05,1.15,1.30):
        for T in (24,30):
            m=r.run(T,fall=fall,margin=margin,n=3000)
            print(f"{fall}   {margin:.2f}   {T} | {m['ko']:.0%}  {m['dur']:5.1f}s  {m['leads']:.2f}")
