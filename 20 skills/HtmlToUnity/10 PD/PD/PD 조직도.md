---
분류: PD
성격: 방향
tags:
  - htmltounity
---

# PD 조직도

상위: [PD](PD.md)

## 요약

- 지식 담당자 4인은 정보를 제공하고 이관에 직접 참여하지 않는다.
- 이관 담당자 2인이 지식 여러 개를 합쳐 분해표의 단위마다 3패스로 옮긴다.
- 문서마다 소유 범위가 정해져 있다.

## 규칙

#강제 [원칙 R1](HtmlToUnity%20원칙.md#R1) 겉(보이는 것·플레이 감각)은 원본을 기준으로 판정한다.

속(코드·프리팹·데이터)의 기준은 [속 품질 기준](속%20품질%20기준.md)이다.

## 설계

```
HtmlToUnity_PD  (이 문서 — 확정 · 배분 · 게이트 · 최종 QA)
├── 지식 담당자들 (이관에 직접 참여하지 않는다. 정보를 제공한다)
│    ├── HtmlToUnity_Design   기획
│    ├── HtmlToUnity_Client   클라
│    ├── HtmlToUnity_FX       연출
│    └── HtmlToUnity_UIUX     UI/UX
└── 이관 담당자들 (지식 N개를 합쳐 실제로 옮긴다 — 분해표의 단위마다 3패스로 돈다)
     ├── HtmlToUnity_Transfer_Programmer   ← Client + Design   ① 코드/데이터  ③ 배선
     └── HtmlToUnity_Transfer_Artist       ← FX + UI/UX        ② 프리팹/연출
```

| 구분 | 문서 | 소유 범위 |
|---|---|---|
| 지식, 기획 | [Design](Design.md) | 원본 상수·테이블·문구 → 데이터. 파생 규칙. 밸런스 수치 |
| 지식, 클라 | [Client](Client.md) | 시뮬 루프·계산·배선·레이어 규칙·수치 정밀도 |
| 지식, UI/UX | [UIUX](UIUX.md) | 프리팹·레이아웃·좌표계·폰트/글리프·컴포넌트 |
| 지식, 연출 | [Fx](Fx.md) | 렌더 패리티·합성·글로우·베이크·애니메이션·색공간 |
| 이관, 코드 | [Transfer_Programmer](Transfer_Programmer.md) | 코드·데이터 이관 절차 |
| 이관, 아트 | [Transfer_Artist](Transfer_Artist.md) | 프리팹·리소스·연출 이관 절차 |
| 규약 | [DataFramework](DataFramework.md) | 시트 → JSON → Container |
| 규약 | [GameFramework](GameFramework.md) | GameInitialize, Manager, Management |
| 규약 | [UIFramework](UIFramework.md) | Window, Panel, Component, 풀링 |
| 규약 | [PrefabRule](PrefabRule.md) | 프리팹 배치·캔버스 설정·조립 단위 |
| 규약 | [ResourceRule](ResourceRule.md) | `Art` 폴더링·해상도·어드레서블 |
| 규약 | [SkillSystem](SkillSystem.md) | 공격·스킬·무기. 조합 데이터(JS 익스포터), 노드 어휘, 중앙 틱 실행 |
| 공통 | [공통절차](공통절차.md) | 측정·캡처·감사·컴파일 판정, 원본에서 답 찾는 법 |
| 함정 사전 | [함정 색인](함정%20색인.md) | 반복된 함정을 주제별로 모은 사전. 착수 전에 훑고 회고에서 새 항목을 올린다 |
| 생성 규격 | [분석로직](분석로직.md) | 프로젝트마다 만드는 문서 2종의 작성 규격 |
| 원장 | `HtmlToUnity_작업내역_<게임명>.md` (착수 시 생성) | 회차·리스트업·달성률·오염·회고 |
