---
층: 방법
tags: [계통/사운드]
상태: 확정
갱신: 2026-10-29
---

# 사운드

상위: [[CD 보관함 입구]], 카테고리: 리소스

## 요약

1. 곡과 효과음의 목록은 DB 가 든다. 배경음은 `BackgroundMusicData`, 효과음은 `SoundEffectData` 한 줄이 한 소리다. 언제 무엇이 나는지는 [[설정]] 「배경음, 효과음」 이다.
2. 효과음은 `SoundManager.PlaySoundEffect(SoundEffectType)` 하나다. 표의 `CooldownMilliseconds` 안에 온 같은 소리는 버린다.
3. 소리 파일은 사운드 담당에게 받은 것을 들인다. 런타임 합성기를 만들지 않는다.
4. AudioMixer 를 쓰지 않는다. 볼륨은 `AudioSource.volume` 직접이고 마스터는 `ConstantData` 의 `SoundEffectMasterVolume`, `SoundBackgroundMusicMasterVolume` 이다.

## 규칙

### 적용 경계

| 여기가 든다 | 여기가 안 든다 |
|---|---|
| 배경음과 효과음 재생, 거르기, 볼륨 | 클립 파일의 주소, 라벨 [[CD 어드레서블]] |
| 볼륨 상수 | 설정 값의 저장 [[CD 세이브]] (`GameSettings`) |
| 소리 파일을 표에 싣는 법 | 언제 어느 소리를 내나. 부르는 쪽이 정한다 |

- 소리 폴더는 `SFX`, `BGM`, 파일은 `sfx_`, `bgm_` 접두 이름을 쓴다. enum, 표, 상수는 줄임말 없이 둔다 [[소리 파일 이름 꼴]].
- 배경음은 표의 `PlaylistGroup` 이 같은 곡끼리 묶어 무작위로 고르고, `NextBackgroundMusicType` 이 있으면 이어 튼다. 곡을 바꾸면 `SoundBackgroundMusicFadeSeconds` 동안 크로스페이드한다.
- 같은 소리가 한꺼번에 많이 나는 것(적 피격)은 거르기가 짧으면 소리가 뭉개지고 길면 맞는 손맛이 빈다.

### 판단이 필요한 자리

| 갈림길 | 무엇을 보고 고르나 |
|---|---|
| 새 효과음을 넣는다 | `SoundEffectType` 멤버(`_EnumS`), `SoundEffectData` 한 줄, `Assets/Sound/SFX/<이름>` 클립, 어드레서블 등록 |
| 새 배경음을 넣는다 | `BackgroundMusicType` 멤버(`_EnumB`), `BackgroundMusicData` 한 줄, `Assets/Sound/BGM/bgm_<이름>` 클립, 어드레서블 등록 |
| 같은 소리가 연달아 난다 | 표의 `CooldownMilliseconds` 안에 온 것은 버린다 |
| 볼륨 | `ConstantData` 마스터 곱하기 설정 슬라이더다. 코드에 박지 않는다 |

### 파일과 주소

| | 폴더 | 어드레서블 주소 |
|---|---|---|
| 효과음 | `Assets/Sound/SFX/` | `art_audio_sfx_<파일이름>` (`art_audio_sfx_sfx_enemy_hit`) |
| 배경음 | `Assets/Sound/BGM/` | `art_audio_bgm_<파일이름>` (`art_audio_bgm_bgm_lobby`) |

- 표의 `ClipPath` 는 `Audio/SFX/<파일이름>`, `Audio/BGM/<파일이름>` 꼴이고 `ArtAddress.ToAddress` 가 위 주소로 접는다. 그룹은 `GameArt_Audio`, 라벨은 `game_art_audio` 다. 주소 앞 `audio_` 가 `ArtCategoryType.Audio` 를 가른다.

## 실패 신호

| 증상 | 원인 |
|---|---|
| 효과음이 안 난다 | 주소가 틀렸다. `SoundManager` 의 클립 못 받음 경고가 유일한 신호다 |
| 연타했는데 한 번만 난다 | 표의 `CooldownMilliseconds` 다. 정상이다 |
| 적이 많이 맞을 때 소리가 웅웅 뭉친다 | `EnemyHit` 거르기가 너무 짧다. 표에서 늘린다 |

## 설계

`Assets/Scripts/Manager/SoundManager.cs` 가 이 계통의 전부다. 효과음은 `PlaySoundEffect`, 배경음은 `PlayBgm`, `StopBgm`, `SetBgmVolume`, `SetBgmMute` 로 부른다. 버튼 소리는 `CButton` 공용 하나가 낸다. 적 피격은 `DamageSystem` 에서 피해가 0 보다 클 때만 내고, 화상과 중독 틱은 소리를 내지 않는다.

관련: [[CD 어드레서블]], [[CD 데이터 파이프라인]]
