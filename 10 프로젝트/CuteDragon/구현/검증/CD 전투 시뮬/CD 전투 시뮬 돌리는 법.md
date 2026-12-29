---
층: 방법
tags: [계통/도구, 계통/밸런스]
상태: 확정
갱신: 2026-11-18
---

# CD 전투 시뮬 돌리는 법

상위: [[CD 전투 시뮬]]

```
dotnet build _DataExporter/내부/전투시뮬 -v q
dotnet _DataExporter/내부/전투시뮬/bin/Debug/net8.0/전투시뮬.dll --stages 1-1..1-10 --difficulty 0 --grow auto
```

| 인자 | 뜻 |
|---|---|
| `--stages` | `1-1..1-10`, `1-1,2-5`, 숫자 하나 |
| `--difficulty` | 0 쉬움, 1 보통, 2 어려움 |
| `--grow` | `auto`(권장 전투력과 난이도 체력 배율), `auto15`, `auto09`, `auto2`, 숫자, `none`(세이브 그대로). `balbot` 의 `driver` 와 같은 성장 식 |
| `--save` | `LocalData` 파일이 든 폴더. `C:\Project\QA_Saves\easy_5_10` 같은 세이브 셋을 그대로 쓴다 |
| `--subs` | 3 이면 서브 둘을 같이 키운다, 1 이면 메인만 |
| `--seed`, `--repeat` | 난수 씨앗, 같은 조건 반복 |
| `--budget`, `--control`, `--main`, `--lock-level`, `--lock-hp` | `balbot` 조작값과 같다 |
| `--deck 종류,종류`, `--bt 돌파번호,번호` | 판 시작에 그 스킬 카드와 돌파를 바로 준다(DevCheats skill, skillBreakthrough 와 같은 길). 새 계정이 안 가진 스킬을 재는 법 |
| `--dt` | 한 틱 길이(초). 기본 1/60, 유니티 turbo 는 0.033 |
| `--aspect` | 화면 가로 나누기 세로. 기본 1208/2160 |
| `--data` | GameData 폴더. 기본 `Assets/GameData` |
| `--visuals` | `visuals.json` 경로. 적 입 자리, 맞는 모양, 투사체 그림 크기를 든다 |
| `--frames N` | 초당 N 프레임으로 적, 탄, 빔 자리를 `{태그}_{런}_frames.json` 에 낸다 |
| `--out`, `--tag` | 결과 폴더(기본 `run/out`)와 파일 머리 |
