# 레이아웃 라이브러리 — 설계

- 작성일: 2026-11-27
- 앞선 설계: [인트로 레이아웃 탭](2026-11-27-intro-layouts-design.md) — 그 페이지 틀·토큰·검사 규칙을 넓혀서 쓴다.
- 결정 (2026-11-27 사용자): 유형 3개(프로젝트 상세 블록, 홈페이지 섹션, 회사 소개 섹션) · 섹션 종류마다 패턴 15개 이상 · 패턴마다 한 페이지 · 국·영문 두 벌 · 워크플로로 병렬 제작 · 프로젝트 상세 블록부터.

## 1. 종류 (23개, 패턴 약 345개)

| 유형 (탭) | 폴더 | 종류 (국문 / 영문 / 폴더) |
|---|---|---|
| 프로젝트 상세 블록 | `layouts/blocks/` | 커버 Cover `cover` · 개요·메타 Overview & meta `overview` · 본문 Narrative `narrative` · 이미지 갤러리 Gallery `gallery` · 성과 숫자 Results `results` · 인용 Quote `quote` · 크레딧·팀 Credits `credits` · 다음 프로젝트 Next project `next` |
| 홈페이지 섹션 | `layouts/home/` | 히어로 Hero `hero` · 인트로 Intro `intro` · 서비스·역량 Services `services` · 작업 목록 Work list `work` · 숫자·성과 Numbers `stats` · 클라이언트 로고 Clients `clients` · 후기 Testimonials `testimonials` · CTA·문의 Contact CTA `cta` · 푸터 Footer `footer` |
| 회사 소개 섹션 | `layouts/about/` | 팀 Team `team` · 일하는 방식 Process `process` · 연혁 History `history` · 수상·언론 Awards & press `awards` · 채용 Careers `careers` · 오피스 Offices `office` |
| 책 (2026-12-16 추가) | `layouts/book/` | 책장 Bookshelf `shelf` — time&space Book Corner 한 곳을 뜯어 8개 (사용자 결정) |

지금 있는 인트로 12개는 `layouts/home/intro/`로 옮기고 3개를 더해 15개로 맞춘다 (홈 섹션 차례에).

## 2. 파일 구조

```
index.html                     탭: 상세 페이지 ● | 프로젝트 상세 블록 | 홈페이지 섹션 | 회사 소개
blocks.html / home.html / about.html   유형별 목록 (종류마다 묶음 → 패턴 목록, 항목마다 국문 링크 + EN)
layouts/
  colors_and_type.css          라이브러리 공통 토큰 (f-intro 것을 옮김)
  components.css               공통 틀: 상단 바, 재현 영역, 기본 데모 히어로, 12칸 그리드, 노트, 도식, 측정표, 참고 링크, 페이저
  blocks/cover/
    01-full-bleed-title.html   영문
    01-full-bleed-title.ko.html 국문
    01-full-bleed-title.css    이 패턴 전용 CSS (토큰만)
  …
docs/research/layouts/<종류>.md 종류별 리서치 (패턴마다 실제 사이트 링크·측정값·도식)
tools/check.py                 라이브러리 검사로 일반화
tools/catalog.py               목록 페이지 세 개를 패턴 파일에서 다시 만든다 (정적 HTML 출력)
```

- 페이지 스타일시트 순서: `../../../shared/base.css` → `../../colors_and_type.css` → `../../components.css` → `NN-slug.css`.
- **패턴 전용 CSS를 파일로 나눈다.** 수백 개 패턴을 한 파일에 넣지 않고, 병렬로 만들 때 서로 같은 파일을 건드리지 않게 하려는 것.
- `f-intro/`와 `layouts.html`은 아직 배포 전이라 새 구조로 옮기고 없앤다.

## 3. 패턴 페이지 틀 (인트로와 같음)

```
<p class="lang-switch lang-switch--float">  KOR | ENG  (오른쪽 위에 떠 있음 — 2026-12-01 상단 바 대신)
<main>
  <h1 class="page-title">커버 01 풀블리드 제목</h1>   뒤로 가기(↖)에 마우스를 대면 그 옆에 작은 검은 글자로 나타남
  <section class="demo" aria-label="재현">   실제 크기 재현. 앞뒤 문맥 조금 (예: 커버 → 개요 첫 줄)
  <section class="notes">
    lead(언제 쓰나) · 도식(SVG rect) · 실제 사이트 측정값(표, 측정 방법 열 포함) · 참고 사이트(1~3개, 새 탭) · 쓸 때 주의 · 페이저(같은 종류 안 이전·목록·다음, 끝↔처음 순환)
  <a class="edge-back"> ↖ 목록 · <nav class="edge-nav"> ← → 이전·다음 (shared/base.css, 마우스가 가까이 가면 나타남)
```
- 데모 문구는 가상 회사 온도 스튜디오(Ondo Studio). 프로젝트 이름은 기존 상세 페이지의 가상 프로젝트(Northmere Library, Tamo Bank, Fieldnote, Meridian Rail, 오늘장)와 새 가상 이름만.
- 측정값 열 `측정 방법`: `브라우저`(직접 렌더링해서 잼) / `원본 CSS`(HTML·CSS 값) / `추정`.

## 4. 토큰·색·글자

- 인트로 탭 토큰 그대로 (스케일 72/48/32/24/22/18/14 + 디스플레이 2개 + `--fw-light`).
- 거대 디스플레이 `--fs-display-0: clamp(var(--fs-48), calc(24vw - 58px), 288px)` 추가 (2026-11-27 사용자 승인). 1440px에서 288px(화면 폭 20%), 375px에서 48px. 실제 사이트가 200px 넘게 쓰는 히어로·커버·거대 숫자에만 쓴다.
- 흑백만, 헤딩은 검정/흰색. 액센트 색 없음.
- **패턴 전용 크기 값**: 패턴 CSS 맨 위 `.pat { --이름: 값; }` 한 블록에만 높이·폭·오프셋·모서리 값을 변수로 둘 수 있다. 색·폰트·글자 크기·행간·자간은 공통 토큰만. (2026-11-27 사용자 승인 필요 — 5장)

## 5. 확인한 것 (2026-11-27 사용자 승인)

1. 4장의 "패턴 전용 크기 값" 규칙 — 승인.
2. 첫 웨이브 = 프로젝트 상세 블록 8종(약 120패턴, 240페이지). 끝나면 홈 → 회사 소개 순으로 이어서 돌린다 — 승인.
3. 거대 디스플레이 토큰 `--fs-display-0` 추가 — 승인.

## 6. 워크플로 (웨이브마다)

1. **리서치** (종류마다 에이전트 1): 실제 사이트에서 서로 눈에 띄게 다른 배치 15개 이상 → `docs/research/layouts/<종류>.md` + 제작용 JSON(패턴 이름·참고 URL·배치 설명·국영문 문구·노트).
2. **제작** (종류마다 에이전트 3, 패턴 5개씩): 자기 패턴 파일(국·영 HTML + CSS)만 만든다. 공통 파일은 건드리지 않는다.
3. **검증** (종류마다 에이전트 1): `python3 tools/check.py <종류>`, 국영문 짝, 링크, 줄넘침 정적 점검, 고칠 것 고침.
4. 컨트롤러: `tools/catalog.py`로 목록 갱신 → 전체 검사 → 브라우저로 표본 확인.

## 7. 검사 도구 바뀌는 점

- `layouts/` 아래 폴더를 훑어 패턴 짝(`NN-slug.html` + `.ko.html` + `.css`)을 찾는다. 등록된 종류 폴더가 없거나 패턴이 15개 미만이면 오류 (아직 안 만든 웨이브의 종류는 등록하지 않음).
- 패턴 페이지: 스타일시트 4개 순서, 필수 링크(그 유형 목록 + 같은 종류 다음 패턴), 언어 전환, 국영문 골격 대조, `.ref__link` 외부 링크만 허용.
- 패턴 CSS: 색 리터럴 금지, 글자 크기 `var(--fs-*)`, 크기·행간·자간 토큰 규칙. 단 맨 위 `.pat { … }` 블록의 사용자 정의 변수는 크기 값 허용.
- 목록: `index.html` + 유형 목록 3개, 서로 탭으로 링크, 자기 탭 `aria-current="page"`, 유형 목록은 그 유형의 모든 패턴(국·영)을 링크.
