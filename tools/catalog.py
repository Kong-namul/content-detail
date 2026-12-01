#!/usr/bin/env python3
"""레이아웃 라이브러리 목록(blocks.html · home.html · about.html)을 패턴 파일에서 다시 만든다.

실행: python3 tools/catalog.py
- layouts/<유형>/<종류>/NN-slug.ko.html 을 훑어 패턴 이름(<h1 class="page-title sr-only">종류 NN 이름</h1> 의 "NN 이름")과
  참고 사이트 이름(a.ref__link 글자)을 읽는다.
- 각 목록 페이지의 <!-- catalog:start --> 와 <!-- catalog:end --> 사이만 다시 쓴다. 그 밖(제목·탭·메모)은 손으로 고친다.
- 종류 순서와 국·영문 이름은 tools/check.py 맨 위 CATEGORIES 표를 그대로 쓴다 (표는 한 곳에만 둔다).
- 두 번 돌려도 결과가 같다. tools/check.py 는 목록이 최신인지도 검사한다.
표준 라이브러리만 쓴다.
"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import CATEGORIES, LIB, ROOT, discover_patterns, h1_name, parse_tree  # noqa: E402

START, END = "<!-- catalog:start -->", "<!-- catalog:end -->"
INDENT = "    "
EMPTY = "준비 중"


def esc(text):
    return html.escape(text, quote=False)


def ref_names(path):
    names = []
    for a in parse_tree(path).find_all("a", "ref__link"):
        if a.text() and a.text() not in names:
            names.append(a.text())
    return " · ".join(names)


def build(cat):
    """(목록 영역 HTML, 문제 [(경로, 메시지)]). 문제가 있으면 쓰지 않는다."""
    lines, problems = [], []
    for kind, ko, en in CATEGORIES[cat]:
        patterns, found = discover_patterns(cat, kind)
        problems += found
        lines.append(f'{INDENT}<section class="catalog__group" id="{kind}">')
        lines.append(f'{INDENT}  <h2 class="catalog__lang">{esc(ko)} '
                     f'<span class="catalog__muted" lang="en">{esc(en)}</span></h2>')
        items = []
        for nn, slug in patterns:
            ko_page = LIB / cat / kind / f"{slug}.ko.html"
            name = h1_name(ko_page, kind, "ko")
            if name is None:
                problems.append((ko_page, f"<h1 class=\"page-title\"> must read '{ko} {nn} <이름>'"))
                continue
            href = f"layouts/{cat}/{kind}/{slug}"
            refs = ref_names(ko_page)
            ref_span = f'<span class="catalog__type">{esc(refs)}</span>' if refs else ""
            items.append(f'{INDENT}    <li class="catalog__item"><a href="{href}.ko.html">'
                         f'<span class="catalog__name">{esc(name[0])} {esc(name[1])}</span>{ref_span}</a>'
                         f'<a class="catalog__en" href="{href}.html" hreflang="en" lang="en">EN</a></li>')
        if items:
            lines.append(f'{INDENT}  <ul class="catalog__list">')
            lines += items
            lines.append(f'{INDENT}  </ul>')
        else:
            lines.append(f'{INDENT}  <p class="catalog__empty">{EMPTY}</p>')
        lines.append(f'{INDENT}</section>')
    return "\n".join(lines), problems


def _bounds(text):
    if START not in text or END not in text or text.index(START) > text.index(END):
        return None
    i = text.index(START) + len(START)
    j = text.rfind("\n", 0, text.index(END)) + 1
    return i, max(i, j)


def current_region(text):
    """지금 파일에 들어 있는 목록 영역 (build() 결과와 같은 모양). 표시가 없으면 None."""
    b = _bounds(text)
    if b is None:
        return None
    seg = text[b[0]:b[1]]
    seg = seg[1:] if seg.startswith("\n") else seg
    return seg[:-1] if seg.endswith("\n") else seg


def replace_region(text, region):
    i, j = _bounds(text)
    return text[:i] + "\n" + region + "\n" + text[j:]


def main():
    plans, problems = [], []
    for cat in CATEGORIES:
        path = ROOT / f"{cat}.html"
        if not path.exists():
            problems.append((path, "missing category page"))
            continue
        text = path.read_text(encoding="utf-8")
        if _bounds(text) is None:
            problems.append((path, f"missing {START} … {END} markers"))
            continue
        region, found = build(cat)
        problems += found
        plans.append((cat, path, text, region))
    if problems:
        print(f"FAIL — nothing written, {len(problems)} problem(s):")
        for p, msg in problems:
            print("  -", f"{p.relative_to(ROOT)}: {msg}")
        sys.exit(1)
    for cat, path, text, region in plans:
        new = replace_region(text, region)
        status = "unchanged" if new == text else "updated"
        if new != text:
            path.write_text(new, encoding="utf-8")
        counts = [len(discover_patterns(cat, k)[0]) for k, _, _ in CATEGORIES[cat]]
        print(f"{path.name}: {sum(counts)} patterns in {sum(1 for c in counts if c)} of {len(counts)} kinds ({status})")


if __name__ == "__main__":
    main()
