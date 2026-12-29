---
층: 결정
tags: [계통/코드]
상태: 확정
갱신: 2026-11-24
결정일: 2026-08-04
---

# readonly 안 붙이기

결론: 인스턴스 필드에는 readonly 를 기본으로 붙이지 않고 맨 필드로 쓴다.

## 무엇을 정했나

`private Dictionary<string, SkillTree> _trees = new Dictionary<string, SkillTree>();` 처럼 맨 필드로 쓴다. 새로 쓰는 코드에 건다. 이미 있는 인스턴스 `readonly`(2026-11-24 기준 손으로 쓴 코드 256곳)는 일괄로 걷지 않았다.

## 무엇을 버렸나

`readonly` 를 기본으로 붙이는 스타일.

## 왜

컴파일 타임 재대입 금지 표시일 뿐 런타임 효과가 없다(성능 득실 0). 참조 구현 dfw-client 도 맨 필드가 기본이다.

예외 셋. `static readonly`([[CD UI 프레임워크]] 의 `WindowKey`/`PrefabAuto` 키가 이 형태다), `readonly struct` 안의 필드(CS8340 으로 컴파일러가 강제한다), `const`.

## 뒤집으려면

재대입 사고가 실제로 나야 한다.

관련: [[CD 코드 컨벤션]]
