---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-10-01
---

# CD 프리팹 YAML 에 스프라이트 적기

상위: [[CD 판 반경과 선 굵기]]

모드가 `fileID` 를 정한다. Single 은 `fileID: 21300000`, Multiple 은 `.meta` 의 `spriteSheet.sprites[].internalID`(음수일 수 있다)다. 모드에 안 맞는 값을 적으면 guid 는 맞는데 Unity 가 못 푼다. 인스펙터에 None 으로 뜨고 콘솔에는 아무 경고도 안 난다. 텍스트 검색으로는 「바인딩돼 있음」으로 보여서 어떤 누락 검사에도 안 걸린다.

- 정답 `fileID` 는 에디터에 물어서 확인한다. `AssetDatabase.TryGetGUIDAndLocalFileIdentifier(sprite, out guid, out id)`.
- 실측은 텍스트가 아니라 `Image.sprite == null` 로 센다. 프리팹을 로드해 전수로 돈다.
- 참조하던 에셋이 지워졌으면 guid 자체가 안 풀린다. `AssetDatabase.GUIDToAssetPath` 가 빈 문자열이면 그 경우다.
- Multiple 에서 Single 로 되돌릴 때는 guid 는 맞으니 텍스트 치환이 정확하다. `{fileID: <옛 internalID>, guid: G, type: 3}` 를 `{fileID: 21300000, guid: G, type: 3}` 로 바꾸고 `Image.sprite != null` 로 다시 센다.
- 아트가 폴더를 갈면 프리팹 참조가 조용히 죽는다. 아트 갱신 회차에는 `Image.sprite == null` 을 전수로 세는 것부터 한다.

화면 값을 코드가 넣는 일의 경계는 [[CD 프리팹 규약]] 이 정본이다.
