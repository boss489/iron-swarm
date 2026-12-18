# IRON SWARM · 최후의 전선

모바일 세로 화면을 우선으로 만든 2D SF 로그라이트 생존 슈팅 게임입니다. Phaser 3 WebGL에서 실제 스프라이트와 타일을 렌더링하며, 실행 중 3D 모델이나 외부 CDN을 사용하지 않습니다.

격납고 → 장비 구매·강화·장착 → 5분 생존 → DREAD CARAPACE 보스전 → 보상 저장 → 다음 작전으로 이어집니다. 첫 작전을 중심으로 완성한 플레이 가능한 버전입니다. 요청 명세와 비교한 추가 작업은 [미완료 기능](REMAINING.md)에 구체적으로 정리했습니다.

- 플레이 주소: **https://boss489.github.io/iron-swarm/**
- 공개 소스: **https://github.com/boss489/iron-swarm**
- 배포본 에셋 프리뷰: **https://boss489.github.io/iron-swarm/ASSET_PREVIEW.html**

## 실행

Node.js 22.18 이상을 권장합니다.

```sh
cd iron-swarm
npm install
npm run dev
```

기본 주소: **http://localhost:4177/**

```sh
npm test
npm run build
npm run preview
```

- 빌드 결과: `dist/`
- 에셋 프리뷰: **http://localhost:4177/ASSET_PREVIEW.html**
- 소스와 원본 그림: `src/`, `scripts/`, `public/assets/`
- 검증 결과: [VALIDATION.md](VALIDATION.md), `artifacts/*.json`
- 실제 브라우저 스크린샷: `artifacts/screenshots/`

빌드된 `index.html`을 `file://`로 직접 여는 대신 HTTP 서버에서 실행하세요. Phaser의 에셋 로딩과 서비스 워커에 HTTP 또는 HTTPS가 필요합니다.

## 조작

| 기능 | 모바일 | PC |
|---|---|---|
| 이동 | 왼쪽 영역을 드래그하는 동적 조이스틱 | WASD / 방향키 / 드래그 |
| 조준·사격 | 자동 | 자동 |
| 수류탄 | 오른쪽 수류탄 버튼 | Q |
| 긴급 회피 | 회피 버튼 | Space |
| 공중 화력 지원 | 공중 지원 버튼 | F |
| 탑승·하차 | 장비에 접근 후 탑승 버튼 | E |
| 재장전 | 빈 탄창일 때 자동 | R / 자동 |
| 일시정지 | 우측 상단 버튼 | Esc |

노란 표식의 무기 보급품과 응급 보급품은 가까이 가면 자동 획득합니다. 특수 무기는 시간이 끝나면 기존 주 무기로 복귀합니다. 전차는 자체 내구도와 연료를 사용합니다. 하차한 장비는 남은 내구도·연료로 다시 탑승할 수 있고, 파괴되면 병사가 긴급 탈출합니다.

## 포함된 콘텐츠

- 원본 픽셀아트 아틀라스 7개, 총 1,086개 프레임. 8방향 하체, 16방향 상체·무기, 분리된 장갑·헬멧·바이저, 10종 벌레의 관절 보행.
- 주 무기 7종, 제한 시간 특수 무기 8종, 무기별 발사·폭발·연쇄 전류·관통·유도·지속 화염 공격.
- 27개 전투 중 능력, 네 가지 희귀도, 여섯 가지 능력 조합 보너스.
- 중전차·전투 로봇·장갑차·화염 전차의 서로 다른 전투 동작.
- 5분 타임라인, 정예 중간 보스, 경고가 있는 3단계 최종 보스, 승리·패배 정산.
- 10개 작전 슬롯과 순차 해금. 후반 지역은 지형 배치·색·위험 지대·적 구성 변형을 사용합니다.
- 무기 구매·판매·강화·장착, 영구 장비 8종, 소모품 4종, 누적 처치 업적.
- IndexedDB 저장. 구매·강화 성공은 저장 트랜잭션 완료 뒤 반영되며, 전투 결과 ID로 중복 보상을 방지합니다. 저장이 불가능하면 알림을 표시합니다.
- 로컬 WAV 효과음 24개와 Web Audio 음악 시퀀서.
- 오프라인 캐시, 설치용 manifest, GitHub Pages Actions 워크플로.

## 모바일 테스트

1. PC와 스마트폰을 같은 Wi-Fi에 연결합니다.
2. `npm run dev`에 출력되는 Network 주소를 스마트폰에서 엽니다. 예: `http://192.168.0.10:4177/`.
3. 왼쪽 드래그를 유지하면서 오른손으로 수류탄과 회피를 누릅니다. 손가락을 떼거나 앱을 전환한 뒤 이동이 멈추는지 확인합니다.
4. 세로 화면에서 HUD, 레벨업 카드, 상점의 스크롤과 Safe Area를 확인합니다.
5. PWA 설치·오프라인 사용은 GitHub Pages 등 **HTTPS 배포본**에서 검사합니다. 일반 LAN HTTP에서는 서비스 워커가 허용되지 않습니다.

브라우저의 저장소 지우기나 시크릿 모드 종료는 진행 기록을 지울 수 있습니다. 여러 기기 사이의 계정 동기화는 없습니다.

## 자동 검증

```sh
npm test
npx playwright install chromium
npm run dev
# 별도 터미널
npm run test:browser
```

`scripts/browser-test.mjs`는 Chromium에서 이동, 전투, 레벨업, 전차, 보스, 구매·재접속, 네 가지 세로 해상도를 검사하고 스크린샷을 남깁니다. 2026-12-18 배포 전 macOS Chromium에서 전체 스크립트를 통과했습니다. 결과는 `artifacts/browser-results.json`에 있습니다. 별도의 Orca WebGL 검증 기록도 함께 보존했습니다.

개발 서버의 `?qa=1`에서만 `window.iron.game`과 검증 기능을 사용할 수 있습니다. 프로덕션 빌드는 읽기 전용 상태 조회만 노출합니다. QA의 강제 무적·적 생성·시간 진행은 실제 게임 규칙이 아닙니다.

## 아트 재생성

완성된 PNG·JSON·WAV가 모두 포함되어 있으므로 실행과 빌드에는 Python이 필요하지 않습니다. 원본을 수정해 다시 생성하려면 Pillow가 설치된 Python으로 실행합니다.

```sh
python3 scripts/assets.py
```

이 스크립트는 저장된 원본 이미지를 프레임으로 분리하고, 방향별 캐릭터·장비·벌레, 지형, 아이콘, 음향을 재생성합니다. 생성된 그림의 실시간 회전으로 캐릭터 조준을 흉내 내지 않고, 미리 제작된 방향별 프레임을 선택합니다.

`ASSET_PREVIEW.html`에서 개별 에셋을 정지·재생하고 방향, 동작, 재생 속도를 변경할 수 있습니다. [아트 출처와 제작 지침](ASSET_LICENSES.md)을 참고하세요.

## GitHub Pages

1. **이 `iron-swarm` 폴더의 내용**을 GitHub 저장소의 루트로 올립니다.
2. 저장소 Settings → Pages → Source를 **GitHub Actions**로 선택합니다.
3. `main` 브랜치에 push하거나 Actions의 **Deploy IRON SWARM**을 수동 실행합니다.
4. `.github/workflows/pages.yml`이 설치·검사·빌드 후 `dist/`를 Pages에 배포합니다.

Vite `base: './'`와 상대 에셋 경로를 사용하므로 `/저장소이름/` 하위 경로에도 대응합니다. 이 프로젝트의 원격 저장소는 `boss489/iron-swarm`이며, `main`에 push하면 검사와 빌드를 거쳐 자동으로 갱신됩니다. 배포 상태는 [GitHub Actions](https://github.com/boss489/iron-swarm/actions/workflows/pages.yml)에서 확인할 수 있습니다.

## 구현 구조

| 파일 | 역할 |
|---|---|
| `src/game.ts` | 60Hz 전투, 적 AI, 무기, 보급, 장비, 보스, 타임라인 |
| `src/actor.ts` | 캐릭터 레이어 및 독립 방향 조준, 전차 차체·포탑 |
| `src/core.ts` | 공간 해시, 객체 풀, 선분 충돌, 보상 계산 |
| `src/data.ts` | 무기·적·스테이지·능력·상점 데이터 |
| `src/storage.ts` | 프로필 검증 및 IndexedDB 트랜잭션 |
| `src/ui.ts`, `src/style.css` | 모바일 HUD, 격납고, 상점, 결과, 키보드 접근 |
| `src/audio.ts` | 로컬 음향 로딩, Web Audio 재생·음악 시퀀싱 |
| `scripts/assets.py` | 픽셀아트·아틀라스·타일·WAV 제작 |
| `scripts/service-worker.mjs` | 빌드 파일 해시를 이용한 오프라인 캐시 생성 |

실행 가능한 소프트웨어와 예술 에셋의 품질은 각각 검증했습니다. 상용 출시 수준의 실기기 성능·장시간 밸런스 검증은 아직 남아 있습니다.
