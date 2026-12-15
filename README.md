# 매일 1문제 · SQLD · ADsP · 정보보안기사

https://biblepark.github.io/ — 자격증 공부를 **매일 한 문제씩** 정리하는 블로그.
문제 하나마다 ① 문제 ② 그림 도해 ③ 단계별 해설 + 함정 ④ 연습문제 네 칸이 고정으로 붙는다.

- 빌드 도구: `scripts/build.py` (파이썬 표준 라이브러리만, 외부 패키지 없음)
- 배포: `main` 브랜치 `/` → GitHub Pages (legacy) 그대로 사용
- 결과물 HTML 도 저장소에 함께 커밋한다.

## 매일 하는 일

0. (선택) 뼈대 자동 생성

   ```bash
   python3 scripts/new_post.py -c sqld -t "윈도우 함수의 프레임"
   ```

1. 글 파일 하나 추가

   ```
   posts/2026-12-16-window-function-frame.md
   ```

   ```markdown
   ---
   title: "윈도우 함수의 프레임 — ROWS와 RANGE는 무엇이 다른가"
   date: 2026-12-16
   category: sqld          # sqld | adsp | security
   tags: [윈도우 함수, 프레임]
   summary: "한 줄 요약."
   difficulty: 중
   ---

   ::: problem 기출 변형 · 2과목
   문제 내용
   ::: choices
   보기1
   보기2
   보기3
   보기4
   :::
   :::

   ::: diagram 그림 설명
   <figure class="fig"> ... 인라인 SVG ... </figure>
   :::

   ::: explain
   ## 1단계 — ...
   본문
   ::: trap 자주 틀리는 지점
   ...
   :::
   :::

   ::: practice 연습문제
   ...
   ::: answer 정답 · 풀이
   ...
   :::
   :::
   ```

2. 빌드

   ```bash
   python3 scripts/build.py
   ```

3. 커밋 · 푸시 → GitHub Pages 자동 배포 (보통 1분 이내)

   ```bash
   git add -A && git commit -m "post: 2026-12-16 윈도우 함수 프레임" && git push
   ```

## 문법 요약

| 블록 | 쓰임 |
| --- | --- |
| `::: problem` | ① 오늘의 문제 (필수) |
| `::: diagram` | ② 핵심 원리 도해 (필수) |
| `::: explain` | ③ 단계별 해설 (필수) |
| `::: practice` | ④ 관련 연습문제 (필수) |
| `::: choices` | 보기 목록 (자동 번호) |
| `::: trap` / `::: note` / `::: tip` | 함정 · 참고 · 팁 박스 |
| `::: formula` | 수식 강조 박스 |
| `::: answer` | 접히는 정답 (버튼으로 열기) |

네 개의 고정 섹션이 없거나 순서가 틀리면 **빌드가 실패**한다. 빠뜨린 채 배포되는 일은 없다.

수식은 `$...$`(인라인), `$$...$$`(블록)로 쓰면 KaTeX가 그린다.
코드 블록은 ` ```sql ` 처럼 언어를 적으면 하이라이팅된다.

## 설정

`site.json`

- `adsense_client`: 구글 애드센스 승인 뒤 `ca-pub-...` 값을 넣고 다시 빌드하면
  모든 페이지 `<head>`에 스크립트가, 글 본문 하단에 광고 슬롯이 자동으로 생긴다.
  비워두면 주석으로만 남는다.
- `categories`: 과목(키·이름·색·설명)을 추가하면 목록·네비·사이트맵에 함께 반영된다.

## 구조

```
site.json               사이트 설정
scripts/build.py        빌더
posts/*.md              글 원본 (여기만 쓰면 된다)
assets/                 css · js · favicon
index.html              생성물 (손대지 않음)
posts/<slug>/index.html 생성물
sqld/ adsp/ security/   생성물
sitemap.xml robots.txt feed.xml 404.html
.nojekyll               Jekyll 처리 끄기
```

`posts/*.md`를 지우고 다시 빌드하면 그 글의 생성 디렉터리도 함께 정리된다.
