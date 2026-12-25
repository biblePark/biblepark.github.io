---
title: "분석 담당자를 어디에 두는가 — 집중형·분산형·혼합형 분석 조직"
date: 2026-12-26
category: adsp
tags: [분석 조직, 조직 구조, 집중형, 분산형, 혼합형, 분석 기획]
summary: "같은 분석 인력이라도 어디에 앉히느냐에 따라 조직은 집중형·분산형·혼합형으로 갈린다. 전담 조직을 두지 않고 각 현업 부서가 직접 분석하는 구조가 분산형 — 현업 이해도는 높지만 중복 투자와 역량 편차를 낳는다. 세 구조를 평면도로 나란히 놓고, 장단점·판별 문장·거버넌스와의 경계까지 정리한다."
difficulty: 하
answer: 4
practice_answer: 2
---

::: problem 기출 변형 · 2과목 데이터 분석 기획
별도의 분석 전담 조직을 두지 않고, 각 현업 부서가 자기 부서의 데이터를 직접 분석해 업무에 활용하는 분석 조직 구조는?

::: choices
집중형 조직
혼합형 조직
기능형 조직
분산형 조직
:::
:::

::: diagram 분석 담당자를 한곳에 모을까, 부서마다 둘까
분석 조직의 유형을 가르는 질문은 하나다 — **분석하는 사람이 어디에 앉아 있는가**. 한곳에 모으면 **집중형**, 부서마다 흩어져 전담 조직이 없으면 **분산형**, 둘 다 두면 **혼합형**이다. 문제 문장의 "별도의 분석 전담 조직을 두지 않고" + "각 현업 부서가 직접"은 그림 1 가운데 평면도의 모습과 정확히 같다. 정답은 ④ **분산형 조직**이다.

<figure class="fig">
<svg viewBox="0 0 760 510" role="img" aria-labelledby="ao-t">
  <title id="ao-t">분석 조직 구조 세 가지 평면도. 왼쪽 집중형은 본사 분석 전담 조직 한 곳에 분석 인력이 모여 있고 세 부서가 화살표로 요청한다. 가운데 분산형은 전담 조직 없이 영업·마케팅·운영 부서 안에 각각 분석 담당이 있어 초록색 정답 카드로 표시되어 있다. 오른쪽 혼합형은 위쪽 중앙 분석 조직과 아래 부서별 분석 담당을 함께 둔다. 아래 네 카드에서 4번 분산형 조직이 초록색 정답이다.</title>
  <defs>
    <marker id="ao-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#8fd8ea"/>
    </marker>
    <radialGradient id="ao-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#f4d03f" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#f4d03f" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="510" fill="url(#ao-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#f7e39a;font-size:11px">분석 담당자를 어디에 두는가 — 집중형 · 분산형 · 혼합형</text>

  <rect x="20" y="34" width="232" height="292" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="34" y="58" style="fill:#8fd8ea;font-size:12px;font-weight:700">집중형</text>
  <text x="34" y="75" style="fill:#9fb0c8;font-size:8.5px">전사 분석 전담 조직이 맡는다</text>

  <rect x="58" y="92" width="156" height="64" rx="8" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="136" y="112" text-anchor="middle" style="fill:#d3e9f2;font-size:10.5px;font-weight:700">분석 전담 조직</text>
  <text x="136" y="127" text-anchor="middle" style="fill:#9fb0c8;font-size:8px">전문 인력이 한곳에</text>
  <circle cx="100" cy="142" r="5" fill="#8fd8ea"/>
  <circle cx="136" cy="142" r="5" fill="#8fd8ea"/>
  <circle cx="172" cy="142" r="5" fill="#8fd8ea"/>

  <line x1="63" y1="244" x2="100" y2="160" stroke="#8fd8ea" stroke-width="1.5" marker-end="url(#ao-ar)"/>
  <line x1="133" y1="244" x2="133" y2="160" stroke="#8fd8ea" stroke-width="1.5" marker-end="url(#ao-ar)"/>
  <line x1="203" y1="244" x2="172" y2="160" stroke="#8fd8ea" stroke-width="1.5" marker-end="url(#ao-ar)"/>

  <rect x="32" y="244" width="62" height="48" rx="7" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="63" y="273" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px">영업</text>
  <rect x="102" y="244" width="62" height="48" rx="7" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="133" y="273" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px">마케팅</text>
  <rect x="172" y="244" width="62" height="48" rx="7" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="203" y="273" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px">운영</text>
  <text x="136" y="314" text-anchor="middle" style="fill:#9fb0c8;font-size:8.5px">부서는 요청, 분석은 전담 조직이</text>

  <rect x="264" y="34" width="232" height="292" rx="12" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="278" y="58" style="fill:#b9dcab;font-size:12px;font-weight:700">분산형</text>
  <text x="482" y="58" text-anchor="end" style="fill:#b9dcab;font-size:9.5px;font-weight:700">정답</text>
  <text x="278" y="75" style="fill:#9fb0c8;font-size:8.5px">전담 조직 없이 부서가 직접</text>

  <rect x="278" y="100" width="62" height="152" rx="7" fill="#83c167" fill-opacity="0.05" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="309" y="122" text-anchor="middle" style="fill:#d3e9f2;font-size:10px;font-weight:700">영업</text>
  <line x1="286" y1="130" x2="332" y2="130" stroke="#83c167" stroke-opacity="0.3" stroke-width="1"/>
  <circle cx="309" cy="160" r="17" fill="#f4d03f" fill-opacity="0.12" stroke="#f4d03f" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="309" y="163" text-anchor="middle" style="fill:#f7e39a;font-size:7.5px">분석</text>
  <text x="309" y="196" text-anchor="middle" style="fill:#c3ccdf;font-size:8px">부서 소속</text>
  <text x="309" y="212" text-anchor="middle" style="fill:#c3ccdf;font-size:8px">분석 담당</text>
  <text x="309" y="232" text-anchor="middle" style="fill:#9fb0c8;font-size:8px">자체 수행</text>

  <rect x="348" y="100" width="62" height="152" rx="7" fill="#83c167" fill-opacity="0.05" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="379" y="122" text-anchor="middle" style="fill:#d3e9f2;font-size:10px;font-weight:700">마케팅</text>
  <line x1="356" y1="130" x2="402" y2="130" stroke="#83c167" stroke-opacity="0.3" stroke-width="1"/>
  <circle cx="379" cy="160" r="17" fill="#f4d03f" fill-opacity="0.12" stroke="#f4d03f" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="379" y="163" text-anchor="middle" style="fill:#f7e39a;font-size:7.5px">분석</text>
  <text x="379" y="196" text-anchor="middle" style="fill:#c3ccdf;font-size:8px">부서 소속</text>
  <text x="379" y="212" text-anchor="middle" style="fill:#c3ccdf;font-size:8px">분석 담당</text>
  <text x="379" y="232" text-anchor="middle" style="fill:#9fb0c8;font-size:8px">자체 수행</text>

  <rect x="418" y="100" width="62" height="152" rx="7" fill="#83c167" fill-opacity="0.05" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="449" y="122" text-anchor="middle" style="fill:#d3e9f2;font-size:10px;font-weight:700">운영</text>
  <line x1="426" y1="130" x2="472" y2="130" stroke="#83c167" stroke-opacity="0.3" stroke-width="1"/>
  <circle cx="449" cy="160" r="17" fill="#f4d03f" fill-opacity="0.12" stroke="#f4d03f" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="449" y="163" text-anchor="middle" style="fill:#f7e39a;font-size:7.5px">분석</text>
  <text x="449" y="196" text-anchor="middle" style="fill:#c3ccdf;font-size:8px">부서 소속</text>
  <text x="449" y="212" text-anchor="middle" style="fill:#c3ccdf;font-size:8px">분석 담당</text>
  <text x="449" y="232" text-anchor="middle" style="fill:#9fb0c8;font-size:8px">자체 수행</text>
  <text x="380" y="314" text-anchor="middle" style="fill:#9fb0c8;font-size:8.5px">부서마다 분석 담당 — 중복 투자·편차</text>

  <rect x="508" y="34" width="232" height="292" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="522" y="58" style="fill:#8fd8ea;font-size:12px;font-weight:700">혼합형</text>
  <text x="522" y="75" style="fill:#9fb0c8;font-size:8.5px">중앙 전담 조직 + 현업 분석 담당</text>

  <rect x="574" y="88" width="100" height="38" rx="7" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="624" y="106" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px;font-weight:700">중앙 분석 조직</text>
  <text x="624" y="120" text-anchor="middle" style="fill:#9fb0c8;font-size:7px">공통 기반·핵심 과제</text>

  <line x1="624" y1="126" x2="557" y2="192" stroke="#8fd8ea" stroke-width="1.5" marker-end="url(#ao-ar)"/>
  <line x1="624" y1="126" x2="623" y2="192" stroke="#8fd8ea" stroke-width="1.5" marker-end="url(#ao-ar)"/>
  <line x1="624" y1="126" x2="691" y2="192" stroke="#8fd8ea" stroke-width="1.5" marker-end="url(#ao-ar)"/>

  <rect x="522" y="196" width="62" height="82" rx="7" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="553" y="216" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px">영업</text>
  <line x1="530" y1="222" x2="576" y2="222" stroke="#58c4dd" stroke-opacity="0.3" stroke-width="1"/>
  <circle cx="553" cy="240" r="10" fill="#f4d03f" fill-opacity="0.12" stroke="#f4d03f" stroke-opacity="0.7" stroke-width="1.1"/>
  <text x="553" y="262" text-anchor="middle" style="fill:#f7e39a;font-size:7.5px">분석 담당</text>

  <rect x="592" y="196" width="62" height="82" rx="7" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="623" y="216" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px">마케팅</text>
  <line x1="600" y1="222" x2="646" y2="222" stroke="#58c4dd" stroke-opacity="0.3" stroke-width="1"/>
  <circle cx="623" cy="240" r="10" fill="#f4d03f" fill-opacity="0.12" stroke="#f4d03f" stroke-opacity="0.7" stroke-width="1.1"/>
  <text x="623" y="262" text-anchor="middle" style="fill:#f7e39a;font-size:7.5px">분석 담당</text>

  <rect x="662" y="196" width="62" height="82" rx="7" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="693" y="216" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px">운영</text>
  <line x1="670" y1="222" x2="716" y2="222" stroke="#58c4dd" stroke-opacity="0.3" stroke-width="1"/>
  <circle cx="693" cy="240" r="10" fill="#f4d03f" fill-opacity="0.12" stroke="#f4d03f" stroke-opacity="0.7" stroke-width="1.1"/>
  <text x="693" y="262" text-anchor="middle" style="fill:#f7e39a;font-size:7.5px">분석 담당</text>
  <text x="624" y="314" text-anchor="middle" style="fill:#9fb0c8;font-size:8.5px">공통 기반은 중앙, 실무는 현업</text>

  <rect x="20" y="340" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="362" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">① 집중형 조직</text>
  <text x="34" y="382" style="fill:#c3ccdf;font-size:9px">전사 전담 조직이 분석</text>
  <text x="34" y="398" style="fill:#c3ccdf;font-size:9px">전문성·일관성 높음</text>

  <rect x="203" y="340" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="217" y="362" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">② 혼합형 조직</text>
  <text x="217" y="382" style="fill:#c3ccdf;font-size:9px">중앙 + 현업 분석 담당</text>
  <text x="217" y="398" style="fill:#c3ccdf;font-size:9px">기반은 중앙, 실무는 현업</text>

  <rect x="386" y="340" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="362" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">③ 기능형 조직</text>
  <text x="400" y="382" style="fill:#c3ccdf;font-size:9px">분석 조직 표준 유형 아님</text>
  <text x="400" y="398" style="fill:#c3ccdf;font-size:9px">기능별 조직 형태와 혼동</text>

  <rect x="569" y="340" width="171" height="76" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="583" y="362" style="fill:#b9dcab;font-size:10.5px;font-weight:700">④ 분산형 조직</text>
  <text x="726" y="362" text-anchor="end" style="fill:#b9dcab;font-size:9px;font-weight:700">정답</text>
  <text x="583" y="382" style="fill:#c3ccdf;font-size:9px">전담 조직 없이 부서가</text>
  <text x="583" y="398" style="fill:#c3ccdf;font-size:9px">자체적으로 분석 수행</text>

  <rect x="20" y="426" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="453" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ④ 분산형 조직 — 별도 전담 조직을 두지 않고 각 현업 부서가 자체적으로 분석한다</text>
  <text x="380" y="492" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① 집중형 ✕ · ② 혼합형 ✕ · ③ 기능형 ✕ · ④ 분산형 ○ (정답)</text>
</svg>
<figcaption>그림 1 — 세 평면도의 차이는 <b>분석 담당자(노란 원)의 자리</b>다. 가운데 <b>분산형</b> 은 전담 조직을 두지 않고 <b>부서 안</b>에 분석 담당을 둔다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#f4d03f"></i><b>분석 담당자</b> 노란 원이 분석하는 사람이다. 이 원이 한곳에 모이면 집중형, 부서마다 있으면 분산형.</li>
<li><i style="--c:#83c167"></i><b>정답 ④ 분산형 조직</b> 전담 조직이 없고 각 현업 부서가 자체적으로 분석을 수행한다.</li>
<li><i style="--c:#58c4dd"></i><b>집중형 · 혼합형</b> 집중형은 전담 조직 한 곳, 혼합형은 중앙 전담 조직과 현업 담당을 함께 둔다.</li>
</ul>
:::

::: explain 네 단계로 따라가기
## 1단계 — 분석 조직은 '분석 담당자를 어디에 두나'로 갈린다

| 구조 | 분석 담당자의 자리 | 대표 문장 |
| --- | --- | --- |
| **집중형** 조직 | 전사 분석 **전담 조직 한 곳**에 모여 있다 | "분석은 전문 조직이 맡는다" |
| **분산형** 조직 | 전담 조직 없이 **각 현업 부서** 소속으로 흩어져 있다 | "현업이 직접 분석한다" |
| **혼합형** 조직 | 중앙 **전담 조직 + 현업 분석 담당**을 함께 둔다 | "공통은 중앙, 실무는 현업" |

::: formula
$$\text{분석 조직} = \begin{cases} \text{집중형} & \text{전담 조직 한 곳} \\ \text{분산형} & \text{전담 조직 없음 · 현업 부서가 각자} \\ \text{혼합형} & \text{중앙 전담 조직 + 현업 분석 담당} \end{cases}$$
:::

세 이름 모두 "분석'을' 어디서 하느냐"가 아니라 **"누가 하느냐"** 의 구분이다. 그래서 문제에 "전담 조직이 없다", "현업 부서가 직접" 같은 **주체** 표현이 나오면 곧바로 구조 유형 문제다.

## 2단계 — 세 구조의 장단점은 서로 거울이다

| 구조 | 장점 | 단점 | 유리한 상황 |
| --- | --- | --- | --- |
| **집중형** | 전문성과 일관성, 우수 인력 확보·양성, 전사·고난도 과제 수행 | 현업 업무 이해 부족, 요청·전달의 커뮤니케이션 비용, 병목 | 분석 역량을 한곳에 모아 전사 표준을 세울 때 |
| **분산형** | **현업 업무 이해도가 높다**, 현장 문제에 빠른 대응, 결과의 활용도 높음 | **중복 투자, 부서 간 역량 편차**, 전사 일관성·시너지 부족 | 부서별 의사결정이 독립적이고 분석 인력이 갖춰졌을 때 |
| **혼합형** | 전문성과 현업 이해를 함께 확보, 공통 기반은 중앙이 | 역할·책임 경계가 모호, 조정 비용 | 전사 공통 기반과 현업 실무가 모두 필요할 때 |

한 구조의 장점은 다른 구조의 단점과 맞물린다. 가운데 줄의 **분산형** 은 "현업 이해도"를 얻는 대신 "중복 투자·역량 편차"를 치른다.

## 3단계 — 문장의 단서로 바로 고르기

| 문제 문장의 단서 | 고를 구조 |
| --- | --- |
| "별도 전담 조직 없이", "각 현업 부서가 자체적으로" | **분산형** |
| "전사 분석 전담 조직이 모든 과제를", "우수 인력을 한곳에" | 집중형 |
| "중앙 집중 조직이 공통 기반을, 현업 담당이 실무를" | 혼합형 |

::: trap "'분산형'이면 데이터 거버넌스까지 부서별로 제각각이다"
분석 조직 구조는 **분석 업무를 누가 수행하는가**의 배치 문제다. 데이터 표준·품질·보안 같은 **거버넌스**는 중앙에서 정하고 분석 수행만 부서에 맡기는 것도 분산형이다. 조직 구조와 거버넌스 체계는 다른 축이다.
:::

::: trap "'집중형은 현업 이해도가 높다'"
반대다. **집중형**의 강점은 **전문성·일관성**이고, 현업 업무 이해도는 **분산형**(현업이 직접 하므로)과 **혼합형**의 강점이다. "현업 이해도"가 보이면 집중형은 먼저 지운다.
:::

::: trap "'혼합형은 전담 조직이 없다'"
혼합형은 **중앙 전담 조직과 현업 분석 담당을 함께** 둔다. 전담 조직이 아예 없는 것은 **분산형**뿐이다.
:::

::: trap "'기능형 조직'도 분석 조직의 한 유형이다"
분석 조직의 3가지 구조는 **집중형·분산형·혼합형**이다. 기능형은 마케팅·재무처럼 기능별로 나뉜 일반 조직 형태를 가리키는 말로, 분석 조직 구조의 표준 유형 이름이 아니다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 집중형 조직 | **X** | 전사 분석 전담 조직을 따로 두고 그 조직이 과제를 수행한다 |
| ② 혼합형 조직 | **X** | 중앙 집중 조직과 현업 분석 담당을 함께 둔다 — 전담 조직이 있다 |
| ③ 기능형 조직 | **X** | 분석 조직 구조의 유형 분류(집중·분산·혼합)에 없는 말이다 |
| ④ **분산형 조직** | **O → 정답** | 별도 전담 조직을 두지 않고 각 현업 부서가 자체적으로 분석을 수행한다 |

"별도 전담 조직을 두지 않고" + "각 현업 부서가 직접"이라는 두 표현이 모두 분산형의 정의를 가리킨다. 정답은 ④다.

::: note 한 줄 판별
**"전담 조직이 한곳에 = 집중형 · 전담 없이 부서마다 = 분산형 · 중앙과 부서에 함께 = 혼합형."**
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 분석 조직의 **분산형 구조**에 대한 설명으로 옳은 것은?

::: choices
전사 분석 전담 조직이 우수 인력을 한곳에 모아 전사 과제를 수행하므로 전문성과 일관성이 높다.
현업 부서가 직접 분석을 수행하므로 업무 이해도가 높은 대신, 부서별 중복 투자와 역량 편차가 나타날 수 있다.
중앙 집중 조직이 공통 기반을 맡고 현업의 분석 담당이 실무를 맡아, 전문성과 현업 이해를 함께 얻는다.
분석 담당자를 기능별로 나누어 배치하는 형태로, 분석 조직의 세 가지 표준 유형 가운데 하나다.
:::

::: answer 정답 2번 · 풀이
**현업 부서가 직접 분석을 수행하므로 업무 이해도가 높은 대신, 부서별 중복 투자와 역량 편차가 나타날 수 있다** — 분산형이다.

분산형은 전담 조직 없이 **현업 부서가 분석의 주체**가 되는 구조다. 현업이 자기 데이터를 직접 다루므로 업무 맥락을 잘 알고 결과를 바로 활용하지만, 부서마다 인력·도구를 따로 들이면서 **중복 투자**가 생기고 부서 사이 **역량 편차**가 벌어진다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 전담 조직이 한곳에 모아 전문성·일관성 | X | **집중형**의 설명이다 |
| ② **현업이 직접 → 이해도 높음, 중복 투자·역량 편차** | **O → 정답** | 분산형의 장점과 단점이 짝으로 나온다 |
| ③ 중앙 집중 조직 + 현업 분석 담당 | X | **혼합형**의 설명이다 |
| ④ 기능별로 나눈 표준 유형 | X | 분석 조직의 표준 유형은 집중형·분산형·혼합형뿐이다 |

| 구조 | 한 줄 요약 | 대표 단점 |
| --- | --- | --- |
| 집중형 | 전문 조직이 전사 과제를 맡는다 | 현업 이해 부족, 병목 |
| 분산형 | 현업이 자기 데이터를 직접 분석한다 | 중복 투자, 역량 편차 |
| 혼합형 | 중앙이 기반, 현업이 실무 | 경계 모호, 조정 비용 |

::: note 출처
51회 ADsP 복원 기출에서 다룬 분석 조직 구조(집중형·분산형·혼합형) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
