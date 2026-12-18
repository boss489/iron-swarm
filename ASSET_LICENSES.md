# 에셋 출처 및 제작 기록

이 프로젝트를 위해 제작한 캐릭터·생물·총기·세계관 이름을 사용합니다. 외부 게임의 스프라이트, 인터넷 음원, 상업용 에셋 팩을 복사하지 않았습니다. 리소스는 모두 `public/assets/`에 포함되어 있습니다.

## 제작한 시각·음향 리소스

| 경로 | 제작 방식 | 사용 |
|---|---|---|
| `source/hangar-original.png` | 내장 이미지 생성 도구로 신규 생성 | `environment/hangar.jpg`, 격납고 배경 |
| `source/props-original.png` | 내장 이미지 생성, 투명 4×2 셀 | `environment/props.png/json`, 8개 구조물 |
| `source/vanguard-original.png` | 내장 이미지 생성, 투명 단일 캐릭터 | `player/hangar-vanguard.png`, 격납고 병사 |
| `source/explosion-original.png` | 내장 이미지 생성, 투명 4×4 프레임 | `effects/fx.png/json`, 폭발·화염 |
| `source/dread-original.png` | 내장 이미지 생성, 투명 4×2 방향 프레임 | `bosses/dread.png/json`, 보스 갑각 |
| `player/soldier.png/json` | `scripts/assets.py`의 직접 제작 래스터 드로잉 | 8방향 하체·16방향 상체 5개 레이어 |
| `enemies/swarm.png/json` | 같은 스크립트의 관절·갑각 드로잉 | 벌레 10종 × 8방향 × 6프레임 |
| `weapons/arsenal.png/json` | 같은 스크립트의 기계 부품 드로잉 | 무기 15종 × 16방향 및 별도 아이콘 |
| `vehicles/armor.png/json` | 같은 스크립트의 래스터 투영·드로잉 | 차체·포탑·보행 로봇 |
| `tiles/desert.png`, `tiles/map.json` | 시드가 고정된 직접 제작 타일·맵 | 사막·콘크리트·금속 지형 |
| `effects/fx.png/json`의 나머지 프레임 | 직접 제작 래스터 드로잉 | 총구 화염·체액·탄피·먼지·접지 그림자 |
| `ui/icon-192.png`, `ui/icon-512.png` | 직접 제작 군단 마크 | 앱 아이콘 |
| `audio/*.wav` | 직접 합성한 PCM 파형, 24종 | 총기·재장전·폭발·신호 등 |

생성 이미지는 이 작업의 요청으로 신규 제작되었습니다. 제3자 에셋 팩의 라이선스를 적용한 것으로 표시하지 않습니다. 사용자의 이미지 생성 서비스 약관이 생성 결과물 이용에 적용됩니다. 이 기록은 독점권 또는 제3자 권리 무침해를 보증하는 법률 문서가 아닙니다.

## 이미지 생성 프롬프트 명세

모두 **내장 image_gen 도구**를 사용했습니다. API 키를 사용하는 별도 CLI는 사용하지 않았습니다. 원본에서 셀 분리·크기 조정·피벗 정렬·아틀라스 패킹은 사용자가 허용한 Pillow 제작 과정으로 처리했습니다. 투명 배경의 알파를 보존하고 Nearest Neighbor로 축소했습니다.

1. **Hangar** — Original production pixel-art background for IRON SWARM; wide 1536×1024; dim underground industrial hangar, three-quarter top-down view; navy/charcoal steel, amber safety lights, cyan work lights; empty central octagonal maintenance platform; pipes, cables, repair consoles, ventilation, tank at right, welding station at left; no text or UI; no cute or low-detail styling.
2. **Environment atlas** — Transparent 1536×1024 sheet, exact 4×2 cells; wrecked armored carrier, rust-red freight container, crashed transport, communications antenna, barricades/sandbags, supply crates, alien egg nest, fuel barrels/tire; uniform pixel density, top-left light, six material shades, dusty ochre/gunmetal; isolated production sprites without captions.
3. **Vanguard portrait** — Transparent full-body soldier, elevated three-quarter view facing southeast; 192×192 logical pixel grid; navy powered armor, thick beveled helmet, cyan visor, shoulder pauldrons, articulated joints, generator cooling fins, cartridge belt, pouches, combat boots and rifle in two hands; six shades, scratches, yellow unit marking; human proportions, no chibi/vector/3D look.
4. **Explosion** — Transparent square 4×4 animation sheet; 16 centered progressive frames: white flash, yellow starburst, irregular flame tongues, expanding fire/debris, dark smoke and diminishing embers; 128 logical pixels per frame, 12-color fire/smoke palette; no concentric disks, captions, checkerboard or flat vector forms.
5. **Dread body directions** — Transparent 1536×1024 exact 4×2 sheet of the same boss body in E, SE, S, SW, W, NW, N, NE directions; body only for independent animated legs/claws; charcoal and rusty bronze segmented chitin, orange weakpoint fissures, four orange eyes, mandibles and barbs; top-left light, strong silhouette, six material shades, no labels.

## 라이브러리

| 소프트웨어 | 라이선스 | 비고 |
|---|---|---|
| Phaser 3.90.0 | MIT | 런타임 엔진, 상업적 이용·수정·재배포 허용. 저작권·허가 고지 유지 |
| EventEmitter3 5.0.4 | MIT | Phaser 의존성, 고지 유지 |
| Vite 7.3.8 | MIT | 빌드 도구, 고지 유지 |
| TypeScript 5.9.3 | Apache-2.0 | 개발 도구, 라이선스 고지 유지 |
| Playwright 1.64.1 | Apache-2.0 | 개발용 브라우저 검증 도구 |
| Pillow | HPND | 선택적 에셋 재생성 도구, 게임 배포에 포함되지 않음 |

버전과 무결성 해시는 `package-lock.json`, 실제 설치된 패키지의 고지는 각 패키지의 LICENSE 파일에 있습니다. 런타임 배포용 고지는 `public/THIRD_PARTY_NOTICES.txt`에 함께 포함했습니다. 한글은 OS에 설치된 시스템 글꼴을 사용하며 외부 폰트를 재배포하지 않습니다.
