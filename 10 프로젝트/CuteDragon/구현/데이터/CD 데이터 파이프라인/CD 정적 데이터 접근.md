---
층: 방법
tags: [계통/데이터]
상태: 확정
갱신: 2026-09-15
---

# CD 정적 데이터 접근

상위: [[CD 데이터 파이프라인]]

```csharp
var elpis = GameRoot.Instance.ElpisDataContainer.Get(1);
var all   = GameRoot.Instance.CurrencyDataContainer.AllValues;
var stat  = GameRoot.Instance.ElpisStatConfigDataContainer.Data;
```

`DataManager.Instance.GetContainer<T>()` 직접 호출 대신 GameRoot 프로퍼티를 쓴다.

한 메서드에서 같은 컨테이너를 두 번 이상 꺼내지 않는다. 맨 위에서 지역 변수로 한 번 받고 그걸 쓴다. `GameRoot.Instance.XxxContainer` 는 프로퍼티 체인이라 부를 때마다 딕셔너리 조회를 다시 탄다.

```csharp
var elpisStatConfigData = GameRoot.Instance.ElpisStatConfigDataContainer.Data;
var firepower = elpisStatConfigData.BaseFirepower;
var maxHp     = elpisStatConfigData.BaseMaxHp;
```

- 단일 행 표는 `.Data` 까지 받아 지역 변수 이름을 `<표 이름>` 그대로(`elpisStatConfigData`), 그 밖은 컨테이너를 받아 `<표 이름>Container` 로 둔다.
- 컨테이너를 `static` 필드에 캐시하지 않는다. 재로드가 인스턴스를 갈아치우므로 낡은 참조를 붙든다. 캐시는 메서드 지역까지다.
- 끌어내면서 식을 바꾸지 않는다. 같은 `~Multiplier` 라도 다른 값이다. 이름이 비슷한 다른 배율 칸으로 바뀌면 값이 달라진다.

`Id` 가 아닌 컬럼으로 조회해야 하면 콘크리트 컨테이너에서 `SubCollectionConstructor` / `SubCollectionAdd` 를 재정의해 자료구조를 직접 만든다. 로드마다 `Constructor` 가 새로 만들고 행마다 `Add` 가 채우므로 재로드 시 중복 누적이 없고, `Clear()` 도 베이스가 알아서 비워준다. 모양은 `ElpisLineDataContainer`(엘피스 Id 로 묶음 조회)가 보여 준다. 경로 조회(`Get(filePath)`)도 같은 훅으로 만든다(`WeaponMethodSpreadDataContainer` 가 `FilePath` 사전을 둔다). 캐싱이 필요한 컬럼은 전부 이 한 가지 방식이고, `CodeContainer` 같은 특례 베이스는 만들지 않는다. 한 컨테이너가 인덱스를 여럿 가져도 된다(Id 와 경로 둘 다).
