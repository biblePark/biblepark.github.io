---
title: "층마다 따로 뽑는다 — 이질적인 모집단을 동질적인 층으로 나누는 층화추출"
date: 2027-01-02
category: adsp
tags: [층화추출, 확률표본추출, 비례배분, 단순임의추출, 계통추출, 군집추출, 표본조사, 표본오차]
summary: "모집단을 서로 다른 성질을 가진 여러 소집단(층)으로 나눈 뒤 각 층에서 필요한 수의 표본을 무작위로 뽑는 방법이 층화추출이다. 층 안은 동질적, 층 사이는 이질적이도록 나누고 보통 모집단 크기에 비례해 표본을 배분한다(n_h = n × N_h/N). 단순임의추출·계통추출·군집추출과 무엇이 다른지 네 보기를 검산한다."
difficulty: 하
answer: 3
practice_answer: 2
---

::: problem 기출 변형 · 3과목 데이터 분석
전국 고객을 **연령대(20대·30대·40대)** 로 먼저 나눈 뒤, 각 연령대 안에서 무작위로 표본을 뽑아 설문하려고 한다. 이렇게 **서로 다른 성질을 가진 소집단으로 나눈 뒤 소집단마다 표본을 뽑는** 확률표본추출 방법은 무엇인가?

::: choices
단순임의추출
계통추출
층화추출
군집추출
:::
:::

::: diagram 이질적인 모집단을 동질적인 층으로 — 그다음 층마다 따로
그림 1 왼쪽처럼 모집단 30명을 연령대 세 **층**으로 나눈다. 20대 6명(20%)·30대 9명(30%)·40대 15명(50%)인데, 각 층은 그 안이 비슷하고 층과 층은 서로 다르다. 여기서 10명을 뽑으면 각 층에서 **같은 비율만큼**(2명·3명·5명) 따로 무작위로 뽑혀, 모집단의 20 : 30 : 50 구성이 표본에 그대로 옮겨진다. 오른쪽 네 칸은 네 방법을 나란히 놓은 것이다 — ① 전체에서 제비뽑기, ② k번째마다 규칙적으로, ③ 층마다 비율만큼 따로, ④ 집단을 통째로. 문제의 "**소집단으로 나눈 뒤 소집단마다**"에 맞는 것은 **③ 층화추출**뿐이다.

<figure class="fig">
<svg viewBox="0 0 760 504" role="img" aria-labelledby="st-t">
  <title id="st-t">층화추출 도해. 왼쪽에는 모집단 30명이 20대 6명, 30대 9명, 40대 15명의 세 층으로 나뉘어 있고, 층마다 같은 비율로 2명, 3명, 5명씩 모두 10명의 표본이 뽑혀 있다. 오른쪽에는 단순임의추출, 계통추출, 층화추출, 군집추출 네 방법이 작은 그림으로 비교되어 있고 층화추출 칸이 초록색으로 강조되어 있다. 아래 네 보기 카드 가운데 3번 층화추출이 초록색 정답이다.</title>
  <defs>
    <marker id="st-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#8fd8ea"/>
    </marker>
    <radialGradient id="st-glow" cx="30%" cy="8%" r="85%">
      <stop offset="0%" stop-color="#f4d03f" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#f4d03f" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="504" fill="url(#st-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#f7e39a;font-size:11px">층화추출 — 이질적인 모집단을 동질적인 층으로 나눈 뒤, 층마다 따로 뽑는다</text>

  <rect x="20" y="38" width="350" height="330" rx="10" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="57" style="fill:#8fd8ea;font-size:9.2px;font-weight:700">① 모집단 → 층으로 나누기 → 층마다 뽑기</text>

  <rect x="36" y="64" width="140" height="76" rx="7" fill="#58c4dd" fill-opacity="0.12" stroke="#58c4dd" stroke-opacity="0.7" stroke-width="1.2"/>
  <text x="44" y="78" style="fill:#8fd8ea;font-size:8.2px;font-weight:700">20대 · 6명 (20%)</text>
  <circle cx="66" cy="100" r="4.2" fill="#58c4dd"/>
  <circle cx="102" cy="100" r="4.2" fill="#58c4dd"/>
  <circle cx="138" cy="100" r="4.2" fill="#58c4dd"/>
  <circle cx="66" cy="122" r="4.2" fill="#58c4dd"/>
  <circle cx="102" cy="122" r="4.2" fill="#58c4dd"/>
  <circle cx="138" cy="122" r="4.2" fill="#58c4dd"/>

  <rect x="36" y="148" width="140" height="86" rx="7" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="44" y="162" style="fill:#b9dcab;font-size:8.2px;font-weight:700">30대 · 9명 (30%)</text>
  <circle cx="66" cy="184" r="4.2" fill="#83c167"/>
  <circle cx="102" cy="184" r="4.2" fill="#83c167"/>
  <circle cx="138" cy="184" r="4.2" fill="#83c167"/>
  <circle cx="66" cy="204" r="4.2" fill="#83c167"/>
  <circle cx="102" cy="204" r="4.2" fill="#83c167"/>
  <circle cx="138" cy="204" r="4.2" fill="#83c167"/>
  <circle cx="66" cy="224" r="4.2" fill="#83c167"/>
  <circle cx="102" cy="224" r="4.2" fill="#83c167"/>
  <circle cx="138" cy="224" r="4.2" fill="#83c167"/>

  <rect x="36" y="242" width="140" height="96" rx="7" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="44" y="256" style="fill:#f7e39a;font-size:8.2px;font-weight:700">40대 · 15명 (50%)</text>
  <circle cx="54" cy="280" r="4.2" fill="#f4d03f"/>
  <circle cx="80" cy="280" r="4.2" fill="#f4d03f"/>
  <circle cx="106" cy="280" r="4.2" fill="#f4d03f"/>
  <circle cx="132" cy="280" r="4.2" fill="#f4d03f"/>
  <circle cx="158" cy="280" r="4.2" fill="#f4d03f"/>
  <circle cx="54" cy="302" r="4.2" fill="#f4d03f"/>
  <circle cx="80" cy="302" r="4.2" fill="#f4d03f"/>
  <circle cx="106" cy="302" r="4.2" fill="#f4d03f"/>
  <circle cx="132" cy="302" r="4.2" fill="#f4d03f"/>
  <circle cx="158" cy="302" r="4.2" fill="#f4d03f"/>
  <circle cx="54" cy="324" r="4.2" fill="#f4d03f"/>
  <circle cx="80" cy="324" r="4.2" fill="#f4d03f"/>
  <circle cx="106" cy="324" r="4.2" fill="#f4d03f"/>
  <circle cx="132" cy="324" r="4.2" fill="#f4d03f"/>
  <circle cx="158" cy="324" r="4.2" fill="#f4d03f"/>
  <text x="34" y="356" style="fill:#9fb0c8;font-size:7.8px">층 안은 같은 성질 · 층과 층은 서로 다른 성질</text>

  <line x1="182" y1="200" x2="220" y2="200" stroke="#8fd8ea" stroke-width="1.5" marker-end="url(#st-ar)"/>
  <text x="201" y="190" text-anchor="middle" style="fill:#9fb0c8;font-size:7.4px">층마다</text>
  <text x="201" y="214" text-anchor="middle" style="fill:#9fb0c8;font-size:7.4px">따로 뽑기</text>

  <rect x="226" y="90" width="128" height="250" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="290" y="108" text-anchor="middle" style="fill:#8fd8ea;font-size:9.2px;font-weight:700">표본 n = 10</text>
  <text x="236" y="124" style="fill:#9fb0c8;font-size:7.4px">층 비율 그대로 20 : 30 : 50</text>
  <line x1="234" y1="132" x2="346" y2="132" stroke="#58c4dd" stroke-opacity="0.3" stroke-width="1"/>

  <text x="236" y="147" style="fill:#8fd8ea;font-size:7.8px;font-weight:700">20대 · 2개</text>
  <circle cx="252" cy="163" r="5" fill="#58c4dd"/>
  <circle cx="284" cy="163" r="5" fill="#58c4dd"/>
  <line x1="234" y1="176" x2="346" y2="176" stroke="#58c4dd" stroke-opacity="0.2" stroke-width="1"/>

  <text x="236" y="190" style="fill:#b9dcab;font-size:7.8px;font-weight:700">30대 · 3개</text>
  <circle cx="246" cy="206" r="5" fill="#83c167"/>
  <circle cx="276" cy="206" r="5" fill="#83c167"/>
  <circle cx="306" cy="206" r="5" fill="#83c167"/>
  <line x1="234" y1="220" x2="346" y2="220" stroke="#58c4dd" stroke-opacity="0.2" stroke-width="1"/>

  <text x="236" y="234" style="fill:#f7e39a;font-size:7.8px;font-weight:700">40대 · 5개</text>
  <circle cx="246" cy="250" r="5" fill="#f4d03f"/>
  <circle cx="274" cy="250" r="5" fill="#f4d03f"/>
  <circle cx="302" cy="250" r="5" fill="#f4d03f"/>
  <circle cx="260" cy="272" r="5" fill="#f4d03f"/>
  <circle cx="288" cy="272" r="5" fill="#f4d03f"/>
  <line x1="234" y1="290" x2="346" y2="290" stroke="#58c4dd" stroke-opacity="0.3" stroke-width="1"/>

  <text x="236" y="308" style="fill:#d3e9f2;font-size:7.8px">각 층에서 따로 무작위로</text>
  <text x="236" y="324" style="fill:#b9dcab;font-size:7.8px;font-weight:700">→ 모집단 비율을 그대로 옮김</text>

  <rect x="396" y="46" width="166" height="152" rx="9" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="404" y="64" style="fill:#8fd8ea;font-size:9px;font-weight:700">① 단순임의추출</text>
  <text x="404" y="79" style="fill:#9fb0c8;font-size:7.6px">전체를 한 통에 넣고 제비뽑기</text>
  <circle cx="430" cy="108" r="5" fill="#58c4dd"/>
  <circle cx="458" cy="108" r="5" fill="#83c167"/>
  <circle cx="486" cy="108" r="5" fill="#f4d03f"/>
  <circle cx="514" cy="108" r="5" fill="#58c4dd"/>
  <circle cx="430" cy="132" r="5" fill="#83c167"/>
  <circle cx="458" cy="132" r="5" fill="#58c4dd"/>
  <circle cx="486" cy="132" r="5" fill="#83c167"/>
  <circle cx="514" cy="132" r="5" fill="#f4d03f"/>
  <circle cx="458" cy="108" r="8.5" fill="none" stroke="#f7e39a" stroke-width="1.4"/>
  <circle cx="486" cy="132" r="8.5" fill="none" stroke="#f7e39a" stroke-width="1.4"/>
  <text x="404" y="160" style="fill:#d3e9f2;font-size:7.8px">층·순서 없이 무작위</text>
  <text x="404" y="176" style="fill:#d3e9f2;font-size:7.8px">가장 기본, 대표성은 운에</text>
  <text x="404" y="190" style="fill:#9fb0c8;font-size:7.6px">→ 보기 ① 오답</text>

  <rect x="564" y="46" width="166" height="152" rx="9" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="572" y="64" style="fill:#8fd8ea;font-size:9px;font-weight:700">② 계통추출</text>
  <text x="572" y="79" style="fill:#9fb0c8;font-size:7.6px">정렬한 뒤 k번째마다 뽑기</text>
  <circle cx="590" cy="108" r="4.5" fill="#4b5b78"/>
  <circle cx="612" cy="108" r="4.5" fill="#4b5b78"/>
  <circle cx="634" cy="108" r="4.5" fill="#f7e39a"/>
  <circle cx="656" cy="108" r="4.5" fill="#4b5b78"/>
  <circle cx="678" cy="108" r="4.5" fill="#4b5b78"/>
  <circle cx="590" cy="132" r="4.5" fill="#4b5b78"/>
  <circle cx="612" cy="132" r="4.5" fill="#4b5b78"/>
  <circle cx="634" cy="132" r="4.5" fill="#4b5b78"/>
  <circle cx="656" cy="132" r="4.5" fill="#f7e39a"/>
  <circle cx="678" cy="132" r="4.5" fill="#4b5b78"/>
  <circle cx="634" cy="108" r="7.8" fill="none" stroke="#f7e39a" stroke-width="1.4"/>
  <circle cx="656" cy="132" r="7.8" fill="none" stroke="#f7e39a" stroke-width="1.4"/>
  <text x="572" y="160" style="fill:#d3e9f2;font-size:7.8px">k = N / n 간격으로 규칙적</text>
  <text x="572" y="176" style="fill:#d3e9f2;font-size:7.8px">주기와 겹치면 한쪽으로 치우침</text>
  <text x="572" y="190" style="fill:#9fb0c8;font-size:7.6px">→ 보기 ② 오답</text>

  <rect x="396" y="204" width="166" height="154" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.85" stroke-width="1.6"/>
  <text x="404" y="222" style="fill:#b9dcab;font-size:9px;font-weight:700">③ 층화추출</text>
  <text x="404" y="237" style="fill:#c3ccdf;font-size:7.6px">층으로 나눈 뒤 각 층에서</text>
  <rect x="406" y="244" width="142" height="24" rx="5" fill="#58c4dd" fill-opacity="0.12" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1"/>
  <text x="412" y="260" style="fill:#8fd8ea;font-size:7.2px;font-weight:700">20대</text>
  <circle cx="462" cy="256" r="3.8" fill="#58c4dd"/>
  <circle cx="486" cy="256" r="3.8" fill="#58c4dd"/>
  <circle cx="510" cy="256" r="3.8" fill="#58c4dd"/>
  <circle cx="534" cy="256" r="3.8" fill="#58c4dd"/>
  <circle cx="462" cy="256" r="6.6" fill="none" stroke="#f7e39a" stroke-width="1.3"/>
  <circle cx="510" cy="256" r="6.6" fill="none" stroke="#f7e39a" stroke-width="1.3"/>
  <rect x="406" y="272" width="142" height="24" rx="5" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.55" stroke-width="1"/>
  <text x="412" y="288" style="fill:#b9dcab;font-size:7.2px;font-weight:700">30대</text>
  <circle cx="456" cy="284" r="3.8" fill="#83c167"/>
  <circle cx="478" cy="284" r="3.8" fill="#83c167"/>
  <circle cx="500" cy="284" r="3.8" fill="#83c167"/>
  <circle cx="522" cy="284" r="3.8" fill="#83c167"/>
  <circle cx="544" cy="284" r="3.8" fill="#83c167"/>
  <circle cx="478" cy="284" r="6.6" fill="none" stroke="#f7e39a" stroke-width="1.3"/>
  <circle cx="522" cy="284" r="6.6" fill="none" stroke="#f7e39a" stroke-width="1.3"/>
  <rect x="406" y="300" width="142" height="24" rx="5" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1"/>
  <text x="412" y="316" style="fill:#f7e39a;font-size:7.2px;font-weight:700">40대</text>
  <circle cx="452" cy="312" r="3.8" fill="#f4d03f"/>
  <circle cx="472" cy="312" r="3.8" fill="#f4d03f"/>
  <circle cx="492" cy="312" r="3.8" fill="#f4d03f"/>
  <circle cx="512" cy="312" r="3.8" fill="#f4d03f"/>
  <circle cx="532" cy="312" r="3.8" fill="#f4d03f"/>
  <circle cx="472" cy="312" r="6.6" fill="none" stroke="#f7e39a" stroke-width="1.3"/>
  <circle cx="512" cy="312" r="6.6" fill="none" stroke="#f7e39a" stroke-width="1.3"/>
  <text x="404" y="340" style="fill:#b9dcab;font-size:7.8px;font-weight:700">층 안은 동질 → 표본오차가 작다</text>
  <text x="404" y="353" style="fill:#b9dcab;font-size:7.6px">→ 보기 ③ 정답</text>

  <rect x="564" y="204" width="166" height="154" rx="9" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="572" y="222" style="fill:#8fd8ea;font-size:9px;font-weight:700">④ 군집추출</text>
  <text x="572" y="237" style="fill:#9fb0c8;font-size:7.6px">집단(군집)을 통째로 뽑기</text>
  <rect x="574" y="246" width="46" height="54" rx="5" fill="#4b5b78" fill-opacity="0.25" stroke="#4b5b78" stroke-opacity="0.7" stroke-width="1"/>
  <circle cx="586" cy="262" r="3.6" fill="#4b5b78"/>
  <circle cx="608" cy="262" r="3.6" fill="#4b5b78"/>
  <circle cx="597" cy="282" r="3.6" fill="#4b5b78"/>
  <rect x="626" y="246" width="46" height="54" rx="5" fill="#83c167" fill-opacity="0.14" stroke="#83c167" stroke-opacity="0.9" stroke-width="1.6"/>
  <circle cx="638" cy="262" r="3.6" fill="#83c167"/>
  <circle cx="660" cy="262" r="3.6" fill="#83c167"/>
  <circle cx="649" cy="282" r="3.6" fill="#83c167"/>
  <rect x="678" y="246" width="46" height="54" rx="5" fill="#4b5b78" fill-opacity="0.25" stroke="#4b5b78" stroke-opacity="0.7" stroke-width="1"/>
  <circle cx="690" cy="262" r="3.6" fill="#4b5b78"/>
  <circle cx="712" cy="262" r="3.6" fill="#4b5b78"/>
  <circle cx="701" cy="282" r="3.6" fill="#4b5b78"/>
  <text x="572" y="318" style="fill:#d3e9f2;font-size:7.8px">조사는 편하지만 군집 안은 비슷</text>
  <text x="572" y="334" style="fill:#d3e9f2;font-size:7.8px">대표성이 떨어질 수 있다</text>
  <text x="572" y="350" style="fill:#9fb0c8;font-size:7.6px">→ 보기 ④ 오답</text>

  <rect x="20" y="386" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="408" style="fill:#8fd8ea;font-size:9px;font-weight:700">① 단순임의추출</text>
  <text x="34" y="427" style="fill:#c3ccdf;font-size:8px">전체에서 제비뽑기</text>
  <text x="34" y="442" style="fill:#c3ccdf;font-size:8px">층·순서를 두지 않는다</text>
  <text x="34" y="458" style="fill:#9fb0c8;font-size:8px">→ 오답</text>

  <rect x="203" y="386" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="217" y="408" style="fill:#8fd8ea;font-size:9px;font-weight:700">② 계통추출</text>
  <text x="217" y="427" style="fill:#c3ccdf;font-size:8px">k번째마다 규칙적으로</text>
  <text x="217" y="442" style="fill:#c3ccdf;font-size:8px">출발점만 무작위로 고른다</text>
  <text x="217" y="458" style="fill:#9fb0c8;font-size:8px">→ 오답</text>

  <rect x="386" y="386" width="171" height="80" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="400" y="408" style="fill:#b9dcab;font-size:9px;font-weight:700">③ 층화추출</text>
  <text x="400" y="427" style="fill:#c3ccdf;font-size:8px">이질적인 층으로 나눈 뒤</text>
  <text x="400" y="442" style="fill:#c3ccdf;font-size:8px">층마다 비율만큼 뽑는다</text>
  <text x="400" y="458" style="fill:#b9dcab;font-size:8px;font-weight:700">→ 정답</text>

  <rect x="569" y="386" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="408" style="fill:#8fd8ea;font-size:9px;font-weight:700">④ 군집추출</text>
  <text x="583" y="427" style="fill:#c3ccdf;font-size:8px">집단을 통째로 표본으로</text>
  <text x="583" y="442" style="fill:#c3ccdf;font-size:8px">고른 집단 안만 조사한다</text>
  <text x="583" y="458" style="fill:#9fb0c8;font-size:8px">→ 오답</text>

  <text x="380" y="490" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">정답 ③ — 서로 다른 성질의 소집단(층)으로 나누고, 각 층에서 따로 뽑는 층화추출</text>
</svg>
<figcaption>그림 1 — 왼쪽: 모집단 30명을 <b>20대·30대·40대</b> 세 층으로 나눈 뒤, 층마다 <b>2·3·5명</b>씩 비율대로 뽑아 표본 10명을 만든다. 오른쪽: 네 확률표본추출법 비교 — <b>③ 층화추출</b>만 "층마다 따로" 뽑는다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>층(Stratum)</b> 서로 다른 성질을 가진 소집단. 층과 층은 <b>이질적</b>, 층 안은 <b>동질적</b>이도록 나눈다.</li>
<li><i style="--c:#83c167"></i><b>층마다 따로 무작위 추출</b> 모든 층이 표본에 반드시 등장하고, 보통 모집단 크기에 비례해 표본 수를 배분한다.</li>
<li><i style="--c:#f4d03f"></i><b>정답 ③ 층화추출</b> "소집단으로 나눈 뒤 소집단마다"가 층화추출의 정의다. 집단을 통째로 뽑는 것은 군집추출이다.</li>
</ul>
:::

::: explain 층마다 따로 뽑는 이유 — 층화추출의 원리와 네 가지 표본추출
## 1단계 — 확률표본추출 네 가지를 한자리에

모집단의 모든 원소가 뽑힐 확률을 알 수 있게(보통 같은 확률로) 표본을 뽑는 것이 **확률표본추출**이다. 대표적인 네 가지를 나란히 놓으면 이렇다.

| 방법 | 어떻게 뽑나 | 한 줄 기억 |
| --- | --- | --- |
| **단순임의추출** | 모집단 전체에서 난수·제비뽑기로 필요한 만큼 뽑는다 | 가장 기본. 구현이 쉽지만 작은 집단이 빠질 수 있다 |
| **계통추출** | 정렬한 뒤 첫 표본을 무작위로 고르고, 거기서 $k$ 번째마다 뽑는다 | $k = N/n$. 규칙적이라 주기와 겹치면 치우친다 |
| **층화추출** | 서로 다른 성질의 **층**으로 나눈 뒤, 각 층에서 따로 뽑는다 | 층 사이 이질, 층 안 동질. 모든 층이 표본에 등장 |
| **군집추출** | **군집** 몇 개를 고르고 그 안의 원소를 전부 또는 일부 조사한다 | 집단을 통째로. 조사는 편하지만 정밀도는 낮아지기 쉽다 |

## 2단계 — 층은 "다른 것끼리 갈라 담는다"

층화추출의 첫 일은 모집단을 **층(stratum)** 으로 나누는 것이다. 나누는 기준은 보통 **조사 결과에 영향을 주는 변수**다 — 연령대, 성별, 지역, 소득 구간처럼.

- **층 안은 동질적**: 같은 층 안의 원소들은 조사하려는 값이 서로 비슷하다. 예를 들어 연령대로 나누면 20대끼리는 소비 성향이 비교적 비슷하다.
- **층과 층은 이질적**: 20대와 50대는 서로 다르다. 그래서 층마다 하나씩은 반드시 표본에 들어가게 해서, 어느 한 연령대가 통째로 빠지는 일을 막는다.
- **각 층에서 독립적으로 무작위 추출**한다. 이것이 확률표본추출인 이유다 — 층 안에서 뽑는 방식이 무작위이므로 편의표본추출(아무나 조사)과 다르다.

이 구조 덕분에 층화추출은 ① 전체 평균 하나만이 아니라 **층별 추정**도 할 수 있고, ② 층 안의 변동만 남겨 두고 뽑기 때문에 같은 표본 수라면 단순임의추출보다 **추정의 분산이 작아지는** 경우가 많다.

## 3단계 — 비례배분: 층 크기만큼 자리를 나눠 준다

각 층에서 몇 명을 뽑을지는 **모집단의 층 크기 $N_h$** 에 비례해 정하는 것이 기본이다. 총 표본 수를 $n$, 모집단 크기를 $N$ 이라 하면

::: formula
$$ n_h = n \times \frac{N_h}{N}, \qquad \sum_{h=1}^{H} n_h = n $$
:::

예를 들어 재학생 3,000명(1학년 1,200 · 2학년 900 · 3학년 600 · 4학년 300)에서 200명을 비례배분으로 뽑으면 이렇게 나뉜다.

| 학년(층) | 모집단 $N_h$ | 비율 $N_h/N$ | 뽑을 수 $n_h$ |
| --- | --- | --- | --- |
| 1학년 | 1,200 | 40% | 80 |
| 2학년 | 900 | 30% | 60 |
| 3학년 | 600 | 20% | 40 |
| 4학년 | 300 | 10% | 20 |
| **합계** | **3,000** | **100%** | **200** |

층화추출의 전체 평균 추정량은 층별 평균을 층의 비중 $W_h = N_h/N$ 로 가중평균한 것이고, 그 분산은 층마다 따로 계산해 더한다.

$$ \bar{x}_{st} = \sum_{h=1}^{H} W_h \bar{x}_h, \qquad V(\bar{x}_{st}) = \sum_{h=1}^{H} W_h^2\,\frac{S_h^2}{n_h}\left(1 - \frac{n_h}{N_h}\right) $$

- $S_h^2$ 는 층 $h$ 안의 분산이다. **층 안 분산이 작을수록** 이 합이 작아져 추정이 정밀해진다.
- 층마다 분산이 크게 다르면 비례배분 대신 분산이 큰 층에 표본을 더 주는 **최적(네이만) 배분**을 쓰기도 한다. 비례배분은 그중 가장 흔하고 단순한 배분이다.

## 4단계 — 함정 다섯 가지

::: trap "층화추출은 집단을 통째로 뽑는 것"
집단을 통째로 뽑는 것은 **군집추출**이다. 층화추출은 층을 나눈 뒤 **모든 층에서** 각각 조금씩 뽑는다. "소집단으로 나눈 뒤 소집단마다 뽑는다"는 말이 층화추출의 표지다.
:::

::: trap "층은 서로 비슷한 것끼리 묶는다"
반대다. **층과 층은 서로 다르게(이질적)**, **층 안은 비슷하게(동질적)** 나눈다. 서로 비슷한 것끼리 묶으면 층을 나눠도 정보가 늘지 않는다.
:::

::: trap "각 층에서 같은 수를 뽑아야 층화추출이다"
층화추출의 핵심은 **층으로 나눠 각 층에서 뽑는 것**이고, 몇 명씩 뽑는지는 배분 문제다. 보통은 모집단 크기에 비례하는 **비례배분**을 쓰고, 필요하면 최적배분처럼 다른 배분을 쓴다. "같은 수"로 뽑는 것이 정의는 아니다.
:::

::: trap "층화추출은 확률표본추출이 아니다"
각 층 안에서 무작위로 뽑으므로 **확률표본추출**이다. 확률표본추출이 아닌 것은 편의표본추출, 판단표본추출, 할당표본추출 같은 비확률표본추출이다.
:::

::: trap "군집추출이 층화추출보다 정밀하다"
일반적으로 반대다. 군집 안의 원소들은 서로 비슷해서 군집을 통째로 쓰면 정보가 겹쳐 분산이 커지기 쉽다. 군집추출은 비용·조사 편의가 장점이고, 층화추출은 정밀도가 장점이다.
:::

## 5단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 단순임의추출 | **✕** | 모집단 전체에서 제비뽑기. 소집단으로 나누어 각각 뽑지 않는다 |
| ② 계통추출 | **✕** | 정렬한 뒤 $k$ 번째마다 뽑는 방법. 층을 나누지 않는다 |
| ③ **층화추출** | **O → 정답** | 서로 다른 성질의 소집단(층)으로 나눈 뒤, 각 층에서 무작위로 표본을 뽑는다 |
| ④ 군집추출 | **✕** | 집단(군집) 몇 개를 통째로 골라 그 안을 조사한다. 각 집단에서 조금씩 뽑지 않는다 |

문제의 두 열쇠말은 "**서로 다른 성질을 가진 여러 소집단으로 나눈 뒤**"와 "**각 소집단에서 무작위로**"다. 두 조건을 모두 만족하는 보기는 **③ 층화추출** 하나다.

::: note 한 줄 판별
**"층화 = 칸칸이 나눠 층마다 뽑기 · 군집 = 집단 통째로 · 계통 = k번째마다 · 단순임의 = 제비뽑기."**
:::

::: note 함께 보기
- [「얼마나 올랐는지는 묻지 않는다 — 부호검정, +와 −의 개수만 세는 비모수 검정」](/posts/2027-01-01-sign-test/) — 이렇게 뽑은 표본으로 우연인지 아닌지 묻는 다음 단계
- [「손전등을 여러 각도로 비춰 지도를 그린다 — 탐색적 데이터 분석(EDA)과 확증적 분석(CDA)」](/posts/2026-12-23-eda-vs-cda/) — 표본을 보고 가설을 세우는 흐름
:::
:::

::: practice 층의 크기가 다를 때, 같은 비율로
어느 대학에서 재학생 3,000명(1학년 1,200 · 2학년 900 · 3학년 600 · 4학년 300)을 학년별로 층화해 **200명**을 **비례배분**으로 뽑는다. **1학년**에서 뽑을 표본 수는?

::: choices
60명
80명
100명
120명
:::

::: answer 정답 2번 · 풀이
**80명** — 1학년의 모집단 비율이 $1{,}200 / 3{,}000 = 0.4$ 이므로

$$ n_1 = n \times \frac{N_1}{N} = 200 \times \frac{1{,}200}{3{,}000} = 200 \times 0.4 = 80 $$

| 학년 | $N_h$ | 비율 | $n_h = 200 \times N_h/3{,}000$ |
| --- | --- | --- | --- |
| 1학년 | 1,200 | 40% | **80 — 정답** |
| 2학년 | 900 | 30% | 60 |
| 3학년 | 600 | 20% | 40 |
| 4학년 | 300 | 10% | 20 |
| 합계 | 3,000 | 100% | 200 |

- 보기 ① 60명은 **2학년**의 몫이다.
- 보기 ③ 100명은 5%, ④ 120명은 6%에 해당해 비율이 맞지 않는다.
- 네 층의 표본을 모두 더하면 80 + 60 + 40 + 20 = 200명으로 총 표본 수와 맞는다.

::: note 출처
ADsP 51회 복원 기출에서 다룬 층화추출 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다. 비례배분 계산은 200 × 1,200 / 3,000 = 80 으로 직접 검산했습니다.
:::
:::
:::
