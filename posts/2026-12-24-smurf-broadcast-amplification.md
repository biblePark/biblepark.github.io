---
title: "한 통의 요청이 수백 통의 응답으로 — 스머프(Smurf) 공격"
date: 2026-12-24
category: security
tags: [DoS, 스머프 공격, ICMP, 브로드캐스트, 증폭, 스푸핑, 네트워크 보안]
summary: "출발지 주소를 피해자로 위조한 ICMP 에코 요청을 브로드캐스트 주소로 보내면, 그 네트워크의 수많은 호스트가 피해자에게 에코 응답을 보낸다. 요청 한 통이 호스트 수만큼의 응답으로 불어나 피해자 한 곳에 쏟아지는 스머프(Smurf) 공격이다. 표적형 DoS 네 가지(스머프·랜드·티어드롭·핑 오브 데스)를 한 장의 도해로 가르고, 직접 브로드캐스트 차단·uRPF 같은 대응까지 검산한다."
difficulty: 중
answer: 4
practice_answer: 1
---

::: problem 기출 변형 · 2과목 네트워크 보안
출발지 주소를 피해자의 주소로 위조한 ICMP 에코 요청을 브로드캐스트 주소로 보내, 다수의 응답이 피해자에게 집중되게 하는 공격은 무엇인가?

::: choices
랜드(LAND) 공격
티어드롭(TearDrop) 공격
핑 오브 데스(Ping of Death) 공격
스머프(Smurf) 공격
:::
:::

::: diagram 위조한 발신인 하나가 수백 통의 회신을 부른다
그림 1의 공격자는 **출발지 주소에 피해자의 IP를 적고**, 목적지에는 증폭 네트워크의 브로드캐스트 주소를 적어 ICMP 에코 요청 한 통을 보낸다. 브로드캐스트는 그 네트워크의 **모든 호스트**가 받고, 각 호스트는 요청을 보낸 사람 — 위조된 주소, 즉 피해자 — 에게 에코 응답을 보낸다. 요청은 한 통인데 응답은 호스트 수만큼, 수십~수백 통이 피해자 한 곳으로 쏟아진다. 이것이 **스머프(Smurf) 공격**이다. 정답은 ④.

<figure class="fig">
<svg viewBox="0 0 760 500" role="img" aria-labelledby="sm-t">
  <title id="sm-t">스머프 공격 도해. 공격자가 출발지를 피해자 IP로 위조한 ICMP 에코 요청 한 통을 증폭 네트워크의 브로드캐스트 주소로 보내면, 그 네트워크의 호스트 8대가 각자 피해자에게 에코 응답을 보내 응답이 피해자 한 곳에 집중된다. 아래 네 카드에서 랜드, 티어드롭, 핑 오브 데스를 비교하고 4번 스머프가 정답이다.</title>
  <defs>
    <marker id="sm-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#fc6255"/>
    </marker>
    <radialGradient id="sm-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#fc6255" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#fc6255" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="500" fill="url(#sm-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#ff9b91;font-size:11px">한 통의 ICMP 요청 → 호스트 수만큼의 응답 → 피해자 한 곳으로</text>

  <rect x="20" y="40" width="720" height="280" rx="12" fill="#fc6255" fill-opacity="0.03" stroke="#7c8aa8" stroke-opacity="0.35" stroke-width="1.1"/>

  <rect x="36" y="140" width="104" height="58" rx="8" fill="#fc6255" fill-opacity="0.07" stroke="#fc6255" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="88" y="160" text-anchor="middle" style="fill:#ff9b91;font-size:10.5px;font-weight:700">공격자</text>
  <text x="88" y="177" text-anchor="middle" style="fill:#c3ccdf;font-size:8.5px">출발지 위조</text>
  <text x="88" y="191" text-anchor="middle" style="fill:#ff9b91;font-size:8px;font-family:ui-monospace,monospace">src = 피해자 IP</text>

  <line x1="140" y1="169" x2="232" y2="169" stroke="#fc6255" stroke-width="1.6" marker-end="url(#sm-ar)"/>
  <text x="186" y="156" text-anchor="middle" style="fill:#ff9b91;font-size:8.5px">ICMP 에코 요청</text>
  <text x="186" y="186" text-anchor="middle" style="fill:#9fb0c8;font-size:8px">1통 · dst = 브로드캐스트</text>

  <text x="36" y="236" style="fill:#ff9b91;font-size:9.5px;font-weight:700">공격 순서</text>
  <text x="36" y="254" style="fill:#c3ccdf;font-size:8.5px">1  출발지 = 피해자 IP 위조</text>
  <text x="36" y="270" style="fill:#c3ccdf;font-size:8.5px">2  dst = 브로드캐스트 주소</text>
  <text x="36" y="286" style="fill:#c3ccdf;font-size:8.5px">3  호스트 전원이 응답 → 증폭</text>
  <text x="36" y="302" style="fill:#c3ccdf;font-size:8.5px">4  피해자 한 곳에 응답 집중</text>

  <rect x="236" y="58" width="272" height="232" rx="12" fill="#c58af9" fill-opacity="0.05" stroke="#c58af9" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="250" y="80" style="fill:#dcc4f7;font-size:10.5px;font-weight:700">증폭 네트워크 203.0.113.0/24</text>
  <text x="250" y="96" style="fill:#9fb0c8;font-size:8.5px">브로드캐스트 203.0.113.255 → 모든 호스트가 수신</text>

  <rect x="250" y="112" width="52" height="26" rx="6" fill="#c58af9" fill-opacity="0.07" stroke="#c58af9" stroke-opacity="0.45" stroke-width="1"/>
  <text x="276" y="129" text-anchor="middle" style="fill:#dcc4f7;font-size:8px">호스트 1</text>
  <rect x="314" y="112" width="52" height="26" rx="6" fill="#c58af9" fill-opacity="0.07" stroke="#c58af9" stroke-opacity="0.45" stroke-width="1"/>
  <text x="340" y="129" text-anchor="middle" style="fill:#dcc4f7;font-size:8px">호스트 2</text>
  <rect x="378" y="112" width="52" height="26" rx="6" fill="#c58af9" fill-opacity="0.07" stroke="#c58af9" stroke-opacity="0.45" stroke-width="1"/>
  <text x="404" y="129" text-anchor="middle" style="fill:#dcc4f7;font-size:8px">호스트 3</text>
  <rect x="442" y="112" width="52" height="26" rx="6" fill="#c58af9" fill-opacity="0.07" stroke="#c58af9" stroke-opacity="0.45" stroke-width="1"/>
  <text x="468" y="129" text-anchor="middle" style="fill:#dcc4f7;font-size:8px">호스트 4</text>
  <rect x="250" y="150" width="52" height="26" rx="6" fill="#c58af9" fill-opacity="0.07" stroke="#c58af9" stroke-opacity="0.45" stroke-width="1"/>
  <text x="276" y="167" text-anchor="middle" style="fill:#dcc4f7;font-size:8px">호스트 5</text>
  <rect x="314" y="150" width="52" height="26" rx="6" fill="#c58af9" fill-opacity="0.07" stroke="#c58af9" stroke-opacity="0.45" stroke-width="1"/>
  <text x="340" y="167" text-anchor="middle" style="fill:#dcc4f7;font-size:8px">호스트 6</text>
  <rect x="378" y="150" width="52" height="26" rx="6" fill="#c58af9" fill-opacity="0.07" stroke="#c58af9" stroke-opacity="0.45" stroke-width="1"/>
  <text x="404" y="167" text-anchor="middle" style="fill:#dcc4f7;font-size:8px">호스트 7</text>
  <rect x="442" y="150" width="52" height="26" rx="6" fill="#c58af9" fill-opacity="0.07" stroke="#c58af9" stroke-opacity="0.45" stroke-width="1"/>
  <text x="468" y="167" text-anchor="middle" style="fill:#dcc4f7;font-size:8px">호스트 8</text>

  <text x="250" y="206" style="fill:#c3ccdf;font-size:9px">① 브로드캐스트를 받은 호스트 8대가</text>
  <text x="250" y="222" style="fill:#c3ccdf;font-size:9px">② 요청을 보낸 곳(= 위조된 피해자)으로</text>
  <text x="250" y="238" style="fill:#c3ccdf;font-size:9px">③ 각자 ICMP 에코 응답을 보낸다</text>
  <text x="250" y="266" style="fill:#dcc4f7;font-size:8.5px">호스트가 많을수록 증폭률이 커진다 (예: /24 → 최대 254)</text>

  <line x1="508" y1="128" x2="588" y2="158" stroke="#fc6255" stroke-width="1.4" marker-end="url(#sm-ar)"/>
  <line x1="508" y1="158" x2="588" y2="170" stroke="#fc6255" stroke-width="1.4" marker-end="url(#sm-ar)"/>
  <line x1="508" y1="188" x2="588" y2="184" stroke="#fc6255" stroke-width="1.4" marker-end="url(#sm-ar)"/>
  <line x1="508" y1="218" x2="588" y2="198" stroke="#fc6255" stroke-width="1.4" marker-end="url(#sm-ar)"/>
  <line x1="508" y1="248" x2="588" y2="210" stroke="#fc6255" stroke-width="1.4" marker-end="url(#sm-ar)"/>
  <text x="548" y="119" text-anchor="middle" style="fill:#ff9b91;font-size:8.5px">에코 응답</text>

  <rect x="590" y="146" width="134" height="80" rx="8" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.85" stroke-width="1.6"/>
  <text x="657" y="168" text-anchor="middle" style="fill:#ff9b91;font-size:11px;font-weight:700">피해자</text>
  <text x="657" y="186" text-anchor="middle" style="fill:#c3ccdf;font-size:8.5px">src로 위조된 주소</text>
  <text x="657" y="204" text-anchor="middle" style="fill:#ff9b91;font-size:8.5px">대역폭·CPU 고갈</text>
  <text x="657" y="246" text-anchor="middle" style="fill:#c3ccdf;font-size:8.5px">응답이 한 곳에 몰려 서비스 마비</text>

  <rect x="520" y="266" width="204" height="30" rx="8" fill="#fc6255" fill-opacity="0.08" stroke="#fc6255" stroke-opacity="0.45" stroke-width="1"/>
  <text x="622" y="285" text-anchor="middle" style="fill:#ff9b91;font-size:9px">요청 1통 → 응답 호스트 수만큼 (증폭)</text>

  <rect x="20" y="336" width="171" height="76" rx="9" fill="#fc6255" fill-opacity="0.04" stroke="#fc6255" stroke-opacity="0.4" stroke-width="1.2"/>
  <text x="34" y="358" style="fill:#ff9b91;font-size:10.5px;font-weight:700">① 랜드 (LAND)</text>
  <text x="34" y="378" style="fill:#c3ccdf;font-size:9px">출발지 = 목적지 주소</text>
  <text x="34" y="394" style="fill:#c3ccdf;font-size:9px">같은 주소로 SYN 루프</text>

  <rect x="203" y="336" width="171" height="76" rx="9" fill="#fc6255" fill-opacity="0.04" stroke="#fc6255" stroke-opacity="0.4" stroke-width="1.2"/>
  <text x="217" y="358" style="fill:#ff9b91;font-size:10.5px;font-weight:700">② 티어드롭 (TearDrop)</text>
  <text x="217" y="378" style="fill:#c3ccdf;font-size:9px">단편 오프셋·길이 조작</text>
  <text x="217" y="394" style="fill:#c3ccdf;font-size:9px">재조합 때 오류·중단</text>

  <rect x="386" y="336" width="171" height="76" rx="9" fill="#fc6255" fill-opacity="0.04" stroke="#fc6255" stroke-opacity="0.4" stroke-width="1.2"/>
  <text x="400" y="358" style="fill:#ff9b91;font-size:10.5px;font-weight:700">③ 핑 오브 데스</text>
  <text x="400" y="378" style="fill:#c3ccdf;font-size:9px">비정상 대형 ICMP 패킷</text>
  <text x="400" y="394" style="fill:#c3ccdf;font-size:9px">분할 재조합으로 고갈</text>

  <rect x="569" y="336" width="171" height="76" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="583" y="358" style="fill:#b9dcab;font-size:10.5px;font-weight:700">④ 스머프 (Smurf)</text>
  <text x="726" y="358" text-anchor="end" style="fill:#b9dcab;font-size:9px;font-weight:700">정답</text>
  <text x="583" y="378" style="fill:#c3ccdf;font-size:9px">브로드캐스트 ICMP 요청</text>
  <text x="583" y="394" style="fill:#c3ccdf;font-size:9px">응답이 피해자에게 몰림</text>

  <rect x="20" y="422" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="449" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ④ 스머프 — 피해자 주소로 위조한 ICMP 에코 요청을 브로드캐스트로 보내 응답을 증폭시킨다</text>
  <text x="380" y="484" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① 랜드 ✕ · ② 티어드롭 ✕ · ③ 핑 오브 데스 ✕ · ④ 스머프 ○ (정답)</text>
</svg>
<figcaption>그림 1 — 공격자는 <b>출발지 = 피해자 IP</b>, <b>목적지 = 브로드캐스트</b>인 ICMP 에코 요청 한 통을 보낸다. 네트워크의 모든 호스트가 응답하므로 <b>응답 트래픽이 호스트 수만큼 증폭</b>되어 피해자에게 몰린다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#fc6255"></i><b>출발지 위조</b> 요청의 <code>src</code> 를 피해자 IP로 적는다 — 응답이 피해자를 향하게.</li>
<li><i style="--c:#c58af9"></i><b>증폭 네트워크</b> 브로드캐스트를 받은 호스트 전원이 응답한다 — 요청 1통 → 응답 N통.</li>
<li><i style="--c:#83c167"></i><b>정답 ④ 스머프</b> 브로드캐스트 증폭을 이용한 표적형 DoS 공격.</li>
</ul>
:::

::: explain 네 단계로 따라가기
## 1단계 — 공격의 세 부품: 스푸핑 · 브로드캐스트 · 증폭

스머프 공격은 세 가지를 겹친다.

| 부품 | 하는 일 |
| --- | --- |
| 출발지 IP 스푸핑 | 요청의 출발지를 피해자 주소로 위조한다 |
| 브로드캐스트 | 그 네트워크의 **모든 호스트**가 요청을 받게 한다 |
| 증폭(amplification) | 호스트 수만큼의 응답이 피해자에게 쏟아진다 |

그래서 요청 1통이 응답 $N$ 통이 된다. 네트워크에 호스트가 많을수록 증폭률은 커진다 — `/24` 망의 브로드캐스트라면 최대 254대가 응답한다.

::: formula
$$\text{증폭률} = \frac{\text{피해자에게 도착하는 응답 수}}{\text{공격자가 보낸 요청 수}} \;\approx\; \text{브로드캐스트를 받는 호스트 수}$$
$$\text{Smurf} : \text{src} = \text{피해자 IP},\quad \text{dst} = \text{브로드캐스트},\quad \text{ICMP Echo Request} \;\longrightarrow\; \text{Echo Reply} \times N$$
:::

## 2단계 — 비슷한 표적형 DoS 넷을 가르는 한 줄

| 공격 | 조작하는 것 | 한 줄 기억 |
| --- | --- | --- |
| **스머프(Smurf)** | 출발지 IP 위조 + **브로드캐스트** | 응답을 **증폭**해 피해자에게 몰아넣는다 |
| 랜드(LAND) | **출발지 = 목적지** (같은 IP·포트) | 자기 자신에게 답하게 만들어 루프·고갈 |
| 티어드롭(TearDrop) | **단편화 오프셋** | 겹치는 조각으로 재조합 때 오류·자원 고갈 |
| 핑 오브 데스(Ping of Death) | **ICMP 패킷 크기** | 65,535바이트를 넘는 패킷으로 고갈·오류 |

::: note 스머프의 사촌, 프래글(Fraggle)
같은 브로드캐스트 증폭을 ICMP 대신 **UDP**(echo·chargen 등)로 하는 공격을 프래글(Fraggle)이라고 한다. "브로드캐스트 + 위조 출발지 + 증폭"이라는 뼈대가 같다.
:::

## 3단계 — 대응: 증폭 경로를 끊는다

- **직접 브로드캐스트 차단**: 라우터가 다른 망에서 들어오는 패킷을 서브넷 브로드캐스트(예: `203.0.113.255`)로 넘겨주지 않게 막는다. 시스코 장비라면 인터페이스에 `no ip directed-broadcast` 를 건다.
- **출발지 주소 검증**: 경계 라우터·ISP에서 위조된 출발지 주소를 걸러낸다(uRPF, BCP 38 인그레스 필터링).
- **ICMP 제한**: 브로드캐스트 주소로 가는 ICMP 에코 요청을 필터링·속도 제한한다.
- **호스트·링크 보호**: 대역폭 제한, 방화벽·침입 차단에서 증폭 패턴을 차단한다.

::: trap 스머프를 "크기가 큰 패킷" 공격으로 기억한다
크기로 공격하는 것은 **핑 오브 데스**다. 스머프는 **출발지 위조 + 브로드캐스트 증폭**이다. 보기 ③ 핑 오브 데스와 섞이지 않도록 "스머프 = 브로드캐스트"로 묶어 둔다.
:::

::: trap 랜드(LAND)와 헷갈린다
랜드는 **출발지 주소와 목적지 주소를 둘 다 피해자 주소로** 맞춘다. 스머프의 출발지도 피해자 주소지만 **목적지는 브로드캐스트 주소**다. 이 차이가 두 공격을 가른다.
:::

::: trap 티어드롭도 증폭 공격이라고 생각한다
티어드롭은 증폭과 무관하다. **IP 단편화(offset)** 를 조작한 조각들을 보내 **재조합(reassembly)** 과정에서 오류를 일으킨다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 랜드(LAND) | **X** | 출발지 = 목적지로 같은 주소를 쓴다 — 브로드캐스트 증폭이 없다 |
| ② 티어드롭(TearDrop) | **X** | IP 단편의 오프셋을 조작해 재조합을 방해한다 |
| ③ 핑 오브 데스(Ping of Death) | **X** | 비정상적으로 큰 ICMP 패킷으로 고갈·오류를 일으킨다 |
| ④ **스머프(Smurf)** | **O → 정답** | 피해자 주소로 위조한 ICMP 에코 요청을 브로드캐스트로 보내 응답을 증폭시킨다 |

정답은 ④다.

::: note 한 줄 판별
**"브로드캐스트 ICMP 응답 증폭 = 스머프 · 출발지 = 목적지 = 랜드 · 조각 오프셋 = 티어드롭 · 거대 패킷 = 핑 오브 데스."**
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 스머프(Smurf) 공격에 대한 설명 또는 대응으로 옳지 않은 것은?

::: choices
출발지와 목적지 주소를 모두 피해자 주소로 같게 하여 응답 루프를 일으킨다.
공격자는 ICMP 에코 요청의 출발지 IP를 피해자의 주소로 위조한다.
증폭 네트워크의 브로드캐스트 주소로 ICMP 에코 요청을 보낸다.
라우터에서 직접 브로드캐스트를 차단하면 완화할 수 있다.
:::

::: answer 정답 1번 · 풀이
**출발지와 목적지 주소를 모두 피해자 주소로 같게 하여 응답 루프를 일으킨다** — 이것은 스머프가 아니라 **랜드(LAND) 공격**의 설명이다.

스머프는 출발지만 피해자 주소로 위조하고, 목적지는 **브로드캐스트 주소**로 둔다. 목적지가 브로드캐스트여야 네트워크의 모든 호스트가 요청을 받고 응답이 피해자에게 몰린다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 출발지 = 목적지 = 피해자 주소 | **X → 정답** | 랜드(LAND) 공격이다 — 스머프에는 브로드캐스트 증폭이 없다 |
| ② 출발지 IP를 피해자 주소로 위조 | O | 응답이 피해자에게 가도록 만드는 첫 단계 |
| ③ 브로드캐스트 주소로 ICMP 에코 요청 | O | 호스트 전원이 받아 응답하도록 한다 |
| ④ 라우터에서 직접 브로드캐스트 차단 | O | 대표적인 대응 — 증폭 경로를 끊는다 |

| 공격 | 출발지 | 목적지 |
| --- | --- | --- |
| 스머프 | 피해자 IP (위조) | 증폭 네트워크의 **브로드캐스트** |
| 랜드 | 피해자 IP | **같은** 피해자 IP |

::: note 출처
2026년 4회 정보보안기사 복원 기출에서 다룬 DoS 공격(스머프) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
