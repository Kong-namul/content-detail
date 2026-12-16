# 레이아웃 패턴 작성 가이드

레이아웃 라이브러리(`layouts/`)에 패턴 페이지를 만드는 모든 에이전트가 읽는 문서. 설계 근거는 [레이아웃 라이브러리 설계](specs/2026-11-27-layout-library-design.md). 다 쓴 예시는 `layouts/home/intro/01-offset-steps.*` (8장).

규칙은 대부분 `tools/check.py`가 검사한다. 검사가 통과해도 브라우저에서 1440px·375px로 직접 봐야 끝난다 (7장).

---

## 1. 무엇을 만드나

패턴 하나 = 파일 3개, 종류마다 폴더 하나.

```
layouts/<유형>/<종류>/NN-slug.html      영문
layouts/<유형>/<종류>/NN-slug.ko.html   국문
layouts/<유형>/<종류>/NN-slug.css       이 패턴 전용 CSS
```

- `NN`: 두 자리 번호 `01`부터 빈 번호 없이. `slug`: 영문 소문자·숫자와 `-`만 (`01-full-bleed-title`).
- 폴더 안에는 이 세 종류 파일만 둔다 (다른 파일이 있으면 검사 오류).
- **자기 패턴 파일만 만든다.** 공통 파일(`shared/`, `layouts/colors_and_type.css`, `layouts/components.css`, `index.html`·`blocks.html`·`home.html`·`about.html`, `tools/`)은 건드리지 않는다. 공통에 없는 토큰·클래스가 필요하면 만들지 말고 보고서에 적어 컨트롤러에게 넘긴다 (컨트롤러가 사용자에게 묻는다).

| 유형 (목록 페이지) | 국문 / 영문 | 종류 폴더 (국문 / 영문) |
|---|---|---|
| `blocks` (`blocks.html`) | 프로젝트 상세 블록 / Project blocks | `cover` 커버 / Cover · `overview` 개요·메타 / Overview & meta · `narrative` 본문 / Narrative · `gallery` 이미지 갤러리 / Gallery · `results` 성과 숫자 / Results · `quote` 인용 / Quote · `credits` 크레딧·팀 / Credits · `next` 다음 프로젝트 / Next project |
| `home` (`home.html`) | 홈페이지 섹션 / Homepage sections | `hero` 히어로 / Hero · `intro` 인트로 / Intro · `services` 서비스·역량 / Services · `work` 작업 목록 / Work list · `stats` 숫자·성과 / Numbers · `clients` 클라이언트 로고 / Clients · `testimonials` 후기 / Testimonials · `cta` CTA·문의 / Contact CTA · `footer` 푸터 / Footer |
| `about` (`about.html`) | 회사 소개 / About | `team` 팀 / Team · `process` 일하는 방식 / Process · `history` 연혁 / History · `awards` 수상·언론 / Awards & press · `careers` 채용 / Careers · `office` 오피스 / Offices |
| `book` (`book.html`) | 책 / Books | `shelf` 책장 / Bookshelf (참고 사이트 하나 — time&space Book Corner — 에서 8개, 마우스를 대면 움직이는 CSS 포함) |

이 표의 원본은 `tools/check.py` 맨 위 `CATEGORIES` / `CATEGORY_NAMES`. 이름은 글자 하나까지 그대로 쓴다.

---

## 2. 페이지 틀

아래는 `blocks/cover/01-full-bleed-title`의 국문 파일. `…`만 채우고 나머지 마크업은 그대로 쓴다.

```html
<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>커버 01 풀블리드 제목 — 프로젝트 상세 블록</title>
  <link rel="alternate" hreflang="en" href="01-full-bleed-title.html">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500;600;700&family=Instrument+Serif&display=swap">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
  <link rel="stylesheet" href="../../../shared/base.css?v=6">
  <link rel="stylesheet" href="../../colors_and_type.css?v=5">
  <link rel="stylesheet" href="../../components.css?v=7">
  <link rel="stylesheet" href="01-full-bleed-title.css?v=1">
</head>
<body>
  <p class="lang-switch lang-switch--float"><b aria-current="true">KOR</b> | <a href="01-full-bleed-title.html" hreflang="en" lang="en">ENG</a></p>
  <main>
    <h1 class="page-title">커버 01 풀블리드 제목</h1>
    <section class="demo pat" aria-label="재현">
      <div class="sec cover cover--01">
        <p class="sec__statement">Northmere Library <br>새 도서관의 얼굴</p>
        <div class="ph r-21x9 sec__media" role="img" aria-label="대표 이미지 자리">COVER IMAGE · 21:9</div>
        <p class="cover__meta">브랜드 아이덴티티 · 공간 사인 · 2026</p>
      </div>
    </section>
    <section class="notes" aria-label="노트">
      <div class="notes__inner">
        <p class="notes__lead">언제 쓰는지 한두 문장.</p>
        <h2 class="notes__h">도식</h2>
        <svg class="diagram" viewBox="0 0 320 200" role="img" aria-label="도식이 보여 주는 배치를 문장으로 (칸 번호 포함).">
          <rect class="dg-text" x="16" y="16" width="200" height="12"/>
          <rect class="dg-text" x="16" y="32" width="150" height="12"/>
          <rect class="dg-media" x="16" y="56" width="288" height="124"/>
          <rect class="dg-label" x="16" y="186" width="96" height="4"/>
        </svg>
        <h2 class="notes__h">실제 사이트 측정값</h2>
        <div class="measure-wrap">
          <table class="measure">
            <thead>
              <tr><th scope="col">사이트</th><th scope="col">글자 크기</th><th scope="col">시작·폭</th><th scope="col">다음 연결</th><th scope="col">측정 방법</th></tr>
            </thead>
            <tbody>
              <tr><th scope="row">사이트 이름</th><td>…</td><td>…</td><td>…</td><td>브라우저</td></tr>
            </tbody>
          </table>
        </div>
        <h2 class="notes__h">참고 사이트</h2>
        <ul class="refs">
          <li><a class="ref__link" href="https://…" target="_blank" rel="noopener noreferrer">사이트 이름</a> — 그 페이지에서 무엇을 보면 되는지 한 줄.</li>
        </ul>
        <h2 class="notes__h">쓸 때 주의</h2>
        <ul class="watch">
          <li>…</li>
          <li>…</li>
        </ul>
        <nav class="pager" aria-label="패턴 이동">
          <a class="pager__prev" href="15-….ko.html">← 15 …</a>
          <a class="pager__list" href="../../../blocks.html#cover">목록</a>
          <a class="pager__next" href="02-….ko.html">02 … →</a>
        </nav>
      </div>
    </section>
    <a class="edge-back" href="../../../blocks.html#cover" aria-label="목록으로: 프로젝트 상세 블록 · 커버"><span aria-hidden="true">↖</span></a>
    <nav class="edge-nav" aria-label="패턴 앞뒤 이동">
      <a class="edge-nav__prev" href="15-….ko.html" aria-label="이전 패턴: 15 …"><span aria-hidden="true">←</span></a>
      <a class="edge-nav__next" href="02-….ko.html" aria-label="다음 패턴: 02 …"><span aria-hidden="true">→</span></a>
    </nav>
  </main>
</body>
</html>
```

영문 파일(`01-full-bleed-title.html`)은 **마크업 골격이 국문과 똑같고** (요소·클래스 순서, `<br>` 개수와 위치까지) 글자만 다르다. 다른 곳:

| 자리 | 국문 | 영문 |
|---|---|---|
| `<html lang>` | `ko` | `en` |
| `<title>` | `커버 01 풀블리드 제목 — 프로젝트 상세 블록` | `Cover 01 Full-bleed title — Project blocks` |
| `rel="alternate"` | `hreflang="en" href="01-full-bleed-title.html"` | `hreflang="ko" href="01-full-bleed-title.ko.html"` |
| Pretendard `<link>` | 있음 | **없음** (구글 폰트 한 줄만) |
| 뒤로 가기 (`.edge-back` aria-label) | `목록으로: 프로젝트 상세 블록 · 커버` | `Back to list: Project blocks · Cover` |
| h1 (`page-title`, 뒤로 가기에 마우스를 대면 그 옆에 나타남) | `커버 01 풀블리드 제목` | `Cover 01 Full-bleed title` |
| 언어 전환 | `<b aria-current="true">KOR</b> \| <a href="….html" hreflang="en" lang="en">ENG</a>` | `<a href="….ko.html" hreflang="ko" lang="ko">KOR</a> \| <b aria-current="true">ENG</b>` |
| `aria-label` | `재현` · `노트` · `패턴 이동` | `Demo` · `Notes` · `Pattern navigation` |
| 노트 소제목 | `도식` · `실제 사이트 측정값` · `참고 사이트` · `쓸 때 주의` | `Diagram` · `Measured on the real sites` · `References` · `Watch out` |
| 측정표 | 첫 열 `사이트`, 끝 열 `측정 방법` | 첫 열 `Site`, 끝 열 `Method` |
| 측정 방법 값 | `브라우저` / `원본 CSS` / `추정` | `Browser` / `Source CSS` / `Estimate` |
| 페이저 | `← 15 이름` · `목록` · `02 이름 →`, 링크는 `.ko.html` | `← 15 Name` · `List` · `02 Name →`, 링크는 `.html` |
| 자리표시 `aria-label` | `대표 이미지 자리` | `Cover image placeholder` |

h1 형식은 `<종류 이름> NN <패턴 이름>` 그대로. 목록 페이지(`tools/catalog.py`)가 이 h1에서 `NN 패턴 이름`을, `.ref__link` 글자에서 참고 사이트 이름을 읽는다.

**버전:** 위 `?v=` 값은 지금 공통 파일 버전이다. 같은 파일은 모든 페이지가 같은 `?v=`로 링크해야 한다 (검사 도구가 대조). 공통 파일이 바뀌어 버전이 올라가면 컨트롤러가 전체를 올린다. 자기 패턴 CSS는 처음 `?v=1`, 이미 공개된 뒤 고칠 때만 올린다.

---

## 3. 재현 영역 `.demo.pat`

- `<section class="demo pat">` 하나. `pat` 클래스가 있어야 패턴 CSS의 `.pat { }` 크기 변수가 안에 먹는다.
- 그 안에 패턴 루트 **하나**: `<div class="sec <종류> <종류>--NN">` (예: `sec cover cover--01`). 다른 패턴 번호 클래스(`cover--02` 등)를 남기지 않는다.
- 실제 크기 그대로(1440px 화면 기준) 재현한다. 줄이지 않는다.
- 데모 안 문구는 `<p>`·`<span>`·`<li>`. **헤딩(h1~h6) 금지** (페이지 h1은 `<main>` 맨 앞 `page-title` 하나뿐, 노트는 h2).
- 데모 안 링크·버튼은 전부 `href="#"`. 폼이 필요하면 `action` 없이.
- 이미지·영상은 `.ph` 자리표시만: `<div class="ph r-16x9 sec__media" role="img" aria-label="…">LABEL · 16:9</div>`. 비율 클래스 `r-21x9` `r-16x9` `r-3x2` `r-4x3` `r-1x1` `r-3x4` `r-9x16`, 부모를 꽉 채울 때 `ph--fill`. `<img>` `<video>` `<iframe>` `<style>` `<script>`, `style=""` 속성은 금지.
- 앞뒤 문맥을 조금 둔다. 앞: 홈페이지 섹션처럼 히어로 아래 오는 섹션이면 **기본 데모 히어로**를 루트 앞에 둔다 (섹션이 실제처럼 화면 아래쪽에서 시작해 보인다). 커버·히어로·헤더처럼 패턴 자체가 첫 화면이면 두지 않는다. 뒤: 실제 사이트에서 바로 이어지는 콘텐츠 첫 부분을 루트 `.sec` 안 마지막 줄로 짧게 (예: 커버 → 개요 첫 줄).

```html
<div class="demo-hero">
  <div class="ph ph--fill demo-hero__media" role="img" aria-label="히어로 영상 자리">HERO VIDEO</div>
  <p class="demo-hero__title">온도를 올리세요.</p>
</div>
```
영문: `aria-label="Hero video placeholder"`, `Raise the temperature.`

### 공통 클래스 (`layouts/components.css`)

있으면 이것부터 쓴다. 패턴 CSS에서 `.<종류>--NN .sec__…`로 크기·칸을 덮어써도 된다.

| 클래스 | 모양 |
|---|---|
| `.sec` | 12칸 그리드, `column-gap: --grid-gap`, 위아래 `--space-120` · 좌우 `--gutter` 여백. 768px 이하 1칸 |
| `.sec__label` | 작은 라벨 (`--fs-label`, 600) |
| `.sec__statement` | 큰 문장의 기본 (색 · 400 · `--ls-display`). **글자 크기·행간은 패턴에서** 정한다 |
| `.sec__sub` | 흐린 설명 문단 (`--fs-22`, `--fg-muted`) |
| `.sec__muted` | 문장 안 흐린 부분 |
| `.sec__u` | 밑줄 강조 (2px, `--ul-offset`) |
| `.sec__links` | `/`로 나눈 작은 링크 줄 (`<ul><li><a>`) |
| `.sec__btn`, `.sec__btn--solid` | 알약 버튼 (선 / 채움) |
| `.sec__chips` > `li` > `.sec__chip` | 필터 칩 줄, 현재 칩은 `aria-current="true"` |
| `.sec__media` | 미디어 자리 이름표 (공통 모양 없음, `.ph`와 같이) |
| `.demo-hero`, `__media`, `__title` | 기본 데모 히어로 |

이 패턴에만 있는 요소는 `.<종류>__이름` (예: `.cover__meta`, `.intro__stats`)으로 짓고 패턴 CSS에서만 꾸민다.

---

## 4. 노트 `.notes`

순서 고정: lead → 도식 → 실제 사이트 측정값 → 참고 사이트 → 쓸 때 주의 → 페이저.

- **lead** `<p class="notes__lead">`: 언제 쓰는지 한두 문장.
- **도식** `<svg class="diagram" viewBox="0 0 320 200" role="img" aria-label="…">`: 1440px 배치를 사각형으로. 도형은 `rect` (필요하면 `circle`·`ellipse`·`polygon`, 묶음 `g`), 도형마다 클래스 하나 `dg-text`(큰 글자) · `dg-label`(작은 글자·라벨) · `dg-sub`(흐린 글자·카드·선) · `dg-media`(이미지 자리). `fill`·`stroke`·`style` 속성과 `<text>`는 쓰지 않는다 (색은 CSS 토큰). `aria-label`에 칸 번호로 배치를 문장으로 적는다. 가로 320 = 12칸이면 1칸 약 24.
- **측정표** `<div class="measure-wrap"><table class="measure">`: 첫 열 `사이트`(행 머리는 `<th scope="row">`), 가운데 열은 종류에 맞게 (글자 크기 · 행간 · 시작·폭 · 높이 · 다음 연결 …), **끝 열 `측정 방법`**: `브라우저`(직접 렌더링해서 잼) / `원본 CSS`(HTML·CSS 값) / `추정`. 한 줄에 둘 이상이면 `브라우저 · 원본 CSS`. 모르는 칸은 `—`.
- **참고 사이트** `<ul class="refs">`: 1~3개. `<a class="ref__link" href="https://…" target="_blank" rel="noopener noreferrer">이름</a> — 무엇을 보면 되는지 한 줄.` 실제 도메인 링크는 이것만 허용된다.
- **쓸 때 주의** `<ul class="watch">`: 2~3개.
- **페이저** `<nav class="pager">`: `pager__prev` · `pager__list` · `pager__next`. 같은 종류·같은 언어 안에서 번호 순, 끝↔처음 순환 (01의 이전 = 마지막, 마지막의 다음 = 01). 링크 글자는 상대 페이지 h1의 `NN 이름` 그대로, 앞에 `← ` 또는 뒤에 ` →`. 목록 링크는 `../../../<유형>.html#<종류>`, 글자 `목록` / `List`.
- **뒤로 가기** `<a class="edge-back">` (`edge-nav` 바로 앞): 왼쪽 위 모서리에 고정, 마우스가 근처에 오면 은은하게 나타나는 `↖`. href 는 목록 `../../../<유형>.html#<종류>`, aria-label 은 `목록으로: <유형> · <종류>` / `Back to list: <Category> · <Kind>`.
- **상단 바 없음** (2026-12-01): 재현 화면 위에 라이브러리 안내 줄을 두지 않는다. 언어 전환은 `<body>` 맨 앞 `<p class="lang-switch lang-switch--float">` — 오른쪽 위에 늘 떠 있는 어두운 알약. 패턴 이름은 `<title>` 과 `<main>` 맨 앞 `<h1 class="page-title">` — 평소엔 안 보이고, 왼쪽 위 뒤로 가기에 마우스를 대면 ↖ 와 함께 그 옆에 작은 검은 글자로 나타난다(2026-12-01 사용자 요청).
- **좌우 이동 화살표** `<nav class="edge-nav">` (`</main>` 바로 앞): `edge-nav__prev` · `edge-nav__next` 의 href 는 페이저 이전 · 다음과 같다. aria-label 은 `이전 패턴: NN 이름` · `다음 패턴: NN 이름` / `Previous pattern: …` · `Next pattern: …`, 안은 `<span aria-hidden="true">←</span>` · `→`. 화면 양옆 가운데에 고정되고, 마우스가 근처에 오면 은은하게 나타난다(모양은 `shared/base.css` — 상세 페이지 템플릿 5종도 같은 화살표를 쓴다). 마우스가 없는 터치 기기에서만 숨는다 (창 폭과는 상관없음).

---

## 5. CSS 규칙 (`NN-slug.css`)

```css
/* ==========================================================================
   프로젝트 상세 블록 · 커버 01 풀블리드 제목 — 참고: 사이트 이름
   1440px 기준 배치 한두 줄 (칸 · 크기 · 다음 연결)
   ========================================================================== */
.pat {
  --cover-h: 88vh;            /* 이 패턴만 쓰는 크기 */
  --cover-meta-w: 320px;
}

.cover--01 { padding-top: 0; }
.cover--01 .sec__statement {
  font-size: var(--fs-display-1);
  line-height: var(--lh-none);
}
.cover--01 .sec__media { height: var(--cover-h); }
.cover--01 .cover__meta { max-width: var(--cover-meta-w); color: var(--fg-muted); }

@media (min-width: 769px) {
  .cover--01 .sec__statement { grid-column: 1 / 9; }
  .cover--01 .cover__meta { grid-column: 9 / -1; align-self: end; }
}

@media (max-width: 1200px) {
  .cover--01 .sec__statement br { display: none; }
}
```

- **토큰만.** 색·폰트·글자 크기·굵기·행간·자간·간격은 `layouts/colors_and_type.css` 토큰으로 쓴다:
  - 글자 크기 `--fs-72/48/32/24/22/18/14`, 화면 비례 `--fs-display-0`(1440px에서 288px · 800px 134px · 375px 48px — 화면을 채우는 거대 이름·숫자 전용, 실제 사이트가 200px 넘게 쓸 때만)·`--fs-display-1`(약 122px)·`--fs-display-2`(약 92px), 역할 `--fs-intro-l`(72, 모바일 48)·`--fs-intro-m`(48, 모바일 32)·`--fs-body`·`--fs-label`. 스케일에 없는 크기(13px 등) 금지.
  - 폰트 `--font-sans`·`--font-serif`, 굵기 `--fw-light/regular/medium/semibold/bold`, 행간 `--lh-none/tight/snug/body/body-l`, 자간 `--ls-display/heading/label`.
  - 색 `--bg` `--fg` `--fg-muted` `--line` `--surface` `--ph-bg` `--ph-fg` `--bg-inverse` `--fg-inverse` `--fg-inverse-muted` (흑백만, `transparent`·`currentColor`도 됨). 색 값 직접 쓰기·색 이름·`opacity`로 회색 만들기 금지. **제목·큰 문장은 검정 또는 흰색만**, 액센트 색 없음.
  - 간격 `--space-4/8/12/16/24/32/48/72/96/120`, `--gutter`, `--grid-gap`. 크기 `--demo-hero-h` `--illust-w` `--radius-pill` `--radius-media` `--radius-card` …
  - 예외: 1px·2px 선, `0`, `%`, `vw`/`vh`/`svh`, `fr`, 비율 숫자(`aspect-ratio: 16 / 9`).
- **`.pat { }` 크기 변수 블록**: 토큰에 없는, 이 패턴만 쓰는 높이·폭·오프셋·모서리·비율 값은 파일 **맨 위 `.pat { }` 한 블록**에 `--이름: 값;`으로만 둔다 (2026-11-27 사용자 승인). 값은 크기만 (px · % · vw/vh · em · fr · deg · 숫자 · `var()` · `calc()`/`clamp()`/`min()`/`max()`). 이름이 `--fs` `--lh` `--ls` `--font` `--fw` `--color` `--bg` `--fg`로 시작하면 안 되고, 공통 토큰 이름(`--gutter` 등)을 다시 정의해도 안 된다. 이 블록 밖에는 사용자 정의 변수를 두지 않는다. 모바일 값이 따로 필요하면 같은 블록에 `--cover-h-m` 처럼 하나 더 두고 미디어 쿼리에서 그 변수를 쓴다.
- **선택자는 모두 `.<종류>--NN`으로 시작** (`.pat` 블록만 예외). 언어 전환·노트·`body`는 꾸미지 않는다. `@font-face`·`@import` 금지.
- **칸 배치**(`grid-column`/`grid-row`)는 `@media (min-width: 769px) { }` 안에만. 그래야 768px 이하에서 공통 `.sec > * { grid-column: 1 / -1 }`이 먹어 한 칸이 된다.
- `.sec` 는 `repeat(12, minmax(0, 1fr))` 이고, **칸을 지정하지 않은 자식은 공통 규칙으로 12칸 전체 폭**이 된다 (`.sec > * { grid-column: 1 / -1 }`). 전체 폭이 아닌 자식만 데스크톱에서 칸을 지정한다. 고정 px 폭(카드 더미, 레일 등)은 `min(값, 100%)`로 감싸 800px 태블릿 폭에서도 넘치지 않게 한다. `aspect-ratio` 를 준 상자에 글이 들어가면 모바일에서는 `aspect-ratio: auto` 로 푼다(글이 길면 높이가 폭으로 번져 화면을 넘는다).
- `.ph` 는 base.css 에서 `width: 100%` 다. 음수 여백(`margin-inline: calc(var(--gutter) * -1)`)이나 `position: absolute; left/right` 로 화면 끝까지 늘릴 때는 같은 규칙에 `width: auto` 를 꼭 넣는다 (안 넣으면 왼쪽으로만 밀리고 오른쪽에 거터만큼 빈 띠가 남는다).
- `:nth-of-type()` 은 클래스가 아니라 **태그** 순서를 센다. 형제 중 같은 태그(div·p)가 앞에 있으면 엉뚱한 요소를 가리키거나 아무것도 안 가리킨다. `.a + .b` 같은 인접 선택자나 클래스로 고른다.
- **모바일(≤768px)**: 한 칸, 라벨은 문장 위, 들여쓰기·시작 칸 없앰. 큰 글자는 한 단계 내린다 (`--fs-intro-*`·`--fs-display-*`는 자동). **375px에서 가로 넘침 없음** (긴 영어 단어가 디스플레이 크기에서 넘치기 쉽다).
- **`<br>`**: 의도한 줄바꿈은 국·영문 같은 자리에 같은 개수로 넣고, `단어 <br>단어`처럼 `<br>` 앞에 공백을 둔다. 그 폭에 한 줄이 다 안 들어가면 패턴 CSS에서 끈다: 영문만 `.<종류>--NN .sec__statement:lang(en) br { display: none; }`, 좁은 화면 `@media (max-width: 1200px) { … br { display: none; } }`.

---

## 6. 문구

- 가상 회사 **온도 스튜디오 / Ondo Studio** — 브랜드·인터페이스 스튜디오, 서울 성수동 + 부산 영도.
- 프로젝트 이름: Northmere Library, Tamo Bank, Fieldnote, Meridian Rail, 오늘장 앱 리뉴얼 (영문 Onuljang App Renewal) + 새로 지은 이름. 사람 이름·숫자·연도·수상은 전부 지어낸다.
- 국문은 `합니다`체(데모 문구) / 서술체(노트: `~한다`), 영문은 평이하게.
- 참고 사이트 문구를 그대로 옮기지 않는다 (구조만 참고하고 새로 쓴다). 실제 이미지·로고를 쓰지 않는다 (자리표시만).
- 데모 안 링크·버튼 글자는 짧게 (`전체 작업 보기` / `View all work`).

---

## 7. 검사와 완료 기준

```bash
python3 tools/check.py cover 06-10   # 제작 중: 내 패턴(06~10)만. 아직 없는 이웃 패턴 링크는 봐준다
python3 tools/check.py cover         # 종류 전체 (15개 다 모인 뒤): 순환 페이저 · 번호 연속까지
python3 tools/catalog.py             # 컨트롤러: 목록 페이지 갱신 (두 번 돌려도 같음)
python3 tools/check.py               # 컨트롤러: 전체 (목록이 최신인지도 검사)
```

**완료 체크리스트 (패턴마다)**

- [ ] 파일 3개, 이름 `NN-slug`, 국·영 골격 같음 (`<br>` 포함)
- [ ] 스타일시트 4개 순서·`?v=`, `rel=alternate`, 언어 전환, 뒤로 가기·h1·title 형식
- [ ] `.demo.pat` 안 루트 `sec <종류> <종류>--NN` 하나, 헤딩 없음, 링크 `#`, 이미지는 `.ph`
- [ ] 노트 순서, 도식 `dg-*`만, 측정표 끝 열 측정 방법, 참고 사이트 1~3개 새 탭, 주의 2~3개, 페이저 순환
- [ ] CSS: 토큰만, `.pat` 블록만 크기 변수, 선택자 `.<종류>--NN`, 칸 배치는 `min-width: 769px` 안
- [ ] 검사 통과, 브라우저 1440px·375px에서 실제 사이트와 같은 배치로 보이고 넘침 없음 (375px 확인: 콘솔에서 `[...document.querySelectorAll('.demo *')].filter(e => e.getBoundingClientRect().right > innerWidth + 1)`가 빈 배열)

---

## 8. 다 쓴 예시

`layouts/home/intro/01-offset-steps.html` · `.ko.html` · `.css` — 기본 데모 히어로 + 12칸 계단 배치 + 숫자 카드, 영문·좁은 화면 `<br>` 끄기, 모바일 한 칸.

인트로 01~12는 이 규칙보다 먼저 만들어서 두 가지가 다르다. 새 패턴은 따라 하지 않는다.
- 측정표에 `측정 방법` 열이 없다 (검사 도구가 01~12만 봐준다).
- `.pat` 블록이 없고, 그 패턴 전용 크기 몇 개(`--stat-h` `--dot-size` `--cell-h` …)가 공통 토큰에 들어 있다. 새 패턴 전용 크기는 공통 토큰이 아니라 자기 `.pat` 블록에 둔다.
