---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# 시트 Enum 정의

상위: [DataFramework - 시트 컨벤션](DataFramework%20-%20시트%20컨벤션.md)

## 요약

- Enum 은 `_Enum` 시트에서 나온다.
- 규칙이 없는 프로젝트면 `~Type` 접미가 기본값이다.
- 파이프라인이 정규화하고 위반 시 경고를 낸다. 경고가 보이면 시트 원본을 고친다.

## 규칙

- #강제 [원칙 R15](HtmlToUnity%20원칙.md#R15) enum 이름 규칙은 진입 파일(`CLAUDE.md`)·코딩 컨벤션이 이긴다. 이 저장소는 `E` 접두사다.
- 규약 문서와 프로젝트 컨벤션이 어긋나면 한쪽을 고쳐 맞춘다. 어느 쪽을 고칠지는 판단한다.

## 설계

```
_Enum 시트
  CurrencyType      enum 이름
    Gold
    Gem
    Ticket
  StatType
    Hp
    Atk
```
