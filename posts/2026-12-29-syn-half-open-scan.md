---
title: "악수는 절반만 — SYN 스캔(하프 오픈)과 포트 상태 판별"
date: 2026-12-29
category: security
tags: [SYN 스캔, 하프 오픈, 포트 스캔, TCP Connect, FIN 스캔, XMAS 스캔, 3-way 핸드셰이크, 스텔스 스캔, 네트워크 보안]
summary: "포트 스캔은 대상 포트가 열려 있는지 응답 패킷으로 알아내는 일이다. TCP Connect 스캔은 3-way 핸드셰이크를 끝까지 맺어 응용 프로그램 로그에 남기 쉽고, SYN 스캔(하프 오픈)은 SYN에 대한 응답만 보고 마지막 ACK 없이 RST로 끊는다. 응답별 판정과 다른 플래그 스캔을 나란히 놓고 네 보기를 검산한다."
difficulty: 중
answer: 2
practice_answer: 4
---

::: problem 기출 변형 · 2과목 네트워크 보안
TCP 연결을 완전히 맺지 않고 SYN 패킷에 대한 응답으로 대상 포트의 상태를 확인하는 스캔 방식은 무엇인가?

::: choices
TCP Connect 스캔
SYN 스캔(하프 오픈)
FIN 스캔
XMAS 스캔
:::
:::

::: diagram 악수 세 번, 그리고 두 번만 하는 스캔
포트가 열려 있는지 볼 때 **TCP Connect 스캔**은 그림 1 왼쪽처럼 SYN → SYN/ACK → ACK로 악수를 끝까지 맺는다. 그래서 서버의 응용 프로그램이 연결을 알아차린다. **SYN 스캔(하프 오픈)** 은 오른쪽처럼 SYN을 보내고 돌아온 응답만 본다 — SYN/ACK면 열림, RST/ACK면 닫힘, 무응답이면 필터링이다. 연결을 완성하지 않는 이 방식이 정답 ②다.

<figure class="fig">
<svg viewBox="0 0 760 580" role="img" aria-labelledby="sy-t">
  <title id="sy-t">SYN 스캔 도해. 왼쪽에는 SYN, SYN/ACK, ACK를 모두 주고받아 연결을 완성하는 TCP Connect 스캔, 오른쪽에는 SYN, SYN/ACK 뒤에 마지막 ACK 대신 RST를 보내 끊는 SYN 스캔이 있다. 그 아래에는 SYN 스캔의 응답 판정 세 칸과 네 보기 카드가 있고 2번 SYN 스캔 카드가 초록색 정답이다.</title>
  <defs>
    <marker id="sy-ar-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#8fd8ea"/>
    </marker>
    <marker id="sy-ar-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#ff9b91"/>
    </marker>
    <radialGradient id="sy-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#fc6255" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#fc6255" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="580" fill="url(#sy-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#ff9b91;font-size:11px">포트 스캔 — 악수를 끝까지 맺는 Connect, 절반만 하는 SYN</text>

  <rect x="20" y="36" width="352" height="270" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="34" y="56" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">TCP Connect 스캔 — 악수를 끝까지 맺는다</text>
  <text x="34" y="72" style="fill:#9fb0c8;font-size:8.5px">SYN → SYN/ACK → ACK, 세 번 모두 주고받는다</text>

  <rect x="38" y="88" width="96" height="36" rx="8" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.7" stroke-width="1.2"/>
  <text x="86" y="104" text-anchor="middle" style="fill:#d3e9f2;font-size:9.5px;font-weight:700">스캐너</text>
  <text x="86" y="117" text-anchor="middle" style="fill:#9fb0c8;font-size:7.5px">클라이언트</text>

  <rect x="258" y="88" width="96" height="36" rx="8" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.7" stroke-width="1.2"/>
  <text x="306" y="104" text-anchor="middle" style="fill:#d3e9f2;font-size:9.5px;font-weight:700">대상 서버</text>
  <text x="306" y="117" text-anchor="middle" style="fill:#9fb0c8;font-size:7.5px">포트 22 · 열려 있음</text>

  <line x1="86" y1="124" x2="86" y2="232" stroke="#7c8aa8" stroke-width="1" stroke-dasharray="3 3"/>
  <line x1="306" y1="124" x2="306" y2="232" stroke="#7c8aa8" stroke-width="1" stroke-dasharray="3 3"/>

  <line x1="90" y1="148" x2="298" y2="148" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#sy-ar-b)"/>
  <text x="194" y="142" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px;font-weight:700">① SYN</text>
  <line x1="302" y1="184" x2="94" y2="184" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#sy-ar-b)"/>
  <text x="194" y="178" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px;font-weight:700">② SYN/ACK</text>
  <line x1="90" y1="220" x2="298" y2="220" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#sy-ar-b)"/>
  <text x="194" y="214" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px;font-weight:700">③ ACK — 연결 완성</text>

  <text x="36" y="258" style="fill:#c3ccdf;font-size:8.3px">→ 3-way 핸드셰이크가 끝까지 맺어진다</text>
  <text x="36" y="275" style="fill:#c3ccdf;font-size:8.3px">→ 응용 프로그램 접속 기록·로그에 남기 쉽다</text>
  <text x="36" y="292" style="fill:#9fb0c8;font-size:8.3px">OS의 connect()로 연결을 요청한다</text>

  <rect x="388" y="36" width="352" height="270" rx="12" fill="#fc6255" fill-opacity="0.04" stroke="#fc6255" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="402" y="56" style="fill:#ff9b91;font-size:11.5px;font-weight:700">SYN 스캔(하프 오픈) — 악수를 절반만 한다</text>
  <text x="402" y="72" style="fill:#9fb0c8;font-size:8.5px">SYN → SYN/ACK → RST, 마지막 ACK를 생략한다</text>

  <rect x="406" y="88" width="96" height="36" rx="8" fill="#fc6255" fill-opacity="0.08" stroke="#fc6255" stroke-opacity="0.65" stroke-width="1.2"/>
  <text x="454" y="104" text-anchor="middle" style="fill:#d3e9f2;font-size:9.5px;font-weight:700">스캐너</text>
  <text x="454" y="117" text-anchor="middle" style="fill:#9fb0c8;font-size:7.5px">클라이언트</text>

  <rect x="626" y="88" width="96" height="36" rx="8" fill="#fc6255" fill-opacity="0.08" stroke="#fc6255" stroke-opacity="0.65" stroke-width="1.2"/>
  <text x="674" y="104" text-anchor="middle" style="fill:#d3e9f2;font-size:9.5px;font-weight:700">대상 서버</text>
  <text x="674" y="117" text-anchor="middle" style="fill:#9fb0c8;font-size:7.5px">포트 80 · 443</text>

  <line x1="454" y1="124" x2="454" y2="232" stroke="#7c8aa8" stroke-width="1" stroke-dasharray="3 3"/>
  <line x1="674" y1="124" x2="674" y2="232" stroke="#7c8aa8" stroke-width="1" stroke-dasharray="3 3"/>

  <line x1="458" y1="148" x2="666" y2="148" stroke="#ff9b91" stroke-width="1.4" marker-end="url(#sy-ar-r)"/>
  <text x="562" y="142" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px;font-weight:700">① SYN (포트로 보냄)</text>
  <line x1="670" y1="184" x2="462" y2="184" stroke="#ff9b91" stroke-width="1.4" marker-end="url(#sy-ar-r)"/>
  <text x="562" y="178" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px;font-weight:700">② SYN/ACK → 열림(open)</text>
  <line x1="458" y1="220" x2="666" y2="220" stroke="#ff9b91" stroke-width="1.4" marker-end="url(#sy-ar-r)"/>
  <text x="562" y="214" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px;font-weight:700">③ RST — 연결을 끊는다 (ACK 대신)</text>

  <text x="404" y="258" style="fill:#c3ccdf;font-size:8.3px">→ 3-way를 완성하지 않아 응용 연결이 아니다</text>
  <text x="404" y="275" style="fill:#c3ccdf;font-size:8.3px">→ '스텔스 스캔'이라 불리지만 방화벽·IDS엔 남는다</text>
  <text x="404" y="292" style="fill:#9fb0c8;font-size:8.3px">→ 포트 상태는 돌아온 응답 패킷으로 판단한다</text>

  <text x="34" y="322" style="fill:#8fd8ea;font-size:9.5px;font-weight:700">SYN 스캔의 응답 판정 — 응답 패킷의 종류가 곧 포트 상태다</text>

  <rect x="20" y="330" width="232" height="66" rx="8" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.65" stroke-width="1.2"/>
  <text x="34" y="350" style="fill:#b9dcab;font-size:10px;font-weight:700">SYN/ACK가 돌아오면</text>
  <text x="34" y="368" style="fill:#d3e9f2;font-size:8.5px">→ 포트 열림 (open)</text>
  <text x="34" y="384" style="fill:#9fb0c8;font-size:8.3px">서비스가 듣고 있다</text>

  <rect x="264" y="330" width="232" height="66" rx="8" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="278" y="350" style="fill:#8fd8ea;font-size:10px;font-weight:700">RST/ACK가 돌아오면</text>
  <text x="278" y="368" style="fill:#d3e9f2;font-size:8.5px">→ 포트 닫힘 (closed)</text>
  <text x="278" y="384" style="fill:#9fb0c8;font-size:8.3px">듣고 있지 않다</text>

  <rect x="508" y="330" width="232" height="66" rx="8" fill="#f4d03f" fill-opacity="0.06" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="522" y="350" style="fill:#f7e39a;font-size:10px;font-weight:700">응답이 없으면</text>
  <text x="522" y="368" style="fill:#d3e9f2;font-size:8.5px">→ 필터링 (filtered)</text>
  <text x="522" y="384" style="fill:#9fb0c8;font-size:8.3px">방화벽이 막거나 버렸다</text>

  <rect x="20" y="410" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="431" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">① TCP Connect</text>
  <text x="34" y="450" style="fill:#c3ccdf;font-size:8.3px">연결을 끝까지 맺는다</text>
  <text x="34" y="467" style="fill:#9fb0c8;font-size:8.3px">→ 응용 로그에 남기 쉽다</text>

  <rect x="203" y="410" width="171" height="80" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="217" y="431" style="fill:#b9dcab;font-size:10.5px;font-weight:700">② SYN 스캔(하프 오픈)</text>
  <text x="360" y="431" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">정답</text>
  <text x="217" y="450" style="fill:#c3ccdf;font-size:8.3px">SYN 응답만 보고 판단</text>
  <text x="217" y="467" style="fill:#b9dcab;font-size:8.3px">→ 마지막 ACK를 생략</text>

  <rect x="386" y="410" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="431" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">③ FIN 스캔</text>
  <text x="400" y="450" style="fill:#c3ccdf;font-size:8.3px">FIN만 보내 RST로 판정</text>
  <text x="400" y="467" style="fill:#9fb0c8;font-size:8.3px">→ 닫힌 포트가 RST로 답한다</text>

  <rect x="569" y="410" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="431" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">④ XMAS 스캔</text>
  <text x="583" y="450" style="fill:#c3ccdf;font-size:8.3px">FIN·PSH·URG 조합</text>
  <text x="583" y="467" style="fill:#9fb0c8;font-size:8.3px">→ 트리 불빛 같은 플래그</text>

  <rect x="20" y="502" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="529" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ② SYN 스캔(하프 오픈) — SYN에 SYN/ACK이면 열림, 마지막 ACK 없이 RST로 끊는다</text>

  <text x="380" y="564" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ②만 '연결을 완성하지 않고 응답만 본다' — ①은 완성, ③·④는 플래그 조합 스캔</text>
</svg>
<figcaption>그림 1 — <b>TCP Connect 스캔</b>은 3-way 핸드셰이크를 완성해 응용 프로그램이 연결을 안다. <b>SYN 스캔</b>은 SYN의 응답만 보고 <b>마지막 ACK 대신 RST</b>로 끊어, 연결을 완성하지 않는다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>TCP Connect 스캔</b> SYN → SYN/ACK → ACK를 모두 주고받는다. 연결이 성립해 응용 로그에 남기 쉽다.</li>
<li><i style="--c:#fc6255"></i><b>SYN 스캔(하프 오픈) — 정답 ②</b> SYN에 SYN/ACK이면 열림, RST/ACK이면 닫힘. 마지막 ACK를 보내지 않는다.</li>
<li><i style="--c:#83c167"></i><b>응답 판정</b> SYN/ACK → open · RST/ACK → closed · 무응답 → filtered.</li>
</ul>
:::

::: explain 악수의 어디까지가 '연결'인가
## 1단계 — 포트 스캔이 묻는 것

포트 스캔은 대상 서버의 TCP 포트마다 **"이 포트에서 무언가 듣고 있나?"** 를 묻는 일이다. 답은 패킷의 종류로 온다.

| 포트 상태 | 의미 |
| --- | --- |
| **open(열림)** | 해당 포트에서 서비스가 연결을 기다리고 있다 |
| **closed(닫힘)** | 호스트는 살아 있지만 그 포트에서 듣는 서비스는 없다 |
| **filtered(필터링)** | 방화벽·ACL이 패킷을 막거나 버려 응답이 오지 않는다 |

## 2단계 — 연결을 끝까지 맺는 스캔: TCP Connect

정상적인 TCP 연결은 **3-way 핸드셰이크**로 시작한다.

::: formula
$$\text{TCP Connect}:\quad \text{SYN} \;\longrightarrow\; \text{SYN/ACK} \;\longrightarrow\; \text{ACK} \qquad(\text{3-way 완성} \;\Rightarrow\; \text{응용 프로그램이 연결을 안다})$$
:::

**TCP Connect 스캔**은 운영체제의 `connect()`를 그대로 호출해 이 악수를 **끝까지** 맺는다. 연결이 성립하면 서버의 응용 프로그램이 접속을 인식하고 **로그를 남긴다.** 모든 운영체제에서 동작하고 결과가 정확하지만, "스캔했다"는 흔적이 남기 쉽다.

## 3단계 — 절반만 맺는 스캔: SYN 스캔(하프 오픈)

**SYN 스캔**은 SYN을 보내고 **돌아오는 응답만** 본다. 3-way의 마지막 ACK를 보내지 않으므로 연결은 **완성되지 않고**, 서버의 응용 프로그램은 연결을 받지 않는다. 보내는 쪽이 응답을 받은 뒤 RST를 보내 흔적을 정리한다.

::: formula
$$\text{SYN 스캔}:\quad \text{SYN} \;\longrightarrow\;
\begin{cases}
\text{SYN/ACK} & \Rightarrow \text{open} \;\to\; \text{RST로 끊음}\\
\text{RST/ACK} & \Rightarrow \text{closed}\\
\text{응답 없음} & \Rightarrow \text{filtered}
\end{cases}$$
:::

"악수를 하다 말고 끊었다"는 뜻에서 **하프 오픈(half-open)** 스캔, 연결을 완성하지 않아 흔적이 적다는 뜻에서 **스텔스 스캔**이라고도 부른다. 다만 SYN 패킷 자체는 방화벽·IDS에 보이므로 **절대 탐지되지 않는 것은 아니다.**

| 스캔 | 보내는 패킷 | 열림 판정 | 닫힘 판정 | 특징 |
| --- | --- | --- | --- | --- |
| **TCP Connect** | SYN → ACK까지 완성 | SYN/ACK 후 연결 성립 | RST | 3-way 완성 · 응용 로그에 남음 |
| **SYN (하프 오픈)** | SYN | **SYN/ACK** | **RST/ACK** | 마지막 ACK 생략 · 스텔스 스캔 |
| **FIN** | FIN | **무응답** | RST | RFC 793 규칙 이용 · 주로 비Windows 계열 |
| **XMAS** | FIN·PSH·URG | 무응답 | RST | 플래그를 켜 크리스마스 불빛처럼 |
| **NULL** | 플래그 없음 | 무응답 | RST | 모든 플래그를 끈 채로 보냄 |

::: note FIN·XMAS는 왜 무응답이 '열림'인가
RFC 793에 따르면 **닫힌 포트는 들어온 플래그 패킷에 RST로 답하고, 열린 포트는 무시**한다. FIN·XMAS·NULL 스캔은 이 규칙을 이용한다. 반면 **SYN 스캔에서 무응답은 'filtered'** — SYN을 막는 방화벽이 있다는 뜻이다. 같은 "무응답"이라도 스캔 방식에 따라 해석이 다르다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① TCP Connect 스캔 | **✕** | 3-way 핸드셰이크를 **완전히** 맺는다 |
| ② **SYN 스캔(하프 오픈)** | **O → 정답** | SYN에 대한 응답만 보고 연결을 완성하지 않는다 |
| ③ FIN 스캔 | **✕** | FIN 플래그만 보내 RST 유무로 판단하는 다른 방식이다 |
| ④ XMAS 스캔 | **✕** | FIN·PSH·URG 세 플래그를 함께 세운다 |

"TCP 연결을 완전히 맺지 않고, SYN 패킷에 대한 **응답**으로 포트 상태를 확인" — SYN을 보내는 스캔 중 연결을 완성하지 않는 것은 **SYN 스캔(하프 오픈)** 이다. 정답은 ②.

::: trap "SYN 스캔은 연결을 끝까지 맺는다"
SYN 스캔은 **SYN/ACK를 받은 뒤 ACK 대신 RST**를 보낸다. 3-way를 완성하지 않기 때문에 응용 프로그램 입장에서는 연결이 아니다.
:::

::: trap "SYN 스캔은 탐지할 수 없다"
**스텔스 스캔**이라는 별명은 "응용 프로그램 로그에 안 남는다"는 뜻에 가깝다. SYN 패킷은 방화벽·IDS·IPS에 그대로 보이므로 **탐지가 불가능하다**고 단정하면 안 된다.
:::

::: trap "무응답이면 열린 포트다"
**SYN 스캔의 무응답은 filtered**(방화벽이 응답을 막음)다. 무응답을 열림으로 보는 것은 **FIN·XMAS·NULL** 스캔의 규칙이다. 같은 무응답을 스캔 종류에 따라 다르게 읽는다.
:::

::: trap "RST/ACK가 오면 열림이다"
SYN 스캔에서 **SYN/ACK → 열림**, **RST/ACK → 닫힘**이다. SYN/ACK와 RST/ACK를 바꿔 놓는 것이 가장 흔한 함정이다.
:::

::: trap "FIN 스캔도 SYN 스캔의 다른 이름이다"
FIN 스캔은 **FIN 플래그 하나만** 보내는 별개 방식이고, XMAS는 FIN·PSH·URG를 함께 세운다. 셋 다 "연결을 맺지 않는다"는 점은 같지만 보내는 패킷과 판정 규칙이 다르다.
:::

::: note 한 줄 판별
**"SYN 스캔 = SYN → SYN/ACK(열림) / RST/ACK(닫힘) / 무응답(필터) · 마지막 ACK 생략 · 하프 오픈."**
:::

::: note 함께 보기
- [「인사도 없이 파일만 던진다 — TFTP, UDP 69번의 단순함과 그 대가」](/posts/2026-12-28-tftp-udp69/) — TCP와 UDP, 연결의 유무가 만드는 차이
- [「방화벽이 기억하는 것 — 상태 기반(Stateful) 검사와 연결 상태 테이블」](/posts/2026-12-25-stateful-inspection-firewall/) — 완성되지 않은 절반의 연결을 방화벽은 어떻게 보나
- [「IP는 그대로, MAC만 바꾼다 — ARP 스푸핑과 중간자 공격」](/posts/2026-12-26-arp-spoofing-mitm/) — 같은 네트워크 계층에서 위조 패킷을 다루는 또 하나의 공격
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 **SYN 스캔(하프 오픈)** 에 대한 설명으로 **옳은** 것은?

::: choices
3-way 핸드셰이크를 끝까지 완료하므로 응용 프로그램 로그에 남기 쉽다.
FIN 플래그만 보내 닫힌 포트가 RST로 답한다는 규칙을 이용한다.
SYN에 대한 응답이 없으면 포트가 열려 있다고 판단한다.
SYN에 SYN/ACK가 돌아오면 열려 있다고 판단하고, 마지막 ACK 없이 RST로 끊는다.
:::

::: answer 정답 4번 · 풀이
**SYN에 SYN/ACK가 돌아오면 열려 있다고 판단하고, 마지막 ACK 없이 RST로 끊는다.**

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 3-way를 끝까지 완료해 로그에 남음 | X | **TCP Connect 스캔**의 설명이다 |
| ② FIN만 보내 RST 응답으로 판단 | X | **FIN 스캔**의 설명이다 |
| ③ 응답이 없으면 열림 | X | SYN 스캔에서 무응답은 **filtered(방화벽이 막음)** |
| ④ **SYN/ACK면 열림, 마지막 ACK 없이 RST로 끊음** | **O → 정답** | 연결을 완성하지 않는 하프 오픈 방식이다 |

| 스캔 | 보내는 패킷 | 열림 | 닫힘 | 무응답 |
| --- | --- | --- | --- | --- |
| TCP Connect | SYN → ACK까지 완성 | SYN/ACK | RST | (연결 실패) |
| SYN(하프 오픈) | SYN | SYN/ACK | RST/ACK | filtered |
| FIN | FIN | 무응답 | RST | open 또는 filtered |
| XMAS | FIN·PSH·URG | 무응답 | RST | open 또는 filtered |

::: note 출처
2026년 4회 정보보안기사 복원 기출에서 다룬 SYN 스캔 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
