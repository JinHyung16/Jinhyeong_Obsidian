---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# PrefabRule 완료 체크리스트

상위: [PrefabRule](PrefabRule.md)

## 요약

- 기본 구조 기준 점검이다.
- 다른 선택은 확정표대로 본다.

## 규칙

- [ ] UI/게임오브젝트 구분이 맞고 UI 프리팹의 Layer 가 `UI` 다
- [ ] UI 프리팹이 `Assets/<게임명>/Resources/UI/` 아래에 있고 월드 프리팹이 섞이지 않는다 (하위 폴더 이름은 프로젝트 확정값)
- [ ] Canvas 4항목이 규격값이다 (ScreenSpace-Camera / Scale With Screen Size / Reference / Expand)
- [ ] 계층이 Window → Panel 두 단계 안이고 창 루트에 낱개 위젯이 없다
- [ ] 절대 y·환산 픽셀이 아니라 앵커와 레이아웃 그룹으로 잡혔고 접힘/펼침 두 상태가 같이 맞는다
- [ ] 코드가 `sizeDelta`, `anchoredPosition` 을 계산해 넣는 자리가 없다
- [ ] `[SerializeField]` 참조에 빈 슬롯이 없다
- [ ] #강제 [원칙 R22](HtmlToUnity%20원칙.md#R22) 10-b 가 「프리팹이 주인」이면 빌더를 다시 돌려도 기존 프리팹이 바뀌지 않는다
- [ ] 보이는 조정값이 프리팹 필드에 있다. 코드 상수로 박힌 위치·크기·색·연출 수치가 0 이다 ([속 품질 기준](속%20품질%20기준.md))
- [ ] 재생 중 `RaycastAll` 로 눌러야 하는 것의 첫 결과가 자기 자신이다 (`PLAYMODE=1`)
