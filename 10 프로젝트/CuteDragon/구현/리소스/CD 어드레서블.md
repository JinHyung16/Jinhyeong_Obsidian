---
층: 방법
tags: [계통/어드레서블]
상태: 확정
갱신: 2026-10-29
---

# 어드레서블

상위: [[CD 보관함 입구]], 카테고리: 리소스

## 요약

1. 주소는 `art_` + 경로를 `_` 로 접고 소문자다 (`ArtAddress.ToAddress` → `Flatten`). `Audio/BGM/bgm_lobby` → `art_audio_bgm_bgm_lobby`.
2. 라벨은 카테고리 라벨 다섯(`game_art_background`, `_ui`, `_adjutant`, `_audio`, `_video`)과 `game_art_atlas`, `game_data`, `action_script` 다. 카테고리는 경로 접두가 정한다 (`ArtAddress.ToCategory`).
3. 로드, 해제 단위는 라벨(=카테고리)이다. `SpriteLoader` 가 라벨로 위치를 전량 받아 로드하고 `Release()` 도 라벨 단위다. 단건은 `AddressableUtil` 이 주소별 refcount 로 든다.

## 규칙

### 적용 경계

| 여기 | 저기 |
|---|---|
| 주소, 라벨, 카테고리, 로드 단위 | 프리팹이 아트를 무는 방식(정적 vs 데이터 종속) [[CD 프리팹 규약]] |
| 아트, 오디오, 비디오 | `Assets/GameData/` 는 손댈 것이 없다. 폴더 통째로 `game_data` 한 항목이라 새 JSON 이 자동으로 들어간다 |
| | 스프라이트 애니 프레임 목록 [[CD 월드 오브젝트]] (주소 목록을 에셋이 든다) |

카테고리 다섯. Background, Ui, Elpis(라벨은 `adjutant`), Audio, Video.
경로 접두로 갈린다: `bg_`, `terrain_` → Background, `ui_` → Ui, `adjutants_` → Elpis, `audio_` → Audio, `video_` → Video.
적, 캐릭터, 탄, 연출 그림은 카테고리가 아니라 아틀라스(`game_art_atlas`)와 프리팹 주소(`prefab_*`, 그룹 `GamePrefab_Character`)로 간다.

### 판단이 필요한 자리

| 갈림길 | 무엇을 보고 고르나 |
|---|---|
| UI 아닌 프리팹을 어드레서블로 받는다 | 프리팹은 `Assets/Prefabs/<분류>/` 에 두고 주소는 표의 경로 값에 맞춘다 [[CD 캐릭터 파츠 프리팹]] |
| 새 아트를 넣는다 | 경로 접두가 위 목록에 맞는지 먼저 본다. 안 맞으면 카테고리가 `None` 이 된다 |
| 새 카테고리가 필요하다 | 자리가 다섯이다. `ArtCategoryType` enum, `ToLabel`, `ToCategory` 접두, Addressables 그룹, 라벨 테이블. 하나만 빠져도 조용하다 |
| 그룹을 새로 만드나 | 그룹은 `Assets/AddressableAssetsData/AssetGroups/` 가 정본이다. 로드, 해제 단위가 카테고리라 카테고리 없는 그룹을 만들지 않는다 |
| 단건인가 카테고리인가 | 한 장만 필요하면 `AddressableUtil.LoadAssetAsync(주소)`, 화면 단위로 묶어 쓰면 `SpriteLoader`(라벨 전량) |
| 해제를 언제 | 단건은 `Load` 마다 `Release` 짝. 카테고리는 그 화면을 떠날 때 `SpriteLoader.Release()` |
| 아틀라스 | `ArtAddress.AtlasAddress(name)` 이 `art_atlas_` 뒤에 이름을 낱말마다 밑줄로 푼 소문자를 붙인다(`EnemyBabyDragon` 은 `art_atlas_enemy_baby_dragon`), 라벨 `game_art_atlas` |

## 실패 신호

| 증상 | 원인 |
|---|---|
| 새 아트를 어느 로더도 안 집는다 | 경로 접두가 `ToCategory` 목록에 없어 카테고리가 `None` → 라벨이 `null`. 로드가 안 도는데 에러도 안 난다 |
| 주소가 안 맞는다 | `Flatten` 이 소문자로 접는다. 대문자 폴더, 파일명은 주소에서 사라지므로 코드에 대문자를 적으면 못 찾는다 |
| 이름을 바꿨는데 Play 에서 몬스터가 안 그려지고 체력 바만 뜬다 | 어드레서블 주소에 옛 이름이 소문자로 남았다. 대소문자 구분 grep 으로는 안 걸린다. 이름을 바꾸면 `grep -i` 로 `Assets`, `ProjectSettings`, 엑셀까지 전수 확인하고 Play 로 실제로 그려지는지 본다. 예를 들어 `GamePrefab_Character.asset` 에 옛 이름 `prefab_enemy_swift` 가 남았다. 아틀라스 주소는 대문자 경계를 밑줄로 푼다 |
| 빌드에서만 화면 한 칸이 검거나 빈다 | `Resources` 쪽과 어드레서블 쪽이 같은 에셋을 같이 물어 사본이 갈렸다 [[CD Resources 와 어드레서블이 같은 에셋을 물면 빌드에서 사본이 갈려 화면이 검게 뜬다]] |
| 스프라이트가 단색 판으로 덮는다 | 로드 실패가 아니라 프리팹의 끊긴 guid 다 [[CD 판 반경과 선 굵기]] |
| 해제했는데 메모리가 안 준다 | `AddressableUtil` 의 refcount 가 0 이 아니다. `LoadAssetAsync` 횟수만큼 `Release` 해야 핸들이 풀린다 |
| 새 아틀라스를 만들었는데 그림이 안 나온다 | 그룹에 어드레서블 등록, 주소, `game_art_atlas` 라벨 중 하나가 빠졌다(라벨 없이 등록된 적이 있다). 에러가 안 난다. 아래 「아트 등록 게이트」 가 빌드 전에 잡는다. 프리팹이 직접 무는 아틀라스인데 안 나오면 `bindAsDefault` 다 [[CD 아틀라스와 빌드]] 실패 신호 |

### 아트 등록 게이트

등록은 사람이 파일마다 손으로 한다. 자동 등록 코드는 없다. 그래서 누락을 사람 눈에 맡기지 않고 `Tools/Art/Validate Art Setup` 이 빌드 직전에 잰다. 정본 코드는 `Editor/Art/ArtBuildValidator.cs` 이고 `BuildProcessor` 가 Addressables 를 굽기 전에 부른다.

| 등급 | 무엇을 보나 |
|---|---|
| 오류, 빌드 중단 | 등록된 아틀라스의 주소가 `ArtAddress.AtlasAddress` 와 다르다, `game_art_atlas` 라벨이 없다, 어드레서블에도 없고 `bindAsDefault` 도 0 이라 어디서도 못 쓴다, 엑셀 표의 경로 칸이 아틀라스, 어드레서블 주소, Resources, 아트 폴더 어디에도 없다, 표가 부르는 아틀라스가 어드레서블에 등록돼 있지 않다 |
| 경고, 통과 | 묶는 그림이 없는 아틀라스, Resources 와 어드레서블이 같은 에셋을 같이 물어 빌드에 한 벌 더 실린다 |

표 경로 검사는 열 이름이 `Path`, `Paths` 로 끝나는 칸만 보고, `Weapon/` 으로 시작하는 값은 코드 키라 건너뛴다. 값이 어느 한 곳이라도 맞으면 통과하므로, 다른 종류의 자리에 맞는 이름이 있으면 못 잡는다. Resources 프리팹이 늦게 묶는 아틀라스(UI 아이콘 등)를 물면 `atlasRequested` 로 푸는 설계라 오류가 아니다.

## 설계

`Assets/Scripts/Game/Core/Art/ArtCategoryType.cs` (`ArtAddress` 전부),
`Assets/Scripts/Editor/Art/ArtBuildValidator.cs` (아트 등록 게이트),
`Assets/Scripts/Utility/AddressableUtil.cs` (refcount 캐시),
`Assets/Scripts/Game/Core/Art/SpriteLoader.cs` (라벨 단위 로드),
`Assets/AddressableAssetsData/` (그룹, 라벨).
