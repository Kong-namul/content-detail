#!/usr/bin/env python3
"""정적 검사: 상세 페이지 5종(A–E) + 레이아웃 라이브러리(layouts/) + 목록 페이지 4개.

실행
  python3 tools/check.py                전체 (공통 파일, A–E, 라이브러리 전체, 목록 4개)
  python3 tools/check.py cover          한 종류만 (+ 공통 파일). 유형 이름(blocks), blocks/cover, a-gallery 도 된다
  python3 tools/check.py cover 06-10    제작 중: 그 종류의 06~10 패턴만 본다. 아직 없는 이웃 패턴으로 가는
                                        페이저 링크는 봐주고, 순환·개수 검사는 건너뛴다
통과하면 "OK — N files checked" 와 exit 0, 아니면 오류 목록과 exit 1.

규칙 근거: docs/specs/2026-11-26-detail-pages-design.md, docs/specs/2026-11-27-layout-library-design.md,
작성법: docs/layout-pattern-guide.md
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ==========================================================================
# 레이아웃 라이브러리 등록부 (설계 2026-11-27-layout-library-design.md 1장)
# tools/catalog.py 도 이 표를 그대로 가져다 쓴다 (종류 순서 · 국문/영문 이름의 SSOT).
# ==========================================================================
CATEGORY_NAMES = {                       # 유형(탭) 폴더 -> (국문, 영문). 목록 페이지는 <폴더>.html
    "blocks": ("프로젝트 상세 블록", "Project blocks"),
    "home": ("홈페이지 섹션", "Homepage sections"),
    "about": ("회사 소개", "About"),
    "book": ("책", "Books"),
}
CATEGORIES = {                           # 유형 -> [(종류 폴더, 국문, 영문)] 목록에 나오는 순서
    "blocks": [
        ("cover", "커버", "Cover"),
        ("overview", "개요·메타", "Overview & meta"),
        ("narrative", "본문", "Narrative"),
        ("gallery", "이미지 갤러리", "Gallery"),
        ("results", "성과 숫자", "Results"),
        ("quote", "인용", "Quote"),
        ("credits", "크레딧·팀", "Credits"),
        ("next", "다음 프로젝트", "Next project"),
    ],
    "home": [
        ("hero", "히어로", "Hero"),
        ("intro", "인트로", "Intro"),
        ("services", "서비스·역량", "Services"),
        ("work", "작업 목록", "Work list"),
        ("stats", "숫자·성과", "Numbers"),
        ("clients", "클라이언트 로고", "Clients"),
        ("testimonials", "후기", "Testimonials"),
        ("cta", "CTA·문의", "Contact CTA"),
        ("footer", "푸터", "Footer"),
    ],
    "about": [
        ("team", "팀", "Team"),
        ("process", "일하는 방식", "Process"),
        ("history", "연혁", "History"),
        ("awards", "수상·언론", "Awards & press"),
        ("careers", "채용", "Careers"),
        ("office", "오피스", "Offices"),
    ],
    "book": [
        ("shelf", "책장", "Bookshelf"),
    ],
}
# 지금 반드시 있어야 하는 종류. 웨이브가 끝나면 여기에 (유형, 종류)를 더한다.
ACTIVE_KINDS = (
    ("blocks", "cover"), ("blocks", "overview"), ("blocks", "narrative"), ("blocks", "gallery"),
    ("blocks", "results"), ("blocks", "quote"), ("blocks", "credits"), ("blocks", "next"),
    ("home", "hero"), ("home", "intro"), ("home", "services"), ("home", "work"), ("home", "stats"),
    ("home", "clients"), ("home", "testimonials"), ("home", "cta"), ("home", "footer"),
    ("about", "team"), ("about", "process"), ("about", "history"), ("about", "awards"),
    ("about", "careers"), ("about", "office"),
    ("book", "shelf"),
)
MIN_PATTERNS = {"shelf": 8}   # 책장은 참고 사이트 하나(time&space Book Corner)를 뜯어 8개 (2026-12-16 사용자 결정)             # 종류별 최소 패턴 수. 없으면 DEFAULT_MIN
DEFAULT_MIN = 15
# 측정표 "측정 방법" 열이 생기기 전에 만든 페이지 (값 출처를 모르므로 지어내지 않고 열 없이 둔다)
METHOD_COLUMN_EXEMPT = {("home", "intro", f"{n:02d}") for n in range(1, 13)}

KIND_INDEX = {kind: cat for cat, kinds in CATEGORIES.items() for kind, _, _ in kinds}
KIND_NAMES = {kind: (ko, en) for kinds in CATEGORIES.values() for kind, ko, en in kinds}
TAB_PAGES = ["index.html", "blocks.html", "home.html", "about.html", "book.html"]
LIB = ROOT / "layouts"
PATTERN_FILE = re.compile(r"^(\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)(\.ko\.html|\.html|\.css)$")

FONT_LINKS = {
    "en": ["https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500;600;700&family=Instrument+Serif&display=swap"],
    "ko": ["https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500;600;700&family=Instrument+Serif&display=swap",
           "https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css"],
}
NOTES_HEADINGS = {
    "ko": ["도식", "실제 사이트 측정값", "참고 사이트", "쓸 때 주의"],
    "en": ["Diagram", "Measured on the real sites", "References", "Watch out"],
}
MEASURE_FIRST = {"ko": "사이트", "en": "Site"}
MEASURE_METHOD = {"ko": "측정 방법", "en": "Method"}
METHOD_VALUES = {"ko": {"브라우저", "원본 CSS", "추정"}, "en": {"Browser", "Source CSS", "Estimate"}}
DEMO_LABEL = {"ko": "재현", "en": "Demo"}
LIST_TEXT = {"ko": "목록", "en": "List"}
# 좌우 이동 화살표 <nav class="edge-nav"> 의 aria-label (2026-12-01)
EDGE_TEXT = {"ko": ("패턴 앞뒤 이동", "이전 패턴", "다음 패턴"),
             "en": ("Previous and next pattern", "Previous pattern", "Next pattern")}
# 왼쪽 위 뒤로 가기 <a class="edge-back"> 의 aria-label 앞부분 · 상세 페이지 목록 이름
BACK_TEXT = {"ko": "목록으로", "en": "Back to list"}
DETAIL_LIST_TEXT = {"ko": "상세 페이지", "en": "Detail pages"}
EDGE_DETAIL_TEXT = {"ko": ("상세 페이지 앞뒤 이동", "이전 상세 페이지", "다음 상세 페이지"),
                    "en": ("Previous and next detail page", "Previous detail page", "Next detail page")}

# ==========================================================================
# 상세 페이지 5종 (A–E)
# ==========================================================================
SCALE = {"72", "48", "32", "24", "22", "18", "14"}
REQUIRED_TOKENS = [
    "--fs-72", "--fs-48", "--fs-32", "--fs-24", "--fs-22", "--fs-18", "--fs-14",
    "--fs-body", "--fs-label", "--font-body", "--lh-body",
    "--bg", "--fg", "--fg-muted", "--line", "--ph-bg", "--ph-fg",
    "--shade", "--on-shade", "--dur-fade",   # 좌우 이동 화살표 .edge-nav (shared/base.css)
]
ALLOWED_EXTERNAL = ("https://fonts.googleapis.com", "https://fonts.gstatic.com", "https://cdn.jsdelivr.net")

# 스타일마다 언어별 페이지 두 개. links = 반드시 있어야 하는 링크 (같은 언어 순환 + 목록),
# switch = 상단 KOR | ENG 전환이 가리켜야 하는 같은 프로젝트의 다른 언어 파일.
STYLES = {
    "a-gallery": [
        {"page": "northmere-library.html", "lang": "en", "switch": "northmere-library.ko.html",
         "links": ["../b-chapter/tamo-bank.html"]},
        {"page": "northmere-library.ko.html", "lang": "ko", "switch": "northmere-library.html",
         "links": ["../b-chapter/tamo-bank.ko.html"]},
    ],
    "b-chapter": [
        {"page": "tamo-bank.html", "lang": "en", "switch": "tamo-bank.ko.html",
         "links": ["../c-dossier/fieldnote.html", "../index.html"]},
        {"page": "tamo-bank.ko.html", "lang": "ko", "switch": "tamo-bank.html",
         "links": ["../c-dossier/fieldnote.ko.html", "../index.html"]},
    ],
    "c-dossier": [
        {"page": "fieldnote.html", "lang": "en", "switch": "fieldnote.ko.html",
         "links": ["../d-longread/meridian-rail.html"]},
        {"page": "fieldnote.ko.html", "lang": "ko", "switch": "fieldnote.html",
         "links": ["../d-longread/meridian-rail.ko.html"]},
    ],
    "d-longread": [
        {"page": "meridian-rail.html", "lang": "en", "switch": "meridian-rail.ko.html",
         "links": ["../e-kr-case/onuljang.en.html"]},
        {"page": "meridian-rail.ko.html", "lang": "ko", "switch": "meridian-rail.html",
         "links": ["../e-kr-case/onuljang.html"]},
    ],
    "e-kr-case": [
        {"page": "onuljang.html", "lang": "ko", "switch": "onuljang.en.html",
         "links": ["../a-gallery/northmere-library.ko.html", "../d-longread/meridian-rail.ko.html",
                   "../index.html"]},
        {"page": "onuljang.en.html", "lang": "en", "switch": "onuljang.html",
         "links": ["../a-gallery/northmere-library.html", "../d-longread/meridian-rail.html",
                   "../index.html"]},
    ],
}

DISPLAY = {
    "--fs-display-0": "clamp(var(--fs-48), calc(24vw - 58px), 288px)",
    "--fs-display-1": "clamp(var(--fs-48), 8.5vw, 128px)",
    "--fs-display-2": "clamp(var(--fs-32), 6.4vw, 96px)",
}
DISPLAY_STYLES = {"layouts"}             # 디스플레이 토큰은 layouts/colors_and_type.css 에서만

errors = []
notes = []
checked_files = set()


def err(path, msg):
    errors.append(f"{path.relative_to(ROOT)}: {msg}")


def mark(path):
    checked_files.add(path)


# ==========================================================================
# HTML 파싱 (작은 트리)
# ==========================================================================
VOID_TAGS = {"meta", "link", "br", "img", "input", "hr", "source", "area", "base", "col", "embed",
             "param", "track", "wbr"}


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.children = tag, attrs, parent, []

    @property
    def classes(self):
        return self.attrs.get("class", "").split()

    def iter(self):
        yield self
        for c in self.children:
            if isinstance(c, Node):
                yield from c.iter()

    def text(self):
        raw = "".join(c if isinstance(c, str) else c.text() for c in self.children)
        return " ".join(raw.split())

    def find_all(self, tag=None, cls=None):
        return [n for n in self.iter() if n is not self and (tag is None or n.tag == tag)
                and (cls is None or cls in n.classes)]

    def find(self, tag=None, cls=None):
        found = self.find_all(tag, cls)
        return found[0] if found else None


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {}, None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        node = Node(tag, {k: (v or "") for k, v in attrs}, self.cur)
        self.cur.children.append(node)
        if tag not in VOID_TAGS:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, {k: (v or "") for k, v in attrs}, self.cur))

    def handle_endtag(self, tag):
        node = self.cur
        while node is not self.root and node.tag != tag:
            node = node.parent
        if node is not self.root:
            self.cur = node.parent

    def handle_data(self, data):
        self.cur.children.append(data)


_trees = {}


def parse_tree(path):
    if path not in _trees:
        t = Tree()
        t.feed(path.read_text(encoding="utf-8"))
        _trees[path] = t.root
    return _trees[path]


def parse_html(path):
    """시작 태그 (태그, 속성) 목록, 문서 순서."""
    return [(n.tag, n.attrs) for n in parse_tree(path).iter() if n.tag != "#root"]


# ==========================================================================
# CSS 검사
# ==========================================================================
def strip_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


COLOR_LITERAL = re.compile(r"#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?|oklch|oklab|lab|lch|color-mix)\(")
NAMED_COLOR = re.compile(
    r"(?:^|[;{\s])(?:color|background(?:-color)?|border(?:-[a-z-]+)?|outline(?:-color)?|fill|stroke|"
    r"text-decoration-color|box-shadow)\s*:[^;}]*(?<![\w-])(white|black|gray|grey|red|green|blue|purple|silver)(?![\w-])")
# (?<![\w-]) : var(--book-green) 같은 토큰 이름 속 단어는 색 이름이 아니다 (2026-12-16)
CSS_NAMED_COLORS = set("""
aliceblue antiquewhite aqua aquamarine azure beige bisque black blanchedalmond blue blueviolet brown burlywood
cadetblue chartreuse chocolate coral cornflowerblue cornsilk crimson cyan darkblue darkcyan darkgoldenrod darkgray
darkgreen darkgrey darkkhaki darkmagenta darkolivegreen darkorange darkorchid darkred darksalmon darkseagreen
darkslateblue darkslategray darkslategrey darkturquoise darkviolet deeppink deepskyblue dimgray dimgrey dodgerblue
firebrick floralwhite forestgreen fuchsia gainsboro ghostwhite gold goldenrod gray green greenyellow grey honeydew
hotpink indianred indigo ivory khaki lavender lavenderblush lawngreen lemonchiffon lightblue lightcoral lightcyan
lightgoldenrodyellow lightgray lightgreen lightgrey lightpink lightsalmon lightseagreen lightskyblue lightslategray
lightslategrey lightsteelblue lightyellow lime limegreen linen magenta maroon mediumaquamarine mediumblue
mediumorchid mediumpurple mediumseagreen mediumslateblue mediumspringgreen mediumturquoise mediumvioletred
midnightblue mintcream mistyrose moccasin navajowhite navy oldlace olive olivedrab orange orangered orchid
palegoldenrod palegreen paleturquoise palevioletred papayawhip peachpuff peru pink plum powderblue purple
rebeccapurple red rosybrown royalblue saddlebrown salmon sandybrown seagreen seashell sienna silver skyblue
slateblue slategray slategrey snow springgreen steelblue tan teal thistle tomato turquoise violet wheat white
whitesmoke yellow yellowgreen
""".split())


def check_font_sizes(path, css):
    for m in re.finditer(r"(?<![-\w])font-size\s*:\s*([^;}{]+)", css):
        val = m.group(1).strip().replace("!important", "").strip()
        if not (re.fullmatch(r"var\(--fs-[a-z0-9-]+\)", val) or val in ("inherit", "1em", "100%")):
            err(path, f"font-size must use var(--fs-*): '{val}'")
    for m in re.finditer(r"(?<![-\w])font\s*:\s*([^;}{]+)", css):
        val = m.group(1).strip()
        if val != "inherit" and re.search(r"\d", val) and "var(--fs-" not in val:
            err(path, f"font shorthand with a raw size: '{val}'")


def check_token_file(path, style):
    css = strip_comments(path.read_text(encoding="utf-8"))
    for m in re.finditer(r"(--fs-\d+)\s*:\s*([^;]+);", css):
        name, val = m.group(1), m.group(2).strip()
        num = name.split("-")[-1]
        if num not in SCALE:
            err(path, f"{name} is not on the type scale 72/48/32/24/22/18/14")
        if val != f"{num}px":
            err(path, f"{name} must equal {num}px, got '{val}'")
    for m in re.finditer(r"(--fs-[a-z][a-z0-9-]*)\s*:\s*([^;]+);", css):
        name, val = m.group(1), m.group(2).strip()
        if name in DISPLAY:
            if style not in DISPLAY_STYLES:
                err(path, f"{name} is only allowed in {sorted(DISPLAY_STYLES)}")
            elif re.sub(r"\s+", " ", val) != DISPLAY[name]:
                err(path, f"{name} must be '{DISPLAY[name]}', got '{val}'")
            continue
        if not re.fullmatch(r"var\(--fs-(\d+|display-[012])\)", val):
            err(path, f"role token {name} must point at var(--fs-NN) or var(--fs-display-N), got '{val}'")
    for token in REQUIRED_TOKENS:
        if not re.search(re.escape(token) + r"\s*:", css):
            err(path, f"missing required token {token}")
    check_font_sizes(path, css)
    mark(path)


SIZE_PROPS = (r"padding(?:-[a-z-]+)?|margin(?:-[a-z-]+)?|gap|row-gap|column-gap|inset(?:-[a-z-]+)?|"
              r"top|right|bottom|left|width|height|min-width|max-width|min-height|max-height|"
              r"grid-template-columns|grid-template-rows|grid-auto-rows|flex-basis|border-radius")
# 라이브러리(layouts/)는 크기 값이 들어갈 수 있는 속성을 더 넓게 본다
LIB_SIZE_PROPS = SIZE_PROPS + (
    r"|flex|text-indent|transform|translate|text-underline-offset|outline-offset|outline|"
    r"border(?:-[a-z-]+)?|scroll-margin(?:-[a-z-]+)?|scroll-padding(?:-[a-z-]+)?|column-width|columns|"
    r"grid-auto-columns|grid-template|grid|block-size|inline-size|min-block-size|max-block-size|"
    r"min-inline-size|max-inline-size|word-spacing|vertical-align|box-shadow|text-shadow|"
    r"background-position|background-size|object-position|perspective")
RAW_SIZE = re.compile(r"(?<![-\w])(" + SIZE_PROPS + r")\s*:\s*([^;}{]+)")
LIB_RAW_SIZE = re.compile(r"(?<![-\w])(" + LIB_SIZE_PROPS + r")\s*:\s*([^;}{]+)")
RAW_UNIT = re.compile(r"(?<![\w.-])(\d*\.?\d+)(px|em|rem|ch)\b")
LIB_RAW_UNIT = re.compile(r"(?<![\w.-])-?(\d*\.?\d+)(px|em|rem|ch)\b")   # 음수도 잡는다


def check_raw_sizes(path, css, library=False):
    """간격·폭·높이·행간·자간은 토큰으로. 예외: 1px·2px 선, 0, %, vw/vh, calc 안의 토큰 연산.
    @media / @container 조건은 var()를 못 쓰므로 검사에서 뺀다."""
    css = re.sub(r"@(media|container|supports)[^{]*\{", "{", css)
    size_re, unit_re = (LIB_RAW_SIZE, LIB_RAW_UNIT) if library else (RAW_SIZE, RAW_UNIT)
    for m in size_re.finditer(css):
        prop, val = m.group(1), m.group(2)
        for u in unit_re.finditer(val):
            num = float(u.group(1))
            if u.group(2) == "px" and num <= 2:
                continue
            err(path, f"raw {prop} value '{u.group(0)}' — use a token (--space-*, --measure-*, …)"
                      + (" or a size variable in the top .pat { } block" if library else ""))
    for m in re.finditer(r"(?<![-\w])line-height\s*:\s*([^;}{]+)", css):
        val = m.group(1).strip()
        if not (val.startswith("var(--lh-") or val in ("inherit", "normal")):
            err(path, f"raw line-height '{val}' — use a --lh-* token")
    for m in re.finditer(r"(?<![-\w])letter-spacing\s*:\s*([^;}{]+)", css):
        val = m.group(1).strip()
        if not (val.startswith("var(--ls-") or val in ("0", "inherit", "normal")):
            err(path, f"raw letter-spacing '{val}' — use a --ls-* token")


def check_component_css(path, strict_sizes=True, library=False):
    raw = path.read_text(encoding="utf-8")
    if raw.count("/*") != raw.count("*/"):
        err(path, f"unclosed CSS comment ({raw.count('/*')} '/*' vs {raw.count('*/')} '*/') — the rules after it are silently ignored")
    css = strip_comments(raw)
    for m in COLOR_LITERAL.finditer(css):
        err(path, f"raw color literal '{m.group(0)}' — use a token from colors_and_type.css")
    for m in NAMED_COLOR.finditer(css):
        err(path, f"named color '{m.group(1)}' — use a token")
    if re.search(r"--fs-\d+\s*:", css):
        err(path, "type scale tokens belong in colors_and_type.css")
    check_font_sizes(path, css)
    if strict_sizes:
        check_raw_sizes(path, css, library)
    mark(path)
    return css


def css_rules(css):
    """(감싼 @규칙들, 머리말, 본문) 목록. @media/@supports/@container/@layer 안쪽 규칙도 펼친다.
    @keyframes 같은 블록은 머리말이 @… 인 한 덩어리로, `@import …;` 같은 문장은 본문 None 으로 준다."""
    out, stack, i, start, n = [], [], 0, 0, len(css)
    while i < n:
        ch = css[i]
        if ch == "{":
            prelude = css[start:i].strip()
            if re.match(r"@(media|supports|container|layer)\b", prelude):
                stack.append(prelude)
                i += 1
                start = i
                continue
            depth, j = 1, i + 1
            while j < n and depth:
                depth += {"{": 1, "}": -1}.get(css[j], 0)
                j += 1
            out.append((tuple(stack), prelude, css[i + 1:j - 1]))
            i = start = j
            continue
        if ch == "}":
            if stack:
                stack.pop()
            i += 1
            start = i
            continue
        if ch == ";":
            stmt = css[start:i].strip()
            if stmt:
                out.append((tuple(stack), stmt, None))
            i += 1
            start = i
            continue
        i += 1
    return out


def declarations(body):
    for part in body.split(";"):
        if ":" in part:
            prop, val = part.split(":", 1)
            yield prop.strip(), val.strip()


def split_selectors(prelude):
    parts, depth, cur = [], 0, ""
    for ch in prelude:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(cur.strip())
            cur = ""
        else:
            cur += ch
    parts.append(cur.strip())
    return [p for p in parts if p]


def value_words(val):
    val = re.sub(r"\"[^\"]*\"|'[^']*'", " ", val)            # 문자열 (content: "…")
    val = re.sub(r"var\(--[\w-]+", " ", val)                  # 토큰 이름
    return re.findall(r"(?<![\w-])[a-zA-Z]+(?![\w-])", val)


PAT_FORBIDDEN = ("--fs", "--lh", "--ls", "--font", "--fw", "--color", "--bg", "--fg")
PAT_VALUE = re.compile(
    r"^(?:\s|[-+*/(),]|\d*\.?\d+(?:px|em|rem|%|vw|vh|svh|lvh|dvh|vmin|vmax|ch|fr|deg)?|"
    r"var\(--[a-z0-9-]+\)|calc|clamp|min|max|minmax|repeat|auto|none|min-content|max-content|fit-content)+$")


def token_names():
    path = LIB / "colors_and_type.css"
    if not path.exists():
        return set()
    return set(re.findall(r"(--[\w-]+)\s*:", strip_comments(path.read_text(encoding="utf-8"))))


def check_library_css(path, css, modifier=None):
    """layouts/ CSS 추가 규칙. modifier 가 있으면 패턴 CSS (선택자는 모두 .<종류>--NN 으로 시작,
    사용자 정의 변수는 맨 위 .pat { } 한 블록에만, 그 값은 크기만)."""
    rules = css_rules(css)
    tokens = token_names()
    for idx, (stack, prelude, body) in enumerate(rules):
        if body is None or prelude.startswith("@"):
            at = prelude.split()[0] if prelude else "@"
            if not (modifier and at in ("@keyframes", "@-webkit-keyframes") and body is not None):
                err(path, f"'{at}' is not allowed in library CSS (fonts and tokens come from colors_and_type.css)")
            continue
        is_pat = modifier and idx == 0 and not stack and prelude == ".pat"
        if modifier and not is_pat:
            if re.search(r"(?<![\w-])\.pat(?![\w-])", prelude):
                err(path, f"only one .pat {{ }} block is allowed, as the very first rule: '{prelude}'")
            for sel in split_selectors(prelude):
                if not re.match(re.escape("." + modifier) + r"(?![\w-])", sel):
                    err(path, f"selector '{sel}' must start with .{modifier} (pattern CSS styles only its own section)")
        for prop, val in declarations(body):
            if prop.startswith("--"):
                if not is_pat:
                    where = "the top .pat { } block" if modifier else "colors_and_type.css"
                    err(path, f"custom property {prop} is only allowed in {where}")
                    continue
                if prop.startswith(PAT_FORBIDDEN):
                    err(path, f".pat variable {prop}: colours, fonts, sizes of type, line-height and "
                              f"letter-spacing come from colors_and_type.css only")
                elif prop in tokens:
                    err(path, f".pat must not redefine the shared token {prop}")
                elif not PAT_VALUE.match(val):
                    err(path, f".pat variable {prop} must hold a size (px, %, vw, em, fr, var(), calc() …), got '{val}'")
                continue
            if is_pat:
                err(path, f".pat {{ }} may only declare size variables (--name: value), not '{prop}'")
            if prop == "font-weight" and not re.fullmatch(r"var\(--fw-[a-z]+\)|inherit", val):
                err(path, f"font-weight must use var(--fw-*): '{val}'")
            if prop == "font-family" and not re.fullmatch(r"var\(--font-[a-z]+\)|inherit", val):
                err(path, f"font-family must use var(--font-*): '{val}'")
            if prop == "opacity" and val not in ("0", "1"):
                err(path, f"opacity '{val}' makes a new grey — use --fg-muted / --ph-fg etc.")
            for word in value_words(val):
                if word.lower() in CSS_NAMED_COLORS:
                    err(path, f"named color '{word}' in {prop} — use a token")


# ==========================================================================
# 링크 · 페이지 공통
# ==========================================================================
versions = {}      # 로컬 CSS/JS -> {?v= 값: {페이지}}


def check_links(path, tags, allow_refs=False, tolerate_missing=None):
    """tolerate_missing(target) 이 참이면 그 로컬 링크는 아직 없어도 된다 (제작 중 이웃 패턴)."""
    hrefs = set()
    for tag, attrs in tags:
        for attr in ("href", "src"):
            url = attrs.get(attr)
            if url is None or url == "" or url.startswith("#"):
                continue
            if url.startswith(("mailto:", "tel:")):
                if tag == "a":
                    err(path, f"<a> must not point at a real address: {url} (use href=\"#\")")
                continue
            if url.startswith(("http://", "https://", "//")):
                if tag == "a":
                    if allow_refs and "ref__link" in attrs.get("class", "").split() \
                            and "noopener" in attrs.get("rel", "").split():
                        continue
                    err(path, f"<a> must not point at a real domain: {url} (use href=\"#\")")
                elif not url.startswith(ALLOWED_EXTERNAL):
                    err(path, f"external resource not allowed: {url}")
                continue
            clean = url.split("#")[0]
            local = clean.split("?")[0]
            target = (path.parent / local).resolve()
            if not target.exists() and not (tolerate_missing and tolerate_missing(target)):
                err(path, f"broken link: {url}")
            if tag in ("link", "script") and local.endswith((".css", ".js")):
                m = re.search(r"\?v=([^&#]+)", clean)
                if not m:
                    err(path, f"local {local} must carry a ?v= cache version")
                else:
                    versions.setdefault(target, {}).setdefault(m.group(1), set()).add(path)
            if tag == "a":
                hrefs.add(local)
    return hrefs


def check_switch(path, tags, lang, switch):
    """언어 전환: 같은 폴더의 다른 언어 파일로 가는 <a hreflang="…">, <head>의 rel=alternate."""
    other = "ko" if lang == "en" else "en"
    links = [a for t, a in tags if t == "a" and a.get("href", "").split("?")[0] == switch]
    if not links:
        err(path, f"missing KOR | ENG switch link to {switch}")
    elif not any(a.get("hreflang") == other for a in links):
        err(path, f"switch link to {switch} needs hreflang=\"{other}\"")
    if not any(t == "link" and a.get("rel") == "alternate" and a.get("hreflang") == other
               and a.get("href", "").split("?")[0] == switch for t, a in tags):
        err(path, f"<head> needs <link rel=\"alternate\" hreflang=\"{other}\" href=\"{switch}\">")
    if lang == "ko":
        fonts = [a.get("href", "") for t, a in tags if t == "link" and "stylesheet" in a.get("rel", "")]
        if not any("pretendard" in f.lower() for f in fonts):
            err(path, "Korean page must load Pretendard (jsDelivr) for Hangul")


def check_placeholders(path, tags):
    for tag, attrs in tags:
        style_attr = attrs.get("style", "")
        if re.search(r"font|color|background", style_attr):
            err(path, f"inline style hardcodes design values on <{tag}>: '{style_attr}'")
        classes = attrs.get("class", "").split()
        if "ph" in classes:
            if attrs.get("role") != "img" or not attrs.get("aria-label"):
                err(path, f"placeholder .ph needs role=\"img\" and aria-label (classes: {classes})")
            if not any(c.startswith("r-") for c in classes) and "ph--fill" not in classes:
                err(path, f"placeholder .ph needs a ratio class r-* (classes: {classes})")


def local_sheets(tags):
    return [a.get("href", "").split("?")[0] for t, a in tags
            if t == "link" and "stylesheet" in a.get("rel", "") and not a.get("href", "").startswith("http")]


def check_edge_back(path, root, href, label):
    """왼쪽 위 모서리 뒤로 가기 (shared/base.css .edge-back). 목록 페이지로 간다."""
    backs = root.find_all("a", "edge-back")
    if len(backs) != 1:
        err(path, f"needs exactly one <a class=\"edge-back\" href=\"{href}\"> (top-left back to the list)")
        return
    a = backs[0]
    if a.attrs.get("href") != href:
        err(path, f"edge-back must point at {href}, got '{a.attrs.get('href')}'")
    if a.attrs.get("aria-label") != label:
        err(path, f"edge-back aria-label must be '{label}'")
    if a.text() != "↖":
        err(path, "edge-back must contain only <span aria-hidden=\"true\">↖</span>")


def check_page(style, cfg):
    path = ROOT / style / cfg["page"]
    tags = parse_html(path)
    html_attrs = next((a for t, a in tags if t == "html"), {})
    if html_attrs.get("lang") != cfg["lang"]:
        err(path, f"<html lang> must be '{cfg['lang']}'")

    expected = ["../shared/base.css", "colors_and_type.css", "components.css"]
    normalized = [s[2:] if s.startswith("./") else s for s in local_sheets(tags)]
    if normalized != expected:
        err(path, f"local stylesheets must be exactly {expected} in that order, got {normalized}")

    check_placeholders(path, tags)
    hrefs = check_links(path, tags)
    for link in cfg["links"]:
        if link not in hrefs:
            err(path, f"missing required link to {link}")
    check_switch(path, tags, cfg["lang"], cfg["switch"])

    # 왼쪽 위 뒤로 가기: 첫 탭 목록으로
    check_edge_back(path, parse_tree(path), "../index.html",
                    f"{BACK_TEXT[cfg['lang']]}: {DETAIL_LIST_TEXT[cfg['lang']]}")

    # 좌우 이동 화살표: 상세 페이지 템플릿 A→E 순서, 같은 언어 안에서 끝 ↔ 처음 순환
    order = [(st, c["page"]) for st, cfgs in STYLES.items() for c in cfgs if c["lang"] == cfg["lang"]]
    idx = order.index((style, cfg["page"]))
    edge = parse_tree(path).find("nav", "edge-nav")
    texts = EDGE_DETAIL_TEXT[cfg["lang"]]
    if edge is None:
        err(path, "missing <nav class=\"edge-nav\"> (left/right arrows, see shared/base.css)")
    else:
        if edge.attrs.get("aria-label") != texts[0]:
            err(path, f"edge-nav aria-label must be '{texts[0]}'")
        for cls, step, label, arrow in (("prev", -1, texts[1], "←"), ("next", 1, texts[2], "→")):
            st, pg = order[(idx + step) % len(order)]
            a = edge.find("a", f"edge-nav__{cls}")
            if a is None:
                err(path, f"edge-nav needs <a class=\"edge-nav__{cls}\">")
                continue
            if a.attrs.get("href") != f"../{st}/{pg}":
                err(path, f"edge-nav__{cls} must point at ../{st}/{pg}, got '{a.attrs.get('href')}'")
            if not a.attrs.get("aria-label", "").startswith(f"{label}: "):
                err(path, f"edge-nav__{cls} aria-label must start with '{label}: '")
            if a.text() != arrow:
                err(path, f"edge-nav__{cls} must contain only <span aria-hidden=\"true\">{arrow}</span>")

    if style == "b-chapter":
        chapters = [a for t, a in tags if t == "section" and "data-chapter" in a]
        if len(chapters) != 7:
            err(path, f"expected 7 section[data-chapter], found {len(chapters)}")
        for a in chapters:
            if not a.get("id"):
                err(path, f"chapter '{a.get('data-chapter')}' needs an id")
        scripts = [a.get("src", "").split("?")[0] for t, a in tags if t == "script"]
        if "chapter-nav.js" not in scripts:
            err(path, "chapter-nav.js is not loaded")
    if style == "c-dossier":
        css = (ROOT / style / "colors_and_type.css").read_text(encoding="utf-8")
        for token in ("--brand", "--on-brand"):
            if not re.search(re.escape(token) + r"\s*:", css):
                err(ROOT / style / "colors_and_type.css", f"missing {token}")
        body = next((a for t, a in tags if t == "body"), {})
        client = body.get("data-client")
        if not client:
            err(path, "<body> needs data-client=\"…\" to pick a client brand colour")
        elif f'[data-client="{client}"]' not in css:
            err(path, f"no [data-client=\"{client}\"] block in colors_and_type.css")
    mark(path)


class Skeleton(HTMLParser):
    """body 안 요소의 (태그.클래스) 순서. .lang-switch 안쪽은 언어마다 다르므로 뺀다."""

    def __init__(self):
        super().__init__()
        self.seq, self.in_body, self.skip, self.stack = [], False, 0, []

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "body":
            self.in_body = True
            return
        if not self.in_body:
            return
        classes = a.get("class", "").split()
        entering_skip = "lang-switch" in classes
        if not self.skip:
            self.seq.append(".".join([tag] + sorted(classes)))
        if tag not in VOID_TAGS:
            self.stack.append(entering_skip)
            if entering_skip:
                self.skip += 1

    def handle_endtag(self, tag):
        if self.in_body and tag not in VOID_TAGS and self.stack:
            if self.stack.pop():
                self.skip -= 1


def check_pair_parity(first, second):
    """같은 내용의 국문/영문 파일은 마크업 골격이 같아야 한다 (글자만 다름, <br> 위치까지 같음)."""
    seqs = []
    for p in (first, second):
        s = Skeleton()
        s.feed(p.read_text(encoding="utf-8"))
        seqs.append(s.seq)
    a, b = seqs
    if a != b:
        i = next((k for k in range(min(len(a), len(b))) if a[k] != b[k]), min(len(a), len(b)))
        err(second, f"markup skeleton differs from {first.name} at element #{i}: "
                    f"{a[i:i + 3]} vs {b[i:i + 3]} ({len(a)} vs {len(b)} elements)")


def check_parity(style, pages):
    seen = set()
    for cfg in pages:
        if cfg["page"] in seen:
            continue
        pair = next((c for c in pages if c["page"] == cfg["switch"]), None)
        if pair is None:
            continue
        seen.update([cfg["page"], pair["page"]])
        paths = [ROOT / style / cfg["page"], ROOT / style / pair["page"]]
        if all(p.exists() for p in paths):
            check_pair_parity(*paths)


# ==========================================================================
# 레이아웃 라이브러리 패턴
# ==========================================================================
def discover_patterns(cat, kind):
    """layouts/<유형>/<종류>/ 의 패턴 [(NN, "NN-slug")] (NN 순)과 문제 [(경로, 메시지)]."""
    folder = LIB / cat / kind
    problems, groups = [], {}
    if not folder.is_dir():
        return [], problems
    for p in sorted(folder.iterdir()):
        if p.name.startswith("."):
            continue
        m = PATTERN_FILE.match(p.name)
        if not m or not p.is_file():
            problems.append((p, "unexpected file — a kind folder holds only NN-slug.html, NN-slug.ko.html, NN-slug.css"))
            continue
        groups.setdefault((m.group(1), m.group(2)), set()).add(m.group(3))
    patterns, seen_nn = [], {}
    for (nn, slug), exts in sorted(groups.items()):
        for ext in (".html", ".ko.html", ".css"):
            if ext not in exts:
                problems.append((folder / f"{nn}-{slug}{ext}", "missing — every pattern needs .html, .ko.html and .css"))
        if nn == "00":
            problems.append((folder / f"{nn}-{slug}.html", "pattern numbers start at 01"))
        if nn in seen_nn:
            problems.append((folder / f"{nn}-{slug}.html", f"number {nn} is already used by {nn}-{seen_nn[nn]}"))
            continue
        seen_nn[nn] = slug
        if exts >= {".html", ".ko.html", ".css"}:
            patterns.append((nn, f"{nn}-{slug}"))
    return patterns, problems


def h1_name(path, kind, lang):
    """<h1 class="page-title">종류 NN 이름</h1> 에서 (NN, 이름). 형식이 다르면 None."""
    if not path.exists():
        return None
    h1 = parse_tree(path).find("h1", "page-title")
    if h1 is None:
        return None
    m = re.fullmatch(re.escape(KIND_NAMES[kind][0 if lang == "ko" else 1]) + r" (\d{2}) (.+)", h1.text())
    return (m.group(1), m.group(2)) if m else None


def check_measure(path, table, lang, need_method):
    rows = table.find_all("tr")
    if len(rows) < 2:
        err(path, "measure table needs a header row and at least one site row")
        return
    head = [c.text() for c in rows[0].children if isinstance(c, Node) and c.tag in ("th", "td")]
    if not head or head[0] != MEASURE_FIRST[lang]:
        err(path, f"measure table: first column must be '{MEASURE_FIRST[lang]}', got {head[:1]}")
    has_method = bool(head) and head[-1] == MEASURE_METHOD[lang]
    if need_method and not has_method:
        err(path, f"measure table: last column must be '{MEASURE_METHOD[lang]}' "
                  f"({' / '.join(sorted(METHOD_VALUES[lang]))})")
    for tr in rows[1:]:
        cells = [c for c in tr.children if isinstance(c, Node) and c.tag in ("th", "td")]
        if len(cells) != len(head):
            err(path, f"measure row '{cells[0].text() if cells else ''}' has {len(cells)} cells, header has {len(head)}")
            continue
        if cells[0].tag != "th" or cells[0].attrs.get("scope") != "row":
            err(path, "measure rows start with <th scope=\"row\">site name</th>")
        if has_method:
            parts = [p.strip() for p in re.split(r"[·,/]", cells[-1].text()) if p.strip()]
            if not parts or any(p not in METHOD_VALUES[lang] for p in parts):
                err(path, f"measure method '{cells[-1].text()}' must be one of "
                          f"{' / '.join(sorted(METHOD_VALUES[lang]))}")


def check_pattern_page(cat, kind, nn, slug, lang, patterns, draft):
    folder = LIB / cat / kind
    suffix = ".ko.html" if lang == "ko" else ".html"
    path = folder / f"{slug}{suffix}"
    switch = f"{slug}{'.html' if lang == 'ko' else '.ko.html'}"
    cat_name = CATEGORY_NAMES[cat][0 if lang == "ko" else 1]
    kind_name = KIND_NAMES[kind][0 if lang == "ko" else 1]
    root = parse_tree(path)
    tags = parse_html(path)
    list_href = f"../../../{cat}.html#{kind}"

    html_attrs = next((a for t, a in tags if t == "html"), {})
    if html_attrs.get("lang") != lang:
        err(path, f"<html lang> must be '{lang}'")
    expected = ["../../../shared/base.css", "../../colors_and_type.css", "../../components.css", f"{slug}.css"]
    if local_sheets(tags) != expected:
        err(path, f"local stylesheets must be exactly {expected} in that order, got {local_sheets(tags)}")
    external = [a.get("href", "") for t, a in tags
                if t == "link" and "stylesheet" in a.get("rel", "") and a.get("href", "").startswith("http")]
    if external != FONT_LINKS[lang]:
        err(path, f"font stylesheets must be exactly {FONT_LINKS[lang]}, got {external}")
    for tag, attrs in tags:
        if tag in ("style", "script", "img", "video", "picture", "iframe", "object", "embed", "canvas"):
            err(path, f"<{tag}> is not allowed in pattern pages (layout in the pattern CSS, media as .ph placeholders)")
        if "style" in attrs:
            err(path, f"inline style on <{tag}> — put it in {slug}.css")
        for c in attrs.get("class", "").split():
            m = re.fullmatch(r"([a-z]+)--(\d{2})", c)
            if m and m.group(1) in KIND_NAMES and c != f"{kind}--{nn}":
                err(path, f"class '{c}' belongs to another pattern (this page is {kind}--{nn})")
    check_placeholders(path, tags)

    def sibling_pending(target):
        return draft and target.parent == folder.resolve() and PATTERN_FILE.match(target.name) is not None

    hrefs = check_links(path, tags, allow_refs=True, tolerate_missing=sibling_pending)
    if f"../../../{cat}.html" not in hrefs:
        err(path, f"missing required link to ../../../{cat}.html (#{kind})")
    check_switch(path, tags, lang, switch)

    # 상단 바는 없다 (2026-12-01): 언어 전환은 오른쪽 위에 떠 있고, 패턴 이름은 왼쪽 위 뒤로 가기 옆 h1
    if root.find("header", "bar") is not None:
        err(path, "the top bar <header class=\"bar\"> was removed — use <p class=\"lang-switch lang-switch--float\"> and <h1 class=\"page-title\">")
    if root.find("p", "lang-switch--float") is None:
        err(path, "needs <p class=\"lang-switch lang-switch--float\"> (top-right language switch)")
    h1s = root.find_all("h1")
    name = h1_name(path, kind, lang)
    if len(h1s) != 1 or set(h1s[0].classes) != {"page-title"}:
        err(path, "exactly one <h1 class=\"page-title\"> (first in <main>, shown next to the top-left back corner)")
    elif name is None or name[0] != nn:
        err(path, f"h1 must read '{kind_name} {nn} <pattern name>', got '{h1s[0].text()}'")
    else:
        title = root.find("title")
        want = f"{kind_name} {nn} {name[1]} — {cat_name}"
        if title is None or title.text() != want:
            err(path, f"<title> must be '{want}', got '{title.text() if title else ''}'")

    # 재현 영역
    demos = root.find_all("section", "demo")
    pats = root.find_all(cls="pat")
    if len(demos) != 1:
        err(path, "exactly one <section class=\"demo pat\">")
    else:
        demo = demos[0]
        if "pat" not in demo.classes or len(pats) != 1:
            err(path, "the .demo section carries class=\"pat\" (and nothing else does)")
        if demo.attrs.get("aria-label") != DEMO_LABEL[lang]:
            err(path, f"demo section needs aria-label=\"{DEMO_LABEL[lang]}\"")
        for n in demo.iter():
            if re.fullmatch(r"h[1-6]", n.tag):
                err(path, f"no headings inside the demo (<{n.tag}>) — use <p>/<span> with classes")
            if n.tag == "a" and n.attrs.get("href") != "#":
                err(path, f"demo links use href=\"#\", got '{n.attrs.get('href')}'")
            if n.tag == "form" and n.attrs.get("action", "#") != "#":
                err(path, "demo forms must not submit anywhere (action=\"#\" or none)")
        roots = demo.find_all(cls=f"{kind}--{nn}")
        if len(roots) != 1:
            err(path, f"the demo needs exactly one pattern root with class \"sec {kind} {kind}--{nn}\", found {len(roots)}")
        elif not {"sec", kind} <= set(roots[0].classes):
            err(path, f"pattern root must have classes \"sec {kind} {kind}--{nn}\", got {roots[0].classes}")

    # 노트
    notes_sec = root.find("section", "notes")
    inner = notes_sec.find("div", "notes__inner") if notes_sec else None
    if inner is None:
        err(path, "missing <section class=\"notes\"><div class=\"notes__inner\">")
    else:
        if inner.find("p", "notes__lead") is None:
            err(path, "notes need <p class=\"notes__lead\"> (when to use it)")
        heads = [h.text() for h in inner.find_all("h2", "notes__h")]
        if heads != NOTES_HEADINGS[lang]:
            err(path, f"notes headings must be {NOTES_HEADINGS[lang]} in that order, got {heads}")
        svg = inner.find("svg", "diagram")
        if svg is None:
            err(path, "missing <svg class=\"diagram\">")
        else:
            # HTMLParser 는 속성 이름을 소문자로 준다 (viewBox -> viewbox)
            if not svg.attrs.get("viewbox") or svg.attrs.get("role") != "img" or not svg.attrs.get("aria-label"):
                err(path, "diagram svg needs viewBox, role=\"img\" and an aria-label describing the layout")
            for n in svg.find_all():
                if n.tag not in ("rect", "circle", "ellipse", "polygon", "g", "title"):
                    err(path, f"diagram uses <{n.tag}> — draw with rect (circle/ellipse/polygon if needed)")
                bad = [a for a in ("fill", "stroke", "style", "color") if a in n.attrs]
                if bad:
                    err(path, f"diagram <{n.tag}> sets {bad} — colour comes from the dg-* classes")
                if n.tag in ("rect", "circle", "ellipse", "polygon") and \
                        not [c for c in n.classes if c in ("dg-label", "dg-text", "dg-sub", "dg-media")]:
                    err(path, f"diagram <{n.tag}> needs one of dg-label / dg-text / dg-sub / dg-media")
        wrap = inner.find("div", "measure-wrap")
        table = wrap.find("table", "measure") if wrap else None
        if table is None:
            err(path, "missing <div class=\"measure-wrap\"><table class=\"measure\">")
        else:
            check_measure(path, table, lang, (cat, kind, nn) not in METHOD_COLUMN_EXEMPT)
        refs = inner.find("ul", "refs")
        links = refs.find_all("a", "ref__link") if refs else []
        if not 1 <= len(links) <= 3:
            err(path, f"<ul class=\"refs\"> needs 1–3 a.ref__link, found {len(links)}")
        for a in links:
            rel = a.attrs.get("rel", "").split()
            if not a.attrs.get("href", "").startswith("https://") or a.attrs.get("target") != "_blank" \
                    or "noopener" not in rel or "noreferrer" not in rel:
                err(path, f"ref link '{a.text()}' needs href=\"https://…\" target=\"_blank\" rel=\"noopener noreferrer\"")
        watch = inner.find("ul", "watch")
        if watch is None or len(watch.find_all("li")) < 2:
            err(path, "<ul class=\"watch\"> needs at least 2 items")

    # 페이저: 같은 종류 안 이전 · 목록 · 다음 (끝 ↔ 처음 순환)
    pager = root.find("nav", "pager")
    if pager is None:
        err(path, "missing <nav class=\"pager\">")
        return
    order = [s for _, s in patterns]
    idx = order.index(slug) if slug in order else None
    for cls in ("pager__prev", "pager__list", "pager__next"):
        a = pager.find("a", cls)
        if a is None:
            err(path, f"pager needs <a class=\"{cls}\">")
            continue
        href = a.attrs.get("href", "")
        if cls == "pager__list":
            if href != list_href or a.text() != LIST_TEXT[lang]:
                err(path, f"pager list link must be <a class=\"pager__list\" href=\"{list_href}\">{LIST_TEXT[lang]}</a>")
            continue
        if draft or idx is None:
            if not re.fullmatch(r"\d{2}-[a-z0-9-]+" + re.escape(suffix), href) or \
                    (suffix == ".html" and href.endswith(".ko.html")):
                err(path, f"{cls} must point at a sibling pattern page NN-slug{suffix}, got '{href}'")
            continue
        step = -1 if cls == "pager__prev" else 1
        target = order[(idx + step) % len(order)]
        if href != f"{target}{suffix}":
            err(path, f"{cls} must point at {target}{suffix} (cyclic by number), got '{href}'")
            continue
        tname = h1_name(folder / f"{target}{suffix}", kind, lang)
        if tname:
            want = f"← {tname[0]} {tname[1]}" if step < 0 else f"{tname[0]} {tname[1]} →"
            if a.text() != want:
                err(path, f"{cls} text must be '{want}', got '{a.text()}'")
    if not draft and idx is not None:
        nxt = order[(idx + 1) % len(order)]
        if f"{nxt}{suffix}" not in hrefs:
            err(path, f"missing required link to the next pattern {nxt}{suffix}")

    # 왼쪽 위 뒤로 가기: 목록의 이 종류 자리로
    check_edge_back(path, root, list_href, f"{BACK_TEXT[lang]}: {cat_name} · {kind_name}")

    # 좌우 이동 화살표: 페이저 이전 · 다음과 같은 곳으로
    edge = root.find("nav", "edge-nav")
    if edge is None:
        err(path, "missing <nav class=\"edge-nav\"> (left/right arrows, see the guide)")
        return
    if edge.attrs.get("aria-label") != EDGE_TEXT[lang][0]:
        err(path, f"edge-nav aria-label must be '{EDGE_TEXT[lang][0]}'")
    for cls, label, arrow in (("prev", EDGE_TEXT[lang][1], "←"), ("next", EDGE_TEXT[lang][2], "→")):
        a, pa = edge.find("a", f"edge-nav__{cls}"), pager.find("a", f"pager__{cls}")
        if a is None:
            err(path, f"edge-nav needs <a class=\"edge-nav__{cls}\">")
            continue
        if pa is not None:
            if a.attrs.get("href") != pa.attrs.get("href"):
                err(path, f"edge-nav__{cls} href must equal the pager's ('{pa.attrs.get('href')}')")
            name = pa.text().removeprefix("← ").removesuffix(" →")
            if a.attrs.get("aria-label") != f"{label}: {name}":
                err(path, f"edge-nav__{cls} aria-label must be '{label}: {name}'")
        if a.text() != arrow:
            err(path, f"edge-nav__{cls} must contain only <span aria-hidden=\"true\">{arrow}</span>")


def check_kind(cat, kind, numbers=None):
    """한 종류 폴더 검사. numbers 가 있으면 제작 중(draft) 모드로 그 번호만."""
    folder = LIB / cat / kind
    if not folder.is_dir():
        err(LIB, f"missing folder layouts/{cat}/{kind}/")
        return
    patterns, problems = discover_patterns(cat, kind)
    draft = numbers is not None
    for p, msg in problems:
        m = PATTERN_FILE.match(p.name)
        if draft and not (m and m.group(1) in numbers):
            continue
        err(p, msg)
    if not draft:
        nns = [nn for nn, _ in patterns]
        if nns != [f"{i:02d}" for i in range(1, len(nns) + 1)]:
            err(folder, f"pattern numbers must run 01, 02, … without gaps, got {nns}")
        minimum = MIN_PATTERNS.get(kind, DEFAULT_MIN)
        if (cat, kind) in ACTIVE_KINDS and len(patterns) < minimum:
            err(folder, f"{kind} has {len(patterns)} patterns, needs at least {minimum}")
        elif (cat, kind) not in ACTIVE_KINDS and len(patterns) < minimum:
            notes.append(f"note — layouts/{cat}/{kind} has {len(patterns)} patterns "
                         f"({minimum} needed before it goes into ACTIVE_KINDS)")
    for nn, slug in patterns:
        if draft and nn not in numbers:
            continue
        css_path = folder / f"{slug}.css"
        css = check_component_css(css_path, library=True)
        check_library_css(css_path, css, modifier=f"{kind}--{nn}")
        for lang in ("ko", "en"):
            check_pattern_page(cat, kind, nn, slug, lang, patterns, draft)
            mark(folder / f"{slug}{'.ko.html' if lang == 'ko' else '.html'}")
        check_pair_parity(folder / f"{slug}.ko.html", folder / f"{slug}.html")


def check_library_shared():
    tokens = LIB / "colors_and_type.css"
    comps = LIB / "components.css"
    for p in (tokens, comps):
        if not p.exists():
            err(ROOT, f"missing layouts/{p.name}")
    if tokens.exists():
        check_token_file(tokens, "layouts")
    if comps.exists():
        css = check_component_css(comps, library=True)
        check_library_css(comps, css)


def check_library_tree():
    """layouts/ 아래에 등록되지 않은 폴더·파일이 없는지 (오타 폴더 방지)."""
    if not LIB.is_dir():
        err(ROOT, "missing layouts/")
        return
    for p in sorted(LIB.iterdir()):
        if p.name.startswith(".") or p.name in ("colors_and_type.css", "components.css"):
            continue
        if not (p.is_dir() and p.name in CATEGORIES):
            err(p, f"unexpected — layouts/ holds only colors_and_type.css, components.css and {sorted(CATEGORIES)}")
            continue
        kinds = {k for k, _, _ in CATEGORIES[p.name]}
        for q in sorted(p.iterdir()):
            if not q.name.startswith(".") and not (q.is_dir() and q.name in kinds):
                err(q, f"unexpected — kinds of {p.name} are {[k for k, _, _ in CATEGORIES[p.name]]}")


def existing_kinds():
    return [(cat, kind) for cat, kinds in CATEGORIES.items() for kind, _, _ in kinds
            if (LIB / cat / kind).is_dir() or (cat, kind) in ACTIVE_KINDS]


# ==========================================================================
# 목록 페이지 (index.html + 유형 목록 3개)
# ==========================================================================
def check_tabs(cpath, tags, catalog):
    items = [a for t, a in tags if t == "a" and "tabs__item" in a.get("class", "").split()]
    if [a.get("href", "") for a in items] != TAB_PAGES:
        err(cpath, f"tabs must be {TAB_PAGES} in that order, got {[a.get('href', '') for a in items]}")
    for a in items:
        current = a.get("aria-current") == "page"
        if a.get("href") == catalog and not current:
            err(cpath, f"tab for {catalog} needs aria-current=\"page\"")
        if a.get("href") != catalog and current:
            err(cpath, f"only the own tab carries aria-current (found on {a.get('href')})")


def check_catalogs():
    for catalog in TAB_PAGES:
        cpath = ROOT / catalog
        if not cpath.exists():
            err(ROOT, f"missing {catalog}")
            continue
        tags = parse_html(cpath)
        hrefs = check_links(cpath, tags)
        check_tabs(cpath, tags, catalog)
        for other in TAB_PAGES:
            if other != catalog and other not in hrefs:
                err(cpath, f"missing link to the other tab page {other}")
        if catalog == "index.html":
            for style, pages in STYLES.items():
                for cfg in pages:
                    if f"{style}/{cfg['page']}" not in hrefs:
                        err(cpath, f"missing link to {style}/{cfg['page']}")
        else:
            cat = catalog[:-len(".html")]
            root = parse_tree(cpath)
            ids = [n.attrs.get("id") for n in root.find_all("section", "catalog__group")]
            want = [k for k, _, _ in CATEGORIES[cat]]
            if ids != want:
                err(cpath, f"needs <section class=\"catalog__group\" id=\"…\"> for {want} in that order, got {ids}")
            for kind in want:
                for nn, slug in discover_patterns(cat, kind)[0]:
                    for page in (f"{slug}.ko.html", f"{slug}.html"):
                        if f"layouts/{cat}/{kind}/{page}" not in hrefs:
                            err(cpath, f"missing link to layouts/{cat}/{kind}/{page}")
            try:
                import catalog as catalog_tool
                region, problems = catalog_tool.build(cat)
                text = cpath.read_text(encoding="utf-8")
                current = catalog_tool.current_region(text)
                if current is None:
                    err(cpath, "missing <!-- catalog:start --> … <!-- catalog:end --> markers")
                elif not problems and current != region:
                    err(cpath, "list is out of date — run python3 tools/catalog.py")
            except ImportError:
                err(cpath, "tools/catalog.py not found")
        mark(cpath)


# ==========================================================================
def parse_args(argv):
    styles, kinds, numbers, unknown = [], [], None, []
    for a in argv:
        if a in STYLES:
            styles.append(a)
        elif a in CATEGORIES:
            kinds += [(a, k) for k, _, _ in CATEGORIES[a] if (LIB / a / k).is_dir() or (a, k) in ACTIVE_KINDS]
        elif a in KIND_INDEX:
            kinds.append((KIND_INDEX[a], a))
        elif "/" in a and a.split("/", 1)[0] in CATEGORIES and a.split("/", 1)[1] in KIND_INDEX \
                and KIND_INDEX[a.split("/", 1)[1]] == a.split("/", 1)[0]:
            kinds.append(tuple(a.split("/", 1)))
        elif re.fullmatch(r"\d{2}(-\d{2})?", a):
            lo, hi = a.split("-") if "-" in a else (a, a)
            numbers = (numbers or set()) | {f"{i:02d}" for i in range(int(lo), int(hi) + 1)}
        else:
            unknown.append(a)
    if unknown:
        print(f"unknown argument(s): {unknown}. choose from styles {list(STYLES)}, "
              f"categories {list(CATEGORIES)}, kinds {list(KIND_INDEX)}, or pattern numbers like 06 / 06-10")
        sys.exit(2)
    if numbers is not None and len(kinds) != 1:
        print("pattern numbers (06, 06-10) need exactly one kind, e.g. python3 tools/check.py cover 06-10")
        sys.exit(2)
    return styles, kinds, numbers


def main():
    argv = sys.argv[1:]
    styles, kinds, numbers = parse_args(argv)
    full = not argv

    base = ROOT / "shared" / "base.css"
    if not base.exists():
        err(ROOT, "missing shared/base.css")
    else:
        # base.css 는 스타일과 무관해서 스타일 토큰(--space-* 등)을 쓸 수 없다. 크기 검사는 제외.
        check_component_css(base, strict_sizes=False)

    for style, pages in STYLES.items():
        if not full and style not in styles:
            continue
        for name in ["colors_and_type.css", "components.css"] + [cfg["page"] for cfg in pages]:
            if not (ROOT / style / name).exists():
                err(ROOT, f"missing {style}/{name}")
        if (ROOT / style / "colors_and_type.css").exists():
            check_token_file(ROOT / style / "colors_and_type.css", style)
        if (ROOT / style / "components.css").exists():
            check_component_css(ROOT / style / "components.css")
        for cfg in pages:
            if (ROOT / style / cfg["page"]).exists():
                check_page(style, cfg)
        check_parity(style, pages)

    if full or kinds:
        check_library_shared()
    if full:
        check_library_tree()
        kinds = existing_kinds()
    for cat, kind in kinds:
        check_kind(cat, kind, numbers)

    if full:
        check_catalogs()

    # 같은 공통 CSS/JS 는 모든 페이지에서 같은 ?v= 로 링크해야 한다 (하나만 올리고 나머지를 빠뜨리지 않게)
    for target, by_version in sorted(versions.items()):
        if len(by_version) > 1:
            detail = ", ".join(f"?v={v} on {len(pages)} page(s) e.g. {sorted(pages)[0].relative_to(ROOT)}"
                               for v, pages in sorted(by_version.items()))
            err(target, f"linked with different cache versions: {detail}")

    for n in notes:
        print(n)
    if errors:
        print(f"FAIL — {len(errors)} problem(s):")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    print(f"OK — {len(checked_files)} files checked")


if __name__ == "__main__":
    main()
