---
층: 결정
tags: [계통/데이터, 계통/코드]
상태: 확정
갱신: 2026-11-24
결정일: 2026-08-04
---

# enum 직속 선언

결론: enum 은 감싸는 클래스 없이 Game 네임스페이스에 바로 선언하고 이름 충돌은 예약 이름 게이트가 막는다.

## 무엇을 정했나

`Assets/Scripts/DataLoader/GameEnum.cs`(생성 파일)는 `namespace Game` 에 `public enum` 을 나열할 뿐이고 감싸는 클래스가 없다. 호출부는 `GameEnum.` 접두 없이 `StatType` 처럼 쓴다.

## 무엇을 버렸나

`GameEnum` static 래퍼 클래스.

## 왜

프로젝트 네임스페이스가 전부 `Game.*` 라 접두가 필요 없는데 호출부마다 붙었다.

대가를 알고 골랐다. enum 이 `Game` 직속이라 `Game.*` 전 파일에서 같은 이름의 `UnityEngine`, `System` 타입을 가린다. `EventType` 하나가 에디터 창 4개 53곳을 깼고 런타임 어셈블리는 0 에러였다.

그래서 예약 이름 게이트가 붙었다. `_DataExporter/내부/게이트/이름과enum검사.py` 가 `unity_type_names.txt`(Unity, System, TMPro 직속 타입 이름 목록)와 대조하고, 걸리면 종료 코드 1 을 내 `데이터_내보내기.bat` 이 `[STOP]` 을 띄운다.

## 뒤집으려면

이름 충돌 게이트가 못 막는 사고가 나야 한다.

관련: [[CD Enum 컨벤션]]
