#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
새 글 뼈대를 만든다.

    python3 scripts/new_post.py --category sqld --title "윈도우 함수의 프레임"
    python3 scripts/new_post.py -c adsp -t "정규화와 이상 현상" --date 2026-12-17
    python3 scripts/new_post.py -c security -t "ARP 스푸핑" --slug arp-spoofing --answer 2 --practice-answer 3

만들어진 뒤에는 본문을 채우고

    python3 scripts/build.py

를 실행하면 사이트에 반영된다. 고정 섹션 4개와 보기 블록은 미리 채워 두었으므로
지우지만 않으면 빌드 검증을 통과한다.

`answer`(① 오늘의 문제) · `practice_answer`(④ 관련 연습문제)는 보기 번호다. 두 섹션의
`::: choices` 가 클릭해서 정답을 확인하는 보기 카드로 렌더링되므로, 본문을 고쳐 보기
순서가 바뀌면 이 번호도 함께 고쳐야 한다. 비워 두면 빌드가 경고하고 정적 목록으로 나간다.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KST = timezone(timedelta(hours=9))

TEMPLATE = """---
title: "{title}"
date: {date}
category: {category}
tags: []
summary: "{summary}"
difficulty: 중
answer: {answer}
practice_answer: {practice_answer}
---

::: problem 기출 변형 · {catname}
문제 상황을 여기에 적는다. 표가 필요하면 마크다운 표로.

::: choices
보기 1
보기 2
보기 3
보기 4
:::
:::

::: diagram 무엇을 그릴지 한 줄로
이 그림이 답하는 질문을 먼저 쓴다.

<figure class="fig">
<svg viewBox="0 0 760 320" role="img" aria-label="도해 설명">
  <rect x="0" y="0" width="760" height="320" fill="none"/>
  <text x="380" y="160" text-anchor="middle" style="fill:#58c4dd;font-size:14px">여기에 도해</text>
</svg>
<figcaption>그림 1 — 캡션.</figcaption>
</figure>
:::

::: explain
## 1단계 — 첫 번째로 볼 것
설명.

::: trap 자주 틀리는 지점
함정 내용.
:::
:::

::: practice 같은 함정, 다른 옷
연습문제.

::: choices
보기 1
보기 2
보기 3
보기 4
:::

::: answer 정답 · 풀이
풀이.
:::
:::
"""


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="새 글 뼈대 만들기")
    parser.add_argument("-c", "--category", required=True, help="sqld | adsp | security")
    parser.add_argument("-t", "--title", required=True, help="글 제목")
    parser.add_argument("--date", help="YYYY-MM-DD (기본: 오늘, 한국 시간)")
    parser.add_argument("--slug", help="URL 조각 (기본: 제목의 영문/숫자)")
    parser.add_argument("--summary", default="", help="한 줄 요약")
    parser.add_argument("--answer", type=int, default=1, help="① 오늘의 문제 정답 보기 번호 (기본 1)")
    parser.add_argument("--practice-answer", type=int, default=1, help="④ 연습문제 정답 보기 번호 (기본 1)")
    args = parser.parse_args(argv)

    cfg = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
    cats = {c["key"]: c for c in cfg["categories"]}
    if args.category not in cats:
        print(f"카테고리는 {list(cats)} 중 하나여야 합니다.", file=sys.stderr)
        return 1

    day = args.date or datetime.now(KST).strftime("%Y-%m-%d")
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", day):
        print("--date 는 YYYY-MM-DD 형식이어야 합니다.", file=sys.stderr)
        return 1

    if not 1 <= args.answer <= 9 or not 1 <= args.practice_answer <= 9:
        print("--answer / --practice-answer 는 보기 번호(1~9)여야 합니다.", file=sys.stderr)
        return 1

    slug = args.slug or slugify(args.title) or "daily-problem"
    path = ROOT / "posts" / f"{day}-{slug}.md"
    if path.exists():
        print(f"이미 있습니다: {path.relative_to(ROOT)}", file=sys.stderr)
        return 1

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        TEMPLATE.format(
            title=args.title.replace('"', "'"),
            date=day,
            category=args.category,
            catname=cats[args.category]["name"],
            summary=args.summary or args.title,
            answer=args.answer,
            practice_answer=args.practice_answer,
        ),
        encoding="utf-8",
    )
    print(f"만들었습니다: {path.relative_to(ROOT)}")
    print(f"정답 번호: ① {args.answer}번 · ④ {args.practice_answer}번 — 보기 순서를 바꾸면 front matter 도 고치세요.")
    print("본문을 채운 뒤 `python3 scripts/build.py` 를 실행하세요.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
