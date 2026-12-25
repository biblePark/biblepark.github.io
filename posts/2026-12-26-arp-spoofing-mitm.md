---
title: "IP는 그대로, MAC만 바꾼다 — ARP 스푸핑과 중간자 공격"
date: 2026-12-26
category: security
tags: [ARP 스푸핑, ARP 캐시, 중간자 공격, MITM, DAI, 네트워크 보안]
summary: "ARP는 '이 IP는 어느 MAC인가'를 인증 없이 묻고 답한다. 공격자는 위조 ARP 응답으로 피해자와 게이트웨이의 ARP 캐시를 동시에 바꿔, 두 호스트 사이의 모든 프레임이 자기 MAC으로 흐르게 만든다 — ARP 스푸핑이 중간자 공격으로 이어지는 구조다. 스위치 환경에서도 같은 서브넷이면 성립하는 이유와, TTL 조작 같은 별개 개념과의 경계, DAI·정적 ARP 같은 대응까지 정리한다."
difficulty: 중
answer: 2
practice_answer: 4
---

::: problem 기출 변형 · 2과목 네트워크 보안
ARP 스푸핑 공격에 대한 설명으로 **옳지 않은** 것은?

::: choices
위조된 ARP 응답으로 피해 PC의 ARP 캐시를 변조한다.
IP 헤더의 TTL 값을 조작해 라우터를 우회한다.
게이트웨이의 MAC 주소를 공격자 것으로 바꿔 중간자 공격에 이용할 수 있다.
스위치로 연결된 같은 서브넷 안에서도 성립한다.
:::
:::

::: diagram 같은 IP, 바뀐 MAC — 흐름이 공격자를 거치게 된다
이더넷에서 실제로 프레임을 전달할 때 쓰는 주소는 IP가 아니라 **MAC**이다. 호스트는 "192.168.1.1의 MAC이 뭐지?"를 ARP로 묻고, 그 답을 **ARP 캐시**에 적어 둔다. 문제는 ARP에 **인증이 없다**는 것이다 — 누가 보내든 응답을 받아 캐시를 갱신한다. 그림 1처럼 공격자가 양쪽에 위조 응답을 보내면 피해자와 게이트웨이의 캐시가 모두 **공격자 MAC(EE:EE:…:99)** 을 가리키게 되고, 두 호스트 사이의 통신이 공격자를 거쳐 간다. 정답은 옳지 않은 설명인 ② **TTL 값 조작**이다.

<figure class="fig">
<svg viewBox="0 0 760 560" role="img" aria-labelledby="as-t">
  <title id="as-t">ARP 스푸핑 도해. 위쪽 왼쪽 피해자 PC 192.168.1.10 과 오른쪽 게이트웨이 192.168.1.1 사이의 정상 경로가 회색 점선으로 표시되고 빨간 대각선으로 끊겨 있다. 가운데 공격자 192.168.1.99 가 양쪽으로 위조 ARP 응답을 보내고, 피해자가 보낸 패킷이 공격자를 거쳐 게이트웨이로 중계된다. 아래 왼쪽 피해자 ARP 캐시에는 192.168.1.1 이 공격자 MAC EE:EE:EE:00:00:99 로, 오른쪽 게이트웨이 ARP 캐시에는 192.168.1.10 이 같은 공격자 MAC 으로 바뀌어 표시되어 있다. 아래 네 카드에서 2번 TTL 값 조작이 초록색 정답이다.</title>
  <defs>
    <marker id="as-cy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#8fd8ea"/>
    </marker>
    <marker id="as-rd" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#fc6255"/>
    </marker>
    <marker id="as-gy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <radialGradient id="as-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#fc6255" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#fc6255" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="560" fill="url(#as-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#ff9b91;font-size:11px">ARP 스푸핑 — IP 는 그대로, MAC 주소만 공격자 것으로 바꾼다</text>

  <rect x="20" y="54" width="150" height="80" rx="8" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="95" y="76" text-anchor="middle" style="fill:#8fd8ea;font-size:11px;font-weight:700">피해자 PC</text>
  <text x="95" y="95" text-anchor="middle" style="fill:#c3ccdf;font-size:8.5px;font-family:ui-monospace,monospace">192.168.1.10</text>
  <text x="95" y="112" text-anchor="middle" style="fill:#7c8aa8;font-size:7.5px;font-family:ui-monospace,monospace">MAC AA:AA:AA:00:00:10</text>

  <rect x="590" y="54" width="150" height="80" rx="8" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="665" y="76" text-anchor="middle" style="fill:#8fd8ea;font-size:11px;font-weight:700">게이트웨이</text>
  <text x="665" y="95" text-anchor="middle" style="fill:#c3ccdf;font-size:8.5px;font-family:ui-monospace,monospace">192.168.1.1</text>
  <text x="665" y="112" text-anchor="middle" style="fill:#7c8aa8;font-size:7.5px;font-family:ui-monospace,monospace">MAC BB:BB:BB:00:00:01</text>

  <line x1="170" y1="94" x2="590" y2="94" stroke="#7c8aa8" stroke-width="1.4" stroke-dasharray="5 5" marker-end="url(#as-gy)"/>
  <text x="380" y="84" text-anchor="middle" style="fill:#7c8aa8;font-size:8px">정상이면: 목적지 MAC = BB:BB:BB:00:00:01 로 직접 전송</text>
  <line x1="372" y1="88" x2="386" y2="104" stroke="#fc6255" stroke-width="2.2"/>
  <text x="380" y="112" text-anchor="middle" style="fill:#ff9b91;font-size:8px">스푸핑 후에는 이 길이 공격자를 거친다</text>

  <rect x="295" y="150" width="170" height="66" rx="8" fill="#fc6255" fill-opacity="0.08" stroke="#fc6255" stroke-opacity="0.7" stroke-width="1.4"/>
  <text x="380" y="172" text-anchor="middle" style="fill:#ff9b91;font-size:11px;font-weight:700">공격자</text>
  <text x="380" y="190" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">192.168.1.99</text>
  <text x="380" y="206" text-anchor="middle" style="fill:#ff9b91;font-size:7.5px;font-family:ui-monospace,monospace">MAC EE:EE:EE:00:00:99</text>

  <line x1="312" y1="150" x2="152" y2="136" stroke="#fc6255" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#as-rd)"/>
  <text x="225" y="136" text-anchor="middle" style="fill:#ff9b91;font-size:8.5px">위조 ARP 응답</text>
  <line x1="448" y1="150" x2="608" y2="136" stroke="#fc6255" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#as-rd)"/>
  <text x="535" y="136" text-anchor="middle" style="fill:#ff9b91;font-size:8.5px">위조 ARP 응답</text>

  <line x1="70" y1="136" x2="293" y2="186" stroke="#8fd8ea" stroke-width="1.6" marker-end="url(#as-cy)"/>
  <text x="170" y="200" text-anchor="middle" style="fill:#8fd8ea;font-size:8.5px">패킷이 공격자로</text>
  <line x1="467" y1="186" x2="690" y2="136" stroke="#8fd8ea" stroke-width="1.6" marker-end="url(#as-cy)"/>
  <text x="585" y="200" text-anchor="middle" style="fill:#8fd8ea;font-size:8.5px">공격자가 게이트웨이로 중계</text>

  <rect x="20" y="234" width="240" height="104" rx="8" fill="#fc6255" fill-opacity="0.06" stroke="#fc6255" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="32" y="252" style="fill:#ff9b91;font-size:9.5px;font-weight:700">피해자 PC의 ARP 캐시</text>
  <text x="32" y="268" style="fill:#7c8aa8;font-size:8px">IP 주소</text>
  <text x="122" y="268" style="fill:#7c8aa8;font-size:8px">MAC 주소</text>
  <line x1="28" y1="273" x2="252" y2="273" stroke="#fc6255" stroke-opacity="0.3" stroke-width="1"/>
  <text x="32" y="288" style="fill:#c3ccdf;font-size:8px;font-family:ui-monospace,monospace">192.168.1.10</text>
  <text x="122" y="288" style="fill:#c3ccdf;font-size:8px;font-family:ui-monospace,monospace">AA:AA:AA:00:00:10</text>
  <rect x="26" y="293" width="228" height="20" rx="3" fill="#fc6255" fill-opacity="0.12"/>
  <text x="32" y="308" style="fill:#ff9b91;font-size:8px;font-family:ui-monospace,monospace">192.168.1.1</text>
  <text x="122" y="308" style="fill:#ff9b91;font-size:8px;font-family:ui-monospace,monospace">EE:EE:EE:00:00:99</text>
  <text x="32" y="331" style="fill:#7c8aa8;font-size:8px">원래 192.168.1.1 의 MAC = BB:BB:…:01</text>

  <rect x="500" y="234" width="240" height="104" rx="8" fill="#fc6255" fill-opacity="0.06" stroke="#fc6255" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="512" y="252" style="fill:#ff9b91;font-size:9.5px;font-weight:700">게이트웨이의 ARP 캐시</text>
  <text x="512" y="268" style="fill:#7c8aa8;font-size:8px">IP 주소</text>
  <text x="602" y="268" style="fill:#7c8aa8;font-size:8px">MAC 주소</text>
  <line x1="508" y1="273" x2="732" y2="273" stroke="#fc6255" stroke-opacity="0.3" stroke-width="1"/>
  <text x="512" y="288" style="fill:#c3ccdf;font-size:8px;font-family:ui-monospace,monospace">192.168.1.1</text>
  <text x="602" y="288" style="fill:#c3ccdf;font-size:8px;font-family:ui-monospace,monospace">BB:BB:BB:00:00:01</text>
  <rect x="506" y="293" width="228" height="20" rx="3" fill="#fc6255" fill-opacity="0.12"/>
  <text x="512" y="308" style="fill:#ff9b91;font-size:8px;font-family:ui-monospace,monospace">192.168.1.10</text>
  <text x="602" y="308" style="fill:#ff9b91;font-size:8px;font-family:ui-monospace,monospace">EE:EE:EE:00:00:99</text>
  <text x="512" y="331" style="fill:#7c8aa8;font-size:8px">원래 192.168.1.10 의 MAC = AA:AA:…:10</text>

  <text x="380" y="270" text-anchor="middle" style="fill:#ff9b91;font-size:8.5px">양쪽 캐시 모두</text>
  <text x="380" y="288" text-anchor="middle" style="fill:#ff9b91;font-size:9px;font-weight:700">공격자 MAC</text>
  <text x="380" y="306" text-anchor="middle" style="fill:#ff9b91;font-size:7.5px;font-family:ui-monospace,monospace">EE:EE:EE:00:00:99</text>
  <text x="380" y="326" text-anchor="middle" style="fill:#ff9b91;font-size:8.5px">을 가리킨다</text>

  <rect x="20" y="352" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="374" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">① ARP 캐시 변조</text>
  <text x="34" y="394" style="fill:#c3ccdf;font-size:9px">위조 응답으로 매핑 덮어쓰기</text>
  <text x="34" y="410" style="fill:#c3ccdf;font-size:9px">피해 PC의 ARP 표가 바뀐다</text>

  <rect x="203" y="352" width="171" height="78" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="217" y="374" style="fill:#b9dcab;font-size:10.5px;font-weight:700">② TTL 값 조작</text>
  <text x="360" y="374" text-anchor="end" style="fill:#b9dcab;font-size:9px;font-weight:700">정답</text>
  <text x="217" y="394" style="fill:#c3ccdf;font-size:9px">ARP 와는 무관한 별개 개념</text>
  <text x="217" y="410" style="fill:#c3ccdf;font-size:9px">라우터 우회와 다른 이야기</text>

  <rect x="386" y="352" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="374" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">③ 게이트웨이 MAC 위조</text>
  <text x="400" y="394" style="fill:#c3ccdf;font-size:9px">중간자 공격(MITM)에 이용</text>
  <text x="400" y="410" style="fill:#c3ccdf;font-size:9px">통신이 공격자를 거쳐 간다</text>

  <rect x="569" y="352" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="374" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">④ 같은 서브넷이면 가능</text>
  <text x="583" y="394" style="fill:#c3ccdf;font-size:9px">스위치로 이어진 같은 서브넷</text>
  <text x="583" y="410" style="fill:#c3ccdf;font-size:9px">에서도 그대로 성립한다</text>

  <rect x="20" y="440" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="467" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ② TTL 값 조작 — ARP 스푸핑은 MAC 주소 매핑을 속이는 공격으로, IP 헤더의 TTL 과는 무관하다</text>

  <rect x="20" y="494" width="720" height="36" rx="9" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="36" y="517" style="fill:#8fd8ea;font-size:10px;font-weight:700">대응 — 정적 ARP 등록 · DAI(Dynamic ARP Inspection) · 포트 보안 · ARP 스푸핑 탐지 도구</text>
  <text x="380" y="550" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① ○ · ② ✕ (정답) · ③ ○ · ④ ○ — '옳지 않은 것' 하나만 고른다</text>
</svg>
<figcaption>그림 1 — 공격자는 <b>양쪽</b>에 위조 ARP 응답을 보낸다. 피해자와 게이트웨이의 ARP 캐시가 모두 <b>공격자 MAC</b> 을 가리키면, IP 주소는 그대로인데도 통신이 <b>공격자를 거쳐</b> 간다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#fc6255"></i><b>위조 ARP 응답</b> "그 IP 의 MAC 은 나야" — 인증이 없어 누가 보내든 캐시가 갱신된다.</li>
<li><i style="--c:#8fd8ea"></i><b>바뀐 경로</b> 피해자 → 공격자 → 게이트웨이. IP 주소는 원래 목적지 그대로다.</li>
<li><i style="--c:#83c167"></i><b>정답 ② TTL 값 조작</b> IP 헤더의 TTL 은 라우터를 지날 때 줄어드는 홉 제한 값 — ARP 와는 다른 계층의 별개 개념이다.</li>
</ul>
:::

::: explain 네 단계로 따라가기
## 1단계 — ARP에는 인증이 없다

이더넷에서 프레임을 실제로 전달할 때 쓰는 주소는 IP가 아니라 **MAC**이다. 같은 서브넷 안에서 호스트는 보내기 전에 "이 IP의 MAC이 뭐지?"를 **ARP 요청**(브로드캐스트)으로 묻고, 해당 호스트가 **ARP 응답**으로 자기 MAC을 알려 준다. 받은 답은 잠시 **ARP 캐시**에 적어 둔다.

| 항목 | 내용 |
| --- | --- |
| 하는 일 | IPv4 주소 → MAC 주소 대응을 알아낸다 |
| 요청 방식 | 브로드캐스트 "192.168.1.1 누구세요?" |
| 응답 방식 | 해당 IP의 호스트가 자기 MAC을 유니캐스트로 회신 |
| 저장 | ARP 캐시(ARP 테이블)에 IP–MAC 한 줄, 일정 시간 뒤 만료 |
| 약점 | **응답을 인증하지 않는다** — 요청하지 않았는데 보내는 응답(**gratuitous ARP**)도 캐시를 갱신한다 |

::: formula
$$\text{ARP 캐시}: \; 192.168.1.1 \mapsto \text{BB:BB:BB:00:00:01} \;\xrightarrow{\;\text{위조 응답}\;}\; 192.168.1.1 \mapsto \text{EE:EE:EE:00:00:99}$$
:::

캐시 한 줄만 바꿔치기하면, 피해자는 "게이트웨이로 보내는 중"이라고 믿으면서 실제로는 공격자의 MAC으로 프레임을 보낸다. IP 주소는 조작할 필요조차 없다.

## 2단계 — 두 방향을 함께 오염시켜 중간자 공격으로 만든다

| 순서 | 공격자가 보내는 위조 응답 | 그 결과 |
| --- | --- | --- |
| ① | 피해자 PC에게 "192.168.1.1(게이트웨이)의 MAC 은 EE:EE:…:99" | 피해자 ARP 캐시: 게이트웨이 → 공격자 MAC |
| ② | 게이트웨이에게 "192.168.1.10(피해자)의 MAC 은 EE:EE:…:99" | 게이트웨이 ARP 캐시: 피해자 → 공격자 MAC |
| ③ | 공격자는 받은 프레임을 실제 목적지로 전달 | 피해자 ↔ 게이트웨이 통신이 **공격자를 경유** = **중간자 공격(MITM)** |

양쪽을 다 속여야 한다. 한쪽만 바꾸면 응답이 상대에게 닿지 않아 연결 자체가 끊긴다. 공격자가 중간에서 프레임을 그대로 넘겨주면 사용자는 끊김을 거의 느끼지 못한 채 **도청(스니핑)·세션 하이재킹·패킷 변조·차단**의 피해자가 된다.

::: trap "스위치를 쓰면 ARP 스푸핑이 안 통한다"
스위치는 받은 프레임을 **MAC 주소**로만 포워딩할 뿐 ARP 응답의 진위를 따지지 않는다. ARP 요청은 같은 서브넷(브로드캐스트 도메인) 안을 모두 돌기 때문에, 공격자와 피해자가 같은 서브넷·VLAN 안에 있으면 스위치 환경에서도 그대로 성립한다 — 문제의 ④는 옳은 설명이다. 막으려면 DAI·포트 보안처럼 스위치에서 ARP를 **검증**하는 기능을 따로 켜야 한다.
:::

::: trap "ARP 스푸핑으로 라우터 너머(다른 서브넷) 호스트까지 속일 수 있다"
ARP 요청·응답은 라우터를 넘지 않는다. 같은 L2 세그먼트(서브넷·VLAN) 안에서만 통한다. 다른 서브넷의 호스트를 노리려면 그 서브넷에 직접 자리를 잡아야 한다.
:::

## 3단계 — 대응: 캐시를 믿지 말고 검증한다

| 대응 기법 | 하는 일 |
| --- | --- |
| **정적 ARP 등록** | 게이트웨이 등 중요한 IP–MAC 대응을 관리자가 고정해 동적 갱신을 막는다 |
| **DAI(Dynamic ARP Inspection)** | 스위치가 **DHCP 스누핑**으로 만든 IP–MAC 바인딩 표를 기준으로, 신뢰하지 않는 포트에서 들어오는 ARP의 송신지 IP·MAC을 검증하고 어긋나면 버린다. ARP 속도 제한도 함께 건다 |
| **포트 보안(Port Security)** | 포트마다 허용할 MAC 주소·개수를 제한한다 |
| **탐지 도구** | `arpwatch` 처럼 IP–MAC 대응의 변경·gratuitous ARP를 감시해 경보한다 |
| **암호화(HTTPS·VPN)** | 도청·변조는 어렵게 만들지만, 공격 자체(ARP 스푸핑)를 막지는 못한다 |

::: note 왜 DHCP 스누핑은 DAI의 재료인가
DAI는 스스로 "정상 매핑"을 모른다. 스위치가 DHCP 대화를 엿봐 만든 **(IP, MAC, 포트, VLAN) 바인딩 표**를 정답지로 삼아 ARP 패킷을 대조한다. 그래서 DAI·IP Source Guard는 보통 DHCP 스누핑과 함께 켠다.
:::

## 4단계 — 보기를 하나씩 검산 (옳지 않은 것 하나)

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 위조된 ARP 응답으로 피해 PC의 ARP 캐시를 변조 | **O** | ARP 스푸핑의 정의 그 자체다 |
| ② **IP 헤더의 TTL 값을 조작해 라우터를 우회** | **✕ → 정답** | TTL은 **IP 헤더(3계층)** 의 홉 제한 필드다. 거쳐 간 라우터 수를 제한하거나 `traceroute` 경로 추적, TTL 값을 보고 방화벽·IDS를 속이는 **TTL 우회**와 관련된 별개 기법이다. ARP는 **2계층 MAC 매핑**을 속이는 공격으로 TTL을 건드리지 않는다 |
| ③ 게이트웨이의 MAC 주소를 공격자 것으로 바꿔 중간자 공격에 이용 | **O** | 양방향 ARP 캐시를 오염시키면 통신이 공격자를 경유한다 |
| ④ 스위치로 연결된 같은 서브넷 안에서도 성립 | **O** | ARP는 같은 브로드캐스트 도메인 안에서 동작하고, 스위치는 기본적으로 ARP를 검증하지 않는다 |

문제에 "옳지 않은 것"이 있으면 맞는 설명 세 개를 먼저 지우는 편이 빠르다. ①·③·④는 모두 ARP 스푸핑의 실제 설명이고, ②만 계층도 개념도 다른 TTL 이야기다. 정답은 ②다.

::: trap "TTL 을 1 로 보내면 ARP 스푸핑이다"
TTL 조작은 IP 패킷이 라우터를 몇 번까지 지날지 정하는 필드를 바꾸는 일이다(라우팅 루프 방지·경로 추적·방화벽 우회 등). ARP 패킷은 IP 패킷이 아니다 — **ARP는 2계층 프로토콜**이라 IP 헤더의 TTL 필드 자체가 없다.
:::

::: note 한 줄 판별
**"ARP 스푸핑 = 위조 ARP 응답으로 IP–MAC 캐시를 바꿔 통신을 공격자 경유로(MITM) · 대응 = 정적 ARP·DAI·포트 보안."**
:::
:::

::: practice 같은 함정, 다른 옷
스위치가 DHCP 스누핑으로 만든 IP–MAC 바인딩 표를 기준으로, 신뢰하지 않는 포트에서 들어오는 ARP 패킷의 송신지 IP·MAC이 표와 맞는지 검사해 어긋나면 버리는 기능은?

::: choices
포트 보안(Port Security) — 포트마다 허용할 MAC 주소와 수를 제한한다
DHCP 스누핑(DHCP Snooping) — 비신뢰 포트의 DHCP 서버 응답을 막고 바인딩 표를 만든다
IP Source Guard — 바인딩 표로 출발지 IP·MAC이 위조된 IP 패킷을 거른다
DAI(Dynamic ARP Inspection) — 바인딩 표를 기준으로 ARP 패킷의 송신지 매핑을 검증한다
:::

::: answer 정답 4번 · 풀이
**DAI(Dynamic ARP Inspection)** — DHCP 스누핑 바인딩 표를 기준으로 ARP 패킷을 검증하는 기능이다.

DAI는 스위치의 신뢰하지 않는 포트에서 들어오는 ARP 요청·응답의 **송신지 IP–MAC–포트**를 DHCP 스누핑 바인딩 표(또는 관리자가 넣은 정적 ACL)와 대조해 어긋나면 버린다. ARP 패킷의 속도도 제한해 대량 위조 응답을 막는다. 표를 만드는 것은 DHCP 스누핑이고, 그 표를 **ARP 검증에 쓰는 것**이 DAI다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 포트 보안 | X | 포트에 연결할 수 있는 MAC 주소·개수를 제한한다 — ARP 내용의 IP–MAC 대응을 검증하지 않는다 |
| ② DHCP 스누핑 | X | 비신뢰 포트의 DHCP 서버 응답을 막고 **바인딩 표를 만드는** 기능이다 — DAI의 재료 |
| ③ IP Source Guard | X | 바인딩 표를 이용하지만 대상이 **IP 패킷**이다. 출발지 IP·MAC이 표와 다른 IP 트래픽을 거른다 |
| ④ **DAI** | **O → 정답** | 바인딩 표를 기준으로 **ARP 패킷**의 송신지 매핑을 검증한다 |

| 기능 | 기준 표 | 검사 대상 |
| --- | --- | --- |
| DHCP 스누핑 | (없음) | DHCP 서버 응답 → **표를 만든다** |
| **DAI** | DHCP 스누핑 바인딩 표 | **ARP 패킷** |
| IP Source Guard | DHCP 스누핑 바인딩 표 | IP 패킷의 출발지 IP·MAC |
| 포트 보안 | 관리자가 정한 MAC 목록 | 포트에 붙는 MAC 주소 |

::: note 출처
2026년 2회 정보보안기사 복원 기출에서 다룬 ARP 스푸핑 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
