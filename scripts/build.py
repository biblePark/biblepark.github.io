#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
biblepark.github.io — 정적 사이트 빌더
=====================================

의존성 없음(파이썬 표준 라이브러리만 사용). GitHub Pages 의 `main` 브랜치 `/` 를 그대로
쓰는 legacy 배포 방식에 맞춰, 빌드 결과물(HTML)을 저장소에 함께 커밋하는 구조다.

사용법
------
    python3 scripts/build.py          # 사이트 전체 빌드
    python3 scripts/build.py --quiet  # 요약만 출력

매일의 작업 흐름
----------------
1. `posts/YYYY-MM-DD-slug.md` 파일을 하나 만든다. (front matter + 본문)
2. `python3 scripts/build.py` 를 돌린다.
3. 생성된 HTML 을 커밋·푸시하면 GitHub Pages 가 자동 배포한다.

생성되는 것
-----------
    index.html                첫 화면 (최신 글 + 안내)
    posts/index.html          전체 글 목록
    sqld/ adsp/ security/     카테고리별 목록
    posts/<slug>/index.html   개별 글
    sitemap.xml robots.txt feed.xml 404.html

본문 문법 (Markdown + 고정 섹션)
--------------------------------
front matter 는 `---` 사이의 `key: value` 목록.

    ---
    title: "글 제목"
    date: 2026-12-15
    category: sqld          # site.json 의 categories[].key
    tags: [JOIN, 집합]
    summary: "한 줄 요약"
    difficulty: 중           # 선택
    answer: 3               # ① 오늘의 문제 정답 (보기 번호, 1부터)
    practice_answer: 2      # ④ 관련 연습문제 정답 (보기 번호, 1부터)
    ---

본문에는 아래 네 개의 고정 섹션이 **순서대로 모두** 있어야 한다(없으면 빌드 실패).

    ::: problem [부제]      오늘의 문제
    ::: diagram [부제]      핵심 원리 도해
    ::: explain [부제]      단계별 해설 & 함정 포인트
    ::: practice [부제]     관련 연습문제

섹션 안에서 쓰는 보조 블록:

    ::: choices             보기 목록 (한 줄에 보기 하나, 번호는 자동)
    ::: trap [제목]         함정 포인트 박스
    ::: note [제목]         참고 박스
    ::: tip [제목]          팁 박스
    ::: formula             수식 강조 박스
    ::: answer              접히는 정답·해설 (버튼으로 열기)

보기 클릭 정답 확인
-------------------
front matter 의 `answer` / `practice_answer` 에 보기 번호를 적으면, 그 섹션의
`::: choices` 가 **누를 수 있는 보기 카드**로 렌더링되고 클릭 즉시 정답/오답을 알려 준다.

- 정답이면 그린(#83C167) 테두리·배경과 "✓ 정답입니다!", 오답이면 코랄(#FC6255)과
  "✕ 오답입니다." 가 뜨고 다른 보기를 다시 눌러볼 수 있다. 맞히면 나머지 보기는 잠긴다.
- `answer` 는 ① 오늘의 문제, `practice_answer` 는 ④ 관련 연습문제의 보기 번호다.
  `3`, `3번`, `③` 표기를 모두 받아들인다.
- 번호가 없으면 그 섹션은 **경고만 내고** 예전처럼 정적 목록으로 발행된다(정답 확인 꺼짐).
  번호가 보기 개수를 벗어나거나 숫자가 아니면 빌드가 실패한다.
- `--strict` 로 빌드하면 경고도 실패로 처리한다. 새 글 검수용.
"""

from __future__ import annotations

import hashlib
import html
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = ROOT / "posts"
ASSETS_DIR = ROOT / "assets"
CONFIG_PATH = ROOT / "site.json"

# 고정 섹션: (키, 제목, 번호)
SECTIONS = [
    ("problem", "오늘의 문제", "1"),
    ("diagram", "핵심 원리 도해", "2"),
    ("explain", "단계별 해설 & 함정 포인트", "3"),
    ("practice", "관련 연습문제", "4"),
]
SECTION_TITLES = {k: t for k, t, _ in SECTIONS}
SECTION_ORDER = [k for k, _, _ in SECTIONS]

CALLOUTS = {
    "trap": ("함정 포인트", "trap"),
    "note": ("참고", "note"),
    "tip": ("TIP", "tip"),
}

KATEX_CSS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css"
KATEX_JS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"
KATEX_AUTO = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"


# ---------------------------------------------------------------------------
# 작은 도구들
# ---------------------------------------------------------------------------

def esc(text: str) -> str:
    return html.escape(text, quote=True)


def load_config() -> dict:
    with CONFIG_PATH.open(encoding="utf-8") as fh:
        return json.load(fh)


def asset_version(rel: str) -> str:
    """CSS/JS 캐시 무효화용 짧은 해시. 빌드 결과는 결정적이어야 하므로 시간은 쓰지 않는다."""
    path = ROOT / rel
    if not path.exists():
        return "0"
    return hashlib.md5(path.read_bytes()).hexdigest()[:8]


def reading_time(text: str) -> int:
    """한국어 기준 대략 분. 공백 제외 글자수 500자/분 + 코드 줄 가중."""
    plain = re.sub(r"```.*?```", "", text, flags=re.S)
    plain = re.sub(r"<svg.*?</svg>", "", plain, flags=re.S)
    plain = re.sub(r"<[^>]+>", "", plain)
    plain = re.sub(r"[#>*`|\-:\[\]()]", "", plain)
    chars = len(re.sub(r"\s", "", plain))
    return max(2, round(chars / 480))


def fmt_date(value: date) -> str:
    return f"{value.year}년 {value.month}월 {value.day}일"


def kstamp(value: date) -> str:
    return value.strftime("%Y-%m-%d")


# ---------------------------------------------------------------------------
# front matter / markdown
# ---------------------------------------------------------------------------

def parse_front_matter(raw: str) -> tuple[dict, str]:
    if not raw.startswith("---"):
        raise ValueError("front matter(`---`)로 시작해야 합니다.")
    lines = raw.split("\n")
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        raise ValueError("front matter가 닫히지 않았습니다(`---`).")

    meta: dict = {}
    for line in lines[1:end]:
        line = line.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        meta[key.strip()] = _scalar(value.strip())
    return meta, "\n".join(lines[end + 1:]).lstrip("\n")


def _scalar(value: str):
    if not value:
        return ""
    if value[0] in "\"'" and value[-1] == value[0] and len(value) >= 2:
        return value[1:-1]
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [_scalar(part.strip()) for part in inner.split(",") if part.strip()]
    return value


_CIRCLED = "①②③④⑤⑥⑦⑧⑨⑩"


def _answer_number(text: str, where: str) -> int:
    """`3`, `3번`, `③` 같은 표기를 보기 번호(int)로 바꾼다."""
    raw = text.strip()
    if raw and raw[0] in _CIRCLED:
        return _CIRCLED.index(raw[0]) + 1
    m = re.fullmatch(r"(\d+)\s*(?:번)?", raw)
    if not m:
        raise ValueError(f"{where} 는 보기 번호여야 합니다 (받은 값: {text!r}).")
    return int(m.group(1))


# --- 코드 하이라이팅 -------------------------------------------------------

_LANGS = {
    "sql": {
        "kw": """select from where group by having order limit offset join inner left right full
                 outer cross on using as and or not in exists between like is null distinct union
                 all intersect except case when then else end with insert into values update set
                 delete create table view index drop alter primary key foreign references default
                 check unique cascade constraint truncate grant revoke commit rollback""".split(),
        "fn": """count sum avg min max round ceil floor trunc abs mod coalesce nvl nvl2 nullif
                 decode case cast to_char to_date to_number substr instr length trim upper lower
                 replace lpad rpad sysdate systimestamp rownum rowid rank dense_rank row_number
                 lead lag over partition""".split(),
        "comment": ["--"],
    },
    "python": {
        "kw": """def return if elif else for while in not and or is None True False import from
                 as class try except finally with lambda yield pass break continue global
                 nonlocal raise assert del""".split(),
        "fn": """print len range sum min max sorted enumerate zip map filter open int str float
                 list dict set tuple type isinstance""".split(),
        "comment": ["#"],
    },
    "bash": {
        "kw": "cd ls cp mv rm mkdir echo export source sudo git python3 curl if then fi for do done".split(),
        "fn": [],
        "comment": ["#"],
    },
}
_LANG_ALIAS = {"py": "python", "sh": "bash", "shell": "bash", "sqlplus": "sql", "mysql": "sql", "postgresql": "sql"}

_TOKEN_RE = re.compile(
    r"(?P<comment>--[^\n]*|\#[^\n]*|/\*.*?\*/)"
    r"|(?P<string>'(?:[^'\\]|\\.|'')*'|\"(?:[^\"\\]|\\.)*\")"
    r"|(?P<number>\b\d+(?:\.\d+)?\b)"
    r"|(?P<word>[A-Za-z_][A-Za-z0-9_$]*)"
    r"|(?P<space>\s+)"
    r"|(?P<other>.)",
    re.S,
)


def highlight(code: str, lang: str) -> str:
    key = _LANG_ALIAS.get(lang.lower(), lang.lower())
    spec = _LANGS.get(key)
    if spec is None:
        return esc(code)
    kws = {w.lower() for w in spec["kw"]}
    fns = {w.lower() for w in spec["fn"]}
    out = []
    for m in _TOKEN_RE.finditer(code):
        kind = m.lastgroup
        tok = m.group()
        if kind == "comment":
            out.append(f'<span class="tok-c">{esc(tok)}</span>')
        elif kind == "string":
            out.append(f'<span class="tok-s">{esc(tok)}</span>')
        elif kind == "number":
            out.append(f'<span class="tok-n">{esc(tok)}</span>')
        elif kind == "word":
            low = tok.lower()
            if low in kws:
                out.append(f'<span class="tok-k">{esc(tok)}</span>')
            elif low in fns:
                out.append(f'<span class="tok-f">{esc(tok)}</span>')
            else:
                out.append(esc(tok))
        else:
            out.append(esc(tok))
    return "".join(out)


# --- 마크다운 --------------------------------------------------------------

_PH = "\x00"


class Markdown:
    """아주 작은 마크다운 렌더러. 필요한 문법만, 의존성 없이."""

    def __init__(self, answers: dict[str, int] | None = None) -> None:
        self.sections: list[dict] = []
        self.units: str = ""  # 수식/HTML 보호용 임시 저장소
        self.answers: dict[str, int] = answers or {}
        self.section: str = ""        # 지금 렌더링 중인 고정 섹션 키
        self.choice_sets: list[dict] = []  # 발견한 ::: choices 블록 (섹션·보기 수)
        self.quiz_seq: int = 0

    # -- 공개 -----------------------------------------------------------
    def render(self, text: str) -> str:
        lines = text.replace("\r\n", "\n").split("\n")
        body = self._blocks(lines)
        return body.strip()

    # -- 블록 -----------------------------------------------------------
    def _blocks(self, lines: list[str]) -> str:
        out: list[str] = []
        i = 0
        n = len(lines)
        while i < n:
            line = lines[i]
            stripped = line.strip()

            if not stripped:
                i += 1
                continue

            # 코드 펜스
            m = re.match(r"^```(\w*)\s*$", line)
            if m:
                lang = m.group(1) or "text"
                buf = []
                i += 1
                while i < n and not re.match(r"^```\s*$", lines[i]):
                    buf.append(lines[i])
                    i += 1
                i += 1  # 닫는 펜스
                out.append(self._code("\n".join(buf), lang))
                continue

            # 컨테이너
            m = re.match(r"^:::\s*([a-zA-Z][\w-]*)\s*(.*)$", line)
            if m:
                name = m.group(1)
                label = m.group(2).strip()
                depth = 1
                j = i + 1
                inner: list[str] = []
                while j < n:
                    if re.match(r"^:::\s*[a-zA-Z]", lines[j]):
                        depth += 1
                        inner.append(lines[j])
                    elif re.match(r"^:::\s*$", lines[j]):
                        depth -= 1
                        if depth == 0:
                            break
                        inner.append(lines[j])
                    else:
                        inner.append(lines[j])
                    j += 1
                i = j + 1
                if name.lower() == "choices":
                    out.append(self._choices(inner))
                else:
                    prev = self.section
                    if name.lower() in SECTION_TITLES:
                        self.section = name.lower()
                    inner_html = self._blocks(inner)
                    self.section = prev
                    out.append(self._container(name, label, inner_html))
                continue

            # 수평선
            if re.match(r"^\s*([-*_])\1{2,}\s*$", line):
                out.append("<hr>")
                i += 1
                continue

            # 제목
            m = re.match(r"^(#{1,4})\s+(.*)$", line)
            if m:
                level = len(m.group(1)) + 1  # 본문 h1은 글 제목이므로 h2부터
                level = min(level, 6)
                out.append(f'<h{level} class="md-h">{self.inline(m.group(2).strip())}</h{level}>')
                i += 1
                continue

            # 표
            if stripped.startswith("|") and i + 1 < n and re.match(r"^\s*\|?[\s:\-|]+\|?\s*$", lines[i + 1]):
                table, i = self._table(lines, i)
                out.append(table)
                continue

            # 인용
            if stripped.startswith(">"):
                buf = []
                while i < n and lines[i].strip().startswith(">"):
                    buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                    i += 1
                inner = self._blocks(buf)
                out.append(f'<blockquote class="md-quote">{inner}</blockquote>')
                continue

            # 목록
            if re.match(r"^\s*([-*+]|\d+\.)\s+", line):
                lst, i = self._list(lines, i)
                out.append(lst)
                continue

            # 생 HTML 블록 (인라인 SVG 도해 등)
            if re.match(r"^\s*<([a-zA-Z][\w-]*)", line):
                buf = []
                while i < n and lines[i].strip():
                    buf.append(lines[i])
                    i += 1
                out.append("\n".join(buf))
                continue

            # 문단
            buf = []
            while i < n:
                cur = lines[i]
                if not cur.strip():
                    break
                if re.match(r"^(#{1,4}\s|```|:::|>\s?|\s*([-*+]|\d+\.)\s)", cur):
                    break
                if cur.strip().startswith("|"):
                    break
                buf.append(cur.strip())
                i += 1
            if buf:
                out.append(f"<p>{self.inline(' '.join(buf))}</p>")
            else:
                i += 1

        return "\n".join(out)

    def _code(self, code: str, lang: str) -> str:
        label = "" if lang in ("text", "") else lang
        head = (
            f'<div class="code-head"><span class="code-lang">{esc(label or "code")}</span>'
            f'<button class="code-copy" type="button" data-copy>복사</button></div>'
        )
        return (
            f'<figure class="code">{head}'
            f'<pre><code class="lang-{esc(lang)}">{highlight(code, lang)}</code></pre></figure>'
        )

    def _table(self, lines: list[str], i: int) -> tuple[str, int]:
        def cells(row: str) -> list[str]:
            row = row.strip()
            row = row[1:] if row.startswith("|") else row
            row = row[:-1] if row.endswith("|") else row
            return [c.strip() for c in row.split("|")]

        header = cells(lines[i])
        aligns = []
        for spec in cells(lines[i + 1]):
            if spec.startswith(":") and spec.endswith(":"):
                aligns.append("center")
            elif spec.endswith(":"):
                aligns.append("right")
            else:
                aligns.append("left")
        i += 2
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            rows.append(cells(lines[i]))
            i += 1

        def cell(tag: str, idx: int, text: str) -> str:
            align = aligns[idx] if idx < len(aligns) else "left"
            style = f' style="text-align:{align}"' if align != "left" else ""
            return f"<{tag}{style}>{self.inline(text)}</{tag}>"

        thead = "".join(cell("th", k, c) for k, c in enumerate(header))
        body = "".join(
            "<tr>" + "".join(cell("td", k, c) for k, c in enumerate(row)) + "</tr>" for row in rows
        )
        table = (
            f'<div class="table-wrap"><table><thead><tr>{thead}</tr></thead>'
            f"<tbody>{body}</tbody></table></div>"
        )
        return table, i

    def _list(self, lines: list[str], i: int) -> tuple[str, int]:
        items: list[tuple[int, str, str]] = []  # (depth, ordered?, text)
        n = len(lines)
        while i < n:
            m = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", lines[i])
            if m:
                indent = len(m.group(1).expandtabs(2))
                ordered = "ol" if re.match(r"\d+\.", m.group(2)) else "ul"
                items.append((indent, ordered, m.group(3).strip()))
                i += 1
                continue
            if lines[i].strip() and items and lines[i].startswith("  "):
                depth, kind, text = items[-1]
                items[-1] = (depth, kind, text + " " + lines[i].strip())
                i += 1
                continue
            break

        out: list[str] = []
        stack: list[tuple[int, str]] = []

        def close_until(depth: int) -> None:
            while stack and stack[-1][0] > depth:
                d, kind = stack.pop()
                out.append(f"</{kind}>")

        for depth, kind, text in items:
            if not stack or depth > stack[-1][0]:
                stack.append((depth, kind))
                out.append(f'<{kind} class="md-list">')
            else:
                close_until(depth)
                if not stack or stack[-1][0] < depth:
                    stack.append((depth, kind))
                    out.append(f'<{kind} class="md-list">')
                elif stack[-1][1] != kind:
                    d, k = stack.pop()
                    out.append(f"</{k}>")
                    stack.append((d, kind))
                    out.append(f'<{kind} class="md-list">')
            out.append(f"<li>{self.inline(text)}</li>")
        close_until(-1)
        return "".join(out), i

    def _choices(self, lines: list[str]) -> str:
        """보기 목록. 번호는 본문에 쓰지 않고 렌더러가 붙인다.

        해당 섹션의 정답 번호가 front matter 에 있으면 누를 수 있는 보기 카드(quiz)로,
        없으면 예전처럼 정적 목록으로 그린다.
        """
        opts = []
        for raw in lines:
            text = raw.strip()
            if not text:
                continue
            text = re.sub(r"^(?:[-*+]|\d+[.)])\s+", "", text)
            opts.append(text)

        section = self.section
        self.choice_sets.append({"section": section, "count": len(opts)})
        answer = self.answers.get(section) if section else None

        if not answer or not 1 <= answer <= len(opts):
            items = "".join(
                f'<li><span class="choice-text">{self.inline(o)}</span></li>' for o in opts
            )
            return f'<ol class="choices">{items}</ol>'

        self.quiz_seq += 1
        if section == "practice":
            jump_href, jump_label, jump_mode = "#practice", "정답·풀이 보기", "reveal"
        else:
            jump_href, jump_label, jump_mode = "#explain", "해설 보기", "section"

        rows = "".join(
            f'<li><button class="choice" type="button" data-choice="{idx}">'
            f'<span class="choice-num">{idx}</span>'
            f'<span class="choice-text">{self.inline(o)}</span>'
            f'<span class="choice-mark" aria-hidden="true"></span></button></li>'
            for idx, o in enumerate(opts, 1)
        )
        return (
            f'<div class="quiz" data-quiz="{esc(section)}" data-answer="{answer}" '
            f'data-jump="{jump_mode}" data-quiz-id="{self.quiz_seq}">'
            '<p class="quiz-hint">보기를 눌러 정답을 바로 확인할 수 있습니다</p>'
            f'<ol class="choices">{rows}</ol>'
            '<div class="quiz-feedback" role="status" aria-live="polite" hidden>'
            '<p class="quiz-msg"><span class="quiz-ico" aria-hidden="true"></span>'
            '<span class="quiz-msg-text"></span></p>'
            '<p class="quiz-sub"></p>'
            f'<a class="quiz-jump" href="{jump_href}">{esc(jump_label)} '
            '<span aria-hidden="true">→</span></a>'
            "</div></div>"
        )

    def _container(self, name: str, label: str, inner: str) -> str:
        name = name.lower()

        if name in SECTION_TITLES:
            num = SECTION_ORDER.index(name) + 1
            title = SECTION_TITLES[name]
            sub = f'<span class="sec-sub">{self.inline(label)}</span>' if label else ""
            self.sections.append({"key": name, "num": num, "title": title, "label": label})
            return (
                f'<section class="sec sec-{name}" id="{name}">'
                f'<header class="sec-head"><span class="sec-num">{num}</span>'
                f'<h2 class="sec-title">{esc(title)}{sub}</h2></header>'
                f'<div class="sec-body">{inner}</div></section>'
            )

        if name in CALLOUTS:
            default_label, cls = CALLOUTS[name]
            text = self.inline(label) if label else default_label
            return (
                f'<aside class="callout callout-{cls}">'
                f'<div class="callout-label">{text}</div>'
                f'<div class="callout-body">{inner}</div></aside>'
            )

        if name == "formula":
            return f'<div class="formula-box">{inner}</div>'

        if name == "answer":
            text = self.inline(label) if label else "정답과 해설"
            return (
                f'<div class="reveal">'
                f'<button class="reveal-btn" type="button" aria-expanded="false">'
                f'<span class="reveal-label">{text}</span>'
                f'<span class="reveal-ico" aria-hidden="true"></span></button>'
                f'<div class="reveal-body" hidden>{inner}</div></div>'
            )

        if name in ("cols", "grid"):
            return f'<div class="md-cols">{inner}</div>'

        # 모르는 이름은 조용히 무시하지 않고 그대로 감싼다(오타 확인용 클래스).
        return f'<div class="md-unknown" data-container="{esc(name)}">{inner}</div>'

    # -- 인라인 ---------------------------------------------------------
    def inline(self, text: str) -> str:
        store: list[str] = []

        def keep(piece: str) -> str:
            store.append(piece)
            return f"{_PH}{len(store) - 1}{_PH}"

        # 1) 수식 보호
        text = re.sub(r"\$\$(.+?)\$\$", lambda m: keep(f'<span class="math-block">\\[{m.group(1)}\\]</span>'), text, flags=re.S)
        text = re.sub(r"(?<!\\)\$([^$\n]+?)\$", lambda m: keep(f'<span class="math-inline">\\({m.group(1)}\\)</span>'), text)

        # 2) 인라인 코드 보호
        text = re.sub(r"`([^`\n]+)`", lambda m: keep(f"<code class=\"ic\">{esc(m.group(1))}</code>"), text)

        # 3) 인라인 생 HTML 보호 (<br>, <span class="x">, </span> 등)
        text = re.sub(r"</?[a-zA-Z][\w-]*(?:\s[^<>]*)?/?>", lambda m: keep(m.group()), text)

        # 4) 이스케이프
        text = esc(text)

        # 5) 링크 · 이미지
        text = re.sub(
            r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+\"([^\"]*)\")?\)",
            lambda m: f'<img src="{esc(m.group(2))}" alt="{esc(m.group(1))}" loading="lazy">',
            text,
        )
        text = re.sub(
            r"\[([^\]]+)\]\(([^)\s]+)\)",
            lambda m: self._link(m.group(1), m.group(2)),
            text,
        )

        # 6) 강조
        text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
        text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
        text = re.sub(r"~~(.+?)~~", r"<del>\1</del>", text)

        # 7) 복원 (중첩 대비 두 번)
        for _ in range(2):
            text = re.sub(rf"{_PH}(\d+){_PH}", lambda m: store[int(m.group(1))], text)
        return text

    @staticmethod
    def _link(label: str, href: str) -> str:
        external = bool(re.match(r"^https?://", href)) and "biblepark.github.io" not in href
        attrs = ' target="_blank" rel="noopener"' if external else ""
        cls = ' class="ext"' if external else ""
        return f'<a href="{esc(href)}"{cls}{attrs}>{label}</a>'


# ---------------------------------------------------------------------------
# 글 수집
# ---------------------------------------------------------------------------

class Post:
    def __init__(self, path: Path, meta: dict, body: str, cfg: dict) -> None:
        self.path = path
        self.stem = path.stem
        self.meta = meta
        self.body_md = body
        self.cfg = cfg

        self.title = str(meta.get("title") or "").strip()
        if not self.title:
            raise ValueError(f"{path.name}: title 이 없습니다.")

        raw_date = str(meta.get("date") or "").strip()
        try:
            self.date = date.fromisoformat(raw_date)
        except ValueError as exc:
            raise ValueError(f"{path.name}: date 는 YYYY-MM-DD 형식이어야 합니다 (받은 값: {raw_date!r}).") from exc

        self.category = str(meta.get("category") or "").strip().lower()
        keys = [c["key"] for c in cfg["categories"]]
        if self.category not in keys:
            raise ValueError(f"{path.name}: category 는 {keys} 중 하나여야 합니다 (받은 값: {self.category!r}).")

        self.tags = meta.get("tags") or []
        if isinstance(self.tags, str):
            self.tags = [t.strip() for t in self.tags.split(",") if t.strip()]
        self.summary = str(meta.get("summary") or "").strip()
        self.difficulty = str(meta.get("difficulty") or "").strip()

        self.answers = self._parse_answers(meta)
        self.warnings: list[str] = []

        self.md = Markdown(self.answers)
        self.html = self.md.render(body)
        self.sections = self.md.sections
        self._validate_sections()
        self._validate_answers()
        self.reading = reading_time(body)
        self.url = f"/posts/{self.stem}/"

    def _parse_answers(self, meta: dict) -> dict[str, int]:
        """front matter 의 answer(① 문제) · practice_answer(④ 연습문제) 를 보기 번호로 읽는다."""
        answers: dict[str, int] = {}
        for key, section in (("answer", "problem"), ("practice_answer", "practice")):
            raw = str(meta.get(key) or "").strip()
            if not raw:
                continue
            answers[section] = _answer_number(raw, f"{self.path.name}: {key}")
        return answers

    def _validate_sections(self) -> None:
        found = [s["key"] for s in self.sections]
        missing = [k for k in SECTION_ORDER if k not in found]
        if missing:
            names = ", ".join(f":::{k}" for k in missing)
            raise ValueError(f"{self.path.name}: 고정 섹션이 빠졌습니다 → {names}")
        if found != SECTION_ORDER:
            raise ValueError(
                f"{self.path.name}: 고정 섹션 순서가 잘못됐습니다 → {found} "
                f"(기대: {SECTION_ORDER})"
            )

    def _validate_answers(self) -> None:
        """보기 목록과 front matter 정답 번호를 맞춰 본다.

        번호가 없으면 경고만 내고 정적 목록으로 발행한다(발행이 막히지 않게).
        숫자가 아니거나 보기 개수를 벗어나면 빌드를 실패시킨다.
        """
        found: dict[str, list[int]] = {}
        for item in self.md.choice_sets:
            found.setdefault(item["section"], []).append(item["count"])

        for section in ("problem", "practice"):
            num = SECTION_ORDER.index(section) + 1
            label = f"{num}. {SECTION_TITLES[section]}(:::{section})"
            key = "answer" if section == "problem" else "practice_answer"
            counts = found.get(section, [])
            count = counts[0] if counts else 0
            answer = self.answers.get(section)

            if len(counts) > 1:
                self.warnings.append(
                    f"{label} 에 ::: choices 블록이 {len(counts)}개 있습니다 — 첫 블록에만 정답이 붙습니다."
                )
            if answer is None:
                if count:
                    self.warnings.append(
                        f"{key} 미지정 — {label} 의 보기 {count}개가 정적 목록으로 나가고 "
                        f"클릭 정답 확인이 꺼집니다(front matter 에 {key}: <보기 번호> 를 넣으세요)."
                    )
                continue
            if not count:
                self.warnings.append(
                    f"{key}: {answer} 가 있지만 {label} 에 ::: choices 블록이 없습니다."
                )
            elif not 1 <= answer <= count:
                raise ValueError(
                    f"{self.path.name}: {key}={answer} 는 보기 번호를 벗어났습니다 "
                    f"→ {label} 의 보기는 1~{count} 번입니다."
                )

        extra = found.get("", [])
        if extra:
            self.warnings.append(
                "고정 섹션 밖에 ::: choices 블록이 있습니다 — 정답 번호가 붙지 않아 정적 목록으로 나갑니다."
            )

    @property
    def cat(self) -> dict:
        for c in self.cfg["categories"]:
            if c["key"] == self.category:
                return c
        raise KeyError(self.category)

    @property
    def date_human(self) -> str:
        return fmt_date(self.date)


def load_posts(cfg: dict) -> list[Post]:
    if not POSTS_DIR.exists():
        return []
    posts = []
    seen: dict[str, str] = {}
    for path in sorted(POSTS_DIR.glob("*.md")):
        raw = path.read_text(encoding="utf-8")
        meta, body = parse_front_matter(raw)
        post = Post(path, meta, body, cfg)
        if post.stem in seen:
            raise ValueError(f"slug 중복: {post.stem}")
        seen[post.stem] = path.name
        posts.append(post)
    posts.sort(key=lambda p: (p.date, p.stem), reverse=True)
    return posts


# ---------------------------------------------------------------------------
# 공통 조각
# ---------------------------------------------------------------------------

def nav_html(cfg: dict, active: str) -> str:
    items = [("", "전체", "/")]
    for cat in sorted(cfg["categories"], key=lambda c: c.get("order", 99)):
        items.append((cat["key"], cat["name"], f'/{cat["key"]}/'))
    parts = []
    for key, name, href in items:
        cls = "nav-link is-active" if key == active else "nav-link"
        parts.append(f'<a class="{cls}" href="{href}">{esc(name)}</a>')
    return "".join(parts)


def adsense_head(cfg: dict) -> str:
    client = str(cfg.get("adsense_client") or "").strip()
    if client:
        return (
            f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
            f'?client={esc(client)}" crossorigin="anonymous"></script>'
        )
    return (
        "<!-- 애드센스: site.json 의 \"adsense_client\" 에 ca-pub-... 를 넣고 build.py 를 다시 실행하면\n"
        "     아래 한 줄이 자동으로 살아납니다.\n"
        "     <script async src=\"https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXXXXXXXXXXXX\" crossorigin=\"anonymous\"></script>\n"
        "-->"
    )


def ad_slot(cfg: dict, where: str) -> str:
    client = str(cfg.get("adsense_client") or "").strip()
    if not client:
        return f'<!-- 광고 슬롯 자리({where}) : adsense_client 설정 시 표시 -->'
    return (
        f'<div class="ad-slot" data-ad-client="{esc(client)}">'
        f'<ins class="adsbygoogle" style="display:block" data-ad-client="{esc(client)}" '
        f'data-ad-slot="auto" data-ad-format="auto" data-full-width-responsive="true"></ins>'
        f"<script>(adsbygoogle=window.adsbygoogle||[]).push({{}});</script></div>"
    )


def page_shell(
    cfg: dict,
    *,
    title: str,
    description: str,
    body: str,
    active: str = "",
    canonical: str = "",
    body_class: str = "",
    og_type: str = "website",
    extra_head: str = "",
) -> str:
    base = cfg["base_url"].rstrip("/")
    site_title = cfg.get("title", "")
    subtitle = cfg.get("subtitle", "")
    css_v = asset_version("assets/css/main.css")
    js_v = asset_version("assets/js/main.js")
    full_title = title if title == site_title else f"{title} · {site_title}"
    canon = f'<link rel="canonical" href="{esc(base + canonical)}">' if canonical else ""

    return f"""<!DOCTYPE html>
<html lang="{esc(cfg.get('lang', 'ko'))}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="author" content="{esc(cfg.get('author', ''))}">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#0b0f19">
{canon}
<meta property="og:type" content="{esc(og_type)}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:site_name" content="{esc(site_title)}">
{f'<meta property="og:url" content="{esc(base + canonical)}">' if canonical else ''}
<meta name="twitter:card" content="summary">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="{esc(site_title)}" href="/feed.xml">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="{esc(KATEX_CSS)}">
<link rel="stylesheet" href="/assets/css/main.css?v={css_v}">
<script>document.documentElement.classList.add('js');</script>
{adsense_head(cfg)}
{extra_head}
</head>
<body class="{esc(body_class)}">
<a class="skip" href="#main">본문으로</a>
<div class="progress" aria-hidden="true"></div>
<header class="topbar">
  <div class="topbar-inner">
    <a class="brand" href="/">
      <span class="brand-mark" aria-hidden="true">
        <svg viewBox="0 0 28 28" width="26" height="26"><circle cx="14" cy="14" r="11.5" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="14" cy="14" r="3.4" fill="currentColor"/><path d="M14 2.5v5M14 20.5v5M2.5 14h5M20.5 14h5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg>
      </span>
      <span class="brand-text"><b>{esc(site_title)}</b><i>{esc(subtitle)}</i></span>
    </a>
    <nav class="nav" aria-label="주제">{nav_html(cfg, active)}</nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="footer">
  <div class="footer-inner">
    <div class="footer-brand">
      <b>{esc(site_title)}</b>
      <p>{esc(cfg.get('tagline', ''))}</p>
    </div>
    <div class="footer-links">
      <a href="/posts/">전체 글</a>
      <a href="/feed.xml">RSS</a>
      <a href="/sitemap.xml">사이트맵</a>
      <a href="https://github.com/{esc(cfg.get('author', ''))}" target="_blank" rel="noopener">GitHub</a>
    </div>
  </div>
  <div class="footer-note">
    <span>© {esc(cfg.get('author', ''))} · 매일 한 문제씩.</span>
    <span class="footer-glyph" aria-hidden="true">∫</span>
  </div>
</footer>
<script src="{esc(KATEX_JS)}" defer></script>
<script src="{esc(KATEX_AUTO)}" defer></script>
<script src="/assets/js/main.js?v={js_v}" defer></script>
</body>
</html>
"""


def post_card(post: Post, *, featured: bool = False) -> str:
    cat = post.cat
    cls = "card is-featured" if featured else "card"
    diff = f'<span class="chip chip-ghost">{esc(post.difficulty)}</span>' if post.difficulty else ""
    tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in post.tags[:3])
    return f"""<a class="{cls}" href="{post.url}" style="--accent:{cat['color']}">
  <div class="card-top">
    <span class="chip" style="--accent:{cat['color']}">{esc(cat['name'])}</span>
    <time datetime="{kstamp(post.date)}">{kstamp(post.date)}</time>
    {diff}
  </div>
  <h3 class="card-title">{esc(post.title)}</h3>
  <p class="card-summary">{esc(post.summary)}</p>
  <div class="card-bottom">
    <div class="card-tags">{tags}</div>
    <span class="card-more">읽기 <span aria-hidden="true">→</span></span>
  </div>
</a>"""


# ---------------------------------------------------------------------------
# 페이지 빌드
# ---------------------------------------------------------------------------

def build_index(cfg: dict, posts: list[Post]) -> str:
    latest = posts[0] if posts else None
    rest = posts[1:7]
    cats = sorted(cfg["categories"], key=lambda c: c.get("order", 99))

    stat_posts = len(posts)
    stat_cats = len({p.category for p in posts})

    hero = f"""<section class="hero">
  <div class="hero-grid" aria-hidden="true"></div>
  <svg class="hero-curve" viewBox="0 0 1200 420" preserveAspectRatio="none" aria-hidden="true">
    <path class="curve" d="M0,330 C180,330 240,90 380,90 C520,90 560,330 700,330 C840,330 900,120 1040,120 C1120,120 1170,240 1200,300" fill="none" stroke="url(#gc)" stroke-width="2.4"/>
    <path class="curve ghost" d="M0,300 C200,300 260,170 400,170 C540,170 580,300 720,300 C860,300 920,200 1060,200 C1140,200 1180,260 1200,290" fill="none" stroke="#58c4dd" stroke-width="1" stroke-dasharray="4 8" opacity=".45"/>
    <defs><linearGradient id="gc" x1="0" x2="1"><stop offset="0" stop-color="#58c4dd"/><stop offset=".55" stop-color="#83c167"/><stop offset="1" stop-color="#f4d03f"/></linearGradient></defs>
  </svg>
  <div class="hero-inner">
    <p class="eyebrow"><span class="dot"></span>매일 1문제 · {esc(cfg.get('subtitle', ''))}</p>
    <h1 class="hero-title">오늘의 한 문제를,<br><span class="grad">그림으로 이해한다.</span></h1>
    <p class="hero-lede">{esc(cfg.get('description', ''))}</p>
    <div class="hero-actions">
      {f'<a class="btn btn-primary" href="{latest.url}">최신 글 읽기 <span aria-hidden="true">→</span></a>' if latest else ''}
      <a class="btn btn-ghost" href="/posts/">전체 글 보기</a>
    </div>
    <dl class="hero-stats">
      <div><dt>정리한 문제</dt><dd>{stat_posts}</dd></div>
      <div><dt>다루는 과목</dt><dd>{stat_cats}</dd></div>
      <div><dt>업데이트</dt><dd>{kstamp(latest.date) if latest else '준비 중'}</dd></div>
    </dl>
  </div>
</section>"""

    cat_cards = "".join(
        f"""<a class="cat-card" href="/{c['key']}/" style="--accent:{c['color']}">
  <div class="cat-card-head">
    <span class="cat-dot"></span>
    <h3>{esc(c['name'])}</h3>
    <span class="cat-count">{sum(1 for p in posts if p.category == c['key'])}</span>
  </div>
  <p>{esc(c['desc'])}</p>
</a>"""
        for c in cats
    )

    latest_block = ""
    if latest:
        latest_block = f"""<section class="lane">
  <div class="lane-head">
    <h2>최신 문제</h2>
    <a class="lane-more" href="{latest.url}">{esc(latest.date_human)} <span aria-hidden="true">→</span></a>
  </div>
  {post_card(latest, featured=True)}
</section>"""

    rest_block = ""
    if rest:
        rest_block = f"""<section class="lane">
  <div class="lane-head">
    <h2>지난 문제</h2>
    <a class="lane-more" href="/posts/">전체 글 <span aria-hidden="true">→</span></a>
  </div>
  <div class="card-grid">{''.join(post_card(p) for p in rest)}</div>
</section>"""

    method = f"""<section class="lane">
  <div class="lane-head"><h2>이 블로그의 방식</h2></div>
  <div class="method-grid">
    <div class="method"><span class="method-num">1</span><h3>문제를 다시 쓴다</h3><p>기출·예상 문항을 그대로 옮기지 않고, 판단 기준이 드러나도록 조건과 보기를 재구성한다.</p></div>
    <div class="method"><span class="method-num">2</span><h3>그림으로 옮긴다</h3><p>집합·실행 순서·패킷 흐름처럼 말로 설명하면 흐려지는 것을 직접 그린 도해로 붙잡는다.</p></div>
    <div class="method"><span class="method-num">3</span><h3>함정을 남긴다</h3><p>틀리는 지점을 따로 표시하고, 같은 함정을 다시 밟지 않도록 확인 문제를 하나 남긴다.</p></div>
  </div>
</section>"""

    body = f"""{hero}
<div class="wrap">
  {latest_block}
  {rest_block}
  <section class="lane">
    <div class="lane-head"><h2>과목</h2></div>
    <div class="cat-grid">{cat_cards}</div>
  </section>
  {method}
</div>"""

    return page_shell(
        cfg,
        title=cfg.get("title", ""),
        description=cfg.get("description", ""),
        body=body,
        active="",
        canonical="/",
        body_class="page-home",
    )


def build_posts_index(cfg: dict, posts: list[Post]) -> str:
    groups = []
    for cat in sorted(cfg["categories"], key=lambda c: c.get("order", 99)):
        items = [p for p in posts if p.category == cat["key"]]
        if not items:
            continue
        rows = "".join(
            f"""<li><a href="{p.url}">
  <time datetime="{kstamp(p.date)}">{kstamp(p.date)}</time>
  <span class="row-title">{esc(p.title)}</span>
  <span class="row-meta">{esc(p.difficulty or '')}</span>
</a></li>"""
            for p in items
        )
        groups.append(
            f"""<section class="archive-group" style="--accent:{cat['color']}">
  <h2><span class="cat-dot"></span>{esc(cat['name'])} <span class="archive-count">{len(items)}</span></h2>
  <ul class="archive-list">{rows}</ul>
</section>"""
        )

    if not groups:
        groups.append('<p class="empty">아직 글이 없습니다. 첫 문제를 기다리는 중입니다.</p>')

    body = f"""<div class="wrap narrow">
  <header class="page-head">
    <p class="eyebrow"><span class="dot"></span>전체 글</p>
    <h1>문제 아카이브</h1>
    <p class="page-lede">지금까지 정리한 {len(posts)}개의 문제. 날짜순으로 쌓입니다.</p>
  </header>
  <input class="filter" type="search" placeholder="제목·태그로 찾기" aria-label="글 검색" data-filter>
  <div class="archive" data-archive>
  {''.join(groups)}
  </div>
</div>"""
    return page_shell(
        cfg,
        title="전체 글",
        description=f"{cfg.get('title', '')} — 지금까지 정리한 문제 아카이브.",
        body=body,
        active="",
        canonical="/posts/",
        body_class="page-archive",
    )


def build_category(cfg: dict, cat: dict, posts: list[Post]) -> str:
    items = [p for p in posts if p.category == cat["key"]]
    if items:
        listing = f'<div class="card-grid">{"".join(post_card(p) for p in items)}</div>'
    else:
        listing = '<p class="empty">첫 문제를 준비하고 있습니다.</p>'

    body = f"""<div class="wrap">
  <header class="page-head cat-head" style="--accent:{cat['color']}">
    <p class="eyebrow"><span class="dot"></span>{esc(cfg.get('title', ''))} · {esc(cat['name'])}</p>
    <h1>{esc(cat['name'])}</h1>
    <p class="page-lede">{esc(cat['desc'])}</p>
    <p class="cat-count-line">정리한 문제 <b>{len(items)}</b>개</p>
  </header>
  {listing}
</div>"""
    return page_shell(
        cfg,
        title=cat["name"],
        description=cat["desc"],
        body=body,
        active=cat["key"],
        canonical=f"/{cat['key']}/",
        body_class="page-category",
    )


def build_post(cfg: dict, post: Post, posts: list[Post]) -> str:
    cat = post.cat
    idx = posts.index(post)
    newer = posts[idx - 1] if idx > 0 else None
    older = posts[idx + 1] if idx + 1 < len(posts) else None

    chips = "".join(
        f'<a class="sec-chip" href="#{s["key"]}"><b>{s["num"]}</b>{esc(s["title"])}</a>'
        for s in post.sections
    )

    tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in post.tags)
    diff = f'<span class="chip chip-ghost">{esc(post.difficulty)}</span>' if post.difficulty else ""

    same_cat = [p for p in posts if p.category == post.category and p is not post][:3]
    related = ""
    if same_cat:
        related = (
            '<section class="related"><h2>같은 과목 문제</h2><ul class="archive-list">'
            + "".join(
                f'<li><a href="{p.url}"><time datetime="{kstamp(p.date)}">{kstamp(p.date)}</time>'
                f'<span class="row-title">{esc(p.title)}</span></a></li>'
                for p in same_cat
            )
            + "</ul></section>"
        )

    nav = ['<nav class="post-nav">']
    if older:
        nav.append(
            f'<a class="post-nav-item" href="{older.url}"><span class="pn-label">이전 문제</span>'
            f'<span class="pn-title">{esc(older.title)}</span></a>'
        )
    if newer:
        nav.append(
            f'<a class="post-nav-item is-next" href="{newer.url}"><span class="pn-label">다음 문제</span>'
            f'<span class="pn-title">{esc(newer.title)}</span></a>'
        )
    nav.append('<a class="post-nav-item is-home" href="/posts/"><span class="pn-label">목록</span>'
               '<span class="pn-title">전체 글 보기</span></a>')
    nav.append("</nav>")

    body = f"""<article class="post" style="--accent:{cat['color']}">
  <header class="post-head">
    <div class="post-meta">
      <a class="chip" href="/{cat['key']}/" style="--accent:{cat['color']}">{esc(cat['name'])}</a>
      <time datetime="{kstamp(post.date)}">{post.date_human}</time>
      <span class="meta-sep">·</span>
      <span>약 {post.reading}분</span>
      {diff}
    </div>
    <h1 class="post-title">{esc(post.title)}</h1>
    <p class="post-summary">{esc(post.summary)}</p>
    <div class="post-tags">{tags}</div>
    <nav class="sec-chips" aria-label="글 구성">{chips}</nav>
  </header>
  <div class="post-body">
    {post.html}
    {ad_slot(cfg, '본문 하단')}
  </div>
  {related}
  {''.join(nav)}
</article>"""

    return page_shell(
        cfg,
        title=post.title,
        description=post.summary or post.title,
        body=body,
        active=post.category,
        canonical=post.url,
        body_class="page-post",
        og_type="article",
    )


def build_404(cfg: dict) -> str:
    body = """<div class="wrap narrow center">
  <p class="code-404" aria-hidden="true">404</p>
  <h1>이 페이지는 공집합입니다</h1>
  <p class="page-lede">∅ — 요청하신 주소에는 아무 원소도 없습니다. 링크가 바뀌었거나, 아직 쓰지 않은 글일 수 있습니다.</p>
  <div class="hero-actions center">
    <a class="btn btn-primary" href="/">첫 화면으로</a>
    <a class="btn btn-ghost" href="/posts/">전체 글 보기</a>
  </div>
</div>"""
    return page_shell(
        cfg,
        title="찾을 수 없음",
        description="페이지를 찾을 수 없습니다.",
        body=body,
        active="",
        body_class="page-404",
    )


def build_sitemap(cfg: dict, posts: list[Post]) -> str:
    base = cfg["base_url"].rstrip("/")
    urls = [("/", None), ("/posts/", None)]
    for cat in cfg["categories"]:
        urls.append((f"/{cat['key']}/", None))
    parts = []
    for path, _ in urls:
        parts.append(f"  <url><loc>{base}{path}</loc><changefreq>daily</changefreq><priority>0.8</priority></url>")
    for p in posts:
        parts.append(
            f"  <url><loc>{base}{p.url}</loc><lastmod>{kstamp(p.date)}</lastmod>"
            f"<changefreq>monthly</changefreq><priority>0.9</priority></url>"
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(parts)
        + "\n</urlset>\n"
    )


def build_robots(cfg: dict) -> str:
    base = cfg["base_url"].rstrip("/")
    return f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n"


def build_feed(cfg: dict, posts: list[Post]) -> str:
    base = cfg["base_url"].rstrip("/")
    items = []
    for p in posts[:20]:
        items.append(
            f"""  <item>
    <title>{esc(p.title)}</title>
    <link>{base}{p.url}</link>
    <guid isPermaLink="true">{base}{p.url}</guid>
    <pubDate>{p.date.strftime('%a, %d %b %Y 00:00:00 +0900')}</pubDate>
    <category>{esc(p.cat['name'])}</category>
    <description>{esc(p.summary)}</description>
  </item>"""
        )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>{esc(cfg.get('title', ''))} · {esc(cfg.get('subtitle', ''))}</title>
  <link>{base}/</link>
  <description>{esc(cfg.get('description', ''))}</description>
  <language>ko</language>
  <atom:link href="{base}/feed.xml" rel="self" type="application/rss+xml"/>
{chr(10).join(items)}
</channel>
</rss>
"""


# ---------------------------------------------------------------------------
# 실행
# ---------------------------------------------------------------------------

def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def prune_stale(posts: list[Post], verbose: bool) -> list[str]:
    """원본 .md 가 사라진 글의 생성 디렉터리를 정리한다."""
    removed = []
    keep = {p.stem for p in posts}
    if not POSTS_DIR.exists():
        return removed
    for child in POSTS_DIR.iterdir():
        if child.is_dir() and (child / "index.html").exists() and child.name not in keep:
            for sub in sorted(child.rglob("*"), reverse=True):
                if sub.is_file():
                    sub.unlink()
                elif sub.is_dir():
                    sub.rmdir()
            child.rmdir()
            removed.append(child.name)
            if verbose:
                print(f"  · 정리: posts/{child.name}/")
    return removed


def main(argv: list[str]) -> int:
    quiet = "--quiet" in argv
    strict = "--strict" in argv
    cfg = load_config()
    posts = load_posts(cfg)

    warnings = [(post.path.name, w) for post in posts for w in post.warnings]
    if warnings:
        if strict:
            lines = "\n".join(f"  · {name}: {w}" for name, w in warnings)
            raise ValueError(f"정답 번호 검사에서 경고 {len(warnings)}건 (--strict):\n{lines}")
        for name, w in warnings:
            print(f"경고: {name}: {w}", file=sys.stderr)

    if not quiet:
        print(f"빌드: {len(posts)}개 글 · 사이트 {cfg['base_url']}")

    generated = []

    def emit(rel: str, content: str) -> None:
        write(ROOT / rel, content)
        generated.append(rel)

    emit("index.html", build_index(cfg, posts))
    emit("posts/index.html", build_posts_index(cfg, posts))
    for cat in cfg["categories"]:
        emit(f"{cat['key']}/index.html", build_category(cfg, cat, posts))
    for post in posts:
        emit(f"posts/{post.stem}/index.html", build_post(cfg, post, posts))
    emit("404.html", build_404(cfg))
    emit("sitemap.xml", build_sitemap(cfg, posts))
    emit("robots.txt", build_robots(cfg))
    emit("feed.xml", build_feed(cfg, posts))
    emit(".nojekyll", "")

    removed = prune_stale(posts, verbose=not quiet)

    if not quiet:
        print(f"  · 생성 {len(generated)}개 파일")
        if removed:
            print(f"  · 오래된 글 {len(removed)}개 정리")
        for post in posts:
            quiz = ""
            if post.answers:
                got = ", ".join(
                    f"{'①' if k == 'problem' else '④'}{v}" for k, v in post.answers.items()
                )
                quiz = f"  [정답 {got}]"
            print(f"  · {kstamp(post.date)}  [{post.cat['name']}]  {post.title}  → {post.url}{quiz}")
        print("완료.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except ValueError as err:
        print(f"빌드 실패: {err}", file=sys.stderr)
        sys.exit(1)
