---
title: "브라우저는 시키지 않은 송금도 대신 보낸다 — CSRF와 토큰·SameSite 쿠키"
date: 2027-01-01
category: security
tags: [CSRF, 사이트 간 요청 위조, CSRF 토큰, SameSite, XSS, SSRF, Referer, 세션 쿠키, 웹 보안]
summary: "CSRF는 사용자가 이미 로그인된 사이트(예: 쇼핑몰)로 가는 요청을, 사용자 브라우저가 공격자가 준비한 대로 몰래 보내게 만드는 공격이다. 브라우저는 목적지 주소만 보고 세션 쿠키를 자동으로 붙이고, 서버는 유효한 쿠키가 있으니 정상 요청으로 처리한다. 공격자는 쿠키 값도 비밀번호도 몰라도 된다 — 인증을 뚫는 것이 아니라 사용자의 권한을 빌리는 것이다. 쿠키 탈취(XSS)·서버가 내부로 요청(SSRF)·쿼리 조작(SQL 인젝션)과 가르고, CSRF 토큰·SameSite 쿠키가 무엇을 막는지 네 보기를 검산한다."
difficulty: 중
answer: 1
practice_answer: 1
---

::: problem 기출 변형 · 3과목 애플리케이션 보안
**CSRF 공격**에 대한 설명으로 옳은 것은?

::: choices
인증된 사용자의 브라우저가 공격자가 의도한 요청을 자동으로 보내도록 만든다.
악성 스크립트를 게시판에 저장해 다른 사용자의 쿠키를 탈취한다.
서버가 내부망 주소로 요청을 보내게 만든다.
데이터베이스 쿼리 결과를 조작해 인증을 우회한다.
:::
:::

::: diagram 브라우저가 대신 보내 주는 요청 — CSRF의 네 장면
그림 1은 CSRF가 일어나는 순서다. ① 공격자가 만든 페이지에는 화면에 보이지 않는 요청(폼·이미지)이 숨어 있다. ② 사용자가 그 페이지를 열면 ③ 브라우저가 **쇼핑몰 주소로** 요청을 보내는데, 이때 브라우저는 그 주소에 맞는 **세션 쿠키를 저절로 붙인다**. ④ 쇼핑몰 서버는 유효한 쿠키가 달린 요청을 받고 "로그인한 사용자가 보낸 요청"으로 믿어 실행한다 — 사용자는 아무 버튼도 누르지 않았다. 공격자는 쿠키 값도 비밀번호도 모른다. 그저 **사용자의 브라우저를 심부름꾼으로 쓴다**. 정답은 **①**.

<figure class="fig">
<svg viewBox="0 0 760 570" role="img" aria-labelledby="cs-t">
  <title id="cs-t">CSRF 공격 도해. 위쪽 공격자 사이트에는 숨겨 둔 자동 요청이 있고, 그 페이지를 연 피해자 브라우저는 쇼핑몰 세션 쿠키를 저장한 로그인 상태다. 브라우저가 숨은 요청을 쇼핑몰로 보내면서 세션 쿠키를 자동 첨부하고, 쇼핑몰 서버는 유효한 쿠키를 보고 정상 요청으로 처리해 비밀번호 변경 같은 일을 실행한다. 아래 초록 상자에는 CSRF 토큰, SameSite 쿠키, Origin 검사, 재인증 같은 방어가 적혀 있고, 네 보기 카드 가운데 1번 인증된 사용자의 브라우저가 의도한 요청을 보내도록 만든다는 설명이 초록색 정답이다.</title>
  <defs>
    <marker id="cs-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#ff9b91"/>
    </marker>
    <marker id="cs-ay" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#8fd8ea"/>
    </marker>
    <radialGradient id="cs-glow" cx="50%" cy="5%" r="85%">
      <stop offset="0%" stop-color="#fc6255" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#fc6255" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="570" fill="url(#cs-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#ff9b91;font-size:11px">CSRF — 사용자의 브라우저가, 이미 로그인된 권한으로 공격자의 요청을 대신 보낸다</text>

  <rect x="20" y="44" width="300" height="104" rx="10" fill="#fc6255" fill-opacity="0.06" stroke="#fc6255" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="34" y="64" style="fill:#ff9b91;font-size:9.4px;font-weight:700">① 공격자 사이트 — evil.example</text>
  <text x="34" y="84" style="fill:#d3e9f2;font-size:8.2px">게시판·광고에 심어 둔 보이지 않는 요청</text>
  <text x="34" y="102" style="fill:#ffd2cb;font-size:7.8px;font-family:ui-monospace,monospace">&lt;img src="shop.example/pw_change?new=x"&gt;</text>
  <text x="34" y="120" style="fill:#d3e9f2;font-size:8.2px">사용자는 링크를 열거나 글을 읽었을 뿐</text>
  <text x="34" y="137" style="fill:#9fb0c8;font-size:7.8px">요청을 보내는 것은 공격자가 아니라 사용자의 브라우저다</text>

  <rect x="340" y="44" width="400" height="104" rx="10" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.2" stroke-dasharray="4 3"/>
  <text x="354" y="64" style="fill:#8fd8ea;font-size:9.2px;font-weight:700">한눈에 가르기 — 심부름꾼이 누구인가</text>
  <text x="354" y="84" style="fill:#b9dcab;font-size:8.1px;font-weight:700">CSRF → 사용자의 브라우저가 로그인된 사이트로 요청 (쿠키 자동 첨부)</text>
  <text x="354" y="101" style="fill:#c3ccdf;font-size:8.1px">XSS → 스크립트가 사이트 안에서 실행되어 쿠키를 읽어 간다</text>
  <text x="354" y="118" style="fill:#c3ccdf;font-size:8.1px">SSRF → 서버가 내부망 주소로 요청을 보낸다</text>
  <text x="354" y="135" style="fill:#c3ccdf;font-size:8.1px">SQL 인젝션 → 입력값이 SQL 문법으로 해석된다</text>

  <line x1="170" y1="148" x2="170" y2="186" stroke="#ff9b91" stroke-width="1.5" marker-end="url(#cs-ar)"/>
  <text x="182" y="166" style="fill:#ffb1a8;font-size:8.2px;font-weight:700">브라우저가 이 페이지를 연다</text>
  <text x="182" y="181" style="fill:#9fb0c8;font-size:8px">→ 숨은 요청이 자동으로 전송된다</text>

  <rect x="20" y="190" width="300" height="152" rx="10" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="34" y="210" style="fill:#8fd8ea;font-size:9.2px;font-weight:700">② 피해자 브라우저 — 쇼핑몰에 로그인된 상태</text>
  <rect x="34" y="220" width="272" height="48" rx="6" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="44" y="239" style="fill:#d3e9f2;font-size:8px;font-family:ui-monospace,monospace">쿠키 저장소: shop.example · SESSION=abc123</text>
  <text x="44" y="256" style="fill:#9fb0c8;font-size:7.8px">이 쿠키는 shop.example 로 가는 요청마다 자동으로 붙는다</text>
  <text x="34" y="288" style="fill:#d3e9f2;font-size:8.2px">사용자는 evil.example 을 열었지만,</text>
  <text x="34" y="304" style="fill:#d3e9f2;font-size:8.2px">브라우저는 shop.example 로 요청을 보낸다</text>
  <text x="34" y="324" style="fill:#f7e39a;font-size:7.9px">공격자는 쿠키 값을 읽지 못한다 — 브라우저가 대신 붙일 뿐</text>

  <line x1="320" y1="266" x2="436" y2="266" stroke="#8fd8ea" stroke-width="1.5" marker-end="url(#cs-ay)"/>
  <text x="378" y="250" text-anchor="middle" style="fill:#8fd8ea;font-size:8.2px;font-weight:700">③ 요청 전송</text>
  <text x="378" y="284" text-anchor="middle" style="fill:#b9dcab;font-size:8px;font-weight:700">쿠키 자동 첨부</text>

  <rect x="440" y="190" width="300" height="152" rx="10" fill="#fc6255" fill-opacity="0.06" stroke="#fc6255" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="454" y="210" style="fill:#ff9b91;font-size:9.2px;font-weight:700">④ 쇼핑몰 서버 — shop.example</text>
  <text x="454" y="232" style="fill:#d3e9f2;font-size:8.2px">도착한 요청에 SESSION=abc123 쿠키가 있다</text>
  <text x="454" y="250" style="fill:#d3e9f2;font-size:8.2px">세션 표에서 '김고객' 님의 로그인 세션 확인</text>
  <text x="454" y="268" style="fill:#d3e9f2;font-size:8.2px">→ 정상 요청으로 믿고 실행: 비밀번호 변경</text>
  <text x="454" y="292" style="fill:#ff9b91;font-size:8.4px;font-weight:700">사용자는 버튼을 누른 적이 없다</text>
  <text x="454" y="310" style="fill:#9fb0c8;font-size:7.9px">서버의 입장: 쿠키가 맞으니 본인이 보낸 요청이다</text>
  <text x="454" y="326" style="fill:#9fb0c8;font-size:7.9px">→ 인증을 뚫은 것이 아니라 권한을 도용한 것</text>

  <rect x="20" y="356" width="720" height="82" rx="10" fill="#83c167" fill-opacity="0.06" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="34" y="376" style="fill:#b9dcab;font-size:9.4px;font-weight:700">막는 법 — 공격자가 모르는 값을 요청마다 요구한다</text>
  <text x="34" y="396" style="fill:#d3e9f2;font-size:8.2px">① CSRF 토큰 — 폼마다 예측 불가능한 값을 심어 제출 때 대조. 다른 사이트의 스크립트는 이 값을 읽지 못한다</text>
  <text x="34" y="412" style="fill:#d3e9f2;font-size:8.2px">② SameSite=Lax/Strict 쿠키 — 다른 사이트에서 오는 요청에는 쿠키를 아예 붙이지 않는다</text>
  <text x="34" y="428" style="fill:#d3e9f2;font-size:8.2px">③ Origin·Referer 검사  ·  ④ 송금·비밀번호 변경 같은 중요한 요청은 재인증</text>

  <rect x="20" y="452" width="171" height="80" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="34" y="474" style="fill:#b9dcab;font-size:9px;font-weight:700">① 로그인된 브라우저가 전송</text>
  <text x="34" y="493" style="fill:#c3ccdf;font-size:8px">인증된 사용자의 브라우저가</text>
  <text x="34" y="508" style="fill:#c3ccdf;font-size:8px">의도한 요청을 자동으로 보낸다</text>
  <text x="34" y="524" style="fill:#b9dcab;font-size:8px">→ 맞다 (정답)</text>

  <rect x="203" y="452" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="217" y="474" style="fill:#8fd8ea;font-size:9px;font-weight:700">② 스크립트로 쿠키 탈취</text>
  <text x="217" y="493" style="fill:#c3ccdf;font-size:8px">게시판에 악성 스크립트 저장</text>
  <text x="217" y="508" style="fill:#c3ccdf;font-size:8px">다른 사용자의 쿠키를 탈취</text>
  <text x="217" y="524" style="fill:#9fb0c8;font-size:8px">→ 저장형 XSS 설명</text>

  <rect x="386" y="452" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="474" style="fill:#8fd8ea;font-size:9px;font-weight:700">③ 내부망으로 요청 보내기</text>
  <text x="400" y="493" style="fill:#c3ccdf;font-size:8px">서버가 내부망 주소로</text>
  <text x="400" y="508" style="fill:#c3ccdf;font-size:8px">요청을 보내게 만든다</text>
  <text x="400" y="524" style="fill:#9fb0c8;font-size:8px">→ SSRF 설명</text>

  <rect x="569" y="452" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="474" style="fill:#8fd8ea;font-size:9px;font-weight:700">④ 쿼리 결과 조작</text>
  <text x="583" y="493" style="fill:#c3ccdf;font-size:8px">DB 쿼리 결과를 조작해</text>
  <text x="583" y="508" style="fill:#c3ccdf;font-size:8px">인증을 우회한다</text>
  <text x="583" y="524" style="fill:#9fb0c8;font-size:8px">→ SQL 인젝션 설명</text>

  <text x="380" y="554" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">정답 ① — 인증된 사용자의 브라우저가 공격자가 의도한 요청을 자동으로 보내게 만든다</text>
</svg>
<figcaption>그림 1 — ① 공격자 페이지의 숨은 요청 → ② 로그인된 브라우저 → ③ <b>세션 쿠키가 자동으로 붙은</b> 요청 → ④ 서버는 정상 요청으로 믿고 실행. 공격자는 쿠키 값을 모른 채 <b>브라우저의 규칙</b>만 이용한다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#fc6255"></i><b>공격자 사이트</b> 화면에 보이지 않는 폼·이미지로 요청을 준비한다. 사용자는 열어 보기만 한다.</li>
<li><i style="--c:#58c4dd"></i><b>피해자 브라우저</b> shop.example 로 가는 요청에 <code>SESSION</code> 쿠키를 자동 첨부한다 — 사용자가 의도했는지는 묻지 않는다.</li>
<li><i style="--c:#83c167"></i><b>막는 법 · 정답 ①</b> CSRF 토큰·SameSite 쿠키·Origin 검사·재인증. ②는 XSS, ③은 SSRF, ④는 SQL 인젝션이다.</li>
</ul>
:::

::: explain 쿠키는 목적지만 보고 붙는다 — CSRF의 원리와 방어
## 1단계 — 브라우저의 규칙: 그 사이트로 가는 요청에는 쿠키를 붙인다

사용자가 쇼핑몰 `shop.example` 에 로그인하면 서버는 세션 식별자 쿠키를 브라우저에 내려 준다(예: `SESSION=abc123`). 브라우저는 이 쿠키를 **`shop.example` 로 가는 모든 요청에 자동으로** 붙인다.

여기서 중요한 점은 **브라우저가 그 요청을 누가 시켰는지 묻지 않는다**는 것이다.

- 사용자가 쇼핑몰 버튼을 눌러 보낸 요청 → 쿠키가 붙는다.
- 사용자가 열어 본 **다른 사이트** `evil.example` 의 페이지 안에 숨어 있던 `<img>`·`<form>` 이 `shop.example` 로 보내는 요청 → **똑같이 쿠키가 붙는다**.

브라우저의 **동일 출처 정책(Same-Origin Policy)** 은 "다른 출처의 **응답을 읽는 것**"을 막을 뿐, "다른 출처로 **요청을 보내는 것**"은 막지 않는다. HTML의 `<img>`, `<form>`, `<script>` 는 어디에 심겨 있든 아무 주소로 요청을 보낼 수 있고, 브라우저는 목적지 주소에 맞는 쿠키를 그 요청에 붙여 준다. 공격자는 이 규칙을 이용한다.

```html
<!-- evil.example 페이지에 숨어 있는 조각: 사용자 화면에는 보이지 않는다 -->
<form action="https://shop.example/mypage/pw_change" method="POST" id="f">
  <input type="hidden" name="new_pw" value="attacker-pw">
</form>
<script>document.getElementById('f').submit();</script>
```

사용자가 `evil.example` 을 여는 순간 숨은 폼이 자동 제출되고, 브라우저는 `shop.example` 로 POST 요청을 보내면서 `SESSION` 쿠키를 함께 붙인다. GET으로 상태를 바꾸는 페이지라면 `<img src="https://shop.example/mypage/pw_change?new_pw=attacker-pw">` 한 줄이면 충분하다.

## 2단계 — 서버는 왜 속는가: 인증을 뚫는 게 아니라 권한을 빌린다

쇼핑몰 서버가 받은 것은 **유효한 세션 쿠키가 달린, 평범한 사용자 브라우저가 보낸 요청**이다. 서버 입장에서는 사용자가 직접 보낸 요청과 구별할 단서가 없다. 그래서 서버는 비밀번호를 바꾸거나, 송금하거나, 계정 이메일을 바꿔 버린다.

주의할 점은 CSRF가 **인증을 우회하는 공격이 아니라는** 것이다.

- 공격자는 사용자의 비밀번호를 모른다. 쿠키 값도 모른다.
- 다만 **사용자가 이미 로그인해 둔 세션**을 타고, 사용자가 원하지 않는 **상태 변경 요청**을 실행시킨다.
- 그래서 대상은 언제나 "로그인한 사용자가 할 수 있는 일"(비밀번호·이메일 변경, 송금, 결제, 글 삭제 등)이고, 사용자가 그 사이트에 **로그인되어 있을 때만** 성립한다.

## 3단계 — 비슷한 넷을 가르는 기준

| 공격 | 누가, 무엇을 하나 | 겨냥하는 것 |
| --- | --- | --- |
| **CSRF** (사이트 간 요청 위조) | 인증된 **사용자의 브라우저**가 공격자가 고른 요청을 그 사이트로 보낸다 | 사용자의 **권한**으로 상태 변경 |
| **XSS** (크로스 사이트 스크립팅) | 악성 **스크립트가 사이트 페이지 안에서 실행**된다 | 사용자의 쿠키·세션 **탈취**, 화면 조작 |
| **SSRF** (서버 측 요청 위조) | **서버**가 내부망 등 다른 주소로 요청을 보내게 한다 | 서버가 접근할 수 있는 내부 시스템 |
| **SQL 인젝션** | **입력값이 SQL 문법으로 해석**되어 질의 구조를 바꾼다 | 데이터베이스 조회·인증 우회 |

한 줄로 줄이면 **"누가 심부름꾼인가"** 다. CSRF의 심부름꾼은 **사용자의 브라우저**이고, 공격자는 쿠키를 직접 만지지 않는다. 쿠키를 읽어 내는 것은 XSS, 서버가 내부로 요청을 보내는 것은 SSRF, DB 질의를 조작하는 것은 SQL 인젝션이다.

::: trap "CSRF는 쿠키를 훔쳐 오는 공격이다"
아니다. CSRF에서 쿠키는 브라우저 안에 그대로 있고 공격자는 그 값을 **모른다**. 공격자가 원하는 것은 값이 아니라, 브라우저가 그 값을 **자동으로 붙여 보내도록** 하는 것이다. 쿠키를 읽어 가는 것은 XSS의 설명이다.
:::

::: trap "CSRF로 로그인을 우회할 수 있다"
일반적인 CSRF는 **이미 로그인된 사용자**의 세션을 이용한다. 비밀번호를 몰라도 로그인하게 해 주는 공격이 아니라, 로그인된 사용자가 하지 않으려던 일을 하게 만드는 공격이다.
:::

## 4단계 — 막는 방법: '공격자가 모르는 값'을 함께 요구한다

CSRF의 전제는 "브라우저가 쿠키를 자동으로 붙이니, 서버가 사용자의 의도와 상관없이 요청을 받아들인다"는 것이다. 그래서 방어의 방향은 **요청에 사용자의 의도(공격자가 흉내 낼 수 없는 값)를 함께 싣게 하는 것**이다.

| 방어 | 어떻게 막나 |
| --- | --- |
| **CSRF 토큰** (동기화 토큰) | 서버가 세션에 묶인 **예측 불가능한 난수**를 발급해 폼의 숨은 필드(또는 헤더)에 심고, 요청이 오면 서버가 대조한다. 공격자는 이 값을 모르고, 다른 사이트에서 실행되는 스크립트는 **동일 출처 정책** 때문에 우리 사이트의 응답·DOM에서 토큰을 **읽을 수 없다** |
| **SameSite 쿠키** | `SameSite=Lax`(기본)나 `Strict` 로 설정하면 **다른 사이트에서 출발한 요청**에는 쿠키를 아예 붙이지 않는다. 쿠키가 안 붙으면 서버는 로그인된 사용자로 보지 않는다 |
| **Origin · Referer 검사** | 요청의 출처가 자기 사이트인지 확인한다. Referer는 정책에 따라 생략될 수 있어 단독 대책으로는 부족하다 |
| **재인증 · 확인 절차** | 송금·비밀번호 변경 같은 민감한 요청은 비밀번호를 다시 묻는다 |
| **상태 변경은 POST로** | GET 링크·이미지로 상태가 바뀌지 않게 한다(토큰은 POST 본문·헤더에 싣는다) |

::: trap "CSRF 토큰을 쓰면 XSS까지 막는다"
아니다. XSS는 **우리 사이트의 출처에서** 스크립트가 실행되므로, 페이지에 심긴 토큰을 읽어 정상 요청에 실어 보낼 수 있다. CSRF 토큰은 **다른 사이트에서 오는 위조 요청**을 막는 장치이고, XSS는 출력 인코딩·CSP 등으로 따로 막아야 한다.
:::

::: trap "SameSite 쿠키만 켜면 완벽하다"
SameSite는 강력하지만 브라우저·버전에 따라 기본값이 다르고, 같은 사이트에서 오는 요청(서브도메인 등)까지 다루려면 추가 설정이 필요하다. 실무에서는 **CSRF 토큰 + SameSite + Origin 검사**를 함께 겹쳐 쓴다.
:::

::: trap "Referer 헤더만 검사하면 충분하다"
Referer는 개인정보 보호 설정·리퍼러 정책에 따라 생략될 수 있다. 그 경우 요청을 거부하면 정상 사용자도 막히고, 허용하면 우회가 가능하다. 보조 수단으로만 쓴다.
:::

## 5단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① **인증된 사용자의 브라우저가 공격자가 의도한 요청을 자동으로 보내도록 만든다** | **O → 정답** | "이미 로그인된(인증된) 사용자의 브라우저"가 "의도하지 않은 요청"을 "자동으로" 보내는 것이 CSRF의 정의다 |
| ② 악성 스크립트를 게시판에 저장해 다른 사용자의 쿠키를 탈취한다 | **✕** | 게시판에 저장된 스크립트가 남의 브라우저에서 실행되어 쿠키를 읽어 가는 것은 **저장형 XSS**다 |
| ③ 서버가 내부망 주소로 요청을 보내게 만든다 | **✕** | 심부름꾼이 **서버**인 것은 **SSRF**다. CSRF의 심부름꾼은 사용자의 브라우저다 |
| ④ 데이터베이스 쿼리 결과를 조작해 인증을 우회한다 | **✕** | 입력값으로 SQL 문의 구조를 바꾸는 **SQL 인젝션**의 설명이다 |

문제는 CSRF에 대한 설명을 묻는다. ①만이 "사용자의 브라우저가 이미 누린 권한으로 원하지 않는 요청을 보내게 만든다"는 CSRF의 핵심을 정확히 말하고 있다. 정답은 **①**이다.

::: note 한 줄 판별
**"사용자의 브라우저가 로그인된 권한으로 몰래 요청을 보내면 CSRF · 스크립트가 쿠키를 읽으면 XSS · 서버가 내부로 요청을 보내면 SSRF · 입력값이 SQL 문법으로 읽히면 SQL 인젝션."**
:::

::: note 함께 보기
- [「입력칸의 따옴표 하나가 조건절을 바꾼다 — SQL 인젝션과 준비된 구문」](/posts/2026-12-31-sql-injection-prepared-statement/) — 같은 웹 보안 시리즈. 입력값이 데이터 자리를 빠져나가는 공격
- [「복귀 주소 앞의 파수꾼 — 스택 카나리, 넘쳐 오는 버퍼를 어떻게 잡는가」](/posts/2026-12-19-stack-canary-return-address/) — 서버 쪽 메모리를 노리는 공격
- [「방화벽이 기억하는 것 — 상태 기반(Stateful) 검사와 연결 상태 테이블」](/posts/2026-12-25-stateful-inspection-firewall/) — 요청의 출처를 따지는 망 경계의 검문소
:::
:::

::: practice 같은 원리, 다른 방어
쇼핑몰이 비밀번호 변경 요청에 **CSRF 토큰**을 쓰기로 했다. 폼마다 서버가 만든 예측 불가능한 값을 숨은 필드에 넣고, 요청이 오면 서버가 그 값을 대조한다. 이 방어가 공격자의 위조 요청을 막는 **핵심 이유**는?

::: choices
토큰은 매 요청에 대해 예측할 수 없는 값이고, 다른 사이트에서 실행되는 스크립트는 동일 출처 정책 때문에 그 값을 읽을 수 없다.
토큰은 쿠키처럼 브라우저가 다른 사이트로 가는 요청에도 자동으로 붙여 준다.
토큰을 넣으면 서버가 입력값을 SQL 문법이 아니라 데이터로만 다룬다.
토큰을 검사하면 브라우저가 세션 쿠키를 저장하지 않는다.
:::

::: answer 정답 1번 · 풀이
**토큰은 매 요청에 대해 예측할 수 없는 값이고, 다른 사이트에서 실행되는 스크립트는 동일 출처 정책 때문에 그 값을 읽을 수 없다.**

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① **예측 불가 + 다른 사이트에서 읽지 못함** | **O → 정답** | 공격자는 토큰 값을 모르므로 위조 요청에 실을 수 없다. 피해자 브라우저는 토큰을 알고 있지만, evil.example 의 스크립트는 동일 출처 정책 때문에 shop.example 의 응답·DOM을 읽어 토큰을 빼낼 수 없다 |
| ② 브라우저가 다른 사이트로 가는 요청에도 자동으로 붙여 준다 | ✕ | 브라우저가 자동으로 붙여 주는 것은 **쿠키**다. 토큰은 서버가 페이지에 심고, 요청을 만드는 쪽(폼·스크립트)이 실어 보낸다. 자동으로 붙는 값이라면 공격자에게도 유리했을 것이다 |
| ③ 입력값을 SQL 문법이 아니라 데이터로만 다룬다 | ✕ | 그것은 **준비된 구문·바인드 변수**(SQL 인젝션 대응)의 설명이다 |
| ④ 브라우저가 세션 쿠키를 저장하지 않는다 | ✕ | CSRF 토큰은 쿠키를 없애지 않는다. 쿠키는 그대로 두고, **요청마다 토큰이 맞는지**를 따진다 |

- 핵심은 **"공격자는 모르고, 피해자 브라우저만 아는 값"** 이 요청에 실리느냐다. 쿠키는 브라우저가 자동으로 붙여 공격자도 이용할 수 있지만, CSRF 토큰은 그렇지 않다.
- 쿠키에 `SameSite=Lax/Strict` 를 함께 걸면 다른 사이트로 나가는 요청에 쿠키 자체가 붙지 않아 한 겹 더 막아 준다.

::: note 출처
2026년 4회 정보보안기사 복원 기출에서 다룬 CSRF 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
