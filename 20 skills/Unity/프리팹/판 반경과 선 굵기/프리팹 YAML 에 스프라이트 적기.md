---
층: 방법
tags: [계통/프리팹]
---

# 프리팹 YAML 에 스프라이트 적기

상위: [[판 반경과 선 굵기]]

모드가 `fileID` 를 정한다. Single 은 `fileID: 21300000`, Multiple 은 `.meta` 의 `spriteSheet.sprites[].internalID`(음수일 수 있다)다. 모드에 안 맞는 값을 적으면 guid 는 맞는데 Unity 가 못 푼다. 인스펙터에 None 으로 뜨고 경고가 없다. 텍스트 검색으로는 바인딩돼 있는 것으로 보여 누락 검사에 안 걸린다.

- 정답 `fileID` 는 에디터에 묻는다. `AssetDatabase.TryGetGUIDAndLocalFileIdentifier(sprite, out guid, out id)`.
- 실측은 텍스트가 아니라 프리팹을 로드해 `Image.sprite == null` 을 전수로 센다.
- 참조하던 에셋이 지워졌으면 guid 자체가 안 풀린다. `AssetDatabase.GUIDToAssetPath` 가 빈 문자열이면 그 경우다.
- Multiple 에서 Single 로 되돌아온 그림은 guid 가 맞으니 텍스트 치환이 정확하다. `{fileID: <옛 internalID>, guid: G, type: 3}` 을 `{fileID: 21300000, guid: G, type: 3}` 으로 바꾸고 `Image.sprite != null` 로 다시 센다.
- 아트가 폴더를 갈면 프리팹 참조가 조용히 죽는다. 아트를 갱신하면 `Image.sprite == null` 전수부터 센다.
