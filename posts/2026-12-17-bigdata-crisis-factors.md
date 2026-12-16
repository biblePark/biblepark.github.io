---
title: "알고리즘은 판단했는데 책임자는 없다 — 빅데이터 위기 요인 세 가지"
date: 2026-12-17
category: adsp
tags: [빅데이터, 위기 요인, 책임 원칙 훼손, 사생활 침해, 데이터 오용]
summary: "빅데이터가 편리함만큼 새로 만드는 위기는 사생활 침해, 책임 원칙 훼손, 데이터 오용 세 가지다. 자동 판단의 화살표가 '책임자' 칸에서 끊기는 그림으로 책임 원칙 훼손을 중심에 놓고, 네 보기의 사례를 세 위기에 정확히 배분하는 연습을 한다. 각 위기에 짝이 되는 통제 방안까지 한 표로 정리한다."
difficulty: 중
answer: 2
practice_answer: 3
---

::: problem 기출 변형 · 1과목 데이터 이해
빅데이터 시대의 위기 요인 중 **책임 원칙의 훼손**에 해당하는 사례로 가장 적절한 것은?

::: choices
분석 결과로 개인의 민감한 정보가 드러나 사생활이 침해된다
편향된 학습 데이터로 알고리즘이 특정 집단에 불리한 판단을 내려도 책임 소재가 모호해진다
수집 목적과 다른 용도로 데이터가 재사용된다
데이터 처리 과정에서 오류와 잡음이 늘어 결과의 신뢰가 떨어진다
:::
:::

::: diagram 판단은 남고, 책임의 화살표만 끊긴다
빅데이터 위기 요인은 **사생활 침해 · 책임 원칙 훼손 · 데이터 오용** 세 가지다. 이 중 책임 원칙 훼손은 데이터가 틀렸다는 문제가 아니라, **자동화된 판단의 결과를 누구에게 물어야 할지 사라지는** 문제다. 데이터가 알고리즘을 거쳐 결정으로 가는 동안에는 화살표가 이어지지만, 결정에서 책임자로 가는 화살표는 끊겨 있다.

<figure class="fig">
<svg viewBox="0 0 760 380" role="img" aria-labelledby="bd-t">
  <title id="bd-t">수집된 데이터에서 자동 심사 알고리즘을 거쳐 대출 거절 결정까지 가는 흐름과, 그 아래 책임자 칸 앞에서 끊기는 화살표. 아래에는 사생활 침해, 책임 원칙 훼손, 데이터 오용 세 위기 요인 칩이 놓여 있다.</title>
  <defs>
    <marker id="bd-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <radialGradient id="bd-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#f4d03f" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#f4d03f" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect x="0" y="0" width="760" height="380" fill="url(#bd-glow)" opacity="0.6"/>

  <text x="380" y="22" text-anchor="middle" style="fill:#f7e39a;font-size:11px">빅데이터 위기 요인 중 '책임 원칙 훼손'의 구조</text>

  <!-- 데이터 -->
  <rect x="20" y="48" width="180" height="76" rx="10" fill="#58c4dd" fill-opacity="0.09" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="110" y="80" text-anchor="middle" style="fill:#9fe4f5;font-size:12.5px;font-weight:700">수집된 데이터</text>
  <text x="110" y="102" text-anchor="middle" style="fill:#7fa8b8;font-size:10px">지원자 정보 · 학습 데이터</text>

  <line x1="202" y1="86" x2="232" y2="86" stroke="#7c8aa8" stroke-width="1.6" marker-end="url(#bd-ar)"/>

  <!-- 알고리즘 -->
  <rect x="236" y="48" width="228" height="76" rx="10" fill="#fc6255" fill-opacity="0.1" stroke="#fc6255" stroke-opacity="0.55" stroke-width="1.5"/>
  <text x="350" y="80" text-anchor="middle" style="fill:#ff9b91;font-size:12.5px;font-weight:700">자동 심사 알고리즘</text>
  <text x="350" y="102" text-anchor="middle" style="fill:#c98d86;font-size:10px">편향된 학습 데이터를 그대로 따라간다</text>

  <line x1="466" y1="86" x2="496" y2="86" stroke="#7c8aa8" stroke-width="1.6" marker-end="url(#bd-ar)"/>

  <!-- 결정 -->
  <rect x="500" y="48" width="240" height="76" rx="10" fill="#f4d03f" fill-opacity="0.09" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="620" y="80" text-anchor="middle" style="fill:#f7e39a;font-size:12.5px;font-weight:700">결정 · 대출 거절</text>
  <text x="620" y="102" text-anchor="middle" style="fill:#c9bd86;font-size:10px">서류 심사 없이 자동으로 내려졌다</text>

  <!-- 끊긴 화살표 -->
  <line x1="620" y1="126" x2="620" y2="148" stroke="#fc6255" stroke-width="1.8" stroke-dasharray="4 4"/>
  <line x1="613" y1="153" x2="627" y2="167" stroke="#fc6255" stroke-width="2"/>
  <line x1="627" y1="153" x2="613" y2="167" stroke="#fc6255" stroke-width="2"/>
  <text x="636" y="163" style="fill:#ff9b91;font-size:10.5px">책임의 화살표가 끊긴다</text>

  <!-- 책임자? -->
  <rect x="500" y="182" width="240" height="68" rx="10" fill="#fc6255" fill-opacity="0.06" stroke="#fc6255" stroke-opacity="0.7" stroke-width="1.5" stroke-dasharray="6 5"/>
  <text x="620" y="208" text-anchor="middle" style="fill:#ff9b91;font-size:12.5px;font-weight:700">책임은 누구에게?</text>
  <text x="620" y="230" text-anchor="middle" style="fill:#c98d86;font-size:10px">수집자 · 개발자 · 운영자 — 책임 소재가 모호</text>

  <!-- 세 위기 요인 -->
  <rect x="20" y="282" width="226" height="64" rx="10" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.3"/>
  <text x="133" y="308" text-anchor="middle" style="fill:#9fe4f5;font-size:12.5px;font-weight:700">① 사생활 침해</text>
  <text x="133" y="329" text-anchor="middle" style="fill:#7fa8b8;font-size:10px">개인정보 노출 · 감시</text>

  <rect x="267" y="282" width="226" height="64" rx="10" fill="#fc6255" fill-opacity="0.14" stroke="#fc6255" stroke-opacity="0.85" stroke-width="1.6"/>
  <text x="380" y="308" text-anchor="middle" style="fill:#ff9b91;font-size:12.5px;font-weight:700">② 책임 원칙 훼손</text>
  <text x="380" y="329" text-anchor="middle" style="fill:#c98d86;font-size:10px">책임 소재 · 설명의 소멸</text>

  <rect x="514" y="282" width="226" height="64" rx="10" fill="#f4d03f" fill-opacity="0.07" stroke="#f4d03f" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="627" y="308" text-anchor="middle" style="fill:#f7e39a;font-size:12.5px;font-weight:700">③ 데이터 오용</text>
  <text x="627" y="329" text-anchor="middle" style="fill:#c9bd86;font-size:10px">목적 외 사용 · 품질 저하</text>
</svg>
<figcaption>그림 1 — 판단은 자동으로 내려지지만, 그 판단 옆의 '책임자' 칸은 비어 있다. 아래 세 칸이 빅데이터의 세 위기 요인이다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>사생활 침해</b> 개인의 정보가 수집·분석·노출되며 프라이버시가 침해된다.</li>
<li><i style="--c:#fc6255"></i><b>책임 원칙 훼손</b> 알고리즘이 내린 판단의 결과에 대해 누가 책임지는지 사라진다.</li>
<li><i style="--c:#f4d03f"></i><b>데이터 오용</b> 목적과 다르게 쓰이거나, 오류와 잡음이 섞인 데이터가 그대로 사용된다.</li>
</ul>

네 보기 중 **"책임 소재가 모호해진다"** 는 문장을 가진 2번만이 그림 1의 책임자 칸을 가리킨다. 1번은 사생활 침해, 3·4번은 데이터 오용의 사례다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 빅데이터의 위기 요인은 셋이고, 저마다 짝이 있다

| 위기 요인 | 무슨 일이 벌어지나 | 대응 원칙 |
| --- | --- | --- |
| 사생활 침해 (Privacy) | 개인정보를 수집·분석하고 결과가 드러나며 사생활이 침해된다 | 익명화, 동의제 |
| 책임 원칙 훼손 (Responsibility) | 자동화된 판단의 결과를 누구의 책임으로 볼 것인지 모호해진다 | 책임 관리, 알고리즘 접근 허용 |
| 데이터 오용 (Data Misuse) | 수집 목적과 다르게 쓰이거나, 품질이 낮은 데이터가 판단에 쓰인다 | 데이터 품질 관리, 공유·활용 통제 |

셋은 "데이터를 얼마나 많이 모았는가"와는 다른 축의 문제다. **개인의 권리**(사생활), **판단의 책임**(책임), **데이터의 쓰임새와 품질**(오용)으로 나뉜다고 기억하면 사례 분류가 쉬워진다.

::: formula
$$\text{책임 원칙 훼손}:\quad \text{판단} \to \text{결과}\ (\text{성립}),\qquad \text{결과} \to \text{책임자}\ (\text{끊김})$$
:::

## 2단계 — 사례를 키워드로 분류한다

| 보기 | 사례의 핵심 표현 | 어느 위기 요인인가 |
| --- | --- | --- |
| 1번 | 분석 결과로 **민감한 정보가 드러나** 사생활 침해 | 사생활 침해 |
| 2번 | 편향된 데이터로 불리한 판단 + **책임 소재가 모호** | **책임 원칙 훼손** (정답) |
| 3번 | 수집 **목적과 다른 용도로 재사용** | 데이터 오용 |
| 4번 | 처리 과정의 **오류와 잡음**, 결과의 신뢰 저하 | 데이터 오용 (품질 문제) |

2번에는 "편향"이라는 말도 들어 있지만, 판단의 근거가 편향됐다는 것만으로는 위기 요인이 정해지지 않는다. **"누구에게 책임을 물어야 하는지 모호하다"** 는 구절이 책임 원칙 훼손의 표지다. 반대로 4번의 오류·잡음은 알고리즘이 아니라 **데이터의 품질**을 문제 삼는 말이므로 데이터 오용 쪽에 놓인다.

## 3단계 — 책임의 사슬은 왜 끊기는가

판단 하나에는 여러 주체가 얽힌다. 데이터를 모은 사람, 모델을 만든 사람, 서비스를 돌리는 사람, 그 결과를 소비하는 사람이 각각 다르다. 그래서 잘못된 판단 앞에서 책임은 이렇게 흩어진다.

<div class="pipeline">
<div class="flow" role="img" aria-label="데이터 수집, 모델 학습, 자동 판단을 거쳐 결과가 나오지만 마지막 책임자 칸은 비어 있다.">
<span class="flow-step">데이터 수집</span><span class="flow-arrow" aria-hidden="true">→</span><span class="flow-step">모델 학습</span><span class="flow-arrow" aria-hidden="true">→</span><span class="flow-step">자동 판단</span><span class="flow-arrow" aria-hidden="true">→</span><span class="flow-step is-hot">책임자?</span>
</div>
<p class="pipeline-cap">그림 2 — 판단은 남는데, 책임의 화살표는 끝 칸에서 끊긴다.</p>
</div>

| 원인 | 무슨 일이 일어나나 |
| --- | --- |
| 책임 주체의 분산 | 수집자·개발자·운영자가 서로에게 책임을 넘긴다 |
| 블랙박스 모델 | 왜 그런 판단이 나왔는지 사람이 설명하기 어렵다 |
| 편향된 학습 데이터 | 과거의 차별이 모델에 그대로 들어가 특정 집단에 불리한 결정이 나온다 |
| 자동화된 결정 | 사람의 검토 없이 결과가 통보되어 이의를 제기할 상대도 불분명하다 |

정리하면 책임 원칙 훼손은 **정확도가 낮다는 문제가 아니라, 설명 가능성과 책임 소재의 문제**다.

::: trap 4번의 '오류와 잡음'을 책임 원칙 훼손으로 고르지 않는다
4번에서 "결과의 신뢰가 떨어졌다"는 말이 책임과 이어져 보일 수 있다. 하지만 오류와 잡음은 **데이터 품질**의 문제이고, 위기 요인 표에서는 데이터 오용의 대응 원칙인 "데이터 품질 관리"로 다룬다. 책임 원칙 훼손을 고르는 문제에서는 **"책임", "책임 소재", "설명 불가"** 라는 단어가 있는 보기를 찾는다.
:::

## 4단계 — 대응 원칙을 위기 요인과 짝지어 둔다

시험은 위기 요인 이름만 묻지 않고, **대응 원칙**을 함께 바꿔 놓는다.

| 위기 요인 | 대응 원칙 | 실제로 하는 일 |
| --- | --- | --- |
| 사생활 침해 | **익명화**, **동의제** | 개인을 식별할 수 없게 가리고, 수집 전에 동의를 받는다 |
| 책임 원칙 훼손 | **책임 관리**, **알고리즘 접근 허용** | 판단의 책임 주체를 정하고, 알고리즘과 근거를 외부가 검증·설명할 수 있게 연다 |
| 데이터 오용 | **데이터 품질 관리**, **공유·활용 통제** | 오류·잡음을 줄이고, 목적 외 사용을 막는다 |

::: trap '알고리즘 접근 허용'은 사생활 침해의 대응이 아니다
알고리즘을 열어 보게 하는 이유는 개인정보를 보호하려는 것이 아니라, **자동 판단의 근거를 검증 가능하게 만들어 책임을 묻기 위해서**다. 그래서 "알고리즘 접근 허용"은 책임 원칙 훼손의 통제 방안이다. 반대로 "익명화"와 "동의제"는 사생활 침해 쪽이다.
:::

::: note 시험에서의 출제 모양
ADsP 1과목에서는 세 위기 요인의 **이름**, 각각의 **사례**, 그리고 **통제 방안**을 서로 바꿔 놓은 보기가 반복해서 나온다. 위기 요인을 하나 고르는 문제라도, 보기마다 어느 요인의 사례인지 머릿속에서 배분하면서 소거하면 함정에 속지 않는다.
:::
:::

::: practice 같은 함정, 다른 옷
빅데이터의 위기 요인과 그 사례를 바르게 짝지은 것은?

::: choices
사생활 침해 — 편향된 학습 데이터로 특정 집단에 불리한 판단이 내려진다
책임 원칙 훼손 — 수집 목적과 다르게 데이터가 재사용된다
데이터 오용 — 수집 목적과 다른 용도로 개인정보를 활용하거나 품질이 낮은 데이터를 그대로 쓴다
데이터 오용 — 알고리즘이 내린 판단의 책임 소재가 모호해진다
:::

::: answer 정답 3번 · 풀이
**데이터 오용 — 수집 목적과 다른 용도로 개인정보를 활용하거나 품질이 낮은 데이터를 그대로 쓴다**

3번은 "목적 외 사용"과 "데이터 품질 저하"를 모두 담고 있어 데이터 오용의 설명으로 맞다.

| 보기 | 짝지어진 사례 | 올바른 위기 요인 |
| --- | --- | --- |
| 1번 | 편향된 학습 데이터로 불리한 판단 | 책임 원칙 훼손 |
| 2번 | 수집 목적과 다른 재사용 | 데이터 오용 |
| 3번 | 목적 외 활용 · 품질이 낮은 데이터 | **데이터 오용** (정답) |
| 4번 | 판단의 책임 소재가 모호 | 책임 원칙 훼손 |

1번은 편향된 데이터로 인한 불리한 판단이 책임 소재의 문제로 이어지는 사례이므로 책임 원칙 훼손과 짝지어야 한다. 2번의 목적 외 재사용은 데이터 오용이다. 4번은 책임 소재가 모호하다고 했으므로 책임 원칙 훼손인데 데이터 오용으로 적었다.

| 위기 요인 | 한 줄 표지 |
| --- | --- |
| 사생활 침해 | 개인 정보 노출·감시 |
| 책임 원칙 훼손 | 책임 소재·설명 가능성 |
| 데이터 오용 | 목적 외 사용·품질 저하 |
:::

::: note 출처
51회 ADsP 복원 기출에서 다룬 빅데이터 위기 요인 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표는 새로 만들었습니다.
:::
:::
