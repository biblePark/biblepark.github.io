---
title: "파일 이름 하나에 울타리가 뚫린다 — 디렉터리 트래버설과 경로 정규화"
date: 2027-01-02
category: security
tags: [디렉터리 트래버설, 경로 조작, Path Traversal, 경로 정규화, 허용 목록, 웹 보안, 파일 다운로드]
summary: "디렉터리 트래버설(경로 조작)은 파일 이름을 받는 파라미터에 ../ 같은 상위 경로 표기를 넣어, 허용된 폴더 밖의 파일을 읽어 가는 공격이다. img/shirt.jpg 대신 img/../../WEB-INF/web.xml 이 들어오면 서버는 문자열을 그대로 해석해 기준 폴더를 벗어난다. 막는 핵심은 URL 디코딩 뒤 경로를 정규화하고 기준 폴더 안인지 확인하는 것, 그리고 파일 이름을 허용 목록으로 검증하는 것이다. 캐시 오염·세션 하이재킹·SQL 인젝션과 갈라 네 보기를 검산한다."
difficulty: 중
answer: 1
practice_answer: 2
---

::: problem 기출 변형 · 3과목 애플리케이션 보안
쇼핑몰 상품 화면이 `view.jsp?file=shirt.jpg`처럼 파일 이름을 받아, 웹 루트 아래 `img/` 폴더의 파일을 보여 준다. 공격자가 `file=../../WEB-INF/web.xml`처럼 **상위 폴더로 올라가는 경로**를 넣어 허용된 폴더 밖의 파일을 읽어 가려 한다. 이 공격에 대한 설명으로 옳은 것은?

::: choices
`../`처럼 상위 폴더로 올라가는 경로를 넣어 허용된 폴더 밖의 파일을 읽어 간다.
서버 응답 헤더를 조작해 캐시에 가짜 응답을 쌓아 둔다.
쿠키의 세션 식별자를 바꿔 다른 이용자의 로그인 상태를 빌려 쓴다.
질의 문자열에 SQL 조각을 붙여 데이터베이스의 표를 읽어 낸다.
:::
:::

::: diagram 같은 파라미터, 다른 경로 — `../` 가 울타리를 넘는다
그림 1 왼쪽 위처럼 `?file=shirt.jpg` 는 `img/` 안의 파일을 가리킨다. 그런데 `?file=../../WEB-INF/web.xml` 이 들어오면 서버는 `img/` 뒤에 문자열을 그대로 이어 붙이고, `..` 를 "한 단계 위 폴더"로 해석해 `img/` → `shop/` → `srv/` 로 두 칸 올라간다. 결국 기준 폴더 밖의 설정 파일 `WEB-INF/web.xml` 이 열린다 — 이것이 **디렉터리 트래버설(경로 조작)** 이다. 오른쪽처럼 막으려면 먼저 경로를 **정규화**해 기준 폴더(`/srv/shop/img`) 안에 있는지 확인하고, 파일 이름은 **허용 목록**으로 거르고, 웹 서버 권한을 낮춰야 한다. 네 보기 중 이 설명에 맞는 것은 **①** 하나다.

<figure class="fig">
<svg viewBox="0 0 760 504" role="img" aria-labelledby="dt-t">
  <title id="dt-t">디렉터리 트래버설 도해. 왼쪽에는 허용된 img 폴더 안의 shirt.jpg, hat.png, logo.png 파일과, ../ 두 번으로 울타리를 넘어 허용 범위 밖의 WEB-INF/web.xml, /etc/passwd, app-config.yml 에 닿는 경로가 그려져 있다. 오른쪽에는 방어법으로 경로 정규화 뒤 기준 폴더 확인, 파일 이름 허용 목록, 낮은 권한과 디렉터리 목록 끄기, 로그 탐지가 적혀 있다. 아래 네 보기 카드 가운데 1번이 초록색 정답이다.</title>
  <defs>
    <marker id="dt-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#ff9b91"/>
    </marker>
    <radialGradient id="dt-glow" cx="30%" cy="8%" r="85%">
      <stop offset="0%" stop-color="#fc6255" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#fc6255" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="504" fill="url(#dt-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#ff9b91;font-size:11px">디렉터리 트래버설 — 파일 이름 하나로 허용된 폴더(img/) 밖을 연다</text>

  <rect x="20" y="38" width="360" height="330" rx="10" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="57" style="fill:#8fd8ea;font-size:9.2px;font-weight:700">① 정상 요청 vs 공격 요청 — 같은 파라미터, 다른 경로</text>

  <text x="34" y="80" style="fill:#b9dcab;font-size:8.2px;font-family:ui-monospace,monospace">?file=shirt.jpg   →  img/shirt.jpg  ✓</text>
  <text x="34" y="97" style="fill:#ff9b91;font-size:8.2px;font-family:ui-monospace,monospace">?file=../../WEB-INF/web.xml   →  울타리 밖 ✗</text>

  <rect x="34" y="110" width="178" height="152" rx="9" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.7" stroke-width="1.3" stroke-dasharray="6 4"/>
  <text x="44" y="127" style="fill:#8fd8ea;font-size:8.2px;font-weight:700">img/ — 허용된 기준 폴더</text>
  <rect x="44" y="136" width="100" height="26" rx="5" fill="#58c4dd" fill-opacity="0.12" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1"/>
  <text x="52" y="153" style="fill:#d3e9f2;font-size:8px;font-family:ui-monospace,monospace">shirt.jpg</text>
  <rect x="44" y="168" width="100" height="26" rx="5" fill="#58c4dd" fill-opacity="0.12" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1"/>
  <text x="52" y="185" style="fill:#d3e9f2;font-size:8px;font-family:ui-monospace,monospace">hat.png</text>
  <rect x="44" y="200" width="100" height="26" rx="5" fill="#58c4dd" fill-opacity="0.12" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1"/>
  <text x="52" y="217" style="fill:#d3e9f2;font-size:8px;font-family:ui-monospace,monospace">logo.png</text>
  <text x="44" y="250" style="fill:#9fb0c8;font-size:7.6px">이 안의 파일만 내려주어야 한다</text>

  <line x1="212" y1="186" x2="246" y2="186" stroke="#ff9b91" stroke-width="1.6" marker-end="url(#dt-ar)"/>
  <text x="229" y="172" text-anchor="middle" style="fill:#ff9b91;font-size:7.6px;font-family:ui-monospace,monospace">.. / ..</text>
  <text x="229" y="204" text-anchor="middle" style="fill:#9fb0c8;font-size:7.2px">한 칸씩 위로</text>

  <rect x="250" y="116" width="116" height="146" rx="9" fill="#fc6255" fill-opacity="0.06" stroke="#fc6255" stroke-opacity="0.7" stroke-width="1.3" stroke-dasharray="6 4"/>
  <text x="258" y="133" style="fill:#ff9b91;font-size:8.2px;font-weight:700">허용 범위 밖</text>
  <rect x="258" y="142" width="100" height="26" rx="5" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.5" stroke-width="1"/>
  <text x="264" y="159" style="fill:#ffd0cb;font-size:7.4px;font-family:ui-monospace,monospace">WEB-INF/web.xml</text>
  <rect x="258" y="174" width="100" height="26" rx="5" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.5" stroke-width="1"/>
  <text x="264" y="191" style="fill:#ffd0cb;font-size:7.4px;font-family:ui-monospace,monospace">/etc/passwd</text>
  <rect x="258" y="206" width="100" height="26" rx="5" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.5" stroke-width="1"/>
  <text x="264" y="223" style="fill:#ffd0cb;font-size:7.4px;font-family:ui-monospace,monospace">app-config.yml</text>
  <text x="258" y="250" style="fill:#9fb0c8;font-size:7.4px">설정·비밀번호·시스템 파일</text>

  <text x="34" y="284" style="fill:#d3e9f2;font-size:8px">경로의 .. 는 "한 단계 위 폴더"라는 뜻이다</text>
  <text x="34" y="302" style="fill:#ff9b91;font-size:7.7px;font-family:ui-monospace,monospace">img/../../WEB-INF/web.xml → /srv/WEB-INF/web.xml</text>
  <text x="34" y="322" style="fill:#9fb0c8;font-size:7.8px">브라우저가 아니라 서버가 이 문자열을 해석한다</text>
  <text x="34" y="340" style="fill:#9fb0c8;font-size:7.8px">%2e%2e%2f 처럼 URL 인코딩으로 .. 를 숨겨 보내기도</text>

  <rect x="396" y="38" width="344" height="330" rx="10" fill="#83c167" fill-opacity="0.05" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="410" y="57" style="fill:#b9dcab;font-size:8.8px;font-weight:700">② 막는 법 — 정규화한 뒤 울타리 안인지 확인한다</text>

  <rect x="406" y="66" width="324" height="94" rx="8" fill="#83c167" fill-opacity="0.06" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="414" y="82" style="fill:#b9dcab;font-size:8.6px;font-weight:700">① 경로를 정규화하고 기준 폴더 안인지 확인</text>
  <text x="414" y="99" style="fill:#d3e9f2;font-size:7.7px;font-family:ui-monospace,monospace">base = /srv/shop/img</text>
  <text x="414" y="115" style="fill:#d3e9f2;font-size:7.7px;font-family:ui-monospace,monospace">join  → /srv/shop/img/../../WEB-INF/web.xml</text>
  <text x="414" y="131" style="fill:#f7e39a;font-size:7.7px;font-family:ui-monospace,monospace">normpath → /srv/WEB-INF/web.xml</text>
  <text x="414" y="148" style="fill:#ff9b91;font-size:7.7px;font-family:ui-monospace,monospace">commonpath ≠ base → 403 거부</text>

  <rect x="406" y="166" width="324" height="70" rx="8" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.1"/>
  <text x="414" y="182" style="fill:#8fd8ea;font-size:8.6px;font-weight:700">② 파일 이름은 허용 목록(allowlist)으로</text>
  <text x="414" y="199" style="fill:#d3e9f2;font-size:7.9px">목록에 있는 이름·확장자만 통과 (예: shirt.jpg, hat.png)</text>
  <text x="414" y="215" style="fill:#d3e9f2;font-size:7.9px">먼저 URL 디코딩 → .. 와 경로 구분자를 금지·제거</text>
  <text x="414" y="229" style="fill:#9fb0c8;font-size:7.8px">번호 → 파일명 대응표에서 고르게 하면 더 안전하다</text>

  <rect x="406" y="242" width="324" height="62" rx="8" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.1"/>
  <text x="414" y="258" style="fill:#8fd8ea;font-size:8.6px;font-weight:700">③ 웹 루트 밖 파일은 낮은 권한으로</text>
  <text x="414" y="275" style="fill:#d3e9f2;font-size:7.9px">웹 서버 계정이 /etc/shadow·DB 설정을 못 읽게 권한 분리</text>
  <text x="414" y="291" style="fill:#d3e9f2;font-size:7.9px">디렉터리 목록 보기 끄기 · 오류에 전체 경로 노출 금지</text>

  <rect x="406" y="310" width="324" height="52" rx="8" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.45" stroke-width="1.1"/>
  <text x="414" y="326" style="fill:#f7e39a;font-size:8.6px;font-weight:700">④ 탐지 — 로그에서 ../ 패턴 찾기</text>
  <text x="414" y="343" style="fill:#d3e9f2;font-size:7.9px">../ , %2e%2e , ..%2f , ..\ 가 든 요청을 기록·차단</text>
  <text x="414" y="356" style="fill:#9fb0c8;font-size:7.6px">WAF 규칙으로도 같은 패턴을 막는다</text>

  <rect x="20" y="386" width="171" height="80" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="34" y="408" style="fill:#b9dcab;font-size:8.4px;font-weight:700">① ../ 로 상위 폴더로</text>
  <text x="34" y="427" style="fill:#c3ccdf;font-size:8px">경로 조작 = 디렉터리 트래버설</text>
  <text x="34" y="442" style="fill:#c3ccdf;font-size:8px">허용 폴더 밖 설정 파일 열람</text>
  <text x="34" y="458" style="fill:#b9dcab;font-size:8px;font-weight:700">→ 정답</text>

  <rect x="203" y="386" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="217" y="408" style="fill:#8fd8ea;font-size:8.4px;font-weight:700">② 응답 헤더를 조작</text>
  <text x="217" y="427" style="fill:#c3ccdf;font-size:8px">캐시에 가짜 응답을 쌓는다</text>
  <text x="217" y="442" style="fill:#c3ccdf;font-size:8px">→ 웹 캐시 포이즈닝</text>
  <text x="217" y="458" style="fill:#9fb0c8;font-size:8px">→ 오답</text>

  <rect x="386" y="386" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="408" style="fill:#8fd8ea;font-size:8.4px;font-weight:700">③ 세션 값을 바꾼다</text>
  <text x="400" y="427" style="fill:#c3ccdf;font-size:8px">다른 이용자로 행세한다</text>
  <text x="400" y="442" style="fill:#c3ccdf;font-size:8px">→ 세션 하이재킹</text>
  <text x="400" y="458" style="fill:#9fb0c8;font-size:8px">→ 오답</text>

  <rect x="569" y="386" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="408" style="fill:#8fd8ea;font-size:8.4px;font-weight:700">④ SQL 조각을 붙인다</text>
  <text x="583" y="427" style="fill:#c3ccdf;font-size:8px">데이터베이스의 표를 읽는다</text>
  <text x="583" y="442" style="fill:#c3ccdf;font-size:8px">→ SQL 인젝션</text>
  <text x="583" y="458" style="fill:#9fb0c8;font-size:8px">→ 오답</text>

  <text x="380" y="490" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">정답 ① — 디렉터리 트래버설(경로 조작)은 ../ 로 기준 폴더 밖의 파일에 접근한다</text>
</svg>
<figcaption>그림 1 — 왼쪽: <b>img/</b> 안의 파일을 내려주는 파라미터에 <code>../../</code> 가 들어오면 <b>img → shop → srv</b> 로 두 칸 올라가 <code>WEB-INF/web.xml</code> 이 열린다. 오른쪽: 정규화 뒤 <b>commonpath</b> 확인과 <b>허용 목록</b>이 울타리를 지킨다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#fc6255"></i><b><code>../</code> = 한 칸 위 폴더</b> 경로 문자열에 상위 디렉터리 표기를 넣어 기준 폴더 밖을 가리킨다.</li>
<li><i style="--c:#83c167"></i><b>정규화 + 기준 폴더 확인</b> 이어 붙인 경로를 정리한 뒤 기준 폴더 안에 있는지 검사한다.</li>
<li><i style="--c:#83c167"></i><b>정답 ①</b> 나머지 셋은 캐시 포이즈닝·세션 하이재킹·SQL 인젝션의 설명이다.</li>
</ul>
:::

::: explain 문자열이 경로가 되는 순간 — 디렉터리 트래버설
## 1단계 — 파일 이름 하나가 경로를 바꾼다

취약한 코드는 흔히 사용자 입력을 경로에 **그대로 이어 붙인다**.

```text
BASE = "/srv/shop/img"
file = 요청 파라미터 "file"
열 파일 = BASE + "/" + file
```

정상 요청이면 아무 문제가 없다. 그러나 `file` 에 `..` 가 들어오면 이야기가 달라진다. `..` 는 "한 단계 위 디렉터리"를 뜻하는 특수한 경로 표기다.

| 요청 `file` 값 | 이어 붙인 경로 | 정규화 결과 | 기준 폴더 안인가 |
| --- | --- | --- | --- |
| `shirt.jpg` | `/srv/shop/img/shirt.jpg` | 그대로 | ✓ |
| `../../WEB-INF/web.xml` | `/srv/shop/img/../../WEB-INF/web.xml` | `/srv/WEB-INF/web.xml` | ✗ |
| `..%2f..%2fetc%2fpasswd` (URL 디코딩 후) | `/srv/shop/img/../../etc/passwd` | `/srv/etc/passwd` | ✗ |

- `img/` → `..` → `shop/` → `..` → `srv/`. `../` 두 번이면 두 칸 위로 올라간다.
- 그래서 기준 폴더가 `/srv/shop/img` 라도, 문자열이 이어 붙은 결과는 `/srv/WEB-INF/web.xml` 이 되어 **울타리 밖**을 연다.
- 이 공격을 **디렉터리 트래버설(Directory Traversal)**, **경로 조작(Path Traversal)** 이라고 부른다. 원래는 웹 루트 안의 파일만 내려주려던 기능이 상위 경로 표기 하나로 뚫리는 것이다.

## 2단계 — 무엇을 노리는가

| 노리는 파일 | 얻는 것 |
| --- | --- |
| `WEB-INF/web.xml`, `application.properties`, `.env` | 데이터베이스 비밀번호, API 키, 내부 주소 |
| `/etc/passwd` | 시스템 계정 목록 (사용자 이름·홈 디렉터리) |
| `/etc/shadow` | 비밀번호 해시 — 보통 권한 때문에 못 읽지만, 권한이 느슨하면 위험 |
| 애플리케이션 소스·백업 파일·로그 | 코드 구조, 세션 키, 개인정보 |
| `~/.ssh/id_rsa` | 서버 접속용 개인키 |

여기서 끝나지 않는다. 파일을 **읽는** 것만으로도 설정의 비밀번호를 얻어 관리자 계정을 노릴 수 있고, 업로드·저장 기능에 같은 구멍이 있으면 파일을 **쓰는** 경로 조작으로 웹셸을 올려 원격 코드 실행까지 이어질 수 있다. PHP의 `include` 처럼 파일을 실행하는 기능에 걸리면 **LFI(로컬 파일 포함)** 라고 부르며 코드 실행으로 번지기도 한다.

## 3단계 — 막는 법: 문자열 검사가 아니라 경로 확인

::: formula
$$ \text{허용} \iff \operatorname{normpath}\!\left(\text{BASE} + \text{"/"} + \text{file}\right) \text{ 가 } \text{BASE} \text{ 안} $$
:::

1. **경로를 정규화한 뒤 기준 폴더 안인지 확인한다.** `..` 를 해석해 실제 목적 경로를 만든 다음, 그 경로가 기준 폴더로 시작하는지(또는 `commonpath` 가 기준 폴더와 같은지) 검사한다. 다르면 403으로 거부한다.
2. **파일 이름은 허용 목록으로 검증한다.** 이름에 경로 구분자(`/`, `\`)와 `..` 를 허용하지 않고, 정해진 이름·확장자만 통과시킨다. 가장 좋은 방법은 파일 이름을 그대로 받지 않고 **번호 → 파일명 대응표**에서 찾는 것이다.
3. **권한을 낮추고 노출을 줄인다.** 웹 서버 계정이 꼭 필요한 폴더만 읽게 하고, 디렉터리 목록 보기(리스팅)를 끄고, 오류 메시지에 전체 경로를 노출하지 않는다.

```python
import os

BASE = "/srv/shop/img"

def safe_path(name: str):
    target = os.path.normpath(os.path.join(BASE, name))
    if os.path.commonpath([BASE, target]) != BASE:
        return None          # 기준 폴더 밖 → 403
    if not os.path.isfile(target):
        return None
    return target
```

이 판정을 세 입력에 직접 돌린 결과다.

| `name` | `target` | `inside` | 처리 |
| --- | --- | --- | --- |
| `shirt.jpg` | `/srv/shop/img/shirt.jpg` | True | 통과 |
| `../../WEB-INF/web.xml` | `/srv/WEB-INF/web.xml` | False | 거부 |
| `..%2f..%2fetc%2fpasswd` (디코딩 후) | `/srv/etc/passwd` | False | 거부 |

::: note 정규화 전에 디코딩부터
요청에는 `..` 가 `%2e%2e` 로, `/` 가 `%2f` 로 인코딩되어 올 수 있다. 서버가 파라미터를 **디코딩한 뒤** 경로로 쓰는 경우라면 검사도 디코딩 뒤에 해야 한다. 디코딩 전 문자열에서 `../` 만 찾으면 `..%2f` 를 그냥 지나친다.
:::

::: note 심볼릭 링크까지 생각하면
`normpath` 는 문자열만 정리할 뿐 심볼릭 링크를 따라가지는 않는다. 기준 폴더 안에 밖을 가리키는 링크가 있다면 `realpath` 로 실제 경로를 확인해야 한다.
:::

## 4단계 — 함정 다섯 가지

::: trap "`../` 문자열만 지우면 막힌다"
`....//` 에서 `../` 를 한 번 지우면 `../` 가 다시 남는다. `..%2f`, `%2e%2e%2f`, `..././` 처럼 표현도 많다. 지우기 필터보다 **디코딩 → 정규화 → 기준 폴더 확인** 순서가 안전하다.
:::

::: trap "브라우저가 `../` 를 정리해 보내니 서버까지 오지 않는다"
공격자는 브라우저 주소창을 쓰지 않는다. 프록시·스크립트·`curl` 로 요청을 직접 만들고, URL 인코딩으로 경로를 숨겨 보낸다. 서버가 문자열을 해석하는 이상 서버에서 막아야 한다.
:::

::: trap "디렉터리 목록 보기를 끄면 트래버설도 막힌다"
목록 보기를 끄면 파일 **이름이 안 보일** 뿐이다. `WEB-INF/web.xml` 처럼 이름을 짐작할 수 있는 파일은 경로를 직접 넣어 여전히 읽힌다. 숨기기와 접근 통제는 다르다.
:::

::: trap "HTTPS를 쓰면 경로 조작도 막힌다"
HTTPS는 전송 구간을 암호화할 뿐이다. 공격자가 보낸 `../../WEB-INF/web.xml` 도 그대로 서버에 도착해 해석된다.
:::

::: trap "파일 이름만 바꿔 보는 사소한 장난"
설정 파일에는 데이터베이스 비밀번호가 들어 있다. 읽기 하나가 계정 탈취와 원격 코드 실행의 출발점이 된다.
:::

## 5단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① `../`처럼 상위 폴더로 올라가는 경로를 넣어 허용된 폴더 밖의 파일을 읽어 간다 | **O → 정답** | 디렉터리 트래버설(경로 조작)의 정의다 |
| ② 서버 응답 헤더를 조작해 캐시에 가짜 응답을 쌓는다 | **✕** | 웹 캐시 포이즈닝(또는 HTTP 응답 분할) 쪽 설명 |
| ③ 쿠키의 세션 식별자를 바꿔 다른 이용자의 로그인 상태를 빌려 쓴다 | **✕** | 세션 하이재킹 — 인증 정보를 훔쳐 쓰는 공격 |
| ④ 질의 문자열에 SQL 조각을 붙여 데이터베이스의 표를 읽어 낸다 | **✕** | SQL 인젝션 — 데이터베이스가 대상이다 |

문제의 열쇠말은 "**상위 폴더로 올라가는 경로**"와 "**허용된 폴더 밖의 파일**"이다. 경로를 다루는 공격은 **①** 하나다.

::: note 한 줄 판별
**"파일 경로에 `../` 가 들어가 울타리 밖을 읽으면 디렉터리 트래버설 · 응답 헤더로 캐시를 오염 → 캐시 포이즈닝 · 세션을 빌림 → 세션 하이재킹 · SQL 조각 → SQL 인젝션."**
:::

::: note 함께 보기
- [「입력칸의 따옴표 하나가 조건절을 바꾼다 — SQL 인젝션과 준비된 구문」](/posts/2026-12-31-sql-injection-prepared-statement/) — 값이 해석의 틀을 바꾸는 같은 뿌리. 저쪽은 SQL 구문, 이쪽은 파일 경로다
- [「umask 027이 남기는 640 — 빼기가 아니라 지우기」](/posts/2026-12-15-umask-bits/) — 웹 서버 계정이 읽을 수 있는 파일을 줄이는 권한 분리의 기초
- [「브라우저는 시키지 않은 송금도 대신 보낸다 — CSRF와 토큰·SameSite 쿠키」](/posts/2027-01-01-csrf-token-samesite/) — 세션을 빌리는 공격과의 구분
:::
:::

::: practice 같은 울타리, 다른 요청
`img/` 폴더의 파일만 내려주는 서버에서 경로 조작을 막으려 한다. 다음 중 가장 적절한 방어 방법은?

::: choices
받은 파일 이름을 그대로 `img/` 경로 뒤에 붙여 연다.
경로를 정규화한 뒤 기준 폴더 안에 있는지 확인하고, 파일 이름은 허용 목록으로 검증한다.
오류가 나면 전체 파일 경로를 화면에 그대로 보여 준다.
디렉터리 목록 보기를 켜 두어 어떤 파일이 있는지 확인하게 한다.
:::

::: answer 정답 2번 · 풀이
**② 경로를 정규화한 뒤 기준 폴더 안에 있는지 확인하고, 파일 이름은 허용 목록으로 검증한다.**

| 보기 | 판정 | 이유 |
| --- | --- | --- |
| ① 그대로 이어 붙여 연다 | **✕** | 바로 그 취약한 코드다. `../../WEB-INF/web.xml` 이 그대로 통과한다 |
| ② **정규화 + 기준 폴더 확인 + 허용 목록** | **O 정답** | `..` 를 해석한 결과가 기준 폴더 밖이면 거부하고, 이름 자체도 허용 목록으로 좁힌다 |
| ③ 오류에 전체 경로를 보여 준다 | **✕** | 서버의 실제 경로 구조를 알려 주어 공격을 돕는다 |
| ④ 디렉터리 목록 보기를 켠다 | **✕** | 파일 이름을 노출해 공격 대상 고르기를 쉽게 한다 |

- 핵심은 **"문자열에서 `../` 를 찾는 것"이 아니라 "정규화한 실제 경로가 기준 폴더 안인지 확인하는 것"** 이다. `..%2f` 처럼 인코딩된 입력도 디코딩 후 같은 검사를 거친다.
- 허용 목록은 경로 확인과 겹쳐 두는 두 번째 겹이다. 이름을 목록에 있는 것만 받으면 새로운 경로 표기가 들어와도 통과하지 못한다.
- ③·④는 접근 통제가 아니라 정보 노출을 늘리는 조치다.

::: note 출처
정보보안기사 2026년 4회 복원 기출에서 다룬 디렉터리 트래버설 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다. 경로 정규화 판정은 파이썬 `os.path.normpath` 와 `os.path.commonpath` 로 직접 실행해 확인했습니다.
:::
:::
:::
