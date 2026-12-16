# content-detail

에이전시 웹사이트의 **프로젝트 상세 페이지**가 정보를 어떻게 적는지 리서치하고, 그 결과로 만든 상세 페이지 템플릿 5종입니다. 국문·영문 두 언어로 되어 있습니다.

모든 프로젝트·인물·수상 내역은 가상입니다 (가상 에이전시 Ondo Studio / 온도 스튜디오).

## 보기

배포: **https://kong-namul.github.io/content-detail/** (GitHub Pages, `main` 브랜치 루트)

로컬에서는 `index.html`을 브라우저로 열면 됩니다. 빌드 과정은 없습니다. 로컬 서버로 보려면:

```bash
python3 -m http.server 8000
```

첫 화면은 탭 다섯 개로 나뉩니다.

- **상세 페이지** (`index.html`) — 프로젝트 상세 페이지 템플릿 5종
- **프로젝트 상세 블록** (`blocks.html`) · **홈페이지 섹션** (`home.html`) · **회사 소개** (`about.html`) · **책** (`book.html`) — 레이아웃 라이브러리. 섹션 종류마다 실제 사이트에서 관찰한 배치를 패턴 한 페이지씩 실제 크기로 재현하고, 도식·실제 사이트 측정값·참고 사이트 링크를 붙였습니다. 지금은 프로젝트 상세 블록 8종(패턴 142개), 홈페이지 섹션 9종(패턴 161개), 회사 소개 섹션 6종(패턴 109개), 책장 1종(패턴 8개 — time&space Book Corner를 뜯어 만듦, 마우스를 대면 책이 빠져나와 펼쳐짐)이 있습니다.

모든 페이지 안에서 상단 `KOR | ENG`로 언어를 바꿀 수 있습니다. 상세 페이지와 레이아웃 라이브러리의 패턴 페이지에서는 화면 왼쪽·오른쪽 가운데에 마우스를 가져가면 이전·다음 페이지로 가는 화살표가, 왼쪽 위 모서리에 가져가면 목록으로 돌아가는 화살표(↖)가 나타납니다.

## 템플릿 5종

| 스타일 | 가상 프로젝트 | 참고한 구조 |
|---|---|---|
| A 갤러리형 | Northmere Library | 이미지가 이야기하는 갤러리 중심 |
| B 챕터형 | Tamo Bank | 결과물 단위 챕터 + 하단 고정 챕터 바 |
| C 성과 도시에형 | Fieldnote | 숫자·인용·수상이 먼저 나오는 팩트시트 |
| D 에디토리얼 롱리드형 | Meridian Rail | 읽는 이야기, 여러 사람의 목소리 |
| E 국내 케이스형 | 오늘장 앱 리뉴얼 | 영문 라벨 + 국문 본문, GOAL·CONCEPT |

## 구조

```
shared/base.css            스타일과 무관한 리셋, 자리표시 박스, 가장자리 이동 화살표(좌우 · 뒤로 가기)
<style>/colors_and_type.css 스타일 공통 토큰 (색·폰트·타입 스케일·간격)
<style>/components.css      스타일 공통 블록 (토큰만 사용)
<style>/*.html              상세 페이지 (영문 / .ko.html 국문, E는 .en.html 영문)
blocks.html · home.html · about.html · book.html  레이아웃 라이브러리 목록 (tools/catalog.py 가 만듦)
layouts/colors_and_type.css 라이브러리 공통 토큰
layouts/components.css      라이브러리 공통 틀 (상단 바, 재현 영역, 12칸 그리드 .sec, 노트, 페이저)
layouts/<유형>/<종류>/       패턴마다 NN-slug.html 영문 / .ko.html 국문 / .css 전용 CSS
tools/check.py              규칙 검사
tools/catalog.py            라이브러리 목록 다시 만들기
docs/                       리서치, 설계, 구현 계획, 패턴 작성 가이드
```

## 홈페이지 섹션 · 인트로 처음 12종 (`layouts/home/intro/`)

인트로는 13~17번이 더 있습니다. 다른 종류의 패턴 목록은 각 목록 페이지(`blocks.html`, `home.html`, `about.html`, `book.html`)에서 봅니다.

| # | 배치 | 참고 |
|---|---|---|
| 01 | 오프셋 계단 | 이스트소프트 |
| 02 | 대각 2단 | ustwo |
| 03 | 오른쪽 좁은 칼럼 | Dogstudio |
| 04 | 미디어 캡션 | Fantasy |
| 05 | 투톤 문단 | Koto |
| 06 | 선언문 | Wieden+Kennedy |
| 07 | 인라인 이미지 | 이노션 |
| 08 | 런인 라벨 + 밑줄 | Wolff Olins |
| 09 | 풀폭 문단 + 괘선 그리드 | Mother Design |
| 10 | 가운데 + 버튼 | Instrument · 이모션 · Droga5 |
| 11 | 작은 리드 + 거대 단어 | Hello Monday |
| 12 | 헤더 줄 인트로 | Lusion |

같은 스타일로 프로젝트를 늘릴 때는 그 폴더의 HTML을 복사해서 내용만 바꿉니다.

## 규칙 검사

```bash
python3 tools/check.py          # 전체
python3 tools/check.py intro    # 한 종류만
python3 tools/catalog.py        # 패턴을 더하거나 이름을 바꾼 뒤 목록 갱신
```

폰트 크기는 72/48/32/24/22/18/14 스케일만(레이아웃 라이브러리만 화면 비례 디스플레이 토큰 3개 추가), 색·폰트·간격·행간은 토큰만, 링크·언어 전환·국영문 마크업 일치, 공통 CSS의 `?v=` 일치, 다섯 목록의 탭과 목록이 최신인지 등을 검사합니다. 실제 사이트 링크는 라이브러리 페이지의 참고 사이트 목록에서만 허용합니다. 패턴을 만드는 방법: [레이아웃 패턴 작성 가이드](docs/layout-pattern-guide.md).

## 문서

- [리서치: 에이전시 프로젝트 상세 페이지 정보 작성 방식](docs/research/agency-project-detail.md)
- [설계](docs/specs/2026-11-26-detail-pages-design.md)
- [구현 계획](docs/plans/2026-11-26-detail-pages-plan.md)
- [리서치: 홈페이지 히어로·스테이트먼트 문구 아카이브](docs/research/hero-copy-archive.md)
- [리서치: 인트로 문구 섹션 배치](docs/research/intro-statement-layouts.md)
- [설계: 인트로 레이아웃 탭](docs/specs/2026-11-27-intro-layouts-design.md)
- [구현 계획: 인트로 레이아웃 탭](docs/plans/2026-11-27-intro-layouts-plan.md)
- [설계: 레이아웃 라이브러리](docs/specs/2026-11-27-layout-library-design.md)
- [레이아웃 패턴 작성 가이드](docs/layout-pattern-guide.md)
- 리서치: 프로젝트 상세 블록 종류별 배치 — [커버](docs/research/layouts/cover.md) · [개요·메타](docs/research/layouts/overview.md) · [본문](docs/research/layouts/narrative.md) · [이미지 갤러리](docs/research/layouts/gallery.md) · [성과 숫자](docs/research/layouts/results.md) · [인용](docs/research/layouts/quote.md) · [크레딧·팀](docs/research/layouts/credits.md) · [다음 프로젝트](docs/research/layouts/next.md)
- 리서치: 홈페이지 섹션 종류별 배치 — [히어로](docs/research/layouts/hero.md) · [인트로 13~17](docs/research/layouts/intro.md) · [서비스·역량](docs/research/layouts/services.md) · [작업 목록](docs/research/layouts/work.md) · [숫자·성과](docs/research/layouts/stats.md) · [클라이언트 로고](docs/research/layouts/clients.md) · [후기](docs/research/layouts/testimonials.md) · [CTA·문의](docs/research/layouts/cta.md) · [푸터](docs/research/layouts/footer.md)
- 리서치: 회사 소개 섹션 종류별 배치 — [팀](docs/research/layouts/team.md) · [일하는 방식](docs/research/layouts/process.md) · [연혁](docs/research/layouts/history.md) · [수상·언론](docs/research/layouts/awards.md) · [채용](docs/research/layouts/careers.md) · [오피스](docs/research/layouts/office.md)
- 리서치: 책장 — [time&space Book Corner 뜯어보기](docs/research/layouts/shelf.md)
