---
title: "방화벽이 기억하는 것 — 상태 기반(Stateful) 검사와 연결 상태 테이블"
date: 2026-12-25
category: security
tags: [방화벽, 상태 기반 검사, Stateful Inspection, 연결 상태 테이블, SYN, 네트워크 보안]
summary: "패킷을 한 통씩 따로 보는 필터는 돌아오는 응답 패킷도 따로 허용해야 한다. 상태 기반(Stateful) 방화벽은 내부에서 시작된 연결을 상태 테이블에 적어 두고, 그 표에 속한 응답은 정책을 다시 보지 않고 통과시킨다. SYN부터 ESTABLISHED·FIN까지의 상태 추적, UDP의 의사 상태, 패킷이 지나는 빠른 경로와 느린 경로, 그리고 상태 테이블 고갈까지 검산한다."
difficulty: 중
answer: 2
practice_answer: 3
---

::: problem 기출 변형 · 2과목 네트워크 보안
방화벽 유형 중 이전 패킷의 연결 상태를 기억해 두고, 그 상태에 따라 패킷을 허용하는 방식은 무엇인가?

::: choices
패킷 필터링
상태 기반(Stateful) 검사
프록시 게이트웨이
애플리케이션 게이트웨이
:::
:::

::: diagram 방화벽 옆에 붙은 '연결 장부'
그림 1의 방화벽은 패킷 한 통 한 통을 따로 보지 않는다. 내부에서 나가는 첫 `SYN` 을 보고 **정책을 확인한 뒤 상태 테이블에 한 줄을 적는다**. 그다음 서버가 돌려보내는 `SYN-ACK` 은 정책 목록에 없지만 — 방금 적은 줄과 5-tuple이 맞으므로 **표를 근거로 통과**한다. 이렇게 연결 상태를 기억하고 그 상태로 패킷을 판단하는 방화벽이 **상태 기반(Stateful) 검사**다. 정답은 ②.

<figure class="fig">
<svg viewBox="0 0 760 500" role="img" aria-labelledby="sf-t">
  <title id="sf-t">상태 기반 방화벽 도해. 내부 클라이언트 10.0.0.5:51234 가 SYN 패킷을 보내면 방화벽이 정책을 확인하고 연결 상태 테이블에 10.0.0.5:51234 에서 203.0.113.9:443 TCP ESTABLISHED 항목을 만든다. 외부 서버 203.0.113.9:443 이 SYN-ACK 로 응답하면 방화벽은 상태 테이블에서 이 흐름을 찾아 통과시킨다. 아래 표에는 TCP ESTABLISHED 항목과 UDP 의사 상태 항목이 있고, 표에 없는 패킷은 정책을 다시 검사한다. 아래 네 카드에서 2번 상태 기반 검사가 정답이다.</title>
  <defs>
    <marker id="sf-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#8fd8ea"/>
    </marker>
    <marker id="sf-ar2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#f4d03f"/>
    </marker>
    <radialGradient id="sf-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#fc6255" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#fc6255" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="500" fill="url(#sf-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#ff9b91;font-size:11px">상태 기반(Stateful) 방화벽 — 연결을 '기억'하고 응답은 표로 통과시킨다</text>

  <rect x="14" y="38" width="732" height="266" rx="12" fill="#fc6255" fill-opacity="0.03" stroke="#7c8aa8" stroke-opacity="0.35" stroke-width="1.1"/>

  <rect x="22" y="96" width="112" height="62" rx="8" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="78" y="118" text-anchor="middle" style="fill:#8fd8ea;font-size:10px;font-weight:700">내부 클라이언트</text>
  <text x="78" y="136" text-anchor="middle" style="fill:#c3ccdf;font-size:8px;font-family:ui-monospace,monospace">10.0.0.5:51234</text>

  <rect x="280" y="56" width="200" height="120" rx="10" fill="#fc6255" fill-opacity="0.07" stroke="#fc6255" stroke-opacity="0.6" stroke-width="1.4"/>
  <text x="380" y="78" text-anchor="middle" style="fill:#ff9b91;font-size:11px;font-weight:700">상태 기반 방화벽</text>
  <line x1="292" y1="86" x2="468" y2="86" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <text x="292" y="104" style="fill:#c3ccdf;font-size:8.5px">① 도착 → 5-tuple로 표 조회</text>
  <text x="292" y="122" style="fill:#c3ccdf;font-size:8.5px">② 표에 있으면 → 그대로 통과</text>
  <text x="292" y="140" style="fill:#c3ccdf;font-size:8.5px">③ 표에 없으면 → 정책 검사</text>
  <text x="292" y="158" style="fill:#b9dcab;font-size:8.5px">④ 허용이면 → 상태 한 줄 생성</text>

  <line x1="136" y1="110" x2="276" y2="110" stroke="#8fd8ea" stroke-width="1.6" marker-end="url(#sf-ar)"/>
  <text x="206" y="100" text-anchor="middle" style="fill:#8fd8ea;font-size:8.5px">① SYN (새 연결)</text>
  <line x1="482" y1="110" x2="622" y2="110" stroke="#8fd8ea" stroke-width="1.6" marker-end="url(#sf-ar)"/>
  <text x="552" y="100" text-anchor="middle" style="fill:#c3ccdf;font-size:8.5px">정책 통과 후 전달</text>

  <line x1="624" y1="148" x2="484" y2="148" stroke="#f4d03f" stroke-width="1.6" marker-end="url(#sf-ar2)"/>
  <text x="552" y="168" text-anchor="middle" style="fill:#f4d03f;font-size:8.5px">② SYN-ACK 응답</text>
  <line x1="278" y1="148" x2="138" y2="148" stroke="#f4d03f" stroke-width="1.6" marker-end="url(#sf-ar2)"/>
  <text x="206" y="168" text-anchor="middle" style="fill:#f4d03f;font-size:8.5px">③ 표에서 찾음 → 통과</text>

  <rect x="626" y="96" width="112" height="62" rx="8" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="682" y="118" text-anchor="middle" style="fill:#8fd8ea;font-size:10px;font-weight:700">외부 서버</text>
  <text x="682" y="136" text-anchor="middle" style="fill:#c3ccdf;font-size:8px;font-family:ui-monospace,monospace">203.0.113.9:443</text>

  <rect x="22" y="190" width="716" height="82" rx="8" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.1"/>
  <text x="36" y="208" style="fill:#8fd8ea;font-size:9.5px;font-weight:700">연결 상태 테이블 — 방화벽이 기억하는 '이미 허용한 대화'</text>
  <text x="36" y="226" style="fill:#7c8aa8;font-size:8px">5-tuple (방향)</text>
  <text x="300" y="226" style="fill:#7c8aa8;font-size:8px">프로토콜</text>
  <text x="360" y="226" style="fill:#7c8aa8;font-size:8px">상태</text>
  <text x="468" y="226" style="fill:#7c8aa8;font-size:8px">근거 · 수명</text>
  <line x1="30" y1="231" x2="730" y2="231" stroke="#58c4dd" stroke-opacity="0.3" stroke-width="1"/>

  <text x="36" y="248" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">10.0.0.5:51234 → 203.0.113.9:443</text>
  <text x="300" y="248" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">TCP</text>
  <text x="360" y="248" style="fill:#b9dcab;font-size:8.5px;font-family:ui-monospace,monospace">ESTABLISHED</text>
  <text x="468" y="248" style="fill:#c3ccdf;font-size:8.5px">SYN 허용 → SYN-ACK 매칭</text>

  <text x="36" y="264" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">10.0.0.5:51235 → 198.51.100.20:53</text>
  <text x="300" y="264" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">UDP</text>
  <text x="360" y="264" style="fill:#f4d03f;font-size:8.5px;font-family:ui-monospace,monospace">UNREPLIED</text>
  <text x="468" y="264" style="fill:#c3ccdf;font-size:8.5px">의사 상태 · 타임아웃 후 삭제</text>

  <text x="36" y="290" style="fill:#ff9b91;font-size:8.5px">⚠ 표에 없는 패킷(외부에서 시작한 새 SYN)은 정책을 다시 검사 → 허용 규칙이 없으면 차단</text>

  <rect x="20" y="336" width="171" height="76" rx="9" fill="#fc6255" fill-opacity="0.04" stroke="#fc6255" stroke-opacity="0.4" stroke-width="1.2"/>
  <text x="34" y="358" style="fill:#ff9b91;font-size:10.5px;font-weight:700">① 패킷 필터링</text>
  <text x="34" y="378" style="fill:#c3ccdf;font-size:9px">패킷마다 따로 판단</text>
  <text x="34" y="394" style="fill:#c3ccdf;font-size:9px">상태 기억 없음 · 헤더만</text>

  <rect x="203" y="336" width="171" height="76" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="217" y="358" style="fill:#b9dcab;font-size:10.5px;font-weight:700">② 상태 기반 검사</text>
  <text x="360" y="358" text-anchor="end" style="fill:#b9dcab;font-size:9px;font-weight:700">정답</text>
  <text x="217" y="378" style="fill:#c3ccdf;font-size:9px">연결 상태 테이블 유지</text>
  <text x="217" y="394" style="fill:#c3ccdf;font-size:9px">응답 패킷은 표로 통과</text>

  <rect x="386" y="336" width="171" height="76" rx="9" fill="#fc6255" fill-opacity="0.04" stroke="#fc6255" stroke-opacity="0.4" stroke-width="1.2"/>
  <text x="400" y="358" style="fill:#ff9b91;font-size:10.5px;font-weight:700">③ 프록시 게이트웨이</text>
  <text x="400" y="378" style="fill:#c3ccdf;font-size:9px">클라이언트 대신 연결</text>
  <text x="400" y="394" style="fill:#c3ccdf;font-size:9px">응용 계층에서 중계</text>

  <rect x="569" y="336" width="171" height="76" rx="9" fill="#fc6255" fill-opacity="0.04" stroke="#fc6255" stroke-opacity="0.4" stroke-width="1.2"/>
  <text x="583" y="358" style="fill:#ff9b91;font-size:10.5px;font-weight:700">④ 애플리케이션 게이트웨이</text>
  <text x="583" y="378" style="fill:#c3ccdf;font-size:9px">응용 프로토콜 내용 검사</text>
  <text x="583" y="394" style="fill:#c3ccdf;font-size:9px">프록시 계열 · 7계층</text>

  <rect x="20" y="422" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="449" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ② 상태 기반(Stateful) 검사 — 연결 상태 테이블을 유지하고 그 상태로 응답 패킷을 허용한다</text>
  <text x="380" y="484" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① 패킷 필터링 ✕ · ② 상태 기반 검사 ○ (정답) · ③ 프록시 ✕ · ④ 앱 게이트웨이 ✕</text>
</svg>
<figcaption>그림 1 — 내부에서 나간 <code>SYN</code> 한 통이 상태 테이블에 한 줄을 남긴다. 돌아오는 <code>SYN-ACK</code> 은 정책 목록이 아니라 <b>그 줄</b>을 근거로 통과한다. 표에 없는 패킷만 정책을 다시 본다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>양 끝 호스트</b> 안쪽 클라이언트와 바깥 서버. 5-tuple이 같은 응답인지가 관건이다.</li>
<li><i style="--c:#f4d03f"></i><b>응답 패킷</b> <code>SYN-ACK</code> 은 정책에 없어도 상태 테이블의 줄과 맞으면 통과한다.</li>
<li><i style="--c:#83c167"></i><b>정답 ② 상태 기반 검사</b> 연결 상태를 기억하고 그 상태에 따라 패킷을 허용하는 방식.</li>
</ul>
:::

::: explain 네 단계로 따라가기
## 1단계 — 상태 없는 필터와 상태 있는 검사

| 구분 | 패킷 필터링(Stateless) | **상태 기반(Stateful) 검사** | 프록시·애플리케이션 게이트웨이 |
| --- | --- | --- | --- |
| 판단 근거 | 현재 패킷 하나의 헤더 | 헤더 + **연결 상태** | 응용 데이터(명령·내용) |
| 기억하는 것 | 없음 | **연결 상태 테이블** | 연결마다 두 개의 세션 |
| 돌아오는 응답 패킷 | 별도 규칙이 필요 | 표에 있으면 **자동 허용** | 대신 받아서 전달 |
| 동작 계층 | 3~4 계층 | 3~4 계층 (전송 계층 상태 추적) | 7 계층 |
| 속도 | 빠름 | 중간 | 느림 |

패킷 필터링은 출발지·목적지·포트·프로토콜(5-tuple)만 보고 각 패킷을 **독립적으로** 판단한다. 그래서 내부→외부 허용 규칙만으로는 돌아오는 응답이 통과하지 못해, 넓은 포트 범위를 열어 주는 식으로 우회하기 쉽다. 상태 기반 검사는 그 구멍을 **연결을 기억하는 것**으로 막는다.

::: formula
$$\text{표에 있으면} \;\Rightarrow\; \text{상태·플래그·순서번호 확인 후 통과 (빠른 경로)}$$
$$\text{표에 없으면} \;\Rightarrow\; \text{정책 검사 (느린 경로)}$$
:::

## 2단계 — 상태 테이블에는 무엇을 적나

| 기록 항목 | 내용 |
| --- | --- |
| 5-tuple | 출발지 IP·포트, 목적지 IP·포트, 프로토콜 |
| TCP 제어 비트·순서 번호 | SYN, ACK, FIN, RST와 시퀀스 번호 |
| 상태 | NEW, ESTABLISHED, RELATED 등 |
| 유휴 시간·타임아웃 | 마지막 패킷 뒤 일정 시간이 지나면 항목 삭제 |

::: formula
$$\text{SYN} \to \text{NEW}, \qquad \text{SYN+ACK} \to \text{ESTABLISHED}, \qquad \text{FIN/RST} \to \text{삭제}, \qquad \text{유휴 타임아웃} \to \text{삭제}$$
:::

::: note UDP·ICMP는 상태가 없는 프로토콜 — 의사 상태(pseudo-state)
TCP처럼 연결 설정·종료 비트가 없는 UDP와 ICMP는 **의사 상태**로 다룬다. 내부에서 나가는 UDP 패킷의 5-tuple을 적어 두고, 같은 5-tuple로 돌아오는 응답을 **타임아웃 동안** 허용한다. ICMP 오류 메시지는 원인이 된 패킷의 헤더 정보로 기존 흐름과 연결해 `RELATED` 로 처리한다.
:::

::: trap "ESTABLISHED면 로그인까지 끝난 안전한 트래픽이다"
방화벽의 `ESTABLISHED` 는 **전송 계층 흐름이 이미 허용된 세션에 속한다**는 뜻일 뿐이다. 사용자가 인증을 마쳤거나 내용이 안전하다는 뜻이 아니다. 응용 내용 검사는 IPS·WAF·프록시처럼 다른 장비·기능의 몫이다.
:::

## 3단계 — 패킷 하나가 방화벽을 지나는 순서

1. 패킷이 도착하면 5-tuple로 **상태 테이블을 조회**한다.
2. 표에 있으면(**빠른 경로**) 상태·플래그·순서 번호를 확인하고 전달한다 — 정책을 다시 보지 않는다.
3. 표에 없으면(**느린 경로**) 새 연결로 보고 **정책을 검사**한다. 허용이면 상태 한 줄을 만들고 전달, 거부면 차단·로그.
4. `FIN`·`RST` 를 보거나 타임아웃이 지나면 그 항목을 지운다.

::: trap "ACK 플래그만 있으면 이미 허용된 연결이다"
ACK는 누구나 켤 수 있다. 상태 기반 방화벽은 플래그 하나가 아니라 **저장된 연결 정보(5-tuple·순서 번호·상태)와 함께** 패킷을 판단한다.
:::

::: trap "외부에서 시작한 새 연결도 내부에서 나간 흐름처럼 허용된다"
내부에서 시작해 허용된 흐름의 **응답**만 표로 통과한다. 외부에서 새로 시작하는 연결(SYN)은 표에 없으므로 정책을 다시 검사하고, 허용 규칙이 없으면 차단한다.
:::

::: trap "상태 테이블은 공짜다"
상태 테이블도 메모리 자원이다. `SYN` 만 보내고 핸드셰이크를 끝내지 않는 **SYN 플러딩**으로 반개방 상태를 가득 채우면 정상 연결까지 거부될 수 있다. 그래서 SYN 쿠키, 연결 속도 제한, 타임아웃 조정을 함께 쓴다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 패킷 필터링 | **X** | 출발지·목적지·포트·프로토콜만 보고 각 패킷을 독립적으로 판단한다 — 상태를 기억하지 않는다 |
| ② **상태 기반(Stateful) 검사** | **O → 정답** | 연결 상태 테이블을 유지하고, 그 상태에 따라 응답 패킷을 허용한다 |
| ③ 프록시 게이트웨이 | **X** | 클라이언트 대신 서버와 연결을 맺어 응용 계층에서 중계한다 |
| ④ 애플리케이션 게이트웨이 | **X** | 응용 프로토콜의 명령·내용을 검사하는 7계층 게이트웨이(프록시 계열)다 |

"이전 패킷의 연결 상태를 기억해 두고 그 상태에 따라 허용"이 상태 기반 검사의 정의 그대로다. 정답은 ②다.

::: note 한 줄 판별
**"연결 상태 테이블 + 응답 자동 허용 = 상태 기반(Stateful) 검사 · 패킷마다 독립 판단 = 패킷 필터링 · 응용 내용 검사 = 프록시·애플리케이션 게이트웨이."**
:::
:::

::: practice 같은 함정, 다른 옷
상태 기반(Stateful) 방화벽에 대한 설명으로 **옳지 않은** 것은?

::: choices
허용된 연결의 상태를 테이블에 기록하고, 그 연결에 속한 응답 패킷은 자동으로 허용할 수 있다.
TCP의 SYN·ACK·FIN 같은 제어 비트와 순서 번호를 추적해 비정상 패킷을 걸러낼 수 있다.
UDP처럼 연결 상태가 없는 프로토콜은 상태를 전혀 다룰 수 없어 항상 차단한다.
상태 테이블의 용량이 한정되어 있어 대량의 연결 요청으로 상태를 고갈시키는 공격에 취약할 수 있다.
:::

::: answer 정답 3번 · 풀이
**UDP처럼 연결 상태가 없는 프로토콜은 상태를 전혀 다룰 수 없어 항상 차단한다** — 틀렸다.

UDP·ICMP는 TCP처럼 연결 설정·종료 비트가 없지만, 상태 기반 방화벽은 내부에서 나가는 패킷의 5-tuple을 저장해 **의사 상태(pseudo-state)** 를 만들고 일정 시간 동안 같은 흐름의 응답을 허용한다. ICMP 오류는 원래 흐름과 연결해 `RELATED` 로 처리한다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 상태 테이블 기록·응답 자동 허용 | O | 상태 기반 검사의 핵심 동작이다 |
| ② 제어 비트·순서 번호 추적 | O | SYN·ACK·FIN과 시퀀스 번호로 세션 하이재킹·비정상 패킷을 거른다 |
| ③ **UDP는 상태를 다룰 수 없어 항상 차단** | **X → 정답** | 의사 상태로 5-tuple을 일정 시간 기억해 응답을 허용한다 |
| ④ 상태 테이블 고갈 공격에 취약 | O | SYN 플러딩처럼 반개방 상태를 채우면 정상 연결까지 거부될 수 있다 |

| 프로토콜 | 상태 | 상태 테이블 처리 |
| --- | --- | --- |
| TCP | SYN·ACK·FIN·RST로 상태를 명시 | NEW → ESTABLISHED → 종료 시 삭제 |
| UDP | 상태 비트 없음 | 내부→외부 패킷 기준 **의사 상태**, 타임아웃 후 삭제 |
| ICMP | 질의·응답 | 질의 응답은 의사 상태, 오류는 `RELATED` 로 기존 흐름에 연결 |

::: note 출처
2026년 4회 정보보안기사 복원 기출에서 다룬 방화벽 유형(상태 기반 검사) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
