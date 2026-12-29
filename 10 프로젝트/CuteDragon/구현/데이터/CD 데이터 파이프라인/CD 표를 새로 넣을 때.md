---
층: 방법
tags: [계통/데이터]
상태: 확정
갱신: 2026-09-15
---

# CD 표를 새로 넣을 때

상위: [[CD 데이터 파이프라인]]

다섯 단계다. 하나라도 빠지면 컨테이너가 `null` 이다.

| # | 하는 것 | 빠뜨리면 |
|---|---|---|
| 1 | Drive `GameData/<도메인>/XxxData` 스프레드시트, 1행 컬럼명, 2행 자료형, 서식([[CD 엑셀 시트]]) | |
| 2 | 엑셀 → JSON (`Assets/GameData/XxxData.json`) | JSON 이 없어 행 0 |
| 3 | Unity `Tools/GameData/Generate Code`(Ctrl+G) → `Generated/XxxData.cs` + `Containers.Generated.cs` 베이스 | 타입이 없어 컴파일 실패 |
| 4 | `DataLoader/Containers/XxxDataContainer.cs`, 베이스 상속 (필요하면 `Validate`) | 콘크리트 타입이 없다 |
| 5 | `DataLoader/Containers/ContainerRegister.cs` 의 `Register(DataManager manager)` 에 `manager.Register(new XxxDataContainer());` 한 줄, `Game/Core/GameRoot.cs` 에 접근 프로퍼티 `public XxxDataContainer XxxDataContainer => GetContainer<XxxDataContainer>();`. 둘 다 도메인 묶음(빈 줄로 가른다) 안에 넣는다. 리플렉션 스캔은 없다 | 1~4 가 다 맞아도 `GetContainer` 가 `null` |

Addressables 는 손댈 것이 없다. `Assets/GameData/` 폴더 통째로 `game_data_folder` 한 항목이라 새 JSON 이 자동으로 들어간다.

- 콘크리트 컨테이너는 사용할 테이블만 직접 쓴다. `Containers.Generated.cs` 의 베이스 둘 중 하나를 상속하고 `Id` 조회만 필요하면 본문은 비운다(`ElpisDataContainer : ElpisDataDictionaryContainer`).

  | 베이스 | 언제 | 접근 |
  |---|---|---|
  | `XxxDictionaryContainer` | 1:1 (Id 하나에 행 하나) | `Get(id)`, `AllValues` |
  | `XxxSingleContainer` | 행이 하나인 게 규칙인 표(설정 표) | `Data`. 키가 없다 |

  단일 행 표를 `Get("code")` 로 읽지 않는다. 코드에 문자열이 박힌다. `SingleContainer` 는 `Data` 하나뿐이라 박을 자리가 없고 `Validate` 가 행 수 1을 강제한다. 1:N 묶음이 필요하면 [[CD 정적 데이터 접근]] 의 `SubCollection` 훅으로 직접 만든다.
- `Validate` 를 오버라이드하면 틀린 행을 전부 모아서 한 번에 넘긴다. `StringBuilder` 에 행마다 한 줄씩 `AppendLine` 하고 끝에 `errorMessage = sb.ToString();`, `return errorMessage.Length == 0;` 다. 첫 불량 행에서 `return false` 하지 않는다. `ValidateAll` 은 컨테이너당 로그를 한 줄만 내므로 조기 반환하면 틀린 행 수만큼 재실행하게 된다. `base.Validate` 를 먼저 체인하고(행 0개 검사가 거기 있다), 메시지에 `{Name}` 은 붙이지 않는다(로그가 이미 테이블명을 찍는다).
