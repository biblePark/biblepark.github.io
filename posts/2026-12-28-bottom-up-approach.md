---
title: "바닥의 문제에서 솟는 화살표 — 상향식 접근법(Bottom-Up)과 하향식"
date: 2026-12-28
category: adsp
tags: [상향식, 하향식, Bottom-Up, Top-Down, 분석 과제 발굴, 프로토타이핑, 시행착오, 데이터 분석 기획]
summary: "분석 과제를 찾는 길은 두 방향이다. 상향식(Bottom-Up)은 현업의 문제에서 출발해 가설과 프로토타이핑, 시행착오를 거치며 과제를 구체화하고, 하향식(Top-Down)은 전사 전략·비전에서 출발해 과제를 하위로 나눈다. 상향식에 대한 설명 중 하향식을 서술한 보기를 골라내는 문제를 도해와 함께 정리한다."
difficulty: 중
answer: 2
practice_answer: 3
---

::: problem 기출 변형 · 2과목 데이터 분석 기획
분석 과제 발굴 방법 중 상향식 접근법(Bottom-Up)에 대한 설명으로 **가장 적절하지 않은** 것은?

::: choices
현업의 문제에서 출발해 데이터로 해결 방안을 찾는다.
전사 전략 과제를 먼저 정한 뒤 이를 하위 과제로 나누어 배분한다.
프로토타이핑을 통해 빠르게 가설을 검증하며 과제를 구체화한다.
문제 정의 자체가 모호한 경우가 많아 시행착오가 필요하다.
:::
:::

::: diagram 천장에서 내려오는 과제, 바닥에서 솟는 과제
분석 과제를 찾는 방향은 두 가지다. 그림 1 오른쪽처럼 **전사 전략·비전**에서 출발해 과제를 하위로 쪼개는 것이 **하향식(Top-Down)**, 왼쪽처럼 **현업의 문제**에서 출발해 위로 올라가는 것이 **상향식(Bottom-Up)** 이다. 상향식은 문제 정의가 모호한 경우가 많아 가설을 세우고 **프로토타이핑**으로 빠르게 검증하며 **시행착오**를 거듭한다. "전사 전략 과제를 먼저 정한 뒤 하위 과제로 나누어 배분한다"는 하향식 설명이므로 정답은 ②다.

<figure class="fig">
<svg viewBox="0 0 760 510" role="img" aria-labelledby="bu-t">
  <title id="bu-t">상향식과 하향식 접근법 도해. 왼쪽 위에는 현업의 문제에서 출발해 가설, 프로토타이핑, 시행착오를 거쳐 분석 과제로 올라가는 네 단계 상자와 위쪽 화살표가 있고, 오른쪽 위에는 전사 전략과 비전 상자에서 세 개의 전략 과제와 하위 과제로 내려가는 화살표가 있다. 가운데에는 상향식의 세 가지 특징 카드(문제 정의가 모호, 프로토타이핑, 시행착오 반복)가 있고, 아래 네 보기 카드에서 2번 전사 전략에서 하위 과제로 배분이 초록색 정답이다.</title>
  <defs>
    <marker id="bu-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#83c167"/>
    </marker>
    <marker id="bu-ar2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#8fd8ea"/>
    </marker>
    <radialGradient id="bu-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#f4d03f" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#f4d03f" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="510" fill="url(#bu-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#f7e39a;font-size:11px">분석 과제 발굴 — 상향식(Bottom-Up)은 바닥에서, 하향식(Top-Down)은 천장에서 출발한다</text>

  <rect x="20" y="36" width="360" height="214" rx="12" fill="#83c167" fill-opacity="0.04" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.3"/>
  <text x="34" y="58" style="fill:#b9dcab;font-size:11.5px;font-weight:700">상향식 Bottom-Up — 아래에서 위로</text>

  <line x1="44" y1="234" x2="44" y2="76" stroke="#83c167" stroke-width="2" marker-end="url(#bu-ar)"/>

  <rect x="58" y="204" width="308" height="30" rx="7" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.65" stroke-width="1.2"/>
  <text x="68" y="223" style="fill:#d3e9f2;font-size:8.5px">현업의 문제에서 출발 — 문제 정의가 모호할 수 있음</text>

  <rect x="58" y="160" width="308" height="30" rx="7" fill="#83c167" fill-opacity="0.07" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="68" y="179" style="fill:#d3e9f2;font-size:8.5px">가설을 세우고 프로토타이핑으로 빠르게 검증</text>

  <rect x="58" y="116" width="308" height="30" rx="7" fill="#83c167" fill-opacity="0.07" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="68" y="135" style="fill:#d3e9f2;font-size:8.5px">시행착오를 거듭하며 분석 과제를 구체화</text>

  <rect x="58" y="72" width="308" height="30" rx="7" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.65" stroke-width="1.2"/>
  <text x="68" y="91" style="fill:#d3e9f2;font-size:8.5px">분석 과제 도출 — 필요하면 전사 관점으로 확장</text>

  <rect x="396" y="36" width="344" height="214" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="410" y="58" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">하향식 Top-Down — 위에서 아래로</text>

  <rect x="410" y="70" width="316" height="42" rx="8" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.65" stroke-width="1.2"/>
  <text x="568" y="88" text-anchor="middle" style="fill:#d3e9f2;font-size:10px;font-weight:700">전사 전략 · 비전 · 경영 목표</text>
  <text x="568" y="103" text-anchor="middle" style="fill:#9fb0c8;font-size:8px">먼저 정해진 큰 과제에서 출발</text>

  <line x1="568" y1="112" x2="568" y2="124" stroke="#8fd8ea" stroke-width="1.5"/>
  <line x1="460" y1="124" x2="676" y2="124" stroke="#8fd8ea" stroke-width="1.5"/>
  <line x1="460" y1="124" x2="460" y2="132" stroke="#8fd8ea" stroke-width="1.5" marker-end="url(#bu-ar2)"/>
  <line x1="568" y1="124" x2="568" y2="132" stroke="#8fd8ea" stroke-width="1.5" marker-end="url(#bu-ar2)"/>
  <line x1="676" y1="124" x2="676" y2="132" stroke="#8fd8ea" stroke-width="1.5" marker-end="url(#bu-ar2)"/>

  <rect x="410" y="132" width="100" height="28" rx="6" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="460" y="150" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px">전략 과제 A</text>
  <rect x="518" y="132" width="100" height="28" rx="6" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="568" y="150" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px">전략 과제 B</text>
  <rect x="626" y="132" width="100" height="28" rx="6" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="676" y="150" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px">전략 과제 C</text>

  <line x1="460" y1="160" x2="460" y2="176" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#bu-ar2)"/>
  <line x1="568" y1="160" x2="568" y2="176" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#bu-ar2)"/>
  <line x1="676" y1="160" x2="676" y2="176" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#bu-ar2)"/>

  <rect x="410" y="176" width="100" height="28" rx="6" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="460" y="194" text-anchor="middle" style="fill:#c3ccdf;font-size:8.5px">하위 과제 1</text>
  <rect x="518" y="176" width="100" height="28" rx="6" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="568" y="194" text-anchor="middle" style="fill:#c3ccdf;font-size:8.5px">하위 과제 2</text>
  <rect x="626" y="176" width="100" height="28" rx="6" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="676" y="194" text-anchor="middle" style="fill:#c3ccdf;font-size:8.5px">하위 과제 3</text>

  <text x="410" y="226" style="fill:#c3ccdf;font-size:8.3px">전사 전략에서 출발해 과제를 하위로 나눈다</text>
  <text x="410" y="242" style="fill:#ff9b91;font-size:8.5px;font-weight:700">② 전사 전략 과제를 먼저 정한다 = 하향식 설명 (정답)</text>

  <text x="20" y="264" style="fill:#9fb0c8;font-size:9px">상향식 접근법의 세 가지 특징 — 이 셋이 상향식을 상향식이게 만든다</text>

  <rect x="20" y="272" width="232" height="46" rx="8" fill="#83c167" fill-opacity="0.05" stroke="#83c167" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="292" style="fill:#b9dcab;font-size:10px;font-weight:700">문제 정의가 모호</text>
  <text x="34" y="308" style="fill:#c3ccdf;font-size:8.3px">무엇을 풀지부터 불명확하다</text>

  <rect x="264" y="272" width="232" height="46" rx="8" fill="#83c167" fill-opacity="0.05" stroke="#83c167" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="278" y="292" style="fill:#b9dcab;font-size:10px;font-weight:700">프로토타이핑</text>
  <text x="278" y="308" style="fill:#c3ccdf;font-size:8.3px">가설을 빠르게 만들어 검증한다</text>

  <rect x="508" y="272" width="232" height="46" rx="8" fill="#83c167" fill-opacity="0.05" stroke="#83c167" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="522" y="292" style="fill:#b9dcab;font-size:10px;font-weight:700">시행착오 반복</text>
  <text x="522" y="308" style="fill:#c3ccdf;font-size:8.3px">실패를 거듭하며 과제를 구체화</text>

  <rect x="20" y="330" width="171" height="84" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="351" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">① 현업 문제에서 출발</text>
  <text x="34" y="371" style="fill:#c3ccdf;font-size:8.3px">데이터로 해결 방안 모색</text>
  <text x="34" y="387" style="fill:#9fb0c8;font-size:8.3px">옳은 설명</text>

  <rect x="203" y="330" width="171" height="84" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="217" y="351" style="fill:#b9dcab;font-size:10.5px;font-weight:700">② 전사 전략 → 배분</text>
  <text x="360" y="351" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">정답</text>
  <text x="217" y="371" style="fill:#c3ccdf;font-size:8.3px">전략 과제를 먼저 정하고</text>
  <text x="217" y="387" style="fill:#c3ccdf;font-size:8.3px">하위 과제로 나눔 → 하향식</text>

  <rect x="386" y="330" width="171" height="84" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="351" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">③ 프로토타이핑 검증</text>
  <text x="400" y="371" style="fill:#c3ccdf;font-size:8.3px">가설을 빠르게 검증하며</text>
  <text x="400" y="387" style="fill:#9fb0c8;font-size:8.3px">과제를 구체화 — 옳음</text>

  <rect x="569" y="330" width="171" height="84" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="351" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">④ 문제 정의가 모호</text>
  <text x="583" y="371" style="fill:#c3ccdf;font-size:8.3px">시행착오 반복이 필요</text>
  <text x="583" y="387" style="fill:#9fb0c8;font-size:8.3px">옳은 설명</text>

  <rect x="20" y="424" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="451" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ② 전사 전략을 먼저 정하고 하위 과제로 배분 = 하향식(Top-Down) 설명</text>

  <text x="380" y="494" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① ○ · ② ✕ (정답) · ③ ○ · ④ ○ — '가장 적절하지 않은 것' 하나만 고른다</text>
</svg>
<figcaption>그림 1 — 왼쪽 <b>상향식</b>은 현업의 문제에서 위로 솟고, 오른쪽 <b>하향식</b>은 전사 전략에서 아래로 내려온다. 문제의 ②는 오른쪽 그림의 설명이다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#83c167"></i><b>상향식 Bottom-Up</b> 현업 문제 → 가설 → 프로토타이핑 → 시행착오 → 분석 과제.</li>
<li><i style="--c:#58c4dd"></i><b>하향식 Top-Down</b> 전사 전략·비전 → 분석 과제 도출 → 하위 과제 배분.</li>
<li><i style="--c:#fc6255"></i><b>정답 ②</b> "전사 전략 과제를 먼저 정한 뒤 하위 과제로 배분"은 하향식 설명이라 상향식 설명이 아니다.</li>
</ul>
:::

::: explain 네 단계로 따라가기
## 1단계 — 분석 과제 발굴, 두 가지 출발점

분석 과제(과제 발굴)는 "어떤 문제를 데이터로 풀 것인가"를 정하는 단계다. 출발점을 기호로 쓰면 $S_{\text{상향}} = \text{현업의 문제}$, $S_{\text{하향}} = \text{전사 전략}$ 이다. 출발점에 따라 두 접근이 갈린다.

| 구분 | **상향식(Bottom-Up)** | **하향식(Top-Down)** |
| --- | --- | --- |
| 출발점 | **현업의 문제** — 현장의 불편·질문 | **전사 전략·비전** — 경영 목표 |
| 방향 | 문제 → 가설 → 과제 (아래에서 위로) | 전략 → 과제 → 하위 과제 (위에서 아래로) |
| 문제 정의 | **모호**한 경우가 많다 | 처음부터 목표가 주어져 있다 |
| 도구 | **프로토타이핑**·가설 검증 | 전략 분해·과제 관리 |
| 대표 예 | 디자인 씽킹(Design Thinking) | 전사 분석 로드맵 |

::: formula
$$\text{상향식}: \text{현업 문제} \to \text{가설} \to \text{프로토타입} \to \text{반복 검증} \to \text{과제}, \qquad \text{하향식}: \text{전사 전략} \to \text{과제} \to \text{하위 과제}$$
:::

## 2단계 — 상향식의 특징: 모호함 → 프로토타입 → 시행착오

상향식은 **현업의 문제에서 출발**한다. "영업이 자꾸 이탈하는데 왜인지 모르겠다" 같은, **무엇이 진짜 문제인지부터 불명확한** 상황에서 시작하는 경우가 많다. 그래서 곧바로 결론을 내리지 않고 다음을 반복한다.

1. **가설을 세운다** — "이탈은 가격 인상 때문일 것이다."
2. **프로토타입으로 빠르게 검증한다** — 작은 표본·간단한 모형으로 가설을 확인한다.
3. **시행착오를 거듭한다** — 빗나간 가설은 버리고 다시 세우며 **분석 과제를 구체화**한다.

가설 $H_0$ 를 세우고 작은 표본 $n$ 으로 검증해 기각되면 다시 $H_1$ 을 세우는 식으로, 가설 공간을 좁혀 가는 과정이다.

::: note 상향식이 "무질서"라는 뜻은 아니다
상향식은 "현장 문제에서 출발"할 뿐, 검증 없이 끝나지 않는다. **프로토타이핑**으로 빠르게 가설을 확인하고 반복하는 **구조화된 탐색**이 핵심이다. 디자인 씽킹(Design Thinking)이 상향식 접근법의 대표적인 예다.
:::

## 3단계 — 하향식과 나란히 놓고 비교한다

| 비교 항목 | 상향식(Bottom-Up) | 하향식(Top-Down) |
| --- | --- | --- |
| 누가 시작하나 | **현업·현장의 문제** | **전사 전략·비전** |
| 초기 문제 정의 | 모호 → 시행착오 필요 | 명확 → 과제 배분 |
| 검증 방식 | **프로토타이핑**으로 가설 검증 | 전략 목표와의 정합성으로 평가 |
| 강점 | 현장 밀착·새로운 기회 발견 | 방향 일관성·자원 배분 |
| 약점 | 중복 과제·방향 이탈 가능 | 현장의 실제 문제를 놓칠 수 있음 |

두 접근은 경쟁 관계가 아니라 **서로 보완**한다. 상향식으로 찾은 과제도 구체화된 뒤에는 전사 관점(중복·우선순위)에서 조정되고, 하향식 과제도 현장의 데이터로 검증된다.

::: trap "상향식은 문제 정의가 명확하다"
반대다. 상향식은 **문제 정의 자체가 모호**한 경우가 많아 가설과 프로토타입, **시행착오**가 필요하다. "명확한 문제 → 바로 해법"은 상향식의 설명이 아니다.
:::

::: trap "프로토타이핑은 하향식 도구다"
프로토타이핑은 **상향식의 핵심 도구**다. 모호한 가설을 작게 만들어 빠르게 검증하는 것이 상향식의 진행 방식이다.
:::

::: trap "가장 적절하지 않은 것 = 오답 찾기"
시험은 "옳지 않은 것"·"가장 적절하지 않은 것"을 묻는다. 상향식에 대한 설명 **셋**과 **하향식 하나**를 골라내는 문제가 자주 나온다. 보기의 **출발점**이 어디인지(현업 vs 전사 전략)만 봐도 바로 갈린다.
:::

## 4단계 — 보기를 하나씩 검산 (적절하지 않은 것 하나)

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 현업의 문제에서 출발해 데이터로 해결 방안을 찾는다 | **O** | 상향식의 출발점 그대로다 |
| ② **전사 전략 과제를 먼저 정한 뒤 하위 과제로 나누어 배분** | **✕ → 정답** | 출발점이 **전사 전략** — 하향식(Top-Down) 설명이다 |
| ③ 프로토타이핑을 통해 빠르게 가설을 검증하며 과제를 구체화 | **O** | 상향식의 검증 방식이다 |
| ④ 문제 정의 자체가 모호한 경우가 많아 시행착오가 필요 | **O** | 상향식이 놓이는 전형적인 상황이다 |

②만 방향이 반대다. 정답은 ②다.

::: note 한 줄 판별
**"현업 문제에서 바닥→천장 = 상향식(Bottom-Up) · 전사 전략에서 천장→바닥 = 하향식(Top-Down)."**
:::

::: note 함께 보기
- [「곧게 떨어지는 폭포, 돌며 커지는 나선 — 폭포수 모델과 나선형 모델」](/posts/2026-12-24-waterfall-vs-spiral/) — 반복·검증을 강조하는 접근의 다른 이름
- [「흩어진 기준을 하나로 모은다 — 데이터 거버넌스의 원칙·조직·프로세스」](/posts/2026-12-27-data-governance/) — 과제를 발굴한 뒤 기준을 세우는 단계
- [「여섯 칸의 준비도 — 분석 준비도 진단에서 '분석 데이터'가 묻는 것」](/posts/2026-12-25-analysis-readiness-data-area/) — 과제 발굴 전에 준비 정도를 진단하는 법
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 상향식 접근법과 하향식 접근법에 대한 설명으로 **옳은** 것은?

::: choices
상향식은 전사 비전에서 분석 과제를 내려받아 하위 과제로 나눈다.
하향식은 현업의 문제에서 출발해 프로토타이핑으로 가설을 검증한다.
하향식은 전사 전략·비전에서 출발해 과제를 도출하고, 상향식은 현장의 문제에서 출발한다.
상향식은 문제 정의가 명확해 시행착오가 거의 없고, 하향식은 문제 정의가 모호해 반복 검증이 필수다.
:::

::: answer 정답 3번 · 풀이
**하향식은 전사 전략·비전에서 출발해 과제를 도출하고, 상향식은 현장의 문제에서 출발한다.**

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 상향식이 전사 비전에서 내려받는다 | X | **거꾸로다**. 전사 비전에서 출발하는 쪽은 **하향식** |
| ② 하향식이 현업 문제에서 프로토타이핑 | X | **거꾸로다**. 현업 문제 + 프로토타이핑은 **상향식** |
| ③ **하향식 = 전사 전략 → 과제 · 상향식 = 현장 문제 → 과제** | **O → 정답** | 두 접근의 출발점을 정확히 짝지었다 |
| ④ 상향식은 명확·하향식은 모호 | X | **거꾸로다**. 모호해서 시행착오가 필요한 쪽은 **상향식** |

| 구분 | 출발점 | 문제 정의 | 도구 |
| --- | --- | --- | --- |
| 상향식(Bottom-Up) | 현업의 문제 | 모호할 수 있음 | 프로토타이핑·가설 검증 |
| 하향식(Top-Down) | 전사 전략·비전 | 명확(목표 주어짐) | 전략 분해·과제 관리 |

::: note 출처
51회 ADsP 복원 기출에서 다룬 상향식 접근법 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
