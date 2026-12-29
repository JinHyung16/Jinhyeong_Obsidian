---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-10-28
---

# CD 프리팹 도구 함정

상위: [[CD 프리팹 함정]]

- 「에디터가 새 코드를 안 먹는다」의 첫 용의자는 컴파일 에러다. 컴파일이 실패하면 유니티는
  직전 성공 어셈블리를 그대로 물고 있어 `isCompiling=False` + 옛 DLL 로 보인다.
  유니티가 파일 변경을 아직 안 집어갔으면 콘솔에도 안 뜬다.
  `dotnet build Assembly-CSharp.csproj` / `Assembly-CSharp-Editor.csproj` 로 0 에러를 확인하기 전에는
  에디터를 의심하지 않는다.
- 증분 빌드 잔재. 에러를 넣었다 되돌린 직후엔 무관한 파일에서 CS0246이 뜬다. `-t:Rebuild`.
- 프리팹 간 컴포넌트 참조는 대상 프리팹이 밖에서 바뀌면 NULL 로 풀릴 수 있다.
  A 프리팹이 B 프리팹 내부 컴포넌트를 `[SerializeField]` 로 물고 있을 때, B 를 에디터 밖 편집, 동시 세션이 고치면 B 만 재임포트되고
  A 의 임포트 결과가 낡은 채 남아 참조가 null 로 풀린다. YAML 의 fileID/guid 는 멀쩡한데도 그렇다.
  「갑자기 참조가 없다」는 에러가 뜨면 코드, 프리팹을 고치기 전에 참조하는 쪽 프리팹을
  `ImportAsset(ForceUpdate)` 로 재임포트부터 해 본다.
- Play Mode 레이캐스트는 좌표 변환을 거친다. 루트 캔버스가 `ScreenSpaceCamera`라
  월드 좌표를 그대로 `PointerEventData.position`에 넣으면 전부 `NONE`이 나와 「다 막혔다」고 오판한다.
  `RectTransformUtility.WorldToScreenPoint(rootCanvas.worldCamera, center)`를 쓴다.
- 새로 만든 `.cs`는 Unity가 `.csproj`를 재생성해야 빌드에 포함된다 (`refresh_unity`).
- `execute_code`는 메서드 본문으로 컴파일된다. `using` 지시문 불가, 정규화된 이름만.
  CodeDom 백엔드는 C# 6이라 로컬 함수도 불가, `System.Func`로 쓴다.
- Play Mode 중에 고친 코드는 그 세션에 안 들어간다. 유니티는 재생 중 도메인 리로드를 미룬다.
  컴파일이 끝나도 돌고 있는 건 이전 어셈블리다. 그 상태로 값을 재면 옛 동작을 측정하고
  「고쳤는데 안 먹는다」로 오판한다. Stop → Play 로 다시 들어가서 잰다.
- Play Mode 를 나온 직후의 에디터는 정적 상태가 꼬여 있다. `MonoSingleton` 은 `OnDestroy` 에서
  플래그를 세우고 `Instance` 가 그 뒤로 영원히 null 을 돌려준다. 재생 뒤 첫 실패는
  내 변경이 아니라 도구 상태부터 의심하고, `refresh_unity(compile)` 로 도메인 리로드를 태운다.

---
