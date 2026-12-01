# 인용 배치 리서치

- 작성일: 2026-11-27
- 대상: 프로젝트 상세(케이스 스터디) 페이지에서 클라이언트 · 팀 · 사용자의 말을 따로 떼어 보여 주는 블록. 이 문서에서는 **인용 블록**이라고 부른다. 레이아웃 라이브러리의 `blocks/quote`(인용 / Quote) 종류의 근거다.
- 조사: 에이전시 39곳(국내 6곳 포함)의 상세 페이지 100여 개를 받거나 열었고, 그중 인용이 있는 18곳(국내 1곳)의 28개 페이지를 기록했다. [에이전시 상세 리서치](../agency-project-detail.md) 2-5 '인용'의 관찰(Instrument · Work & Co · ustwo · Wolff Olins 임원 인용, 이모션 PROJECT INTERVIEW)을 이어받아 배치만 다시 봤다.
- 측정 방법은 세 가지이고, 값마다 어느 쪽인지 적었다.
  - **브라우저**: 크롬 탭을 1440×900으로 맞추고 `getBoundingClientRect` · `getComputedStyle`로 글자 크기 · 행간, 시작 위치와 폭(화면 폭 대비 %), 앞뒤 블록과의 간격을 쟀다. 스크롤 애니메이션 중간 값이라 몇 px 차이는 있을 수 있다.
  - **원본 CSS**: `curl`로 받은 HTML · CSS의 값. rem은 그 사이트 기준으로 환산했다(Work & Co · Netguru 1rem = 10px, Wolff Olins 16px).
  - **추정**: 위 둘로 못 잰 값.
- 원문 문장은 옮기지 않았다. 라벨 · 짧은 제목(5단어 이하)만 그대로 적었다.

---

## 0. 한 장 요약

1. **인용 글자는 23~64px.** 본문(18~22px)보다 1.2~3배 크고 커버 제목보다는 작다. 혼자 서는 인용은 크게(Instrument 64, Netguru 64, Red Antler 46, Wolff Olins 45), 본문 흐름 안 인용은 작게(ustwo 28, thoughtbot 27, Clearleft 29, Cuberto 23) 쓴다. 행간은 1.05~1.25가 기본이고, 본문 크기에 가까운 인용만 1.5~1.7로 넓힌다(thoughtbot, Clearleft).
2. **폭은 세 가지다.** 가운데 8~10칸(Instrument 62%, Red Antler 70%, Netguru 79%), 본문 칼럼과 같은 4~9칸(ustwo · AREA 17 · Bluecadet 44~48%), 화면 반쪽(14islands, Dogstudio, Athletics, 이모션). 왼쪽 끝에서 8칸(Wolff Olins 65%, Fantasy 62%)도 흔하다.
3. **출처는 작게, 이름 · 직함 두 줄이 기본이다.** 사진을 붙이는 곳(Instrument 64px 원, AREA 17 72px 정사각, thoughtbot 63px, Netguru 80px)과 글자만 쓰는 곳이 반반이다. 예외가 패턴을 만든다: 인용과 같은 크기로 흐리게(Fantasy, 14islands), 직함만(Wolff Olins), 출처를 인용보다 먼저(Cuberto).
4. **따옴표 기호가 배치를 정하기도 한다.** 위 가운데 큰 아이콘(Red Antler 88×65), 왼쪽 여백 칸에 건 아이콘(Bluecadet 84×70), 양옆 칸의 100px 괄호(Ragged Edge), 왼쪽 위 작은 아이콘(Clearleft 52×44, Fantasy 32×27), 여는 따옴표만 왼쪽으로 내미는 행잉(Work & Co, AREA 17, Athletics, thoughtbot).
5. **틀은 괘선 · 면 · 카드 중 하나다.** 위아래 괘선 밴드(Work & Co), 위 괘선 한 줄(Ragged Edge, Cuberto, 14islands), 화면 폭 색 면(Netguru), 모서리 24~27px 카드(thoughtbot, Halo Lab). 틀 없이 여백만 쓰는 곳은 앞뒤 간격을 100~130px로 크게 둔다(Wolff Olins 128, Work & Co 100).
6. **다음 연결이 인용의 역할을 말해 준다.** 사이트 버튼(Instrument: 인용이 '보러 가기'의 근거), 숫자 줄(Fantasy: 인용이 성과의 머리말), 미디어(Red Antler, Ragged Edge, Wolff Olins: 이미지 사이 쉼표), 크레딧 · 관련 프로젝트(Dogstudio, Bluecadet, 이모션: 페이지의 마무리).
7. **국내 상세에는 클라이언트 인용이 거의 없다.** 앞 리서치와 같다. 이모션만 'PROJECT INTERVIEW'로 PM의 말을 문단 하나로 싣고 바로 아래 팀 크레딧을 붙인다. 따옴표 · 사진 없이 크레딧과 한 덩어리로 다룬다.

---

## 1. 관찰 기록

| 사이트 | 페이지 | 본 것 | 크기 · 위치 (1440px) | 측정 방법 |
|---|---|---|---|---|
| [Instrument](https://www.instrument.com/work/oura-smart-ring) | Oura | 풀폭 영상 뒤 가운데 세리프 인용 5줄, 아래 원형 사진 + 이름 · 직함 한 줄, 이어서 'Visit OuraRing.com' 알약 버튼 | 64px / 72px 세리프, 19% · 62%(3~10칸). 사진 64px, 이름 15px, 직함 10px 대문자. 영상과 간격 48px, figure 아래 여백 96px | 브라우저 |
| [Instrument](https://www.instrument.com/work/uber-for-business) | Uber for Business (+ Cortica · EA · Giant Steps · Microsoft · ServiceNow) | 같은 `quote--standalone quote--center` 모듈. 페이지마다 글자 등급만 다름(display-1 · headline-3 · headline-4) | `.quote__text-container--standalone.--center{grid-column:3/span 8}`, `.quote__image{max-width:64px; border-radius:50%}`. `--right` 변형(5/span 8)도 CSS에 있음 | 원본 CSS |
| [Red Antler](https://www.redantler.com/work/allbirds) | Allbirds · [AllTrails](https://www.redantler.com/work/all-trails) | 2-up 이미지와 풀폭 이미지 사이. 가운데 큰 따옴표 아이콘 → 가는 산세리프 3줄 → 출처 한 줄(이름, 직함, 회사) | 아이콘 88×65(46.9%), 인용 46px / 48.3px · 300, 14.8% · 70.4%, 출처 15px 가운데 | 브라우저 · 원본 CSS |
| [Work & Co](https://work.co/clients/virgin-america/) | Virgin America | Overview와 Awards 사이 밴드. 위 1px 괘선, 위아래 100px 여백, 가운데 세리프 3줄, 이름 · 직함 두 줄 | 36px / 44px Garamond, 22.6% · 54.9%. 출처 16px / 500. 밴드 높이 439px. CSS `.QuoteSection{border-top;border-bottom}`, `text-indent:-.8rem` | 브라우저 · 원본 CSS |
| [Wolff Olins](https://wolffolins.com/work/bergdorf-goodman) | Bergdorf Goodman · [Blank Street](https://wolffolins.com/work/blank-street) | 왼쪽 정렬 세리프 인용. Bergdorf는 4개가 이미지 블록과 번갈아 나오고 출처는 직함 한 단어(DIRECTOR 등)만 | 45px / 49.5px, 4.3% · 64.8%(`max-w-[36ch]`), 3~5줄. 출처 11px 대문자, 앞에 '— '. 앞뒤 블록과 간격 128px | 브라우저 · 원본 CSS |
| [ustwo](https://ustwo.com/work/peloton/) | Peloton | 본문 칼럼 그대로 들어간 기울임 인용 + 굵은 이름 · 직함. 뒤 챕터(어두운 섹션)에는 사용자 트윗을 같은 모양으로 | 28.3px / 33.9px 기울임 회색, 28.2% · 43.7% = 본문(20.9px)과 같은 칼럼. 이름 18px / 600 | 브라우저 |
| [ustwo](https://ustwo.com/work/the-i-paper/) | The i Paper | 클라이언트 임원 · ustwo 디자인 책임자 · 인터뷰 참가자 · 클라이언트 제품 책임자 4명의 말이 이미지와 번갈아 나옴. 팀 인용만 한 칸씩 넓음 | 기본 `grid-column:4 / span 6`, 팀 인용 `3 / span 8` | 원본 CSS |
| [AREA 17](https://area17.com/clients/elevenlabs) | ElevenLabs (+ Magnific · IEA · OpenAI 등 같은 블록) | `block-el-small-quotes`: 본문 칼럼(4~9칸)에 인용 + 72px 정사각 사진 + 이름 · 직함. 말한 사람은 AREA 17 팀원 | 36px / 41.4px · 500, 25.8% · 48.3%(본문 20px과 같은 칼럼). 여는 따옴표 행잉(`first-letter:-ml-12`) | 브라우저 · 원본 CSS |
| [thoughtbot](https://thoughtbot.com/case-studies/HBR-new-mobile-app) | HBR 모바일 앱 (+ Underdog · Folio 등 `quote--bg-none`) | 본문은 4~9칸인데 인용은 왼쪽 끝에서 시작해 세 칸 내밀어 둠. 핵심 구절만 굵게. 아래 사진 + 이름 · 직함 | 인용 27px / 40.5px, 2.5% · 62.4%. 본문 22.5px, 26.9% · 46.3%. 굵은 구절 700. 사진 63px | 브라우저 |
| [thoughtbot](https://thoughtbot.com/case-studies/vestmark) | Vestmark (+ Closeknit · Teikametrics 등 `quote--bg-*`) | 같은 인용을 짙은 색 카드에 넣음 | 카드 22.9% · 54.2%, 모서리 27px, 안 여백 54px. 인용 27px / 40.5px | 브라우저 · 원본 CSS |
| [Halo Lab](https://www.halo-lab.com/projects/89transfers) | 89transfers | 본문 흐름 안 회색 카드 인용(팀 리드의 말) | 카드 #eee, 모서리 23.8px, 안 여백 31.7px, 4.9% · 61.6%, 글자 17.8px / 26.7px | 브라우저 |
| [Bluecadet](https://www.bluecadet.com/work/mit-museum) | MIT Museum · [Buffalo AKG](https://www.bluecadet.com/work/buffalo-akg) | 크레딧 뒤 페이지 끝. 큰 따옴표 아이콘을 인용 왼쪽 여백 칸에 걸고, 인용은 4~9칸 | 인용 32px / 42px · 500, 25.8% · 47.3%. 아이콘 84×70 at 18.1%(인용 첫 줄 옆). 출처 한 줄 '이름 600 \| 직함 400' 16px | 브라우저 · 원본 CSS |
| [Clearleft](https://clearleft.com/work/ual-design-system) | UAL Design System · [Imperial](https://clearleft.com/work/imperial-business-school) | 도입 문단과 'The Results' 사이. 왼쪽 위 작은 따옴표 아이콘, 넓은 행간의 긴 인용, 이름 · 소속 두 줄(Imperial은 원형 사진 추가) | 29.3px / 49.9px(1.7), 8.2% · 74.3%(`max-width:65ch`). 아이콘 52×44, 인용은 그 아래 44px. 출처 16.5px | 브라우저 · 원본 CSS |
| [Ragged Edge](https://raggededge.com/partnerships/omlet) | Omlet · [Granola](https://raggededge.com/partnerships/granola) | 위 괘선 한 줄. 여는 따옴표는 1~2칸, 닫는 따옴표는 11~12칸에 100px로, 인용은 3~10칸. 이름이 크다 | 인용 40px / 48px, 18.3% · 63.4%. 따옴표 100px, 2.2% · 82.5%. 이름 30px. 괘선 1px(잉크 20%) + 위 여백 16px. 뒤는 풀폭 미디어 | 브라우저 · 원본 CSS |
| [Netguru](https://www.netguru.com/clients/accelerating-kyc-payment-and-compliance-infrastructure-provider) | KYC 인프라 · [Żabka](https://www.netguru.com/clients/autonomous-stores-zabka) (+ 확인한 상세 14쪽 중 7쪽이 같은 `layout--2`, 1쪽은 `layout--3`) | 화면 폭 브랜드색 밴드. 'CLIENT TESTIMONIAL' 라벨 → 54×7 막대 → 거대 인용 → 80px 사진 + 이름 · 직함 | 밴드 위아래 125px, 높이 949px. 라벨 12px 모노 대문자. 인용 64px / 73.6px · 500, 10.4% · 79.2%, 6줄 | 브라우저 · 원본 CSS |
| [14islands](https://www.14islands.com/work/antler) | Antler | 'Technologies' 같은 사양 줄 다음에 'TESTIMONIAL' 라벨(왼쪽 반) + 인용(오른쪽 반). 출처는 같은 크기 기울임 | 라벨 12px 대문자 3.8%. 인용 26.7px / 34.7px, 50.3% · 45.9%, 11줄. 위아래 100px | 브라우저 |
| [Dogstudio](https://dogstudio.co/cases/de-bijenkorf/) | De Bijenkorf | 페이지 끝 '/04 Outcomes' 챕터 자리에 인용. 다음은 같은 2단 구조의 '/05 Credits' | 라벨 9px 굵게 14.4%. 인용 30px / 37px 세리프, 45.3% · 40.3%, 14줄. 출처 13px '이름 / 직함' | 브라우저 |
| [Cuberto](https://cuberto.com/projects/cisco/) | Cisco · [Potion](https://cuberto.com/projects/potion/) (+ 확인한 상세 13쪽 중 9쪽에 같은 섹션) | 1px 구분선 → 왼쪽 'Feedback from client' 라벨, 오른쪽은 **짧은 선 + 이름 · 직함이 먼저**, 그 아래 인용 | 구분선 15%~85%. 라벨 14.4px 대문자 15%. 출처 14.4px 대문자 34.6%. 인용 23px / 30px, 42.3% 폭 | 브라우저 · 원본 CSS |
| [Athletics](https://athleticsnyc.com/work/citrix/) | Citrix | 갭 없는 50:50 사진 줄. 왼쪽은 가로 사진 아래 큰 여백 뒤 인용, 오른쪽은 세로로 긴 사진 하나 | 왼쪽 사진 720×405, 아래 270px 뒤 인용 36px / 43.2px · 300, 560px 폭, 여는 따옴표 행잉. 출처 22px. 오른쪽 사진 720×810 | 브라우저 |
| [Fantasy](https://fantasy.co/work/fubo) | Fubo | 어두운 페이지. 'The Impact' 섹션 뒤 작은 따옴표 아이콘 + 인용, 출처는 **인용과 같은 크기**로 60% 흐리게. 바로 숫자 카드 줄 | 41.7px / 45.8px 흰색, 3.5% · 61.7%(1~8칸). 아이콘 32×27. 출처 41.7px, opacity .6. 위아래 40px | 브라우저 |
| [이모션](https://www.emotion.co.kr/works/30064) | O'food 글로벌 웹사이트 | 'PROJECT INTERVIEW' 헤딩 + PM 인터뷰 문단 하나(따옴표 없음) + 바로 아래 역할 · 이름 크레딧. 모두 왼쪽 반. 오른쪽 반에 PM 이미지 자리 | 헤딩 26px / 700, 7.5% · 42.5%. 문단 18px / 30px, 250자. 크레딧 14px 회색, 역할 라벨 대문자. 뒤는 관련 프로젝트 | 브라우저 |

인용이 없거나 확인하지 못한 곳: Koto(Bolt · Coda), Pentagram, COLLINS, Huge, MetaLab, Hello Monday, Mother Design, Studio Dumbar, BASIC/DEPT®, Clay, Happy Cog, Upstatement, Barrel, Mucho, 플러스엑스, 바이널씨, studio fnt, BKID, 펜타브리드 — 상세 HTML에 인용 블록이 없었다. Further(Deliveroo)는 도메인이 옮겨지며 404, Ramotion은 봇 확인 화면이 떠서 뺐다.

---

## 2. 배치 패턴 17가지

도식에서 `■` = 인용, `··` = 출처 · 작은 글자, `L` = 라벨, `“ ”` = 따옴표 표시, `( )` = 사진(원 · 정사각), `[ ]` = 이미지 · 영상, `──` = 괘선.

### 01 가운데 정렬 + 인물 행 — Instrument
```
[                                  ]
        ■■■■■■■■■■■■■■■■■
       ■■■■■■■■■■■■■■■■■■■
           ■■■■■■■■■■■
            ( ) 이름
                직함
            ( 사이트 보기 )
```
영상 바로 뒤 3~10칸에 큰 세리프 인용을 가운데 정렬하고, 원형 사진 + 이름 · 직함을 한 줄로 묶어 가운데 둔다. 뒤에 사이트 버튼이 붙어 인용이 '보러 가기'의 근거가 된다. 클라이언트 한 사람의 말로 이야기를 맺을 때.

### 02 큰 따옴표 아이콘 + 가운데 — Red Antler
```
[        ][        ]
         “
  ■■■■■■■■■■■■■■■■■■■■■■■■
   ■■■■■■■■■■■■■■■■■■■■■■
         ■■■■■■■■■■
      이름, 직함, 회사
[                    ]
```
가운데 위에 큰 따옴표 하나를 그림처럼 세우고, 가는 글꼴 인용을 10칸 폭으로 넓게 깐다. 출처는 사진 없이 한 줄. 이미지 사이에 쉼표처럼 끼워 넣을 때.

### 03 괘선 밴드 — Work & Co
```
L 개요      ···············
────────────────────────────
     ■■■■■■■■■■■■■■■■■■
       ■■■■■■■■■■■■■■
             이름
             직함
────────────────────────────
L 수상      ···············
```
위아래 가는 괘선 사이에 100px 여백을 두고 가운데 세리프 인용을 놓는다. 앞뒤가 라벨 + 문단 줄인 정보형 페이지에서 인용을 독립 구획으로 세울 때.

### 04 왼쪽 세리프 + 직함만 — Wolff Olins
```
[                                  ]

■■■■■■■■■■■■■■■■■■■
■■■■■■■■■■■■■■■■
■■■■■■■■■■
— 직함

L 관련 프로젝트
[    ] [    ] [    ]
```
왼쪽 끝 1~8칸, 36자 폭 세리프 인용. 출처는 이름 없이 직함 한 단어를 작은 대문자로. 말한 사람이 공개될 수 없거나, 개인보다 조직의 목소리가 중요할 때.

### 05 미디어와 번갈아 여러 목소리 — Wolff Olins, ustwo
```
■■■■■■■■■■■■■■■■■■■
■■■■■■■■■■■■
— 프로덕트 리드
[                                  ]
[                                  ]
■■■■■■■■■■■■■■
— 사용자
```
같은 크기 · 같은 칸의 인용을 이미지 블록과 번갈아 두 번 이상 놓는다. 클라이언트, 사용자, 팀처럼 말하는 사람의 종류가 바뀌어도 모양은 그대로 둬야 리듬이 된다. 롱리드형 상세에서.

### 06 본문 칼럼 안 인용 — ustwo, AREA 17
```
         ···············
         ···············
        “■■■■■■■■■■■■■■
         ■■■■■■■■■■■
         ( ) 이름
             직함
         ···············
```
본문과 같은 4~9칸에 한 단계 큰 글자로 인용을 넣고, 여는 따옴표만 왼쪽으로 내민다. 본문 흐름을 끊지 않고 목소리만 바꿀 때. 팀원의 말(AREA 17)에도 잘 맞는다.

### 07 왼쪽으로 내민 인용 + 굵은 구절 — thoughtbot
```
         L 한 일
         ···············
         ···············
■■■■ ■■■■■■■■■■ ■■■■
■■■■■■■■■■■■■■■■■
( ) 이름
    직함
         L 다음 소제목
```
본문은 4~9칸인데 인용만 1칸에서 시작해 세 칸 내밀고, 핵심 구절만 굵게 한다. 긴 인용에서 읽혀야 할 한 마디를 정확히 짚을 때.

### 08 여백에 건 따옴표 — Bluecadet
```
L 협업   ···············

     “   ■■■■■■■■■■■■■■
         ■■■■■■■■■■■■■
         ■■■■■■■■
         이름 | 직함
```
큰 따옴표를 인용 왼쪽 여백 칸(2~3칸)에 걸어 첫 줄 옆에 둔다. 인용 자체는 본문 칼럼에 맞는다. 페이지 끝, 크레딧 뒤에 마무리 인용을 둘 때.

### 09 위 따옴표 + 넓은 행간 — Clearleft
```
···············
“
■■■■■■■■■■■■■■■■■■■■■■

■■■■■■■■■■■■■■■■■■■■■■

■■■■■■■■
이름
소속
L 결과
```
왼쪽 위에 작은 따옴표 아이콘, 그 아래 65자 폭 · 행간 1.6~1.7의 긴 인용. 글자는 본문보다 조금 큰 정도로 두고 행간으로 숨을 준다. 인용이 3~4문장으로 길 때.

### 10 양옆 큰 따옴표 — Ragged Edge
```
────────────────────────────
“    ■■■■■■■■■■■■■■■■■    ”
     ■■■■■■■■■■■■■■■■
     ■■■■■■■■■■

     이름(크게)
     직함
[                          ]
```
위 괘선 한 줄 아래, 여는 따옴표는 1~2칸 · 닫는 따옴표는 11~12칸에 크게 세우고 인용을 3~10칸에 넣는다. 이름도 크게 써서 출처가 인용만큼 무게를 가진다. 브랜드 리뉴얼처럼 말투가 강한 페이지에서.

### 11 면 밴드 + 라벨 막대 — Netguru
```
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░  L 클라이언트 후기          ░
░  ▬                          ░
░  ■■■■■■■■■■■■■■■■■■■■■■■■  ░
░  ■■■■■■■■■■■■■■■■■■■■■■    ░
░  ■■■■■■■■■■■■■              ░
░  ( ) 이름 · 직함            ░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
```
화면 폭 색 면 위에 라벨 → 짧고 굵은 막대 → 거대 인용 → 사진 · 이름 순으로 쌓는다. 앞뒤 흰 섹션 사이에서 인용이 한 장의 슬라이드처럼 보인다. 상세 페이지 중간의 큰 전환점에.

### 12 라벨 칼럼 + 반쪽 인용 — 14islands, Dogstudio
```
────────────────────────────
L 기술          ··············
────────────────────────────
L 후기          ■■■■■■■■■■■■
                ■■■■■■■■■■■
                ■■■■■■■■■■■■
                ·· 이름, 회사
```
왼쪽 반에 라벨, 오른쪽 반에 인용. 사양 · 기술 · 크레딧 같은 '라벨 + 값' 줄과 같은 그리드를 그대로 쓴다. 인용을 정보 표의 한 줄처럼 차분하게 넣을 때.

### 13 출처 먼저 — Cuberto
```
    [                        ]
    ────────────────────────
    L 클라이언트   — 이름, 직함
      피드백      ■■■■■■■■■■■
                 ■■■■■■■■■■■
                 ■■■■■■
```
구분선 아래 왼쪽은 라벨, 오른쪽은 짧은 선 + 이름 · 직함이 먼저 오고 인용이 그 아래 따라온다. 누가 말했는지가 내용보다 중요할 때(유명 클라이언트, 실명 추천).

### 14 사진 2단 사이 인용 — Athletics
```
[              ][              ]
[              ][              ]
               [              ]
“■■■■■■■■■■■   [              ]
 ■■■■■■■■■■■   [              ]
 ■■■■■■
 출처
[                              ]
```
갭 없는 50:50 사진 줄에서 왼쪽은 가로 사진, 오른쪽은 세로로 긴 사진. 왼쪽 사진 아래 남는 자리에 인용을 내려 놓는다. 이미지가 주인공인 브랜드 페이지에서 글을 따로 떼지 않고 사진 사이에 넣을 때.

### 15 같은 크기 흐린 출처 → 숫자 — Fantasy
```
▓ L 성과 ·····················▓
▓ “                           ▓
▓ ■■■■■■■■■■■■■■■■■■■         ▓
▓ ■■■■■■■■■■■■■               ▓
▓ □□□□ □□□□ □□□□ (흐리게)     ▓
▓ ─────────────────────────── ▓
▓ 3번      40+       2배      ▓
```
어두운 섹션. 출처를 인용과 같은 크기로 이어 쓰되 흐리게 해서 한 문단처럼 읽히게 하고, 바로 아래 숫자 줄로 넘긴다. 인용이 성과 블록의 머리말 역할을 할 때.

### 16 본문 속 인용 카드 — thoughtbot, Halo Lab
```
         L 소제목
         ···············
      ┌──────────────────┐
      │ ■■■■■■■■■■■■■■  │
      │ ■■■■■■■■■■      │
      │ ( ) 이름 · 직함  │
      └──────────────────┘
         L 다음 소제목
```
본문 칼럼보다 조금 넓은 모서리 둥근 면 카드에 인용과 출처를 넣는다. 섹션과 섹션 사이 짧은 증언으로, 본문 흐름은 유지하면서 '다른 사람의 말'임을 면으로 구분할 때.

### 17 인터뷰 + 팀 크레딧 — 이모션
```
[                                  ]
PROJECT INTERVIEW
·················
·················       [         ]
·················       [  팀 사진 ]
DIRECTOR   이름         [         ]
PM         이름
L 관련 프로젝트
```
왼쪽 반에 영문 헤딩, PM 인터뷰 문단 하나(따옴표 없음), 바로 아래 역할 · 이름 크레딧을 이어 쓴다. 국내 케이스형 상세에서 클라이언트 인용 대신 만든 사람의 말로 마무리할 때.

---

## 3. 섞어 쓰는 변형

- **행잉 따옴표**: 여는 따옴표만 글줄 밖으로 내민다(Work & Co `text-indent:-.8rem`, AREA 17 `first-letter` 음수 여백, Athletics `hang-quote`, thoughtbot `hanging-punctuation`). 01 · 03 · 06 · 07 · 14 어디에나 얹을 수 있다.
- **인용 뒤 버튼**: 인용 바로 아래 '사이트 보기' 알약 버튼(Instrument). 인용이 라이브 링크의 근거가 된다.
- **인용 속 숫자**: 인용 문장 안에 핵심 수치를 넣는다(ustwo Peloton). 15처럼 숫자 줄을 따로 두지 않아도 성과가 전해진다.
- **어두운 챕터 반전**: 같은 인용 모양을 어두운 섹션에서 흰 글자로(ustwo 사용자 트윗, Fantasy 전체). 배치는 그대로, 색만 바뀐다.
- **목소리 섞기**: 한 페이지에 클라이언트 · 사용자 · 팀의 말을 함께 싣는다(ustwo The i Paper, AREA 17은 팀원, Halo Lab은 팀 리드). 출처 줄에 '사용성 테스트 참가자'처럼 사람의 종류를 적으면 이름 없이도 된다.
- **출처 앞 줄표**: '— 직함'(Wolff Olins), '이름 | 직함'(Bluecadet), '이름 / 직함'(Dogstudio). 출처 모양만 바꿔도 인상이 달라진다.
