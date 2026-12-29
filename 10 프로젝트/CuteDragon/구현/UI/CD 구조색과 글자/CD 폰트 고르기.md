---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-11-06
---

# CD 폰트 고르기

상위: [[CD 구조색과 글자]]

하나뿐이고 폴백은 하나다

폰트 관련 에셋은 전부 `Assets/TextMesh Pro/` 아래에 있다(TMP 표준 위치). 폰트 폴더를 새로 만들지 않는다.

| 무엇 | 어디 |
|---|---|
| 원본 폰트 | `Assets/TextMesh Pro/Fonts/` 의 `LilitaOne-Regular.ttf`, `NotoSansKR-Medium.ttf`, `NotoSansKR-Bold.ttf` |
| 폰트 에셋 | `Assets/TextMesh Pro/Resources/Fonts & Materials/` 의 `LilitaOne SDF`(Static, 512²), `NotoSansKR-Medium SDF`(Dynamic, 2048², 샘플링 56, 패딩 6, 멀티아틀라스 끔), `NotoSansKR-Bold SDF` |

- `TMP Settings` 의 기본 폰트가 `LilitaOne SDF` 이고 전역 폴백은 비어 있다. 폴백은 `LilitaOne SDF` 가 든 `NotoSansKR-Medium SDF` 한 줄뿐이다.
- 폰트 아틀라스는 「1장」이 규격이다. TMP 는 아틀라스 텍스처마다 머티리얼이 갈리고, 한 라벨의 글자가 여러 장에 흩어지면 장마다 `TMP_SubMeshUI` 를 하나씩 만든다. 글자는 구워진 순서대로 채워지므로 한 단어가 여러 장에 흩어지는 것이 정상 동작이다. 샘플링을 올리면 1장을 넘긴다.
- 거기까지 찬 뒤 들어올 글자는 두부가 아니라 빈칸으로 나온다. 「Importer generated inconsistent result」 가 폰트 에셋에서 뜨면 누적된 동적 아틀라스이므로 `Clear Dynamic Data` 로 비운다.
- 글자 흐름 안의 기호는 폰트가 가진 것만 쓴다. 있는지는 문서가 아니라 `fontTools` 로 코드포인트를 전수로 잰 cmap 이 판정한다. `TMP_FontAsset.HasCharacter` 는 Dynamic 모드에서 아직 안 구워진 글자를 「없음」으로 내고, `TryAddCharacters(uint[])` 는 보조 평면 코드포인트를 16비트로 잘라 보고한다(U+1F5FA → U+F5FA). 의심되면 실기 렌더의 `elementType` 으로 본다.
- TMP 스프라이트 에셋(`TMP_SpriteAsset`)을 쓰지 않는다. `TMP Settings` 의 `m_defaultSpriteAsset` 도 비어 있다. 기호를 글자로 출력하는 계통을 되살리지 않는다. 아이콘은 아이콘 칸에 그린다.
