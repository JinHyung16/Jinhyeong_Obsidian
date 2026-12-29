---
층: 방법
tags: [계통/아트, 계통/리소스]
상태: 초안
갱신: 2026-12-05
---

# CD 일러 생성 환경

상위: [[CD 일러 파이프라인]]

| 항목 | 값 |
|---|---|
| 설치 | `D:\ComfyUI\ComfyUI_windows_portable`, 출력 `D:\ComfyUI\output` |
| GPU, 메모리 | RTX 4060 Laptop 8GB, 시스템 RAM 16GB. 유니티, 블렌더를 같이 켜면 RAM 이 빠듯하다 |
| 깔린 모델 | `animagine-xl-4.0.safetensors`, `4x-AnimeSharp.safetensors`, 안 쓰는 `sd_xl_base_1.0`. LoRA, 커스텀 노드 없음 |
| 가벼운 서버 | `--reserve-vram 2 --disable-smart-memory --cache-none --use-pytorch-cross-attention`. 생성이 끝나면 모델을 VRAM 에서 내린다. 생성 중에는 VRAM 이 거의 차서 게임과 동시에 돌리지 않는다 |
| 사용자 워크플로 | `ブレンド.json`. SD1.5 계열 palealloy 체크포인트 둘과 4x-AnimeSharp, UltimateSDUpscale 을 쓴다. 그 파일들은 이 PC 에 없다 |
