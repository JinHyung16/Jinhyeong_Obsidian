---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# CommonConfig 필수 절

상위: [양식 - CommonConfig](양식%20-%20CommonConfig.md)

확정표 행 ↔ 키.

| 절 | 확정표 | 필수 키 | 어디서 읽나 |
|---|---|---|---|
| `UI` | 3, 6 | `ReferenceResolution` `MatchWidthOrHeight`, 텍스트 단 `FontTitle` `FontBody` `FontCaption` `FontButton`, `BandInterval` | CanvasScaler 빌더, [규약 - UI](규약%20-%20UI.md) 텍스트 크기, `WindowDepth` |
| `View` | 2 | `CameraPitchDeg` `OrthoSize` 또는 `FieldOfView`, `PixelsPerUnit`, `SortingAxis` | 카메라 리그, `build_meta.py` PPU, 정렬 |
| `Budget` | 4 | `TargetFrameRate`, `MaxAlive`, `PrewarmEnemy` `PrewarmFx`, `MaxDrawCalls`(선택) | 스포너 예열, 컬링, [단계 6 - QA](단계%206%20-%20QA.md) G6 |
| `Input` | 8 | `DefaultPreset`, `TouchTargetMinPx`(모바일), `DeadZone` | `InputSettings`, [규약 - 플랫폼](규약%20-%20플랫폼.md) |
| `Audio` | - | `VolumeSfx` `VolumeBgm` `VolumeUi`, `SfxSourceCount`, `SfxMinIntervalSec` | `SfxManager`, [역할 - 아트](역할%20-%20아트.md) 오디오 |
| `Save` | 11 | `SchemaVersion`, `Key` | `SaveData` 마이그레이션, [규약 - 데이터](규약%20-%20데이터.md) 세이브 |

- 행이 "추정"이면 스펙 추정 절의 그 행에 상수 이름을 적는다. 이유: 나중에 값을 바꿀 때 그 행이 근거다.
- 필수 절에는 확정표에 있는 값만 둔다. 게임 고유 값은 고유 절로.
