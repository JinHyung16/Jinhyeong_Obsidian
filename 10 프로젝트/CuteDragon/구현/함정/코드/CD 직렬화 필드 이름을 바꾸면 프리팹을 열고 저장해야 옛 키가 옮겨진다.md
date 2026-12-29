---
층: 함정
tags: [계통/코드, 계통/프리팹, 계통/세이브]
상태: 확정
갱신: 2026-10-28
---

# 직렬화 필드 이름을 바꾸면 프리팹을 열고 저장해야 옛 키가 옮겨진다

## 요약

`[FormerlySerializedAs("옛이름")]` 을 단 뒤 `AssetDatabase.ForceReserializeAssets` 를 돌려도 프리팹 YAML 의 옛 키가 그대로 남는다. `PrefabUtility.LoadPrefabContents` → `SaveAsPrefabAsset` 으로 하나씩 열고 저장해야 새 키로 옮겨진다.
키가 안 옮겨진 채 `FormerlySerializedAs` 를 지우면 컴파일도 콘솔도 조용한 채 프리팹 연결이 전부 빈다.
저장 JSON(Newtonsoft)은 `[JsonProperty("옛이름")]` 으로 키를 지킨다.

## 실패 신호

| 증상 | 원인 |
|---|---|
| 이름을 바꾼 뒤 프리팹의 참조, 값이 비었다. 콘솔은 조용하다 | YAML 에 옛 키가 남은 채 `FormerlySerializedAs` 가 빠졌다 |
| Load/Save 뒤에도 옛 키가 남는다 | 다른 클래스의 같은 이름 필드다. 바꾼 클래스의 것인지 본다 |
| 기존 세이브를 읽으면 목록이 비거나 수가 준다 | 세이브 필드 이름을 `JsonProperty` 없이 바꿨다 |

## 설계

| 자리 | 하는 일 |
|---|---|
| 프리팹 | 옛 키를 가진 프리팹을 `LoadPrefabContents` → `SaveAsPrefabAsset` 으로 하나씩 열고 저장한다. 그 뒤 옛 키 0, 새 키 수를 grep 으로 센다 |
| 세이브 | `[JsonProperty("옛이름")]`. 기존 세이브를 Play 로 읽어 개수가 같은지, 다시 쓴 JSON 에 옛 키가 남는지 본다 |
| 일괄 이름 바꾸기 | Roslyn 은 dotnet-format 폴더의 Workspaces dll 로 `AdhocWorkspace` 를 만들고 Assembly-CSharp, Editor csproj 의 Compile, HintPath 를 넣으면 0 에러로 뜬다 |

스타일 SO 를 표로 옮길 때 `LoadingStyle` 은 로딩 창이 게임 데이터보다 먼저 떠서 표로 못 옮긴다. 오프닝 표는 번역처럼 먼저 읽게 했다.

## 실측

2026-10-28 자료구조 이름 969개를 Roslyn 으로 바꿨다. `ForceReserializeAssets` 뒤에도 옛 키가 남았고, 프리팹 212개를 열고 저장해 키 848쌍을 옮겼다.

관련: [[CD 코드 컨벤션]], [[CD 프리팹 함정]]
