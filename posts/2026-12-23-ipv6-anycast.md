---
title: "같은 주소를 가진 서버 셋, 가장 가까운 한 대가 받는다 — IPv6 애니캐스트"
date: 2026-12-23
category: security
tags: [IPv6, 애니캐스트, 유니캐스트, 멀티캐스트, 브로드캐스트, 네트워크 보안]
summary: "IPv6의 통신 유형에는 유니캐스트·멀티캐스트·애니캐스트가 있고 브로드캐스트는 없다. 애니캐스트는 같은 주소를 여러 인터페이스에 부여해 두고, 라우팅상 가장 가까운 한 노드에만 패킷을 전달하는 방식이다. 주소 문법은 유니캐스트와 같고 운용 방식만 다르다. 세 유형을 한 장의 도해로 비교하고, '라우팅 기준 가장 가까운 한 노드'라는 문장이 왜 ③ 애니캐스트인지 검산한다."
difficulty: 중
answer: 3
practice_answer: 3
---

::: problem 기출 변형 · 2과목 네트워크 보안
IPv6의 통신 방식 중, 하나의 주소로 전송한 패킷이 라우팅 기준 가장 가까운 한 노드에만 전달되는 것은 무엇인가?

::: choices
유니캐스트
멀티캐스트
애니캐스트
브로드캐스트
:::
:::

::: diagram 같은 주소를 가진 서버 셋 — 가장 가까운 한 대에만 도착한다
그림 1의 클라이언트는 `2001:db8::a1` 이라는 **하나의 목적지 주소**로 패킷을 보낸다. 그런데 이 주소는 서버 A·B·C 세 대의 인터페이스에 똑같이 붙어 있다. 라우터는 세 갈래 경로 가운데 라우팅 메트릭이 가장 작은, 즉 **가장 가까운 한 곳**으로만 패킷을 보낸다. 그림에서는 1홉 거리의 서버 A가 받는다. 2홉·3홉의 B·C에는 가지 않는다. 이것이 **애니캐스트**다. 아래 비교 카드에서 유니캐스트는 1:1, 멀티캐스트는 1:N, 브로드캐스트는 IPv6에 아예 없다. 정답은 ③.

<figure class="fig">
<svg viewBox="0 0 760 500" role="img" aria-labelledby="any-t">
  <title id="any-t">IPv6 애니캐스트 도해. 클라이언트가 하나의 목적지 주소 2001:db8::a1로 패킷을 보내면 라우터가 라우팅상 가장 가까운 서버 A 한 대에만 전달하고, 같은 주소를 가진 서버 B와 C에는 전달하지 않는다. 아래 네 카드에서 유니캐스트 1대1, 멀티캐스트 1대N, 애니캐스트 1대 가장 가까운 하나(정답 3번), 브로드캐스트는 IPv6에 없음을 비교한다.</title>
  <defs>
    <marker id="any-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#58c4dd"/>
    </marker>
    <marker id="any-arg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#83c167"/>
    </marker>
    <radialGradient id="any-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#fc6255" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#fc6255" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="500" fill="url(#any-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#ff9b91;font-size:11px">같은 주소 2001:db8::a1을 가진 서버 셋 — 라우팅상 가장 가까운 한 대만 받는다</text>

  <rect x="20" y="40" width="720" height="280" rx="12" fill="#fc6255" fill-opacity="0.03" stroke="#7c8aa8" stroke-opacity="0.35" stroke-width="1.1"/>

  <rect x="36" y="150" width="100" height="56" rx="8" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="86" y="172" text-anchor="middle" style="fill:#8fd8ea;font-size:10px;font-weight:700">클라이언트</text>
  <text x="86" y="190" text-anchor="middle" style="fill:#9fb0c8;font-size:8.5px">목적지는 하나의 주소</text>
  <line x1="136" y1="184" x2="206" y2="184" stroke="#58c4dd" stroke-width="1.5" marker-end="url(#any-ar)"/>
  <rect x="148" y="160" width="48" height="18" rx="4" fill="#58c4dd" fill-opacity="0.15" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1"/>
  <text x="172" y="173" text-anchor="middle" style="fill:#8fd8ea;font-size:8px">패킷</text>

  <circle cx="250" cy="184" r="40" fill="#7c8aa8" fill-opacity="0.08" stroke="#7c8aa8" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="250" y="180" text-anchor="middle" style="fill:#c3ccdf;font-size:10px;font-weight:700">라우터</text>
  <text x="250" y="196" text-anchor="middle" style="fill:#9fb0c8;font-size:8px">최단 경로 선택</text>

  <line x1="281" y1="161" x2="468" y2="102" stroke="#83c167" stroke-width="2.2" marker-end="url(#any-arg)"/>
  <text x="356" y="118" style="fill:#b9dcab;font-size:9px;font-weight:700">1홉 · 최단</text>
  <line x1="290" y1="184" x2="586" y2="186" stroke="#7c8aa8" stroke-opacity="0.55" stroke-width="1.4" stroke-dasharray="5 4"/>
  <text x="480" y="178" style="fill:#7c8aa8;font-size:8.5px">2홉</text>
  <line x1="272" y1="216" x2="468" y2="288" stroke="#7c8aa8" stroke-opacity="0.55" stroke-width="1.4" stroke-dasharray="5 4"/>
  <text x="356" y="268" style="fill:#7c8aa8;font-size:8.5px">3홉</text>

  <rect x="470" y="66" width="150" height="60" rx="8" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.85" stroke-width="1.6"/>
  <text x="482" y="86" style="fill:#b9dcab;font-size:10.5px;font-weight:700">서버 A</text>
  <text x="610" y="86" text-anchor="end" style="fill:#b9dcab;font-size:9px;font-weight:700">도착 ✓</text>
  <text x="482" y="103" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">2001:db8::a1</text>
  <text x="482" y="118" style="fill:#9fb0c8;font-size:8px">같은 애니캐스트 주소</text>

  <rect x="590" y="152" width="140" height="60" rx="8" fill="#7c8aa8" fill-opacity="0.06" stroke="#7c8aa8" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="600" y="172" style="fill:#c3ccdf;font-size:10.5px;font-weight:700">서버 B</text>
  <text x="720" y="172" text-anchor="end" style="fill:#7c8aa8;font-size:8.5px">전달 ✕</text>
  <text x="600" y="189" style="fill:#c3ccdf;font-size:8.5px;font-family:ui-monospace,monospace">2001:db8::a1</text>
  <text x="600" y="204" style="fill:#7c8aa8;font-size:8px">같은 주소를 공유</text>

  <rect x="470" y="256" width="150" height="56" rx="8" fill="#7c8aa8" fill-opacity="0.06" stroke="#7c8aa8" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="482" y="276" style="fill:#c3ccdf;font-size:10.5px;font-weight:700">서버 C</text>
  <text x="610" y="276" text-anchor="end" style="fill:#7c8aa8;font-size:8.5px">전달 ✕</text>
  <text x="482" y="293" style="fill:#c3ccdf;font-size:8.5px;font-family:ui-monospace,monospace">2001:db8::a1</text>
  <text x="482" y="306" style="fill:#7c8aa8;font-size:8px">같은 주소를 공유</text>

  <rect x="20" y="330" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="352" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">① 유니캐스트</text>
  <text x="34" y="372" style="fill:#c3ccdf;font-size:9px">하나의 인터페이스에</text>
  <text x="34" y="388" style="fill:#c3ccdf;font-size:9px">한 노드만 받는다 (1 : 1)</text>

  <rect x="203" y="330" width="171" height="76" rx="9" fill="#c58af9" fill-opacity="0.05" stroke="#c58af9" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="217" y="352" style="fill:#dcc4f7;font-size:10.5px;font-weight:700">② 멀티캐스트</text>
  <text x="217" y="372" style="fill:#c3ccdf;font-size:9px">그룹에 속한 모든 노드가</text>
  <text x="217" y="388" style="fill:#c3ccdf;font-size:9px">모두 받는다 (1 : N)</text>

  <rect x="386" y="330" width="171" height="76" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="400" y="352" style="fill:#b9dcab;font-size:10.5px;font-weight:700">③ 애니캐스트</text>
  <text x="543" y="352" text-anchor="end" style="fill:#b9dcab;font-size:9px;font-weight:700">정답</text>
  <text x="400" y="372" style="fill:#c3ccdf;font-size:9px">같은 주소를 여럿이 공유</text>
  <text x="400" y="388" style="fill:#c3ccdf;font-size:9px">라우팅상 한 곳만 받는다</text>

  <rect x="569" y="330" width="171" height="76" rx="9" fill="#fc6255" fill-opacity="0.04" stroke="#fc6255" stroke-opacity="0.4" stroke-width="1.2"/>
  <text x="583" y="352" style="fill:#ff9b91;font-size:10.5px;font-weight:700">④ 브로드캐스트</text>
  <text x="583" y="372" style="fill:#c3ccdf;font-size:9px">IPv6에는 없는 방식</text>
  <text x="583" y="388" style="fill:#c3ccdf;font-size:9px">멀티캐스트가 대신한다</text>

  <rect x="20" y="416" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="443" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ③ 애니캐스트 — 하나의 주소로 보낸 패킷이 라우팅상 가장 가까운 한 노드에만 전달된다</text>
  <text x="380" y="480" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① 유니캐스트 ✕ · ② 멀티캐스트 ✕ · ③ 애니캐스트 O · ④ 브로드캐스트 ✕ (IPv6에 없음)</text>
</svg>
<figcaption>그림 1 — 클라이언트가 <code>2001:db8::a1</code> 로 보낸 패킷은 같은 주소를 가진 서버 A·B·C 가운데 라우팅상 가장 가까운 <b>서버 A 한 대</b>에만 도착한다. 이것이 <b>애니캐스트</b>다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>유니캐스트</b> 하나의 주소가 하나의 인터페이스를 가리킨다 — 1 : 1.</li>
<li><i style="--c:#c58af9"></i><b>멀티캐스트</b> 하나의 주소로 그룹에 속한 모든 노드에 보낸다 — 1 : N.</li>
<li><i style="--c:#83c167"></i><b>애니캐스트</b> 같은 주소를 여러 노드가 공유하고, 라우팅 기준 가장 가까운 한 노드만 받는다 — 1 : 가장 가까운 1.</li>
<li><i style="--c:#fc6255"></i><b>브로드캐스트</b> IPv6에는 없다 — 그 역할을 멀티캐스트가 대신한다.</li>
</ul>

그림 1에서 목적지 주소는 하나인데 그 주소를 가진 인터페이스는 셋이다. 라우터는 그중 **라우팅 메트릭이 가장 작은 한 곳**으로만 화살표를 뻗는다. "하나의 주소로 전송한 패킷이 라우팅 기준 가장 가까운 한 노드에만 전달된다"는 이 장면의 설명이 그대로 **애니캐스트**의 정의다.
:::

::: explain 네 단계로 따라가기
## 1단계 — IPv6의 통신 유형: 셋, 그리고 없는 하나

IPv6 주소는 목적지에 따라 **유니캐스트 · 멀티캐스트 · 애니캐스트** 세 가지로 나뉜다. IPv4에 있던 **브로드캐스트는 없다**.

| 유형 | 하나의 주소를 누가 받나 | 같은 주소를 쓰는 노드 | 받는 노드 수 |
| --- | --- | --- | --- |
| **유니캐스트** | 지정한 한 인터페이스 | 하나 | 1 |
| **멀티캐스트** | 그룹에 속한 모든 인터페이스 | 그룹 구성원 | 그룹 전체 |
| **애니캐스트** | 라우팅상 **가장 가까운** 한 인터페이스 | 여럿(같은 주소를 공유) | **1** |
| 브로드캐스트 | (IPv6에 없음) | — | — |

## 2단계 — 애니캐스트는 주소 문법이 아니라 운용 방식이 다르다

- 애니캐스트 주소는 **유니캐스트 주소 공간에서 할당**된다. 표기만 보면 유니캐스트 주소와 구분되지 않는다.
- 같은 애니캐스트 주소를 **여러 인터페이스(서버)** 에 붙여 두면, 라우터는 각 라우팅 프로토콜이 가진 경로 중 **메트릭이 가장 작은(가까운) 한 곳**으로만 패킷을 보낸다.
- 그래서 어떤 노드가 받느냐는 **라우팅 기준**으로 정해진다. 물리적 거리가 아니라 홉 수 같은 경로 비용이고, 네트워크 상황이 바뀌면 받는 노드도 바뀔 수 있다.
- 장애가 나면 경로가 다른 노드로 넘어가므로 **이중화·부하 분산**에 쓰인다. 대표 활용은 DNS 루트 서버의 애니캐스트 배치, CDN·대형 서비스의 앞단, IPv6 **서브넷-라우터 애니캐스트 주소**(서브넷의 모든 라우터가 가지는 주소, 인터페이스 식별자가 모두 0 — 예: `2001:db8:1:2::`)다.

::: formula
$$\text{애니캐스트} : \text{하나의 주소} \longrightarrow \{A, B, C\} \longrightarrow \text{라우팅 최단 1곳}$$
$$= \text{유니캐스트 주소 문법} \;+\; \text{여러 인터페이스에 같은 주소 부여} \;+\; \text{최단 1곳 전달}$$
:::

### IPv6 주소 유형과 접두사

| 주소 유형 | 접두사 | 비고 |
| --- | --- | --- |
| 글로벌 유니캐스트 | `2000::/3` | 인터넷에서 쓰는 공인 주소 |
| 링크 로컬 유니캐스트 | `fe80::/10` | 같은 링크 안에서만 유효 |
| 유니크 로컬 | `fc00::/7` | 사설망처럼 쓰는 로컬 주소 |
| 멀티캐스트 | `ff00::/8` | 그룹 통신 |
| 애니캐스트 | 별도 접두사 없음 | 유니캐스트 주소 범위를 여러 인터페이스가 공유 |

## 3단계 — 함정이 숨는 세 곳

::: trap 애니캐스트와 멀티캐스트를 바꿔 놓는다
"여러 노드가 같은 주소를 공유한다"는 점은 닮았지만 **받는 수**가 다르다. **멀티캐스트**는 그룹 구성원 **모두**가 받고, **애니캐스트**는 그중 라우팅상 가장 가까운 **한 대만** 받는다. 문제의 "가장 가까운 한 노드에만"이라는 문장이 애니캐스트를 가리킨다.
:::

::: trap "가장 가까운"을 물리적 거리로 읽는다
애니캐스트의 '가까움'은 케이블 길이가 아니라 **라우팅 프로토콜이 계산한 경로 메트릭**(홉 수, 대역폭, 지연 등)이다. 같은 주소라도 라우팅 테이블이 바뀌면 다른 노드가 받을 수 있다.
:::

::: trap IPv6에 브로드캐스트가 있다고 생각한다
IPv6는 브로드캐스트를 없앴다. 그 역할은 **멀티캐스트**가 맡는다 — 예를 들어 `ff02::1`(같은 링크의 모든 노드), `ff02::2`(같은 링크의 모든 라우터). 보기 ④ 브로드캐스트는 IPv6에 없는 유형이라 함정이다.
:::

::: note 애니캐스트 주소는 유니캐스트와 표기가 같다
애니캐스트 주소는 유니캐스트 주소 범위에서 나오므로, 주소만 봐서는 유니캐스트인지 애니캐스트인지 알 수 없다. 차이는 **같은 주소를 여러 인터페이스에 설정하고, 라우터가 가장 가까운 한 곳에만 전달하게 한다**는 운용에 있다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 유니캐스트 | **X** | 하나의 주소가 한 인터페이스(1 : 1) — 여러 노드가 같은 주소를 공유하지 않는다 |
| ② 멀티캐스트 | **X** | 그룹에 속한 모든 노드가 받는다(1 : N) |
| ③ **애니캐스트** | **O** → **정답** | 같은 주소를 공유하는 여러 노드 중 라우팅상 가장 가까운 한 곳에만 전달 |
| ④ 브로드캐스트 | **X** | IPv6에는 없는 통신 유형 — 멀티캐스트로 대체 |

정답은 ③이다.

::: note 한 줄 판별
**"하나의 주소 → 가장 가까운 한 대 = 애니캐스트 · 그룹 전체 = 멀티캐스트 · 한 노드 = 유니캐스트 · IPv6에 브로드캐스트는 없다."**
:::
:::

::: practice 같은 함정, 다른 옷
IPv6에서 IPv4의 브로드캐스트가 하던 역할을 대신하는 통신 유형은?

::: choices
유니캐스트
애니캐스트
멀티캐스트
링크 로컬 유니캐스트
:::

::: answer 정답 3번 · 풀이
**멀티캐스트** — IPv6에는 브로드캐스트가 없고, 그 자리를 멀티캐스트가 대신한다.

IPv6는 브로드캐스트를 폐지했다. 같은 링크의 모든 노드에 알리려면 `ff02::1`(all-nodes), 모든 라우터에 알리려면 `ff02::2`(all-routers) 같은 멀티캐스트 주소를 쓴다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 유니캐스트 | X | 한 인터페이스에만 보내는 1 : 1 통신 |
| ② 애니캐스트 | X | 같은 주소를 공유한 여러 노드 중 가장 가까운 한 곳에만 |
| ③ **멀티캐스트** | **O** | 그룹 전체에 보내는 1 : N — 브로드캐스트의 역할을 대신한다 |
| ④ 링크 로컬 유니캐스트 | X | 같은 링크 안에서만 쓰는 **주소 유형**(fe80::/10)이지 1 : N 통신 유형이 아니다 |

| IPv4 | IPv6에서의 대응 |
| --- | --- |
| 브로드캐스트 | **멀티캐스트**(all-nodes, all-routers 등) |
| 유니캐스트 | 유니캐스트(글로벌·링크 로컬·유니크 로컬) |
| — | **애니캐스트** 추가 — 같은 주소를 공유하고 가장 가까운 한 곳에만 전달 |

"IPv6에 브로드캐스트가 없다"와 "그 자리는 멀티캐스트"를 한 쌍으로 기억한다.

::: note 출처
2026년 4회 정보보안기사 복원 기출에서 다룬 IPv6 주소 유형(애니캐스트) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
