---
층: 방법
tags: [계통/액션스크립트]
상태: 확정
갱신: 2026-09-07
---

# CD 태그 하나에 클래스 하나

상위: [[CD 태그 어휘 원장]]

태그의 진실 소스는 `Assets/Scripts/ActionScript/TagCategory/<계통>/` 의 클래스다. 절차는 `_DataExporter/ActionScript/태그만들기.md` 다.

- 폴더 = 네임스페이스(`Game.ActionScript.Weapon`). `count`, `origin`, `spread` 가 계통마다 있어서다.
- 등록하는 곳이 없다. `TagRegistry` 가 모으고 순서는 `Order` 가 정한다.
- 공식은 `static`. 항은 탄마다 매 프레임 돈다. 가상 호출을 붙이면 안 되고, 나이 하나로 자리를 내는 닫힌 형태를 깨면 궤적 리본, Pattern Preview 가 죽는다.
- 키 얹기는 가상 메서드(`MoveTag.Overlay`). 발사마다 한 번이라 싸다.
- 값 묶음을 클래스로 만들지 않는다. 동작이면 클래스, 값이면 필드다.
