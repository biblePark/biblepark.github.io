---
title: "대상이 먼저인가, 방법이 먼저인가 — 분석 주제 유형 2×2"
date: 2026-12-29
category: adsp
tags: [분석 주제 유형, 최적화, 통찰, 솔루션, 발견, Optimization, Insight, Solution, Discovery, 분석 과제 발굴, 데이터 분석 기획]
summary: "분석 주제 유형은 '무엇을 분석할지(대상)'와 '어떻게 분석할지(방법)'를 알고 있는지에 따라 최적화·통찰·솔루션·발견 네 가지로 나뉜다. 대상과 방법을 두 축으로 놓은 2×2 격자에서 '방법은 알지만 대상이 명확하지 않은' 칸을 찾고, 네 보기를 하나씩 검산한다."
difficulty: 상
answer: 3
practice_answer: 2
---

::: problem 기출 변형 · 2과목 데이터 분석 기획
분석 주제 유형 가운데 **분석 방법은 알고 있으나 분석 대상이 명확하지 않은** 경우에 해당하는 유형은 무엇인가?

::: choices
최적화(Optimization)
통찰(Insight)
솔루션(Solution)
발견(Discovery)
:::
:::

::: diagram 두 질문이 만드는 네 칸 — 대상(What)과 방법(How)
분석 주제를 고를 때 우리는 두 가지를 안다/모른다 — **무엇을 분석할지(대상, What)** 와 **어떻게 분석할지(방법, How)**. 그림 1의 2×2 격자에서 가로축이 대상, 세로축이 방법이다. "방법은 알고 있으나 대상이 명확하지 않다"는 **방법 ○ · 대상 ✕** 칸, 왼쪽 위의 **솔루션(Solution)** 이다. 정답은 ③.

<figure class="fig">
<svg viewBox="0 0 760 510" role="img" aria-labelledby="at-t">
  <title id="at-t">분석 주제 유형 2x2 도해. 가로축은 분석 대상 인지 여부, 세로축은 분석 방법 인지 여부다. 대상 모름·방법 앎 칸에 솔루션, 대상 앎·방법 앎 칸에 최적화, 대상 모름·방법 모름 칸에 발견, 대상 앎·방법 모름 칸에 통찰이 놓여 있고 왼쪽 위 솔루션 칸이 초록색 정답이다. 오른쪽에는 대상과 방법을 O, X로 적어 외우는 네 줄 요약이 있다. 아래 초록색 막대에 정답 3번 솔루션이 적혀 있다.</title>
  <defs>
    <radialGradient id="at-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#f4d03f" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#f4d03f" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="510" fill="url(#at-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#f7e39a;font-size:11px">분석 주제 유형 — '대상(What)'과 '방법(How)'을 아는가로 갈리는 네 칸</text>

  <text x="209" y="92" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px;font-weight:700">대상 모름 · What ✕</text>
  <text x="395" y="92" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px;font-weight:700">대상 앎 · What ○</text>

  <text x="112" y="172" text-anchor="end" style="fill:#c3ccdf;font-size:9.5px;font-weight:700">방법 앎</text>
  <text x="112" y="186" text-anchor="end" style="fill:#9fb0c8;font-size:8.3px">How ○</text>
  <text x="112" y="318" text-anchor="end" style="fill:#c3ccdf;font-size:9.5px;font-weight:700">방법 모름</text>
  <text x="112" y="332" text-anchor="end" style="fill:#9fb0c8;font-size:8.3px">How ✕</text>

  <rect x="118" y="104" width="182" height="142" rx="10" fill="#83c167" fill-opacity="0.12" stroke="#83c167" stroke-opacity="0.9" stroke-width="1.8"/>
  <text x="288" y="124" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">보기 ③</text>
  <text x="130" y="142" style="fill:#b9dcab;font-size:12.5px;font-weight:700">솔루션 Solution</text>
  <text x="130" y="168" style="fill:#d3e9f2;font-size:8.5px">방법(How)은 알고 있다</text>
  <text x="130" y="186" style="fill:#d3e9f2;font-size:8.5px">대상(What)이 모호하다</text>
  <text x="130" y="210" style="fill:#c3ccdf;font-size:8.5px">→ 아는 방법을 쓸 대상을 찾는다</text>
  <text x="288" y="232" text-anchor="end" style="fill:#b9dcab;font-size:9px;font-weight:700">정답</text>

  <rect x="304" y="104" width="182" height="142" rx="10" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="474" y="124" text-anchor="end" style="fill:#f7e39a;font-size:8.5px">보기 ①</text>
  <text x="316" y="142" style="fill:#f7e39a;font-size:12.5px;font-weight:700">최적화 Optimization</text>
  <text x="316" y="168" style="fill:#d3e9f2;font-size:8.5px">대상도 방법도 알고 있다</text>
  <text x="316" y="186" style="fill:#c3ccdf;font-size:8.5px">→ 최선의 해를 계산한다</text>

  <rect x="118" y="250" width="182" height="142" rx="10" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="288" y="270" text-anchor="end" style="fill:#f7e39a;font-size:8.5px">보기 ④</text>
  <text x="130" y="288" style="fill:#f7e39a;font-size:12.5px;font-weight:700">발견 Discovery</text>
  <text x="130" y="314" style="fill:#d3e9f2;font-size:8.5px">대상도 방법도 모른다</text>
  <text x="130" y="332" style="fill:#c3ccdf;font-size:8.5px">→ 데이터를 탐색해 패턴을 찾는다</text>

  <rect x="304" y="250" width="182" height="142" rx="10" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="474" y="270" text-anchor="end" style="fill:#f7e39a;font-size:8.5px">보기 ②</text>
  <text x="316" y="288" style="fill:#f7e39a;font-size:12.5px;font-weight:700">통찰 Insight</text>
  <text x="316" y="314" style="fill:#d3e9f2;font-size:8.5px">대상은 알지만 방법을 모른다</text>
  <text x="316" y="332" style="fill:#c3ccdf;font-size:8.5px">→ 원인·기회를 탐색한다</text>

  <rect x="502" y="104" width="238" height="288" rx="10" fill="#f4d03f" fill-opacity="0.04" stroke="#f4d03f" stroke-opacity="0.4" stroke-width="1.2"/>
  <text x="514" y="124" style="fill:#f7e39a;font-size:9.5px;font-weight:700">한 줄 암기 — (대상, 방법)</text>

  <rect x="514" y="134" width="214" height="44" rx="7" fill="#f4d03f" fill-opacity="0.06" stroke="#f4d03f" stroke-opacity="0.4" stroke-width="1"/>
  <text x="526" y="161" style="fill:#d3e9f2;font-size:9px">대상 ○ · 방법 ○</text>
  <text x="716" y="161" text-anchor="end" style="fill:#f7e39a;font-size:10.5px;font-weight:700">최적화</text>

  <rect x="514" y="186" width="214" height="44" rx="7" fill="#f4d03f" fill-opacity="0.06" stroke="#f4d03f" stroke-opacity="0.4" stroke-width="1"/>
  <text x="526" y="213" style="fill:#d3e9f2;font-size:9px">대상 ○ · 방법 ✕</text>
  <text x="716" y="213" text-anchor="end" style="fill:#f7e39a;font-size:10.5px;font-weight:700">통찰</text>

  <rect x="514" y="238" width="214" height="44" rx="7" fill="#83c167" fill-opacity="0.12" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="526" y="265" style="fill:#d3e9f2;font-size:9px">대상 ✕ · 방법 ○</text>
  <text x="716" y="265" text-anchor="end" style="fill:#b9dcab;font-size:10.5px;font-weight:700">솔루션</text>

  <rect x="514" y="290" width="214" height="44" rx="7" fill="#f4d03f" fill-opacity="0.06" stroke="#f4d03f" stroke-opacity="0.4" stroke-width="1"/>
  <text x="526" y="317" style="fill:#d3e9f2;font-size:9px">대상 ✕ · 방법 ✕</text>
  <text x="716" y="317" text-anchor="end" style="fill:#f7e39a;font-size:10.5px;font-weight:700">발견</text>

  <text x="514" y="356" style="fill:#9fb0c8;font-size:8.3px">솔루션 = 방법은 알고, 대상은 모름</text>
  <text x="514" y="372" style="fill:#9fb0c8;font-size:8.3px">헷갈리면 이름 대신 두 질문으로 돌아간다</text>

  <rect x="20" y="416" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="443" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ③ 솔루션(Solution) — 분석 방법(How)은 알고 있으나 분석 대상(What)이 명확하지 않다</text>

  <text x="380" y="482" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① 대상○·방법○ · ② 대상○·방법✕ · ③ 대상✕·방법○(정답) · ④ 대상✕·방법✕</text>
</svg>
<figcaption>그림 1 — 가로축은 <b>분석 대상(What)</b>, 세로축은 <b>분석 방법(How)</b>을 아는지다. 왼쪽 위 칸(방법 ○ · 대상 ✕)이 <b>솔루션</b> — "어떻게"는 알지만 "무엇에" 쓸지 모르는 상태다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#f4d03f"></i><b>최적화 — 대상 ○ · 방법 ○</b> 무엇을 어떻게 분석할지 둘 다 안다. 최선의 해를 찾는다.</li>
<li><i style="--c:#f4d03f"></i><b>통찰 — 대상 ○ · 방법 ✕</b> 대상은 알지만 방법을 모른다. 탐색적으로 원인·기회를 찾는다.</li>
<li><i style="--c:#83c167"></i><b>솔루션 — 대상 ✕ · 방법 ○ (정답 ③)</b> 방법은 알지만 적용할 대상이 모호하다.</li>
<li><i style="--c:#f4d03f"></i><b>발견 — 대상 ✕ · 방법 ✕</b> 둘 다 모른다. 데이터 탐색으로 패턴과 가설을 찾는다.</li>
</ul>
:::

::: explain 두 질문으로 네 칸을 채운다
## 1단계 — 분석 주제 유형은 왜 묻나

분석 과제를 발굴할 때 **"무엇을 분석할 것인가(대상)"** 와 **"어떻게 분석할 것인가(방법)"** 를 이미 알고 있는지에 따라 출발점이 달라진다. 둘을 다 아는 팀과 둘 다 모르는 팀이 같은 방식으로 일할 수는 없다. 그래서 분석 주제를 **대상의 인지 여부 × 방법의 인지 여부**로 네 유형으로 나눈다.

::: formula
$$\text{분석 주제 유형} = \bigl(\text{대상(What) 인지 여부}\bigr) \times \bigl(\text{방법(How) 인지 여부}\bigr) \;\Longrightarrow\; \text{최적화 · 통찰 · 솔루션 · 발견}$$
:::

## 2단계 — 네 칸에 이름 붙이기

| | **방법 ✕ (모름)** | **방법 ○ (앎)** |
| --- | --- | --- |
| **대상 ○ (앎)** | **통찰(Insight)** — 대상은 알지만 방법을 모른다 | **최적화(Optimization)** — 대상과 방법을 모두 안다 |
| **대상 ✕ (모름)** | **발견(Discovery)** — 대상과 방법을 모두 모른다 | **솔루션(Solution)** — 방법은 알지만 대상이 모호하다 |

질문에 나온 "**분석 방법은 알고 있으나 분석 대상이 명확하지 않은**" 경우는 표의 오른쪽 아래 칸 — **솔루션(Solution)** 이다.

## 3단계 — 각 유형은 실제로 무엇을 하나

| 유형 | 아는 것 / 모르는 것 | 하는 일 | 예시로 이해하기 |
| --- | --- | --- | --- |
| **최적화** | 대상 ○ · 방법 ○ | 정해진 대상에 가장 좋은 해를 찾는다 | 이탈 고객을 예측하는 모델은 이미 정해져 있고, 이탈을 줄이는 최적 캠페인을 계산한다 |
| **통찰** | 대상 ○ · 방법 ✕ | 대상은 정해져 있으니 방법을 탐색한다 | "재고 회전이 느린 이유"는 알지만, 어떤 분석 기법으로 원인을 찾을지 탐색한다 |
| **솔루션** | 대상 ✕ · 방법 ○ | 쓸 방법은 정해져 있으니 적용할 대상을 찾는다 | 추천 알고리즘(방법)은 있는데, 어떤 고객·상품에 적용할지가 모호하다 |
| **발견** | 대상 ✕ · 방법 ✕ | 데이터를 먼저 들여다보며 가설을 만든다 | 문제도 기법도 없어 탐색적 분석으로 이상 징후·패턴을 찾는다 |

::: note 통찰과 솔루션이 가장 헷갈린다
두 이름의 차이는 **'어느 쪽을 아는가'** 하나뿐이다. **통찰**은 **대상**을 아는 쪽(What ○), **솔루션**은 **방법**을 아는 쪽(How ○)이다. "솔루션은 방법(Solution)이 먼저다", "통찰은 대상을 보고 얻는다"로 묶어 기억하면 뒤집히지 않는다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 알맞은 유형 | 판정 |
| --- | --- | --- |
| ① 최적화(Optimization) | 대상 ○ · 방법 ○ | **✕** — 둘 다 알아야 최적화다 |
| ② 통찰(Insight) | 대상 ○ · 방법 ✕ | **✕** — 대상은 아는 경우다 |
| ③ **솔루션(Solution)** | **대상 ✕ · 방법 ○** | **O → 정답** — 방법은 알고 대상이 모호하다 |
| ④ 발견(Discovery) | 대상 ✕ · 방법 ✕ | **✕** — 둘 다 모르는 경우다 |

"방법은 알고, 대상은 모호하다"를 묻고 있다. 방법을 아는 쪽은 **최적화(대상도 앎)** 와 **솔루션(대상 모름)** 이다. 그중 대상이 모호한 쪽은 **솔루션**이다. 정답은 ③.

::: trap "방법을 알고 대상이 모호하면 통찰이다"
**통찰**은 정반대다 — **대상은 알고 방법을 모르는** 경우다. "분석 방법은 알고 있으나 분석 대상이 명확하지 않은"이라는 문장의 **주어가 방법**임을 놓치면 ②를 고르게 된다.
:::

::: trap "둘 다 모르면 통찰이다"
둘 다 모르는 경우는 **발견(Discovery)** 이다. 통찰은 "무엇을 볼지는 안다"는 전제가 붙는다.
:::

::: trap "최적화는 대상만 알고 방법을 모르는 경우다"
**최적화**는 **대상과 방법을 모두 아는** 경우다. 정답지가 정해져 있어 최선의 해를 계산하는 것이 최적화다.
:::

::: trap "발견은 이름처럼 대상을 찾는 것뿐이다"
**발견**은 대상과 방법이 **모두** 명확하지 않은 상태에서, 탐색적 분석으로 문제와 패턴을 찾아내는 것이다. 대상만 모르고 방법을 아는 것은 **솔루션**이다.
:::

::: note 한 줄 판별
**"(대상, 방법) 순서로 적는다 — ○·○ 최적화 · ○·✕ 통찰 · ✕·○ 솔루션 · ✕·✕ 발견."**
:::

::: note 함께 보기
- [「바닥의 문제에서 솟는 화살표 — 상향식 접근법(Bottom-Up)과 하향식」](/posts/2026-12-28-bottom-up-approach/) — 분석 과제를 찾는 두 방향
- [「방향을 비춰 지도를 그린다 — 탐색적 데이터 분석(EDA)과 확증적 분석(CDA)」](/posts/2026-12-23-eda-vs-cda/) — '발견' 유형에서 쓰는 탐색적 접근
- [「여섯 칸의 준비도 — 분석 준비도 진단에서 '분석 데이터'가 묻는 것」](/posts/2026-12-25-analysis-readiness-data-area/) — 분석 과제 발굴에 앞서 점검하는 것
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 분석 주제 유형에 대한 설명으로 **옳은** 것은?

::: choices
분석 대상과 분석 방법을 모두 알고 있으면 통찰(Insight)에 해당한다.
분석 대상은 모르지만 분석 방법을 알고 있으면 솔루션(Solution)에 해당한다.
분석 대상은 알지만 분석 방법을 모르면 발견(Discovery)에 해당한다.
분석 대상과 분석 방법을 모두 모르면 최적화(Optimization)에 해당한다.
:::

::: answer 정답 2번 · 풀이
**분석 대상은 모르지만 분석 방법을 알고 있으면 솔루션(Solution)에 해당한다.**

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 대상·방법을 모두 알면 통찰 | X | 둘 다 알면 **최적화(Optimization)** |
| ② **대상은 모르고 방법은 알면 솔루션** | **O → 정답** | 방법 ○ · 대상 ✕ = 솔루션 |
| ③ 대상은 알고 방법을 모르면 발견 | X | 대상 ○ · 방법 ✕ = **통찰(Insight)** |
| ④ 대상·방법을 모두 모르면 최적화 | X | 둘 다 모르면 **발견(Discovery)** |

| 유형 | 대상(What) | 방법(How) |
| --- | --- | --- |
| 최적화 Optimization | ○ 앎 | ○ 앎 |
| 통찰 Insight | ○ 앎 | ✕ 모름 |
| 솔루션 Solution | ✕ 모름 | ○ 앎 |
| 발견 Discovery | ✕ 모름 | ✕ 모름 |

::: note 출처
48회 ADsP 복원 기출에서 다룬 분석 주제 유형 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
