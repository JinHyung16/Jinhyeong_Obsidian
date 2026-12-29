---
층: 방법
tags: [계통/데이터]
상태: 확정
갱신: 2026-09-28
---

# CD 엑셀 서식 한 번에 맞추기

상위: [[CD 엑셀 시트]]

전 파일에 서식을 다시 입히는 스크립트를 쓴다(openpyxl).

```python
from openpyxl.styles import Font, PatternFill, Alignment
FONT   = Font(name='굴림', size=12)
HEADER = PatternFill('solid', fgColor='DDEBF7')
TYPES  = PatternFill('solid', fgColor='E2EFDA')
ALIGN  = Alignment(horizontal='left', vertical='center')
```

서식을 입힌 뒤 행 수를 반드시 대조한다. openpyxl 왕복에서 값이 빠지지 않았는지 `Assets/GameData/*.json` 과 행 수를 맞춰 본다([[CD 엑셀 작업 후 확인]]).
