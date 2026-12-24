---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# 생성한 그림 meta 만들기

상위: [양식 - 아트 생성기](양식%20-%20아트%20생성기.md)

`build_meta.py`.

생성기 다음에는 `build_meta.py` 를 이어 돌린다. 이유: `.meta` 가 없으면 GUID 가 새로 잡혀 프리팹 참조가 끊긴다.

```
python _DataExporter/tools/build_<대상>.py   →   python _DataExporter/tools/build_meta.py
```

- GUID 는 경로 md5 로 고정한다.
- `build_meta.py` 는 `.meta` 를 통째로 덮어쓴다. 그래서 9슬라이스 경계(`spriteBorder`)가 있는 UI 폴더는 대상에서 뺀다.
- 피벗은 접두어로 정한다 (`dog_` `alien_` → 발밑). 새 종류를 만들면 `FOOT_PIVOT_PREFIX` 에 한 줄.
