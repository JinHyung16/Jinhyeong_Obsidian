---
층: 함정
tags: [계통/리소스, 계통/월드]
상태: 확정
갱신: 2026-10-29
---

# 프리팹이 문 그림을 늦게 묶는 아틀라스에 넣으면 히어로가 안 보인다

## 요약

히어로 파츠(`_Art/Characters/Elf`)를 `Hero` 아틀라스에 묶었더니 출격 화면에서 히어로가 통째로 사라졌다.
파츠 세 장 모두 `sprite.packed` 거짓, `sprite.texture` 가 `null` 이었고, `Hero` 아틀라스는 `AtlasProvider` 에 들어 있었고 `CanBindTo` 도 참이었다. 콘솔은 조용했다.
`Hero` 아틀라스의 `bindAsDefault`(인스펙터의 Include in Build)를 켜자 세 장이 아틀라스 텍스처에 붙어 보였다.

## 실패 신호

| 증상 | 원인 |
|---|---|
| 캐릭터 프리팹은 떠 있고 `enabled`, `activeInHierarchy` 가 참인데 화면에 없다. 파츠의 `sprite.texture` 가 `null` | 파츠가 늦게 묶는 아틀라스(`bindAsDefault` 0)에 들었고, 묶기 요청이 아틀라스를 들기 전에 왔다 |
| 같은 늦게 묶는 아틀라스인데 UI 그림(`UIIcon`)은 붙고 캐릭터 파츠만 안 붙는다 | 요청 시점이 다르다. 두 경로를 같은 것으로 보고 넘기지 않는다 |
| `Resources` UI 프리팹이 직접 문 로비 그림이 흰 사각이고 `sprite.texture == null` 이다. UILobby 를 다시 구워도 같다 | 로비 그림은 `SpriteLoaders.Instance.Get("UILobby/이름")` 경로로 받는 아틀라스다. 프리팹이 직접 무는 새 그림은 `_Art/UI/Common`(UIIcon 아틀라스)이나 아틀라스 밖 폴더에 둔다. 넣은 뒤 Play 에서 texture 가 null 이 아닌지 먼저 본다 |

## 설계

| 자리 | 묶는 법 |
|---|---|
| 프리팹이 직접 무는 캐릭터 파츠 (`Character`, 2026-09-30 `Hero` 에서 이름을 바꾸고 정령, 적 파츠까지 묶었다) | `bindAsDefault` 1. 불러올 때 유니티가 바로 붙인다 |
| 경로로 받아 쓰는 그림 (`Weapons`, `UIIcon`, `SkillIcon`) | `bindAsDefault` 0. `SpriteLoaders` 가 `AtlasProvider` 에서 꺼낸다 |

`Hero` 는 `GameArt_Atlas` 그룹에 그대로 둔다. 이 파츠를 무는 것은 에셋 번들의 `Elf.prefab` 하나뿐이고 씬, `Resources` 에서 무는 곳이 0 이라, 빌드에 한 벌 더 실리는 경우(「아틀라스와 빌드」 실패 신호의 `UIScreens`)와 다르다. 빌드 크기로는 아직 재지 않았다.

요청이 왜 아틀라스를 들기 전에 왔는지는 재지 못했다. 부팅 순서는 `AtlasProvider.LoadAllAsync` 다음이 `CharacterLoader.LoadAsync` 로 맞다. 늦게 묶는 아틀라스에 캐릭터 파츠를 다시 넣으려면 이 시점부터 잰다.

## 실측

2026-09-29 Play(Main), 1-1 출격. 바꾸기 전 `elf_body_0`, `elf_wing_l_0`, `elf_wing_r_0` 셋 다 `packed=False`, `texture=null`, 화면 캡처에 히어로 없음. 바꾼 뒤 셋 다 `packed=True`, 텍스처 `sactx-0-256x512-ASTC 6x6-Hero`, 캡처에 히어로와 머리 옆 체력 바가 보였다.

2026-10-25 뽑기 카드 뒷면, 2026-10-29 임시 무대 그림을 `_Art/UI/Lobby/Gacha/` 에 두고 `ElpisCinemaWindow` 프리팹이 직접 물었더니 Play 에서 흰 사각으로 나왔다. 원인 추적에 Play 를 세 번 썼다. `_Art/UI/Common` 그림은 프리팹에서 직접 물어도 그려졌다.

관련: [[CD 아틀라스와 빌드]], [[CD 조건 함수 등록이 걷은 계통 안에 있으면 해금 조건이 전부 거짓이 된다]]
