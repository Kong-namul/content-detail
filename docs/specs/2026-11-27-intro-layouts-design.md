# 인트로 레이아웃 탭 — 설계

- 작성일: 2026-11-27
- 근거: [인트로 문구 섹션 배치 리서치](../research/intro-statement-layouts.md), [히어로 문구 아카이브](../research/hero-copy-archive.md)
- 기존 설계: [상세 페이지 설계](2026-11-26-detail-pages-design.md) — 토큰·검사 규칙은 그대로 따르고, 이 문서에서 바뀌는 것만 적는다.

## 1. 목표

히어로 아래, 콘텐츠가 시작되기 전의 **인트로 문구 섹션**을 어떻게 배치할지 고를 때 꺼내 보는 레퍼런스 페이지 모음을 만든다. 실제 사이트에서 관찰한 배치 12가지를 가짜 콘텐츠(온도 스튜디오)로 실제 크기 그대로 재현하고, 각 페이지에 참고 사이트 링크·측정값·도식·사용 팁을 붙인다.

## 2. 결정 사항 (2026-11-27 사용자 승인)

| 항목 | 결정 |
|---|---|
| 페이지 수 | 패턴 12개 전부 |
| 큰 글자 | 화면 비례 디스플레이 토큰 2개를 `f-intro/colors_and_type.css`에만 추가 |
| 언어 | 국문·영문 두 벌 (KOR \| ENG 전환), 총 24페이지 |
| 탭 | 페이지 2개(`index.html`, `layouts.html`) + 위쪽 탭 모양 링크. 스크립트 없음 |
| 이미지 레퍼런스 | 사용자가 나중에 이미지로 주면 해당 패턴 페이지의 참고 사이트 목록에 추가 |

## 3. 구조

```
index.html            상세 페이지 목록 (탭: 상세 페이지 ● | 인트로 레이아웃)
layouts.html          인트로 레이아웃 목록 (탭: 상세 페이지 | 인트로 레이아웃 ●)
shared/base.css       .tabs 추가 → ?v=3 (모든 페이지 버전 올림)
f-intro/
  colors_and_type.css 이 스타일 토큰 (SSOT)
  components.css      공통 틀(상단 바·재현 영역·노트·도식) + 패턴 12개 클래스
  01-offset-steps.html / 01-offset-steps.ko.html
  … 12-header-line.html / 12-header-line.ko.html
tools/check.py        f-intro 검사 추가
```

### 3-1. 탭 (`shared/base.css`)

```html
<nav class="tabs" aria-label="목록">
  <a class="tabs__item" href="index.html" aria-current="page">상세 페이지</a>
  <a class="tabs__item" href="layouts.html">인트로 레이아웃</a>
</nav>
```
`.catalog` 맨 위, 제목 앞에 둔다. 현재 탭은 `aria-current="page"` + 아래 2px 선. 글자는 `--fs-18`.

### 3-2. 목록 (`layouts.html`)

`index.html`과 같은 틀(`.catalog`, 한국어 / English 두 그룹). 항목 = `번호 + 패턴 이름` + 오른쪽 회색 `참고 사이트명`. 예: `01 오프셋 계단` · `이스트소프트`.

## 4. 패턴 12개

| # | 파일 | 국문 이름 | 영문 이름 | 참고 | 앞 (히어로) | 뒤 (다음 콘텐츠) |
|---|---|---|---|---|---|---|
| 01 | 01-offset-steps | 오프셋 계단 | Offset steps | 이스트소프트 | 기본 데모 히어로 | 왼쪽 세로 사진 + 숫자 카드 2×2 |
| 02 | 02-diagonal-split | 대각 2단 | Diagonal split | ustwo | 기본 데모 히어로 | 2단 카드 |
| 03 | 03-narrow-column | 오른쪽 좁은 칼럼 | Narrow right column | Dogstudio | 거대 세리프 3줄 (패턴의 일부) | 소셜 링크 한 줄 |
| 04 | 04-media-caption | 미디어 캡션 | Media caption | Fantasy | 기본 데모 히어로 | 바로 아래 풀폭 미디어 |
| 05 | 05-two-tone | 투톤 문단 | Two-tone paragraph | Koto | 기본 데모 히어로 | 여백 뒤 오른쪽에 붙은 미디어 |
| 06 | 06-manifesto | 선언문 | Manifesto | Wieden+Kennedy | 기본 데모 히어로 | 어두운 섹션 그대로 이어짐 |
| 07 | 07-inline-media | 인라인 이미지 | Inline media | 이노션 | 기본 데모 히어로 | 알약 버튼 |
| 08 | 08-run-in-label | 런인 라벨 + 밑줄 | Run-in label | Wolff Olins | 기본 데모 히어로 | 풀폭 미디어 |
| 09 | 09-full-width-grid | 풀폭 문단 + 괘선 그리드 | Full-width + ruled grid | Mother Design | 기본 데모 히어로 | 괘선 2×2 칸에 키워드 하나씩 |
| 10 | 10-centered-button | 가운데 + 버튼 | Centered + button | Instrument · 이모션 · Droga5 | 기본 데모 히어로 | 버튼 → 필터 칩 → 4열 작업 그리드 |
| 11 | 11-lead-word | 작은 리드 + 거대 단어 | Small lead, giant word | Hello Monday | 없음 (패턴 자체가 첫 화면) | 프로젝트 목록 3줄 |
| 12 | 12-header-line | 헤더 줄 인트로 | Header-line intro | Lusion | 없음 (헤더 줄이 인트로) | 둥근 풀폭 미디어 + Scroll to explore |

**기본 데모 히어로**: 높이 `--demo-hero-h`(64vh), 회색 자리표시 미디어를 배경으로, 왼쪽 아래에 짧은 히어로 문구 한 줄(`--fs-72`, 흰 글자 아님 — 자리표시 위 검정). 국문 `온도를 올리세요.` / 영문 `Raise the temperature.` 인트로가 화면 아래쪽에 살짝 보이게 한다.

### 4-1. 문구 (온도 스튜디오, 새로 쓴 문장)

`/`는 의도한 줄바꿈(`<br>`), `[미디어]`는 문장 속 자리표시, `_단어_`는 밑줄 강조, `{…}`는 흐린 색.

| # | 라벨 | 국문 | 영문 |
|---|---|---|---|
| 01 | What we do | 만지고 싶은 화면. / 오래 기억되는 이름. / 앱, 웹, 공간, 패키지까지 / 브랜드가 닿는 모든 곳에서. / 온도를 설계하는 스튜디오 | Screens people want to touch. / Names people remember. / Apps, web, space and packaging, / wherever a brand is felt. / A studio that designs temperature |
| 01 설명 | | 온도 스튜디오는 브랜드 전략, 아이덴티티, 디지털 제품을 한 팀에서 설계합니다. 처음 만나는 화면부터 손에 쥐는 패키지까지, 사람이 브랜드를 느끼는 온도를 같은 기준으로 맞춥니다. | Ondo designs brand strategy, identity and digital products in one team. From the first screen to the package in your hand, we tune how warm a brand feels to the same standard. |
| 01 숫자 | | 140+ 완료한 프로젝트 · 12년 함께 일한 시간 · 96% 다시 찾은 클라이언트 · 3개 도시 | 140+ Projects shipped · 12 Years together · 96% Clients who came back · 3 Cities |
| 02 | WHAT WE DO | 브랜드와 디지털 제품을 / 사람의 감각에 맞춰 / 설계하고 만듭니다. | We design and build brands / and digital products / tuned to human senses. |
| 02 설명 | | 전략가, 디자이너, 개발자가 한 팀으로 일하고, 출시한 뒤에도 남아서 계속 다듬습니다. | Strategists, designers and engineers work as one team, and we stay after launch to keep refining. |
| 03 히어로 | | 온기를 / 디자인 / 합니다 | We / Design / Warmth |
| 03 | | 온도 스튜디오는 브랜드와 인터페이스 사이에서 일하는 서울의 디자인 스튜디오입니다. | Ondo is a Seoul design studio working between brand and interface. |
| 03 설명 | | 우리의 목표는 사람들이 다시 찾게 되는 경험을 만드는 것입니다. | Our goal is to make experiences people come back to. |
| 04 | | 온도 스튜디오는 브랜드, 디지털 제품, / 공간 경험을 설계하고 만듭니다. | Ondo designs and builds brands, digital products, / and spatial experiences. |
| 05 | | 우리는 오래 쓰이는 브랜드를 만듭니다. 전략과 디자인과 개발이 한 테이블에 앉는 스튜디오. {서울 성수동과 부산 영도에서 일합니다.} | We make brands that last. One studio where strategy, design and code share a table. {Find us in Seongsu, Seoul and Yeongdo, Busan.} |
| 06 | | 우리는 꾸미는 일보다 덜어내는 일을 더 오래 합니다. / 보기 좋은 것보다 손에 맞는 것을 먼저 고릅니다. / 그리고 그 선택이 브랜드의 말투가 될 때까지 다듬습니다. (문단 3개) | We spend longer taking things away than adding them. / We choose what fits the hand before what looks good. / Then we refine that choice until it becomes the brand’s voice. (3 paragraphs) |
| 07 | Our Approach | 작은 손짓 하나도, / 처음 보는 [미디어] 화면에서 / 따뜻하게 느껴지도록. · 버튼 `작업 방식 보기` | Every small gesture, / on a screen [미디어] you’ve never seen, / should still feel warm. · button `See how we work` |
| 08 | Our Ambition | 우리는 _사람_과 _도시_와 _일상_을 조금 더 따뜻하게 만드는 브랜드를 설계합니다. | We design brands that make _people_, _cities_ and _everyday life_ a little warmer. |
| 09 | | 우리는 브랜드와 제품을 다섯 가지 감각으로 설계합니다. 보고, 만지고, 듣고, 기억하고, 다시 찾게 되는 방식으로. 그리고 파트너가 가장 오래 쓰일 모습에 닿을 때까지 _곁에_ 머뭅니다. | We design brands and products for five senses: how they are seen, touched, heard, remembered and found again. And we stay _close_ until our partners reach their most lasting form. |
| 09 그리드 | How we work | 관찰 · 실험 · 정리 · 유지 | Observe · Prototype · Edit · Sustain |
| 10 | | 온도 스튜디오는 감각과 기술이 / 만나는 곳에서 일합니다. · 버튼 `전체 작업 보기` · 칩 `전체 / 브랜드 / 제품 / 공간` | Ondo works where craft / meets technology. · button `View all work` · chips `All / Brand / Product / Space` |
| 11 | | 앞문장 `우리는 따뜻한 (그리고 오래가는)…` · 거대 단어 `인터페이스` · 바꿔 끼우는 단어 표시 `인터페이스 · 브랜드 · 공간` | lead `We make warm (and lasting)…` · word `Interfaces` · alternates `Interfaces · Brands · Spaces` |
| 12 | | 온도 스튜디오는 브랜드가 손끝에서 / 느껴지도록 인터페이스와 / 아이덴티티를 함께 설계합니다. · 버튼 `문의하기` `메뉴` | Ondo designs interfaces and identities / together, so brands can be felt / at the fingertips. · buttons `Let’s talk` `Menu` |

데모 안 링크·버튼은 전부 `href="#"`.

### 4-2. 패턴별 배치 (1440px 기준, 그리드 12칸)

| # | 라벨 | 큰 문장 | 폭·시작 | 그 밖 |
|---|---|---|---|---|
| 01 | 1~3칸, `--fs-label` 굵게 + 작은 점 | `--fs-intro-l`(72), 600, 행간 `--lh-tight` | 5~12칸 | 설명 `--fs-22` 회색 7~12칸, 그 아래 1~4칸 세로 사진(3:4) + 6~12칸 숫자 카드 2×2 |
| 02 | 문장 위, 대문자 `--fs-label` | `--fs-intro-m`(48), 행간 `--lh-snug` | 1~6칸 | 설명 `--fs-22` 7~11칸, 큰 문장 마지막 줄과 바닥선 맞춤(`align-self: end`) |
| 03 | 없음 | 히어로 `--fs-display-1` 세리프 3줄(줄마다 들여쓰기 다르게), 인트로 `--fs-24` 300 | 인트로 8~11칸 | 설명 `--fs-18` 회색, 링크 줄 `--fs-14` |
| 04 | 없음 | `--fs-intro-m`, 행간 `--lh-tight` | 1~8칸 | 바로 아래 풀폭 미디어(21:9), 간격 `--space-48` |
| 05 | 없음 | `--fs-intro-m` 300, 행간 `--lh-tight`, 마지막 문장 `--fg-muted` | 1~6칸 | 아래 `--space-120` 여백 뒤 5~12칸 미디어(16:9) |
| 06 | 없음 | `--fs-intro-m` 300, 행간 `--lh-body-l`, 문단 3개 사이 `--space-24` | 3~10칸 | 섹션 배경 `--bg-inverse`, 글자 `--fg-inverse` |
| 07 | 문장 위 `--fs-label` | `--fs-display-2` 700, 행간 `--lh-tight` | 1~10칸 | 둘째 줄 단어 사이 인라인 미디어 (높이 = 0.8em, 16:9, 둥근 모서리), 아래 알약 버튼 |
| 08 | 첫 줄 앞 인라인 `--fs-label`(문장과 같은 줄 시작) | `--fs-intro-l` 세리프, 행간 `--lh-none` | 1~10칸 | 밑줄 `text-decoration-thickness: 2px`, 아래 풀폭 미디어(16:9) |
| 09 | 그리드 위 `--fs-label` | `--fs-intro-l`, 행간 `--lh-none` | 1~12칸 (꽉 채움) | 위아래 1px 괘선, 2×2 칸마다 `--fs-display-2` 단어 하나 가운데 |
| 10 | 없음 | `--fs-intro-l` 세리프, 가운데 정렬, 행간 `--lh-tight` | 3~10칸 | 알약 버튼, 그 아래 칩 4개 + 4열 미디어(4:5) |
| 11 | 없음 | 앞문장 `--fs-18`, 단어 `--fs-display-1` 세리프 | 가운데 | 위 일러스트 자리표시(1:1, 폭 `--illust-w`), 바꿔 끼우는 단어 `--fs-14` 회색, 아래 목록 3줄 |
| 12 | 없음 | `--fs-24`, 행간 `--lh-snug` | 헤더 줄 4~8칸 | 왼쪽 로고, 오른쪽 버튼 2개, 아래 둥근 미디어(16:9) + `Scroll to explore` |

국문 세리프: Instrument Serif에는 한글이 없으므로 국문 페이지의 세리프 자리는 Pretendard로 보인다. 그대로 둔다 (새 폰트를 추가하려면 사용자에게 먼저 묻는다).

### 4-3. 모바일 (≤768px)

- 모든 패턴 한 칼럼. 라벨은 문장 위로, 칸 시작 위치·들여쓰기 없앰.
- 역할 토큰은 기존 규칙대로 한 단계 내림 (72→48, 48→32, 32→24). 디스플레이 토큰은 vw라 자동으로 줄어든다.
- 07 인라인 미디어는 그대로 문장 안에 둔다. 09 그리드는 1열. 12는 헤더 줄 아래로 인트로를 내린다.
- 375px에서 가로 넘침 없음.

## 5. 페이지 틀 (모든 패턴 공통)

```
<header class="bar">  ← 인트로 레이아웃 목록 | <h1>01 오프셋 계단</h1> | KOR | ENG
<main>
  <section class="demo" aria-label="재현">       ← 실제 크기 재현. 데모 안 문구는 <p>/<span> (헤딩 쓰지 않음)
    [앞] → <div class="intro intro--NN">…</div> → [뒤]
  </section>
  <section class="notes">                         ← 배경 --surface
    <p class="notes__lead">언제 쓰나 한두 문장</p>
    <h2>도식</h2>       인라인 SVG (rect에 .dg-label/.dg-text/.dg-sub/.dg-media 클래스, 색은 CSS 토큰)
    <h2>실제 사이트 측정값</h2>  표: 사이트 · 글자 크기 · 행간 · 시작·폭 · 라벨 · 다음 연결 (리서치 문서 1장 값)
    <h2>참고 사이트</h2>  외부 링크 목록 (<a class="ref__link" href="https://…" target="_blank" rel="noopener noreferrer">) + 무엇을 보면 되는지 한 줄
    <h2>쓸 때 주의</h2>   2~3개
    <nav class="pager">  이전 · 목록 · 다음 (12 다음은 01, 01 이전은 12)
  </section>
</main>
```
영문 페이지 라벨: Diagram · Measured on the real sites · References · Watch out.

## 6. 토큰 (`f-intro/colors_and_type.css`)

- 타입 스케일 72/48/32/24/22/18/14 (기존과 같음)
- **디스플레이 (이번에 추가, 이 스타일 전용)**
  - `--fs-display-1: clamp(var(--fs-48), 8.5vw, 128px);` 1440px에서 약 122px
  - `--fs-display-2: clamp(var(--fs-32), 6.4vw, 96px);` 1440px에서 약 92px
- 역할: `--fs-intro-l: var(--fs-72)`, `--fs-intro-m: var(--fs-48)`, `--fs-body: var(--fs-18)`, `--fs-label: var(--fs-14)`, `--fs-h1: var(--fs-14)`(상단 바), `--fs-h2: var(--fs-24)`(노트)
- 폰트: `--font-sans: "Inter Tight", "Pretendard Variable", "Pretendard", …`, `--font-serif: "Instrument Serif", "Pretendard Variable", "Pretendard", Georgia, serif`, `--font-body: var(--font-sans)`. 굵기 400/500/600/700.
- 행간: `--lh-none: 1`, `--lh-tight: 1.1`, `--lh-snug: 1.25`, `--lh-body: 1.6`, `--lh-body-l: 1.3`
- 자간: `--ls-display: -0.03em`, `--ls-heading: -0.015em`, `--ls-label: 0.08em`
- 색 (흑백만, 헤딩은 검정/흰색): `--bg #ffffff`, `--fg #111111`, `--fg-muted #6b6b6b`, `--line #e2e2e2`, `--surface #f4f4f2`, `--ph-bg #e6e6e3`, `--ph-fg #8a8a86`, `--bg-inverse #111111`, `--fg-inverse #ffffff`, `--fg-inverse-muted #9a9a9a`
- 간격: `--space-4/8/12/16/24/32/48/72/96/120`, `--gutter`, `--grid-gap`
- 크기: `--demo-hero-h: 64vh`, `--bar-h`, `--illust-w`, `--measure-notes`, `--radius-pill`, `--radius-media`

## 7. 검사 도구 바뀌는 점 (`tools/check.py`)

1. `f-intro` 스타일 등록: 패턴 12개 × 국/영. 필수 링크 = `../layouts.html` + 같은 언어 다음 패턴.
2. 디스플레이 토큰: `f-intro/colors_and_type.css`에서만 `--fs-display-1`, `--fs-display-2`를 위 값 그대로 허용. 역할 토큰은 `var(--fs-NN)` 또는 `var(--fs-display-N)`을 가리킬 수 있다.
3. 외부 링크: `f-intro` 페이지에서만, `class="ref__link"` + `rel`에 `noopener` 있는 `<a>`는 실제 도메인 허용. 나머지 `<a>`는 기존대로 금지.
4. 목록: `index.html`은 A~E 10페이지 + `layouts.html`, `layouts.html`은 f-intro 24페이지 + `index.html`을 링크해야 한다. 두 파일 모두 `.tabs`가 있고 자기 자신에 `aria-current="page"`.
5. 국영문 마크업 대조: 스타일마다 파일 두 개 가정 → `switch` 짝끼리 대조하도록 일반화.

## 8. 완료 기준

- `python3 tools/check.py` 통과
- 24페이지 + 두 목록을 1440px·375px에서 열어 가로 넘침 없음, 각 패턴이 표 4-2대로 보임
- KOR ↔ ENG 전환, 이전·다음·목록 링크 동작
- 참고 사이트 링크는 새 탭으로 열림
- 리서치 문서 두 개와 이 설계가 README 문서 목록에 있음
