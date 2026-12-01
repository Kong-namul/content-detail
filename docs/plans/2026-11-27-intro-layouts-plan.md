# 인트로 레이아웃 탭 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 첫 화면을 `상세 페이지 | 인트로 레이아웃` 탭으로 나누고, 인트로 문구 섹션 배치 12가지를 국문·영문 24페이지로 재현한다.

**Architecture:** 정적 HTML/CSS, 빌드 없음. 새 스타일 폴더 `f-intro/`에 스타일 공통 파일 2개(토큰, 컴포넌트)를 두고 페이지는 그 토큰만 쓴다. 목록 두 개(`index.html`, `layouts.html`)는 `shared/base.css`의 `.catalog` + 새 `.tabs`를 쓴다. 규칙은 `tools/check.py`가 검사한다.

**Tech Stack:** HTML, CSS (커스텀 프로퍼티, grid, clamp), Python 3 표준 라이브러리(검사 도구). 폰트: Google Fonts(Inter Tight, Instrument Serif), jsDelivr Pretendard v1.3.9.

**설계:** [docs/specs/2026-11-27-intro-layouts-design.md](../specs/2026-11-27-intro-layouts-design.md) — 문구(4-1), 배치(4-2), 모바일(4-3), 페이지 틀(5), 토큰(6), 검사(7)는 여기 값을 그대로 쓴다.
**리서치:** [docs/research/intro-statement-layouts.md](../research/intro-statement-layouts.md) — 노트의 측정값 표(1장)와 도식(2장)의 출처.

## Global Constraints

- 폰트 크기는 `var(--fs-*)`만. 스케일 72/48/32/24/22/18/14 + 이 스타일 전용 `--fs-display-1: clamp(var(--fs-48), 8.5vw, 128px)`, `--fs-display-2: clamp(var(--fs-32), 6.4vw, 96px)`. 그 밖의 크기 값 금지.
- `components.css`에 색 리터럴·이름 색 금지. 간격·폭·높이·행간·자간은 토큰(`--space-*`, `--measure-*`, `--lh-*`, `--ls-*` …)으로. 예외: 1·2px 선, 0, %, vw/vh, fr. `@media` 조건 안의 px는 허용.
- 필요한 토큰이 `f-intro/colors_and_type.css`에 없으면: **레이아웃 크기 토큰**(높이·폭·오프셋·모서리, 예: `--inline-media-h: 0.8em`, `--cell-h: 240px`, `--ul-offset: 0.12em`)은 그 파일의 `/* 레이아웃 크기 */` 묶음에 추가하고 보고서에 이름을 적는다. **색·폰트·글자 크기·행간·자간 토큰은 추가 금지** — 필요하면 멈추고 NEEDS_CONTEXT로 보고. 설계 6장에 있는 토큰은 만들어도 된다.
- `components.css`의 `height`·`width` 등에 `em` 값을 바로 쓰면 검사에 걸린다. 위처럼 토큰으로 뺀다.
- 헤딩·큰 문장 색은 `--fg`(검정) 또는 `--fg-inverse`(흰색)만. 보라 등 액센트 색 금지. 흐린 색은 `--fg-muted` / `--fg-inverse-muted`.
- HTML `style` 속성에 font/color/background 금지. 자리표시는 `<div class="ph r-16x9" role="img" aria-label="…">LABEL · 16:9</div>` 형식 (비율 클래스 `r-*` 또는 `ph--fill` 필수).
- 데모 안 링크·버튼은 `href="#"`. 실제 사이트 링크는 노트의 참고 사이트 목록에서만 `<a class="ref__link" href="https://…" target="_blank" rel="noopener noreferrer">`.
- 국문(`.ko.html`)과 영문(`.html`) 파일은 body 마크업 골격(태그·클래스 순서)이 같아야 한다. `<br>` 개수까지 같다. `.lang-switch` 안쪽만 다르다.
- 국문 페이지는 `<html lang="ko">` + Pretendard 로드. 영문 페이지는 `<html lang="en">`.
- 로컬 CSS/JS 링크에는 `?v=`. 공통 파일을 고치면 버전을 올린다 (`shared/base.css`는 이번에 `?v=3`).
- 데모 안 문구는 헤딩 태그를 쓰지 않는다(`<p>`, `<span>`). 페이지 헤딩은 상단 바 `<h1>`과 노트의 `<h2>`뿐.
- 커밋하지 않는다. 작업 트리에만 남긴다.
- 셸에서 파일을 스크립트로 잘라 붙이지 않는다. 기존 파일 수정은 Edit 도구로.

## File Map

| 파일 | 할 일 | Task |
|---|---|---|
| `tools/check.py` | f-intro 등록, 디스플레이 토큰, 외부 참고 링크, 목록 두 개, 짝 대조 일반화 | 1 |
| `shared/base.css` | `.tabs` 추가 | 1 |
| A~E 10페이지, `index.html` | `base.css?v=2` → `?v=3` | 1 |
| `index.html` | 탭 추가 | 1 |
| `layouts.html` | 새 목록 | 1 |
| `f-intro/colors_and_type.css` | 토큰 | 1 |
| `f-intro/components.css` | 공통 틀 → 패턴별 섹션 추가 | 1 → 2·3·4 |
| `f-intro/NN-*.html`, `NN-*.ko.html` (24) | 골격 → 데모·노트 채움 | 1 → 2·3·4 |
| `README.md` | 탭·폴더·문서 링크 | 5 |

---

### Task 1: 기반 — 검사 도구, 토큰, 공통 틀, 탭, 목록, 24페이지 골격

**Files:**
- Modify: `tools/check.py`, `shared/base.css`, `index.html`, A~E 10페이지(버전만)
- Create: `layouts.html`, `f-intro/colors_and_type.css`, `f-intro/components.css`, `f-intro/` 24페이지 골격

**Interfaces:**
- Produces: 클래스 `.bar .bar__back .bar__title .demo .demo-hero .demo-hero__media .demo-hero__title .intro .notes .notes__inner .notes__lead .notes__h .diagram .dg-label .dg-text .dg-sub .dg-media .measure .refs .ref__link .watch .pager .pager__prev .pager__list .pager__next`, 12칸 그리드 `.intro`(Task 2~4가 `.intro--NN`로 확장). 토큰은 설계 6장 전부.

- [ ] **Step 1: 검사 도구부터 고친다 (실패하는 상태 만들기)**

`tools/check.py`에 아래를 넣는다.

```python
DISPLAY = {
    "--fs-display-1": "clamp(var(--fs-48), 8.5vw, 128px)",
    "--fs-display-2": "clamp(var(--fs-32), 6.4vw, 96px)",
}
DISPLAY_STYLES = {"f-intro"}

PATTERNS = ["01-offset-steps", "02-diagonal-split", "03-narrow-column", "04-media-caption",
            "05-two-tone", "06-manifesto", "07-inline-media", "08-run-in-label",
            "09-full-width-grid", "10-centered-button", "11-lead-word", "12-header-line"]


def intro_pages():
    out = []
    for i, slug in enumerate(PATTERNS):
        nxt = PATTERNS[(i + 1) % len(PATTERNS)]
        out.append({"page": f"{slug}.html", "lang": "en", "switch": f"{slug}.ko.html",
                    "links": ["../layouts.html", f"{nxt}.html"], "external_refs": True})
        out.append({"page": f"{slug}.ko.html", "lang": "ko", "switch": f"{slug}.html",
                    "links": ["../layouts.html", f"{nxt}.ko.html"], "external_refs": True})
    return out


STYLES["f-intro"] = intro_pages()

# 목록 파일 → 그 목록이 링크해야 하는 스타일
CATALOGS = {
    "index.html": ["a-gallery", "b-chapter", "c-dossier", "d-longread", "e-kr-case"],
    "layouts.html": ["f-intro"],
}
```

바꿀 함수:

1. `check_token_file(path)` → `check_token_file(path, style)`. 역할 토큰 루프에서:
   ```python
   if name in DISPLAY:
       if style not in DISPLAY_STYLES:
           err(path, f"{name} is only allowed in {sorted(DISPLAY_STYLES)}")
       elif re.sub(r"\s+", " ", val) != DISPLAY[name]:
           err(path, f"{name} must be '{DISPLAY[name]}', got '{val}'")
       continue
   if not re.fullmatch(r"var\(--fs-(\d+|display-[12])\)", val):
       err(path, f"role token {name} must point at var(--fs-NN) or var(--fs-display-N), got '{val}'")
   ```
2. `check_links(path, tags)` → `check_links(path, tags, allow_refs=False)`. 외부 `<a>` 분기에서 `allow_refs`이고 `class`에 `ref__link`가 있고 `rel`에 `noopener`가 있으면 통과. 아니면 기존 오류.
3. `check_page`에서 `check_links(path, tags, cfg.get("external_refs", False))`.
4. `check_parity(style, pages)`를 짝 단위로: 이미 본 파일은 건너뛰고, `cfg["switch"]`인 짝을 찾아 두 파일 골격을 비교한다 (비교·메시지는 기존 코드 그대로).
5. `main()`의 index 검사를 `CATALOGS` 루프로: 각 목록 파일이 존재하는지, 그 스타일의 모든 페이지(`{style}/{page}`)와 **다른 목록 파일**을 링크하는지, `class`에 `tabs__item`이 있는 `<a>` 중 `href`가 자기 파일명인 것에 `aria-current="page"`가 있는지.
6. `check_token_file` 호출부에 `style` 인자 전달.

Run: `python3 tools/check.py`
Expected: FAIL — `missing f-intro/...`, `missing layouts.html` 등. (A~E 관련 오류는 없어야 한다.)

- [ ] **Step 2: `shared/base.css`에 탭**

`.catalog` 블록 바로 앞(목록 섹션 안)에 추가:
```css
.tabs {
  display: flex;
  gap: 32px;
  margin-bottom: 48px;
  border-bottom: 1px solid var(--line);
}

.tabs__item {
  padding: 12px 0;
  font-size: var(--fs-18);
  color: var(--fg-muted);
  border-bottom: 2px solid transparent;
  margin-bottom: -1px;
}

.tabs__item[aria-current="page"] {
  color: var(--fg);
  border-bottom-color: var(--fg);
}

.tabs__item:hover { color: var(--fg); }
```
그다음 `base.css?v=2`를 쓰는 모든 HTML(A~E 10페이지, `index.html`)을 `?v=3`으로.

- [ ] **Step 3: `index.html` 탭, `layouts.html` 목록**

`index.html`의 `<main class="catalog">` 첫 자식으로:
```html
<nav class="tabs" aria-label="목록">
  <a class="tabs__item" href="index.html" aria-current="page">상세 페이지</a>
  <a class="tabs__item" href="layouts.html">인트로 레이아웃</a>
</nav>
```
`catalog__note`의 문장은 그대로 두되 "확인용 링크 모음."은 유지.

`layouts.html`: `index.html`과 같은 `<head>`(타이틀 `인트로 레이아웃 12종`), 같은 탭(이번엔 `layouts.html`에 `aria-current="page"`), `<h1 class="catalog__title">인트로 레이아웃 12종</h1>`, 그룹 두 개:
- 한국어: `f-intro/NN-*.ko.html` 12개. `catalog__name` = `01 오프셋 계단`, `catalog__type` = 참고 사이트명(설계 4장 표 "참고" 열 그대로).
- English(`lang="en"`): `f-intro/NN-*.html` 12개. `catalog__name` = `01 Offset steps`, `catalog__type` = `after ESTsoft` 식 (`이스트소프트`→`ESTsoft`, `이노션`→`INNOCEAN`, `이모션`→`e·motion`).
- `catalog__note`: `히어로 아래, 콘텐츠 앞에 오는 회사 소개 문구의 배치 12가지. 각 페이지 아래에 참고 사이트 링크와 측정값이 있습니다. 리서치: docs/research/intro-statement-layouts.md`

- [ ] **Step 4: `f-intro/colors_and_type.css`**

설계 6장을 그대로 옮긴다. 파일 머리 주석은 다른 스타일 형식(`F 인트로 레이아웃 — 스타일 공통 토큰 (SSOT)`). 기존 검사 필수 토큰(`--fs-body --fs-label --font-body --lh-body --bg --fg --fg-muted --line --ph-bg --ph-fg`) 포함. 간격 `--space-4 8 12 16 24 32 48 72 96 120`, `--gutter: 40px`, `--grid-gap: 24px`, `--bar-h: 56px`, `--demo-hero-h: 64vh`, `--illust-w: 240px`, `--measure-notes: 960px`, `--radius-pill: 999px`, `--radius-media: 24px`. 모바일(`@media (max-width: 768px)`)에서 `--fs-intro-l: var(--fs-48)`, `--fs-intro-m: var(--fs-32)`, `--gutter: 20px`, `--space-120: 72px`, `--space-96: 64px`.

- [ ] **Step 5: `f-intro/components.css` 공통 틀**

토큰만 써서:
- `body { font-family: var(--font-body); font-size: var(--fs-body); line-height: var(--lh-body); color: var(--fg); background: var(--bg); }`
- `.bar`: 3칸(뒤로 / 가운데 h1 / 언어 전환), 높이 `--bar-h`, 좌우 `--gutter`, 아래 1px `--line`. `.bar__title`은 `--fs-h1`, 500. `.lang-switch`는 A 스타일과 같은 규칙.
- `.demo`: 여백 없음. `.demo-hero`: `position: relative; height: var(--demo-hero-h)`, `.demo-hero__media`가 꽉 채움, `.demo-hero__title`은 왼쪽 아래(`--gutter`, `--space-48`), `--fs-72`, 500, `--lh-tight`, `--ls-display`.
- `.intro`: `display: grid; grid-template-columns: repeat(12, 1fr); column-gap: var(--grid-gap); padding: var(--space-120) var(--gutter);`
- `.notes`(배경 `--surface`, 위 1px 선, 위아래 `--space-96`), `.notes__inner`(`max-width: var(--measure-notes)`, 가운데), `.notes__lead`(`--fs-22`), `.notes__h`(`--fs-h2`, 위 `--space-72`, 아래 `--space-24`).
- `.diagram`: `width: 100%; max-width: var(--measure-notes)`, `background: var(--bg)`, 1px 선. `.dg-label { fill: var(--fg-muted); } .dg-text { fill: var(--fg); } .dg-sub { fill: var(--line); } .dg-media { fill: var(--ph-bg); }`
- `.measure`: 표, 셀 패딩 `--space-12`, 위아래 1px 선, `--fs-14`, 첫 열 500. 375px에서 가로 스크롤 되도록 `.measure-wrap { overflow-x: auto; }`.
- `.refs li`(아래 `--space-12`), `.ref__link`(밑줄, `--fg`), `.watch`(목록 기호 있는 리스트).
- `.pager`: 3칸 flex, 위 `--space-96`, 위 1px 선, 위 패딩 `--space-24`, `--fs-18`.
- 768px 이하: `.bar` 2줄(h1이 아래), `.intro`는 `grid-template-columns: 1fr` — 패턴들이 `grid-column`을 지정해도 모바일에서는 `.intro > * { grid-column: 1 / -1; }`로 덮는다.

- [ ] **Step 6: 24페이지 골격**

임시 스크립트(저장소 밖 스크래치 폴더)로 만들어도 되고 손으로 써도 된다. 국문 골격(01 예시):

```html
<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>01 오프셋 계단 — 인트로 레이아웃</title>
  <link rel="alternate" hreflang="en" href="01-offset-steps.html">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700&family=Instrument+Serif&display=swap">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
  <link rel="stylesheet" href="../shared/base.css?v=3">
  <link rel="stylesheet" href="colors_and_type.css?v=1">
  <link rel="stylesheet" href="components.css?v=1">
</head>
<body>
  <header class="bar">
    <a class="bar__back" href="../layouts.html">← 인트로 레이아웃</a>
    <h1 class="bar__title">01 오프셋 계단</h1>
    <p class="lang-switch"><b aria-current="true">KOR</b> | <a href="01-offset-steps.html" hreflang="en" lang="en">ENG</a></p>
  </header>
  <main>
    <section class="demo" aria-label="재현">
    </section>
    <section class="notes" aria-label="노트">
      <div class="notes__inner">
        <p class="notes__lead"></p>
        <h2 class="notes__h">도식</h2>
        <h2 class="notes__h">실제 사이트 측정값</h2>
        <h2 class="notes__h">참고 사이트</h2>
        <h2 class="notes__h">쓸 때 주의</h2>
        <nav class="pager" aria-label="패턴 이동">
          <a class="pager__prev" href="12-header-line.ko.html">← 12 헤더 줄 인트로</a>
          <a class="pager__list" href="../layouts.html">목록</a>
          <a class="pager__next" href="02-diagonal-split.ko.html">02 대각 2단 →</a>
        </nav>
      </div>
    </section>
  </main>
</body>
</html>
```
영문: `lang="en"`, `hreflang="ko"` → `.ko.html`, 전환 `<a href="01-offset-steps.ko.html" hreflang="ko" lang="ko">KOR</a> | <b aria-current="true">ENG</b>`, Pretendard 줄은 빼도 된다, 텍스트는 `← Intro layouts` / `01 Offset steps` / `Demo` / `Notes` / `Diagram` / `Measured on the real sites` / `References` / `Watch out` / `List` / `Pattern navigation`. 이름은 설계 4장 표.

- [ ] **Step 7: 검사 통과**

Run: `python3 tools/check.py`
Expected: `OK — 52 files checked` 근처 (base 1 + A~E 20 + f-intro 2+24 + 목록 2 = 49+; 숫자는 출력 그대로 보고).

- [ ] **Step 8: 눈으로 확인**

`python3 -m http.server 8797 --bind 127.0.0.1` 같은 로컬 서버(이미 돌고 있으면 그대로)로 `index.html`, `layouts.html`, `f-intro/01-offset-steps.ko.html`을 열어 탭 전환·전환 링크·페이저가 동작하는지 본다. 다른 세션의 8790·8765 포트는 건드리지 않는다.

---

### Task 2: 패턴 01~04 (국·영 8페이지)

**Files:**
- Modify: `f-intro/components.css`(맨 아래에 `/* 01 오프셋 계단 */` … `/* 04 미디어 캡션 */` 섹션 추가, `?v=` 올림 → 모든 f-intro 페이지 링크도 같이), `f-intro/01~04-*.html`, `.ko.html`

**Interfaces:**
- Consumes: Task 1 클래스·토큰.
- Produces: `.intro--01` … `.intro--04`와 그 하위 클래스(BEM, 예: `.intro--01 .intro__label`). 공통으로 쓸 하위 클래스 이름: `.intro__label`, `.intro__statement`, `.intro__sub`, `.intro__media`, `.intro__stats`, `.intro__stat`, `.intro__links`, `.intro__btn`. 이후 Task가 재사용한다.

- [ ] **Step 1: 패턴마다 데모를 채운다**

각 페이지 `.demo` 안에 설계 4장 표의 "앞" → `<div class="intro intro--NN">` → "뒤" 순서. 문구는 설계 4-1 그대로(국문 파일엔 국문, 영문 파일엔 영문), 배치는 4-2, 모바일은 4-3.
- 기본 데모 히어로 마크업:
  ```html
  <div class="demo-hero">
    <div class="ph ph--fill demo-hero__media" role="img" aria-label="히어로 영상 자리">HERO VIDEO</div>
    <p class="demo-hero__title">온도를 올리세요.</p>
  </div>
  ```
  영문: `aria-label="Hero video placeholder"`, `Raise the temperature.`
- 03은 기본 히어로 대신 `.intro--03` 안에 거대 세리프 3줄(`.intro__hero`)과 오른쪽 좁은 칼럼을 함께 둔다.
- 01 숫자 카드: `.intro__stats` 안 `.intro__stat` 4개, 숫자 `--fs-48`, 설명 `--fs-14`.

- [ ] **Step 2: 노트를 채운다**

- `.notes__lead`: 이 배치를 언제 쓰는지 한두 문장 (국/영).
- 도식: `<svg class="diagram" viewBox="0 0 320 200" role="img" aria-label="…">` 안에 `rect`만으로 리서치 문서 2장 해당 도식을 그린다. 클래스 `.dg-label .dg-text .dg-sub .dg-media`. 색 속성(fill=…) 쓰지 않는다.
- 측정값: `<div class="measure-wrap"><table class="measure">` — 열: 사이트 · 글자 크기 · 행간 · 시작·폭 · 라벨 · 다음 연결 (영문: Site · Size · Leading · Start / width · Label · Leads into). 값은 리서치 문서 1장 해당 행.
- 참고 사이트: `<ul class="refs">` 항목마다 `<a class="ref__link" href="https://…" target="_blank" rel="noopener noreferrer">사이트명</a> — 무엇을 보면 되는지 한 줄`. 01 이스트소프트, 02 ustwo, 03 Dogstudio, 04 Fantasy (URL은 리서치 문서 1장 표).
- 쓸 때 주의: `<ul class="watch">` 2~3개 (예: 01 — 칸 시작 위치를 라벨·문장·설명이 서로 다르게 가져가야 계단이 보인다 / 숫자 카드가 4개를 넘으면 소개보다 숫자가 먼저 읽힌다).

- [ ] **Step 3: 검사·확인**

Run: `python3 tools/check.py f-intro` → OK.
1440px·375px로 01~04 국/영을 열어 4-2·4-3대로 보이는지, 가로 넘침이 없는지 확인 (`document.documentElement.scrollWidth <= innerWidth`).

---

### Task 3: 패턴 05~08 (국·영 8페이지)

Task 2와 같은 절차. 대상 05 투톤 문단(Koto), 06 선언문(Wieden+Kennedy), 07 인라인 이미지(이노션), 08 런인 라벨 + 밑줄(Wolff Olins).
- 05: 흐린 문장은 `<span class="intro__muted">`.
- 06: `.intro--06`은 `background: var(--bg-inverse); color: var(--fg-inverse)`. 문단 3개는 `<p class="intro__statement">` 3개.
- 07: 인라인 미디어는 `<span class="ph intro__inline r-16x9" role="img" aria-label="…">▶</span>` — `display: inline-flex; height: 0.8em; vertical-align: middle; border-radius: var(--radius-media)`. 폭은 `aspect-ratio`로. 알약 버튼 `.intro__btn` (`border-radius: var(--radius-pill)`, 1px 선, 패딩 `--space-12 --space-24`).
- 08: 런인 라벨은 문장 `<p>` 안 첫 `<span class="intro__label">`. 밑줄 단어는 `<span class="intro__u">` (`text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 0.12em`).
- `components.css` 버전 올림 → f-intro 24페이지 링크 모두 갱신.

---

### Task 4: 패턴 09~12 (국·영 8페이지)

Task 2와 같은 절차. 대상 09 풀폭 문단 + 괘선 그리드(Mother Design), 10 가운데 + 버튼(Instrument·이모션·Droga5), 11 작은 리드 + 거대 단어(Hello Monday), 12 헤더 줄 인트로(Lusion).
- 09: 문단은 1~12칸 꽉, 그 아래 `.intro__grid`(2×2, 칸 사이 1px `--line` 괘선, 칸 높이 `--space-120`의 2배 이상은 토큰으로), 칸마다 `--fs-display-2` 단어. 그리드 위 라벨 `How we work`.
- 10: 칩 `.intro__chip` 4개, 작업 그리드 `.intro__work` 4열 `.ph r-4x5`가 없으면 `r-3x4` 사용(base.css에 있는 비율만).
- 11: 기본 히어로 없음. 일러스트 자리표시 `r-1x1`(폭 `--illust-w`), 앞문장 `--fs-18`, 단어 `--fs-display-1` 세리프, 바꿔 끼우는 단어 줄 `--fs-14` 회색, 아래 프로젝트 목록 3줄(`--fs-22`, 위아래 1px 선).
- 12: 기본 히어로 없음. `.intro--12`가 헤더 줄 자체(왼쪽 로고 텍스트 `ONDO`, 가운데 3줄 인트로, 오른쪽 `.intro__btn` 2개), 그 아래 `.intro__media` 둥근 미디어 `r-16x9` + `Scroll to explore`.
- 참고 사이트: 09 Mother Design, 10 Instrument·이모션·Droga5 세 개, 11 Hello Monday, 12 Lusion.
- `components.css` 버전 올림.

---

### Task 5: README·문서 링크·최종 검수

- [ ] `README.md`: 첫 화면 탭 설명, 구조에 `f-intro/` 줄과 `layouts.html` 줄, 문서 목록에 리서치 두 개(`hero-copy-archive.md`, `intro-statement-layouts.md`), 설계·계획 두 개 추가.
- [ ] `python3 tools/check.py` → OK, 파일 수 보고.
- [ ] 26개 화면(목록 2 + 24) 1440·375 가로 넘침 검사, 패턴마다 스크린샷 한 장씩 눈으로 확인.
