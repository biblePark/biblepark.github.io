---
title: "곧게 떨어지는 폭포, 돌며 커지는 나선 — 폭포수 모델과 나선형 모델"
date: 2026-12-24
category: adsp
tags: [폭포수 모델, 나선형 모델, 분석 방법론, 위험 분석, 프로토타이핑, 점진적 개발]
summary: "폭포수 모델은 앞 단계가 끝나야 다음 단계로 가는 순차 모델이고, 나선형 모델은 계획 수립·위험 분석·개발·평가를 한 바퀴씩 돌며 위험을 줄이고 점진적으로 완성하는 모델이다. 곧게 떨어지는 폭포와 중심에서 커지는 나선을 나란히 놓고, '요구사항이 확정되면 각 단계를 한 번만 수행한다'는 설명이 왜 나선형에 맞지 않는지 검산한다."
difficulty: 중
answer: 2
practice_answer: 1
---

::: problem 기출 변형 · 2과목 데이터 분석 기획
폭포수 모델(Waterfall)과 나선형 모델(Spiral)에 대한 설명으로 가장 적절하지 않은 것은?

::: choices
폭포수 모델은 단계를 순차적으로 수행하고 앞 단계가 끝나야 다음 단계로 간다.
나선형 모델은 요구사항이 확정되면 각 단계를 한 번만 수행한다.
폭포수 모델은 요구사항 변경이 잦은 프로젝트에 유연하지 않다.
나선형 모델은 반복 주기를 돌며 위험을 분석하고 점진적으로 완성한다.
:::
:::

::: diagram 한 방향으로 떨어지는 폭포, 중심에서 커지는 나선
그림 1 왼쪽 폭포수 모델은 요구사항 분석 → 설계 → 구현 → 테스트 → 유지보수 순서로 **한 방향**으로 내려간다. 단계마다 문서로 마감하고, 뒤 단계에서 문제가 보이면 앞 단계로 거슬러 올라가야 한다. 그래서 요구사항이 자주 바뀌는 프로젝트에는 잘 맞지 않는다.

오른쪽 나선형 모델은 중심에서 바깥으로 **돌면서** 나아간다. 한 바퀴는 계획 수립 → 위험 분석 → 개발(구축) → 평가 네 단계로 돈다. 바퀴를 돌 때마다 시제품이 만들어지고 완성도가 올라가며, 위험이 큰 쪽을 먼저 확인한다. 요구사항이 확정되어도 반복은 끝나지 않는다 — "각 단계를 한 번만 수행한다"는 말은 폭포수의 설명이지 나선형의 설명이 아니다. 정답은 ②.

<figure class="fig">
<svg viewBox="0 0 760 500" role="img" aria-labelledby="wf-t">
  <title id="wf-t">폭포수 모델과 나선형 모델 비교 도해. 왼쪽은 요구사항 분석, 설계, 구현, 테스트, 유지보수 다섯 단계가 화살표로 한 방향씩 이어지는 폭포수 모델이고, 오른쪽은 중심에서 바깥으로 도는 나선형 모델로 1 계획 수립, 2 위험 분석, 3 개발(구축), 4 평가가 바퀴마다 반복된다. 아래 네 카드에서 보기 2번 '나선형이 요구사항 확정 후 각 단계를 한 번만 수행한다'가 틀린 설명으로 정답이다.</title>
  <defs>
    <marker id="wf-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#58c4dd"/>
    </marker>
    <marker id="wf-ary" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#f4d03f"/>
    </marker>
    <radialGradient id="wf-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#f4d03f" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#f4d03f" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="500" fill="url(#wf-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#f7e39a;font-size:11px">폭포수는 한 방향으로 떨어지고, 나선형은 돌면서 커진다</text>

  <rect x="20" y="40" width="340" height="280" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="36" y="64" style="fill:#8fd8ea;font-size:13px;font-weight:700">폭포수 (Waterfall)</text>
  <text x="36" y="82" style="fill:#9fb0c8;font-size:9.5px">앞 단계가 끝나야 다음 단계 — 한 방향 진행</text>

  <rect x="34" y="98" width="100" height="28" rx="6" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="44" y="116" style="fill:#d3e9f2;font-size:9.5px">① 요구사항 분석</text>
  <rect x="86" y="140" width="100" height="28" rx="6" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="96" y="158" style="fill:#d3e9f2;font-size:9.5px">② 설계</text>
  <rect x="138" y="182" width="100" height="28" rx="6" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="148" y="200" style="fill:#d3e9f2;font-size:9.5px">③ 구현</text>
  <rect x="190" y="224" width="100" height="28" rx="6" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="200" y="242" style="fill:#d3e9f2;font-size:9.5px">④ 테스트</text>
  <rect x="242" y="266" width="100" height="28" rx="6" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="252" y="284" style="fill:#d3e9f2;font-size:9.5px">⑤ 유지보수</text>

  <line x1="100" y1="126" x2="100" y2="138" stroke="#58c4dd" stroke-width="1.5" marker-end="url(#wf-ar)"/>
  <line x1="152" y1="168" x2="152" y2="180" stroke="#58c4dd" stroke-width="1.5" marker-end="url(#wf-ar)"/>
  <line x1="204" y1="210" x2="204" y2="222" stroke="#58c4dd" stroke-width="1.5" marker-end="url(#wf-ar)"/>
  <line x1="256" y1="252" x2="256" y2="264" stroke="#58c4dd" stroke-width="1.5" marker-end="url(#wf-ar)"/>

  <rect x="34" y="218" width="140" height="84" rx="8" fill="#fc6255" fill-opacity="0.06" stroke="#fc6255" stroke-opacity="0.4" stroke-width="1"/>
  <text x="46" y="238" style="fill:#ff9b91;font-size:9.5px;font-weight:700">변경이 생기면</text>
  <text x="46" y="256" style="fill:#c3ccdf;font-size:9px">앞 단계로 거슬러</text>
  <text x="46" y="272" style="fill:#c3ccdf;font-size:9px">올라가 다시 해야 한다</text>
  <text x="46" y="292" style="fill:#9fb0c8;font-size:8.5px">문서 중심 · 1회 수행</text>

  <rect x="400" y="40" width="340" height="280" rx="12" fill="#f4d03f" fill-opacity="0.04" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="416" y="64" style="fill:#f7e39a;font-size:13px;font-weight:700">나선형 (Spiral)</text>
  <text x="416" y="82" style="fill:#9fb0c8;font-size:9.5px">중심에서 바깥으로 — 반복할수록 완성도 ↑</text>

  <path d="M 553 205 A 8 8 0 0 1 569 205 A 16 16 0 0 1 537 205 A 32 32 0 0 1 601 205 A 64 64 0 0 1 473 205 A 80 80 0 0 1 633 205"
        fill="none" stroke="#f4d03f" stroke-width="2.4" stroke-linecap="round" marker-end="url(#wf-ary)"/>
  <circle cx="553" cy="205" r="3" fill="#f4d03f"/>

  <rect x="508" y="96" width="90" height="20" rx="5" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1"/>
  <text x="553" y="110" text-anchor="middle" style="fill:#f7e39a;font-size:9px;font-weight:700">① 계획 수립</text>

  <rect x="640" y="194" width="86" height="22" rx="5" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1"/>
  <text x="648" y="209" style="fill:#f7e39a;font-size:9px;font-weight:700">② 위험 분석</text>

  <rect x="486" y="280" width="98" height="20" rx="5" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1"/>
  <text x="535" y="294" text-anchor="middle" style="fill:#f7e39a;font-size:9px;font-weight:700">③ 개발(구축)</text>

  <rect x="400" y="194" width="68" height="22" rx="5" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1"/>
  <text x="406" y="209" style="fill:#f7e39a;font-size:9px;font-weight:700">④ 평가</text>

  <text x="565" y="314" text-anchor="middle" style="fill:#9fb0c8;font-size:8.5px">바퀴를 돌 때마다 위험 ↓ 완성도 ↑ — 확정돼도 계속 돈다</text>

  <rect x="20" y="336" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="358" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">① 폭포수: 순차 수행</text>
  <text x="34" y="378" style="fill:#c3ccdf;font-size:9px">앞 단계가 끝나야 다음 단계</text>
  <text x="34" y="394" style="fill:#c3ccdf;font-size:9px">폭포수의 정의 — 맞는 설명</text>

  <rect x="203" y="336" width="171" height="76" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="217" y="358" style="fill:#b9dcab;font-size:10.5px;font-weight:700">② 나선형: 1회 수행</text>
  <text x="360" y="358" text-anchor="end" style="fill:#b9dcab;font-size:9px;font-weight:700">정답</text>
  <text x="217" y="378" style="fill:#c3ccdf;font-size:9px">요구사항이 확정돼도 반복</text>
  <text x="217" y="394" style="fill:#c3ccdf;font-size:9px">틀린 설명 (옳지 않음)</text>

  <rect x="386" y="336" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="358" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">③ 폭포수: 변경 취약</text>
  <text x="400" y="378" style="fill:#c3ccdf;font-size:9px">요구 변경이 잦으면 유연성</text>
  <text x="400" y="394" style="fill:#c3ccdf;font-size:9px">부족 — 맞는 설명</text>

  <rect x="569" y="336" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="358" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">④ 나선형: 반복·점진</text>
  <text x="583" y="378" style="fill:#c3ccdf;font-size:9px">반복 주기·위험 분석·</text>
  <text x="583" y="394" style="fill:#c3ccdf;font-size:9px">점진적 완성 — 맞는 설명</text>

  <rect x="20" y="422" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="449" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ② — 나선형은 요구사항이 확정돼도 계획 → 위험 분석 → 개발 → 평가를 반복한다</text>
  <text x="380" y="484" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① O · ② X(옳지 않음 = 정답) · ③ O · ④ O</text>
</svg>
<figcaption>그림 1 — 왼쪽 <b>폭포수</b>는 다섯 단계를 한 방향으로 내려간다. 오른쪽 <b>나선형</b>은 계획 수립 → 위험 분석 → 개발(구축) → 평가를 한 바퀴씩 돌며 바깥으로 커진다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>폭포수 모델</b> 앞 단계가 끝나야 다음 단계 — 순차·문서 중심, 변경에 취약.</li>
<li><i style="--c:#f4d03f"></i><b>나선형 모델</b> 한 바퀴 = 계획 수립 → 위험 분석 → 개발(구축) → 평가의 반복.</li>
<li><i style="--c:#fc6255"></i><b>변경의 대가</b> 폭포수에서 요구가 바뀌면 앞 단계로 거슬러 올라가야 한다.</li>
</ul>
:::

::: explain 네 단계로 따라가기
## 1단계 — 두 모델을 한 표로

| 구분 | 폭포수 모델 | 나선형 모델 |
| --- | --- | --- |
| 진행 방식 | 순차적, 한 방향 | 반복적, 나선형 |
| 단계 | 요구사항 분석 → 설계 → 구현 → 테스트 → 운영·유지보수 | 계획 수립 → 위험 분석 → 개발(구축) → 평가의 반복 |
| 요구사항 | 처음에 확정된 것으로 가정 | 바퀴마다 구체화 |
| 변경 대응 | 어렵다 (거슬러 올라가야) | 유연하다 (다음 바퀴에서 반영) |
| 위험 관리 | 뒤 단계에서 드러난다 | 바퀴마다 위험을 먼저 분석 |
| 강점 | 문서화가 명확, 관리가 단순 | 위험이 큰 대형·복잡한 시스템 |
| 약점 | 변경에 취약, 결과를 늦게 본다 | 반복·평가 비용, 관리가 복잡 |

## 2단계 — 나선형 모델의 한 바퀴

나선형 모델(Boehm)은 한 바퀴를 네 단계로 돈다.

1. **계획 수립**: 목표·제약·대안을 정하고 이번 바퀴의 범위를 잡는다.
2. **위험 분석**: 가장 큰 위험이 무엇인지 찾고, 위험을 줄이는 방안(프로토타입 등)을 정한다.
3. **개발(구축)**: 이번 바퀴의 시제품·부분 시스템을 만든다.
4. **평가**: 결과를 평가해 다음 바퀴의 입력으로 넘긴다.

::: formula
$$\text{한 바퀴} : \text{계획 수립} \longrightarrow \text{위험 분석} \longrightarrow \text{개발(구축)} \longrightarrow \text{평가} \longrightarrow \text{다음 바퀴}$$
$$\text{바퀴를 돌수록}\quad \text{완성도} \uparrow,\qquad \text{위험} \downarrow$$
:::

## 3단계 — 비교 대상인 다른 방법론과 구분하기

| 방법론 | 핵심 |
| --- | --- |
| 폭포수 모델 | 단계별 순차 수행, 문서 중심, 앞 단계 완료 후 다음 단계 |
| 나선형 모델 | 반복 주기, **위험 분석**을 매 바퀴 수행, 점진적 완성 |
| 프로토타이핑 모델 | 시제품을 빠르게 만들어 요구사항을 구체화 (요구가 불명확할 때) |
| 반복(Iterative) 모델 | 기능 묶음을 반복 개발해 점진적으로 완성 |

::: trap "나선형도 요구사항이 확정되면 한 번만 돈다"
나선형의 반복은 요구사항이 확정되기 전의 임시 단계가 아니다. **확정된 뒤에도** 바퀴마다 위험을 다시 보고 평가하며 완성도를 올린다. "각 단계를 한 번만 수행"은 폭포수의 특징이다.
:::

::: trap 폭포수의 장점까지 부정하게 된다
폭포수가 변경에 유연하지 않다는 말은 맞다(보기 ③). 그러나 문서화가 명확하고 단계별 진행·관리가 단순하다는 장점이 있다. "폭포수 = 무조건 나쁨"으로 기억하면 옳은 설명을 틀리다고 지우게 된다.
:::

::: note 나선형은 위험이 큰 프로젝트에 쓴다
나선형의 중심에는 **위험 분석**이 있다. 새 기술을 쓰거나 규모가 크고 복잡해 실패 비용이 큰 프로젝트에서, 위험을 앞 바퀴에서 미리 줄여 나가는 데 적합하다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 폭포수: 단계를 순차적으로, 앞 단계가 끝나야 다음 단계 | **O** | 폭포수의 정의 |
| ② 나선형: 요구사항이 확정되면 각 단계를 한 번만 수행 | **X → 정답** | 나선형은 바퀴마다 반복·평가를 되풀이한다 |
| ③ 폭포수: 요구사항 변경이 잦은 프로젝트에 유연하지 않다 | **O** | 순차·문서 중심이라 거슬러 올라가는 비용이 크다 |
| ④ 나선형: 반복 주기를 돌며 위험을 분석하고 점진적으로 완성 | **O** | 나선형의 정의 |

"가장 적절하지 않은 것"을 고르는 문제다. 정답은 ②다.

::: note 한 줄 판별
**"한 번에 순서대로 = 폭포수 · 돌면서 위험 분석 = 나선형."**
:::
:::

::: practice 같은 함정, 다른 옷
나선형 모델에서 한 반복 주기를 구성하는 네 단계를 순서대로 바르게 나열한 것은?

::: choices
계획 수립 → 위험 분석 → 개발(구축) → 평가
계획 수립 → 개발(구축) → 위험 분석 → 평가
요구사항 분석 → 설계 → 구현 → 검증
위험 분석 → 계획 수립 → 평가 → 개발(구축)
:::

::: answer 정답 1번 · 풀이
**계획 수립 → 위험 분석 → 개발(구축) → 평가**

나선형 모델(Boehm)은 한 바퀴를 이 네 단계로 돈다. 눈여겨볼 점은 **위험 분석이 개발보다 앞**에 온다는 것이다. 위험이 가장 큰 부분을 먼저 찾고, 그 위험을 줄일 방법을 정한 다음에 개발로 들어간다.

| 순서 | 단계 | 하는 일 |
| --- | --- | --- |
| 1 | **계획 수립** | 목표·제약·대안을 정하고 이번 바퀴의 범위를 정한다 |
| 2 | **위험 분석** | 가장 큰 위험을 찾고 줄이는 방안(프로토타입 등)을 정한다 |
| 3 | **개발(구축)** | 이번 바퀴의 시제품·부분 시스템을 만든다 |
| 4 | **평가** | 결과를 평가해 다음 바퀴의 계획으로 넘긴다 |

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① **계획 → 위험 분석 → 개발 → 평가** | **O** | 나선형 한 바퀴의 네 단계 |
| ② 계획 → 개발 → 위험 분석 → 평가 | X | 개발을 먼저 하면 위험 분석이 사후 점검이 된다 |
| ③ 요구사항 분석 → 설계 → 구현 → 검증 | X | 폭포수 모델의 단계 순서다 |
| ④ 위험 분석 → 계획 → 평가 → 개발 | X | 순서가 뒤집혔다 — 계획이 먼저, 개발이 평가보다 먼저다 |

::: note 출처
51회 ADsP 복원 기출에서 다룬 분석 방법론(폭포수·나선형) 개념을 재구성한 학습용 문제입니다. 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
