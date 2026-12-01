# 홈페이지 히어로·스테이트먼트 문구 아카이브

- 작성일: 2026-11-27 (홈페이지 문구는 자주 바뀜. 이 날짜 기준)
- 범위: 문구를 확보한 에이전시 42곳 (해외 디지털 16 · 해외 브랜딩·광고 14 · 국내 12) + 문구 없이 시작하는 곳 10곳
- 목적: 첫 화면 큰 글자 헤드라인과 두 번째 섹션 스테이트먼트를 모아 두고, 문구를 짤 때 꺼내 보는 아이디에이션 자료로 쓴다.
- 수집 방법: 원본 HTML(curl)에서 h1~h3·히어로 클래스 추출. JS로만 그려지는 사이트는 크롬에서 렌더링한 뒤 글자 크기 32px 이상인 텍스트를 뽑아서 확인. 출처 줄에 방법을 적었다.
- 인용 규칙: 헤드라인·스테이트먼트는 **원문 그대로**. 대소문자·구두점·아포스트로피도 원문대로 두었다. 한 곳당 최대 2개, 각 15단어(국문 40자) 이하. 더 긴 문장은 앞부분만 원문으로 적고 `…` 뒤에 나머지를 요약했다. 화면 줄바꿈은 ` / `로 표시.
- 관련 문서: [에이전시 프로젝트 상세 페이지 리서치](agency-project-detail.md)

---

## 0. 한 장 요약

1. **히어로는 짧거나, 아예 길다.** 해외 히어로 26개 중 5단어 이하가 12개, 6~12단어가 10개, 13단어 넘는 긴 문장이 4개다. 중간 길이도 대부분 "우리는 무엇이다" 한 문장이다.
2. **짧은 구호 → 두 번째 섹션에서 정의.** 히어로를 2~4단어 구호로 쓰면, 두 번째 섹션에 `<회사> is a …` 또는 `We design and build …` 정의 문장을 큰 글자로 둔다 (Dogstudio, Fantasy, Huge, Ragged Edge, Koto). Lusion은 반대로 긴 정의가 먼저, 짧은 구호가 뒤다.
3. **동사는 make, build, create, design.** "We make …"가 제일 흔하다 (MetaLab, Huge, Hello Monday, Koto). 명령형도 있다 (Collins "Rewrite …", Fantasy "Lead by …", Moving Brands "Design …").
4. **마침표가 톤을 정한다.** 마침표로 끊으면 단호하다 (Huge "Hello.", Collins, Landor의 스타카토). 마침표가 없으면 라벨처럼 읽힌다 (Locomotive, Immersive Garden).
5. **줄바꿈이 디자인이다.** ustwo·Immersive Garden은 헤드라인을 단어마다 한 줄씩 4줄로 세운다. Huge는 마지막 단어 "people."만 한 줄에 떨어뜨린다.
6. **바뀌는 단어 하나.** 앞부분은 고정하고 끝 단어만 바뀌거나 쌓인다 (14islands, Hello Monday, Wolff Olins, Locomotive 프리로더).
7. **그래픽 짝은 네 가지다.** 풀스크린 영상·릴, WebGL 3D 오브젝트, 마키(흐르는 글자), 텍스트만. 3D 쪽은 문구가 짧거나 아예 없다 (Active Theory, Resn).
8. **국내는 영문 헤드라인 + 국문 서술문 짝.** 국문만 쓸 때는 2~3줄 `~합니다` 서술형이다 (이노션, 바이널씨). 대형 광고대행사는 캠페인 영상 슬라이더로 시작하고, 스테이트먼트는 아래로 내린다.
9. **문구가 없는 것도 선택이다.** Pentagram, Order, Porto Rocha, Base Design, BKID, studio fnt는 첫 화면이 작업 그리드다. 작업이 곧 문구다.

---

## 1. 문구 유형 9가지

각 유형 끝의 *온도 스튜디오 예시*는 이 저장소의 가상 에이전시(Ondo Studio)로 새로 쓴 문장이다. 원문이 아니다.

| # | 유형 | 구조 | 해당 사이트 | 온도 스튜디오 예시 |
|---|---|---|---|---|
| 1 | 정의형 | `<회사> is a <분야> studio …` / `We're a …` | Instrument, Clay, Manual, Unseen, AREA 17, Lusion, (두 번째 섹션) Dogstudio·Fantasy·Basic/Dept·Ragged Edge | *Ondo is a design studio for brands that want to be felt.* |
| 2 | 동사 선언 | `We make / build / create <목적어>` | Work & Co, MetaLab, Hello Monday, Droga5, Gretel, Huge, 이노션, 바이널씨 | *We make interfaces people want to touch.* |
| 3 | 명령·구호 (2~4단어) | `<동사> <목적어>.` | Collins, Fantasy, Moving Brands, Ragged Edge, Instrument의 Purpose | *Raise the temperature.* / *온도를 올리세요.* |
| 4 | 인사 | `Hello.` / `HI, WE ARE <회사>` | Huge, 크로스포인트, Koto | *Hello. We're Ondo.* |
| 5 | 도발·위트 | 금기어, 자기부정, 반전 | Dogstudio, Wieden+Kennedy, DesignStudio, JKR, TBWA코리아 | *A design studio that hates decoration.* |
| 6 | 카테고리 라벨 | 마침표 없는 명사구 | Locomotive, Immersive Garden, Design Bridge, 디엠씨미디어, 나스미디어, 디지털캠프 | *Brand & Interface Studio* |
| 7 | 스타카토 | `A. B. C.` 단어 세 개 | Landor (히어로·슬라이드 캡션), Fantasy의 큰 단어 리스트 | *Warm. Exact. Lasting.* |
| 8 | 대구 | `A will … / B will …` | DesignStudio (Further) | *Trends cool down. / Warmth stays.* / *유행은 식는다. / 온기는 남는다.* |
| 9 | 바뀌는 끝 단어 | 고정 앞부분 + 로테이팅·누적 단어 | 14islands, Hello Monday, Wolff Olins, Locomotive | *Design for / people · cities · tomorrow* |

### 문구 짤 때 체크

- 히어로는 **5단어 이하 구호** 아니면 **한 문장 정의** 둘 중 하나로 정한다. 둘 다 하려면 두 번째 섹션으로 나눈다.
- 줄바꿈 위치를 같이 정한다. 단어마다 끊을지, 마지막 단어만 떨어뜨릴지.
- 마침표를 찍을지 정한다. 찍으면 문장, 안 찍으면 라벨이 된다.
- 표기는 Sentence case가 기본이다. Title Case(Dogstudio, Lusion, Fantasy)나 전부 대문자(Landor, 크로스포인트, TBWA)는 성격이 강하다.
- 국문은 2~3줄, 영문 헤드라인 위나 아래에 국문 서술문을 짝으로 둔다.

---

## 2. 그래픽과의 짝

| 짝 | 어떻게 놓이나 | 사이트 |
|---|---|---|
| 풀스크린 영상·릴 | 영상 위에 흰 글자, 또는 영상이 히어로 전부이고 문구는 아래로 | Fantasy, 14islands, JKR, Koto, Basic/Dept ("Watch Reel" 원형 버튼), Wieden+Kennedy, 이노션, 제일기획, TBWA코리아 |
| WebGL 3D 오브젝트·월드 | 화면 가운데 3D, 글자는 작거나 없음, "scroll" 안내 | Lusion, Immersive Garden, ustwo, Unseen ("Drag to explore"), Ragged Edge, Active Theory, Resn |
| 마키 (흐르는 글자) | 거대한 문장이 가로로 흐름. TBWA코리아는 내비게이션 **위**에 148px 마키를 둔다 | TBWA코리아, Wolff Olins, Instrument, Huge (방사형 카드 마키), Collins (수상 연도 띠) |
| 추상 그래픽 | 선·점 같은 단순 도형이 움직이고, 글자는 작게 구석에 | 플러스엑스 (화면을 가로지르는 십자선), 디엠씨미디어 (컬러 점) |
| 글자 + 이미지 끼워넣기 | 큰 문장 줄 사이나 아래에 사진 | 이노션 (큰 문장 사이 이미지), 이모션 (헤드라인 아래 썸네일 3장) |
| 일러스트 | 손그림 캐릭터 아래 작은 문장 + 거대 세리프 단어 | Hello Monday |
| 풀블리드 워드마크 | 회사 이름이 화면 폭을 채움, 문장은 그 위에 작게 | 이노션 (INNOCEAN), Obys (OBYS) |
| 텍스트만 | 흰 배경 가운데 큰 문장, 영상이나 작업은 아래로 | Droga5, Gretel, Work & Co, Moving Brands |

---

## 3. 해외 디지털·인터랙티브 스튜디오 (16)

### Locomotive — 몬트리올
- **히어로** "Digital-first Design Agency"
- **두 번째** 없음 (바로 Featured work)
- **그래픽** 풀스크린 영상·캔버스. 프리로더에서 단어가 하나씩 쌓이고 이모지가 섞인 장난스러운 라벨이 붙는다.
- [locomotive.ca](https://locomotive.ca/en) · 원본 HTML

### Instrument — 포틀랜드
- **히어로** "We’re a digital-first design agency where creativity meets technology."
- **두 번째** "Shape / A better / Future." (Our Purpose, 3줄)
- **그래픽** 마키, 캐러셀, 로티. 산세리프와 세리프 이탤릭을 섞어 쓴다.
- [instrument.com](https://www.instrument.com/) · 원본 HTML

### Work & Co — 뉴욕
- **히어로** "We solve complex problems through design & technology"
- **두 번째** 없음 (언론 인용 후 뉴스)
- **그래픽** 없음. 텍스트로만 시작한다.
- [work.co](https://work.co/) · 원본 HTML

### Basic/Dept — LA
- **히어로** 문구 없음. 릴 영상 가운데 "WATCH REEL" 원형 버튼과 "BASIC/DEPT® 2010-∞" 라벨.
- **두 번째** "BASIC/DEPT® is a global branding and digital design agency building products, services, and eCommerce experiences…" 뒤는 문화적 가치를 기업 가치로 바꾼다는 내용
- **그래픽** 릴 영상 + 재생 시간 UI
- [basicagency.com](https://www.basicagency.com/) · 원본 HTML + 크롬

### ustwo — 런던
- **히어로** "Digital / products / people / stick with" (한 단어씩 4줄)
- **두 번째** "We design and build digital experiences with human / centred design and deep / technical expertise."
- **그래픽** WebGL 캔버스. 폰트는 ABC Diatype.
- [ustwo.com](https://ustwo.com/) · 원본 HTML

### Lusion — 브리스틀
- **히어로** "We create 3D visual storytelling and interactive web experiences that help brands stand out"
- **두 번째** "Bold Ideas, / Brought to Life"
- **그래픽** 3D WebGL 캔버스 + "scroll to explore". 긴 정의가 먼저, 짧은 구호가 뒤에 오는 역순 구조.
- [lusion.co](https://lusion.co/) · 원본 HTML

### Dogstudio — 브뤼셀
- **히어로** "We Make Good Shit"
- **두 번째** "Dogstudio is a multidisciplinary / creative studio at the intersection / of art, design and technology."
- **그래픽** 글자 단위로 쪼갠 split text 애니메이션, 쇼릴 링크
- [dogstudio.co](https://dogstudio.co/) · 원본 HTML

### Immersive Garden — 파리
- **히어로** "Innovative / digital / experiences / studio" (한 단어씩 4줄)
- **두 번째** "Transcend anything seen / or felt before by crafting / unparalleled experiences / for ambitious brands."
- **그래픽** WebGL 앱 + 로티. Helvetica Neue와 세리프(PS Times)를 섞어 쓴다.
- [immersive-g.com](https://immersive-g.com/) · 원본 HTML

### 14islands — 스톡홀름
- **히어로** "Design / Technology / &" — 뒤에 문구가 바뀌며 이어진다
- **두 번째** "Intelligent Products / from vision to launch" (로테이팅 3세트 중 하나. 나머지 둘도 같은 `명사구 / 수식구` 구조)
- **그래픽** 풀스크린 영상 + 스크롤 연동 캔버스, 글자 단위 split text
- [14islands.com](https://www.14islands.com/) · 원본 HTML (로테이팅 문구는 페이지 데이터에서 확인)

### Hello Monday — 코펜하겐·뉴욕
- **히어로** "We make digital (and magical)…" 작은 문장 아래 거대한 세리프 단어 "Experiences"
- **두 번째** 없음 (바로 프로젝트 목록)
- **그래픽** 손그림 캐릭터 일러스트. 큰 단어는 필터(Experiences / Branding / Platform)와 같은 말이라 바뀌는 단어로 추정.
- [hellomonday.com](https://hellomonday.com/) · 원본 HTML + 크롬

### MetaLab — 샌프란시스코
- **히어로** "We make / interfaces"
- **두 번째** 없음 (히어로 서브카피: 2006년부터 제품을 설계·개발해 왔다는 내용)
- **그래픽** 히어로 영상 + Hover / Drag 안내, 1~14 번호
- [metalab.com](https://www.metalab.com/) · 원본 HTML

### AREA 17 — 파리·뉴욕
- **히어로** "We partner with the world’s most influential organizations to realize their vision and achieve…" 뒤는 가장 큰 임팩트를 낸다는 내용 (문단 길이의 h1)
- **두 번째** "We’re consultants and craftspeople." 뒤는 브랜드·경험·기술을 통합한다는 내용
- **그래픽** 영상
- [area17.com](https://area17.com/) · 원본 HTML

### Huge — 브루클린
- **히어로** "Hello."
- **두 번째** "We make things that matter to / people." ("people."만 한 줄)
- **그래픽** 방사형 카드 마키, 영상 라이트박스
- [hugeinc.com](https://www.hugeinc.com/) · 원본 HTML

### Fantasy — 뉴욕
- **히어로** "Lead by Design"
- **두 번째** "Fantasy designs and builds digital products, / brand experiences, and intelligent systems."
- **그래픽** 풀스크린 히어로 영상. 아래로 서비스명을 한 단어씩 거대하게 쌓은 리스트.
- [fantasy.co](https://fantasy.co/) · 원본 HTML

### Unseen Studio — 브리스틀
- **히어로** "A brand, digital and motion studio creating / refreshingly unexpected ideas and striking visuals…" 뒤는 대담한 브랜드가 소음을 뚫게 돕는다는 내용 (인트로 화면 3줄)
- **두 번째** 없음 ("Drag to explore our world" 안내 + 선정 작업)
- **그래픽** WebGL 3D 월드 탐색, 로고를 한 글자씩 등장시킴, 소리 켜고 들어가기 선택
- [unseen.co](https://unseen.co/) · 원본 HTML

### Clay — 샌프란시스코
- **히어로** "Clay is a global branding and UX design agency"
- **두 번째** 없음 (서브카피: AI·디자인·기술을 섞어 디지털 경험을 만든다는 내용)
- **그래픽** 영상, 단어 단위 split text
- [clay.global](https://clay.global/) · 원본 HTML

---

## 4. 해외 브랜딩·광고 에이전시 (14)

### Collins — 샌프란시스코·뉴욕
- **히어로** "Rewrite your worth."
- **두 번째** "Eleven ways we help brands find and command their unique premium."
- **그래픽** 수상 연도가 반복되는 띠 (마키로 추정)
- [wearecollins.com](https://wearecollins.com/) · 원본 HTML

### Wolff Olins — 런던·뉴욕
- **히어로** 문구 없음. 풀블리드 작업 슬라이더로 시작.
- **두 번째** "We create transformative brands that move / businesses / people / and the / world forward" (끝 단어들이 따로 쪼개져 바뀌거나 흐름)
- **그래픽** 슬라이더, 마키. 높이 축이 있는 자체 가변 폰트, 행간 0.7.
- [wolffolins.com](https://wolffolins.com/) · 원본 HTML

### Manual — 샌프란시스코·시카고
- **히어로** "Manual is the brand studio for / ambitious ideas."
- **두 번째** "We help organizations tell the biggest story they can credibly claim, and stake…" 뒤는 세상에 자기 자리를 세운다는 내용
- **그래픽** 케이스 영상
- [manual.studio](https://manual.studio/) · 원본 HTML

### Mother Design — 런던·뉴욕·LA
- **히어로** 문구 없음. 작업 슬라이더로 시작.
- **두 번째** "We move brands and ideas forward by designing new worlds in five senses and four…" 뒤는 엄마처럼 파트너를 밀어준다는 비유
- **그래픽** 문장 중간 단어 몇 개를 따로 떼어 강조
- [motherdesign.com](https://www.motherdesign.com/) · 원본 HTML

### DesignStudio → Further — 런던
- **히어로** "Design will be commoditised. / Creativity will endure."
- **두 번째** 없음 (사명 변경 안내 원페이지)
- **그래픽** 영상
- [design.studio](https://www.design.studio/) · 원본 HTML

### Koto — 런던 등
- **히어로** "We’re Koto / The Creative Company"
- **두 번째** "We make ambitious ideas for ambitious brands." 뒤는 다섯 도시 사무소 소개
- **그래픽** 쇼릴 영상, 마키. 콘덴스드 산세리프 + 모노 대문자 라벨.
- [koto.com](https://koto.com/) · 원본 HTML

### Design Bridge and Partners (구 Superunion) — 런던 등
- **히어로** "Most awarded global / brand design agency"
- **두 번째** "We design brands with the power to move people"
- **그래픽** 없음. 폰트는 Sequel Sans.
- [designbridge.com](https://www.designbridge.com/) · 원본 HTML

### Ragged Edge — 런던
- **히어로** "Never be the same again"
- **두 번째** "Ragged Edge is a brand company for people who refuse to settle for average." 뒤는 다른 현실에 걸어 보라는 한 문장
- **그래픽** 영상 다수 + WebGL. 아래로 사례별 성과 숫자 카드.
- [raggededge.com](https://raggededge.com/) · 원본 HTML

### Gretel — 뉴욕
- **히어로** "We create clarity." 뒤는 전략과 디자인으로 목적과 소통을 명료하게 한다는 내용 (첫 화면이 이 한 문단뿐)
- **두 번째** 없음 (바로 새 작업 3건)
- **그래픽** 없음. 폰트는 Chivo.
- [gretelny.com](https://gretelny.com/) · 원본 HTML

### JKR (Jones Knowles Ritchie) — 런던·뉴욕
- **히어로** "If you remember only one thing about us, it’s Be Distinctive Everywhere."
- **두 번째** "Since 1990, we’ve helped brands be who they are, only more so."
- **그래픽** 릴 영상 위 흰 글자
- [jkrglobal.com](https://www.jkrglobal.com/) · 원본 HTML

### Landor — 런던 등
- **히어로** "World-leading brand specialists. / Consulting. Design. Experience."
- **두 번째** "EXPLOSIVE. EMOTIVE. EVOCATIVE." (작업 슬라이드 캡션. 슬라이드마다 바뀜)
- **그래픽** 프로젝트 슬라이더
- [landor.com](https://landor.com/) · 원본 HTML

### Moving Brands — 런던
- **히어로** "Design Tomorrow" (검은 배경 가운데, 아래 소개 문단)
- **두 번째** 확인 못 함
- **그래픽** 없음. 화살표 하나로 스크롤 유도.
- [movingbrands.com](https://movingbrands.com/) · 크롬

### Droga5 — 뉴욕
- **히어로** "We build and sustain the most influential brands of the 21st century." (가운데 정렬, 약 100px)
- **두 번째** 없음 (히어로 바로 아래 영상)
- **그래픽** 문장 아래 영상
- [droga5.com](https://droga5.com/) · 크롬

### Wieden+Kennedy — 포틀랜드 등
- **히어로** 문구 없음. 캠페인 영상 슬라이더, 왼쪽 아래에 캠페인 제목이 큰 글자 캡션으로.
- **두 번째** "We were founded as an ad agency that didn’t like advertising."
- **그래픽** 풀스크린 캠페인 영상
- [wk.com](https://www.wk.com/) · 크롬

---

## 5. 국내 (12)

### 이노션 — 서울
- **히어로** "새로운 경험을 설계하고 / 브랜드의 가능성을 바꿉니다." (작은 국문 2줄 아래 화면 폭을 채운 INNOCEAN 워드마크)
- **두 번째** "방대한 데이터와 기술, / 생각하지 못한 / 크리에이티브로 / 새로운 브랜드 경험을 만듭니다." (약 88px, 줄 사이에 이미지)
- **그래픽** 풀블리드 워드마크, 영상 썸네일. 아래로 매출 숫자 카운터.
- [innocean.com](https://www.innocean.com/) · 원본 HTML + 크롬

### 제일기획 — 서울
- **히어로** 문구 없음. 캠페인 영상 슬라이더로 시작.
- **두 번째** "Creating Connected Experiences That Matter" (글자가 아닌 SVG 이미지 타이포)
- **그래픽** 풀스크린 캠페인 영상
- [cheil.com](https://www.cheil.com/) · 원본 HTML

### 오길비 코리아 — 서울
- **히어로** "We Inspire Brands And People / To Impact The World"
- **두 번째** 없음
- **그래픽** 영상 배경으로 추정. 폰트는 Ogilvy Serif.
- [ogilvy.co.kr](https://www.ogilvy.co.kr/kr) · 원본 HTML

### 디엠씨미디어 — 서울
- **히어로** "Based on Data & Tech / Integrated Marketing Company"
- **두 번째** "마케팅 전 영역과 연결된 디엠씨미디어의 인사이트가 / 새로운 브랜드 경험을 만들어 …" 뒤는 고객 비즈니스의 성공으로 잇는다는 내용
- **그래픽** 가운데 점과 컬러 점들
- [dmcmedia.co.kr](https://www.dmcmedia.co.kr/) · 원본 HTML

### 디지털캠프 — 서울
- **히어로** "ALL-IN-ONE / digitalCAMP"
- **두 번째** "디지털캠프의 독자적인 기술로 / 파트너사의 모든 니즈를 ALL-IN-ONE으로 해결합니다."
- **그래픽** 로고 이미지
- [digitalcamp.co.kr](https://digitalcamp.co.kr/) · 원본 HTML

### 나스미디어 — 서울
- **히어로** "DATA INTELLIGENCE NO.1 / 디지털 마케팅 플랫폼 컴퍼니"
- **두 번째** "Our Value, / Goal and Vision"
- **그래픽** 뚜렷한 그래픽 없음
- [nasmedia.co.kr](https://www.nasmedia.co.kr/) · 원본 HTML

### 바이널씨 — 서울
- **히어로** "가장 / 쓸모 있는 경험을 / 디자인합니다"
- **두 번째** 없음 (25장짜리 슬라이드 홈)
- **그래픽** 작업 슬라이드 + 재생 버튼
- [vinylc.com](https://vinylc.com/) · WebFetch (줄바꿈은 재확인 필요)

### 디스트릭트 — 서울
- **히어로** 전시 로고 "O D Y S S E Y" (자간을 크게 벌린 이미지)
- **두 번째** "An Immersive Multisensory / Art Exhibition"
- **그래픽** 전시 키비주얼. 홈 전체가 진행 중인 전시 홍보라 시점에 따라 바뀐다.
- [dstrict.com](https://dstrict.com/) · 원본 HTML

### 크로스포인트 — 서울
- **히어로** "HI, WE ARE CROSSPOINT"
- **두 번째** 없음
- **그래픽** 확인 못 함. 폰트는 Helvetica Neue.
- [crosspoint.co.kr](https://crosspoint.co.kr/) · 원본 HTML

### 홍디자인 — 서울
- **히어로** "전시회 부스 디자인의 새로운 기준"
- **두 번째** "다양한 포트폴리오와 풍부한 경험"
- **그래픽** 배너 사진 슬라이드
- [hongdesign.co.kr](https://hongdesign.co.kr/) · 원본 HTML

### 이모션 — 서울
- **히어로** "By adding value to the experience" (빨간 글자 약 76px, 글자 단위 애니메이션)
- **두 번째** "We are digital experts who will make your business greater."
- **그래픽** 헤드라인 아래 작업 썸네일 3장, "Scroll to Explore"
- [emotion.co.kr](https://www.emotion.co.kr/) · 크롬

### 플러스엑스 — 서울
- **히어로** "Integrated / Brand eXperience / Solutions / for your Brand" (왼쪽 위 24px, 크지 않음)
- **두 번째** 확인 못 함
- **그래픽** 화면 한가운데를 가로지르는 거대한 십자선(+)이 주인공. 글자는 일부러 작게 두고 그래픽으로 크기를 낸다.
- [plus-ex.com](https://www.plus-ex.com/) · 크롬

### TBWA코리아 — 서울
- **히어로** "We Are The Disruption Company®" (내비게이션 위에서 흐르는 148px 마키)
- **두 번째** "WE DISRUPT" (히어로 영상 안의 노란 3단 타이포)
- **그래픽** 풀스크린 캠페인 영상 + 영상 속 거대 타이포
- [tbwakorea.com](https://tbwakorea.com/) · 크롬

---

## 6. 문구 없이 시작하는 곳 (10)

| 사이트 | 첫 화면 |
|---|---|
| [Pentagram](https://www.pentagram.com/) | 작업 그리드 |
| [Order](https://order.design/) | 작업 그리드 |
| [Porto Rocha](https://www.portorocha.com/) | 작업 리스트 |
| [Studio Dumbar](https://studiodumbar.com/) | 작업 그리드 + 영상 |
| [Base Design](https://www.basedesign.com/) | 프로젝트 인덱스 |
| [Obys](https://obys.agency/) | 왼쪽 위 거대 워드마크 + 가운데 세로 작업 캐러셀 + 왼쪽 프로젝트명 목록 |
| [Active Theory](https://activetheory.net/) | WebGL 3D 로고 월드, "Scroll down" |
| [Resn](https://resn.co.nz/) | 어두운 화면 가운데 3D 오브젝트 |
| [BKID](https://bkid.co/) | 작업 썸네일 캐러셀 |
| [studio fnt](https://studiofnt.com/) | 프로젝트 타이틀 그리드 |

---

## 7. 못 본 곳

| 사이트 | 이유 |
|---|---|
| 펜타브리드 | 회사 보안망에서 차단됨 |
| 슬로워크 | 인증서 만료, 블로그로 연결 |
| 일상의실천 | 접근 거부(403), 원본에 큰 문구 없음 |
| 포스트비주얼 | 접속 안 됨 |
| 현대HSAD | 404 |
| 더피프티원 | 오픈 예정 페이지 |
| Character | 접속 안 됨 |
| 돌고래유괴단 | 공식 도메인 못 찾음 |
| Mother London | 큰 헤드라인이 불분명해서 제외 |
