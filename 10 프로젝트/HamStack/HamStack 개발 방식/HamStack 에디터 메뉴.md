---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 에디터 메뉴

상위: [[HamStack 개발 방식]]

메뉴는 모두 `HamStack/` 아래에 있다.

| 메뉴 | 하는 일 | 누르는 때 | 다시 눌러도 되나 |
|---|---|---|---|
| `Build Main Scene` | 씬의 카메라, 루트, 첫 화면을 채우고 연결 | 씬 참조가 비었다는 에러가 날 때 | 된다. 빠진 것만 채운다 |
| `Author UI Prefabs` | 창 프리팹의 처음 모양을 만든다 | 새 창을 더할 때 | 된다. 있는 프리팹은 안 건드린다 |
| `Author Play Anim` | 판 연출 클립을 굽는다 | 판 연출 수치를 고친 뒤 | 된다. 클립을 덮어쓴다 |
| `Author Title Loading Anim` | 첫 화면, 로딩 클립을 굽는다 | 그 연출 수치를 고친 뒤 | 된다. 클립을 덮어쓴다 |
| `Bake Common Art` | 원, 둥근 네모, 고리, 아이콘을 PNG 로 굽는다 | 공용 모양을 고친 뒤 | 된다 |
| `Author Meta UI` | 출석·랭킹 팝업과 로비·판 화면의 판 밖 콘텐츠 자리를 만든다 | `Author UI Prefabs` 가 함께 부른다 | 된다. 이미 만든 것은 안 건드린다 |
| `Build Atlases` | 아틀라스 39개를 만든다 | 그림 폴더를 더한 뒤 | 된다 |
| `Build Art Books` | 폴더마다 그림 목록 에셋을 만든다 | 그림을 넣거나 뺀 뒤. 안 누르면 새 그림이 안 나온다 | 된다 |
| `Sheet/1 Sign in`, `2 Push all default tables`, `3 Pull all tables` | 시트 로그인, 올리기, 받기 | [[HamStack 데이터 표와 시트]] | 된다 |
| `Bake Static Look` | 움직이지 않는 모양을 프리팹에 미리 넣는다 | 창 프리팹을 새로 만든 뒤 | 확인하지 않음 |
| `Migrate Fonts` | 프리팹의 옛 글꼴을 바꾼다 | 한 번 쓰고 끝남 | 쓸 일 없음 |
| `Restructure Lobby Prefab` | 로비 프리팹을 새 계층으로 옮긴다 | 한 번 쓰고 끝남 | 쓸 일 없음 |
