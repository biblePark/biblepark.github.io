---
title: "잔차가 종 모양인가 — 정규성을 묻는 세 도구, 자기상관을 묻는 더빈-왓슨"
date: 2026-12-31
category: adsp
tags: [잔차 진단, 정규성, Q-Q 플롯, 샤피로-윌크, 더빈-왓슨, 자기상관, 회귀분석, 회귀 가정]
summary: "회귀모형의 잔차가 정규분포를 따르는지 보는 도구는 히스토그램, 정규 Q-Q 플롯, 샤피로-윌크(콜모고로프-스미르노프) 검정이다. 더빈-왓슨 통계량은 정규성이 아니라 잔차의 자기상관 곧 독립성을 재는 값으로 0~4 사이에서 2에 가까우면 자기상관이 없다. 회귀의 네 가지 가정 위에서 각 도구가 무엇을 묻는지 가르고, '적절하지 않은 것'을 고르는 보기를 검산한다."
difficulty: 상
answer: 4
practice_answer: 2
---

::: problem 기출 변형 · 3과목 데이터 분석
회귀분석에서 **잔차의 정규성**을 확인하는 방법에 대한 설명으로 가장 **적절하지 않은** 것은?

::: choices
잔차의 히스토그램이 종 모양에 가까운지 살펴본다.
정규 Q-Q 플롯에서 점들이 대각선에 가까이 붙는지 확인한다.
샤피로-윌크 검정으로 정규성 가설을 검정한다.
더빈-왓슨 통계량으로 잔차의 정규성을 판정한다.
:::
:::

::: diagram 종 모양을 묻는 셋과, 이웃과 닮았는지를 묻는 하나
잔차 진단의 도구들은 저마다 **다른 가정**을 본다. 그림 1 왼쪽처럼 잔차가 정규분포의 **종 모양**을 따르는지 보는 도구가 히스토그램(①), 정규 Q-Q 플롯(②), 샤피로-윌크 검정(③)이다. 오른쪽의 **더빈-왓슨(④)** 은 잔차를 시간 순으로 늘어놓고 이웃한 잔차가 서로 닮았는지 — **자기상관(독립성)** — 를 잰다. 세 보기가 정규성을 말하는데 하나만 다른 가정을 본다. 정규성 판정에 쓰이지 않는 **④**가 "적절하지 않은" 설명이다.

<figure class="fig">
<svg viewBox="0 0 760 460" role="img" aria-labelledby="rn-t">
  <title id="rn-t">잔차 정규성 진단 도해. 왼쪽 패널에는 정규성을 보는 세 도구가 있다. ① 잔차 히스토그램이 종 모양인지, ② 정규 Q-Q 플롯의 점이 대각선에 붙는지, ③ 샤피로-윌크 검정으로 p값 0.05 이상이면 정규성을 기각하지 못한다. 오른쪽 패널에는 시간 순으로 늘어놓은 잔차가 이웃끼리 같은 부호로 몰리는 양의 자기상관 그림과 더빈-왓슨 통계량 공식이 있고, 2에 가까우면 자기상관 없음, 0에 가까우면 양의 자기상관, 4에 가까우면 음의 자기상관이다. 아래 네 보기 카드 가운데 4번 더빈-왓슨 카드가 초록색 정답이다.</title>
  <defs>
    <radialGradient id="rn-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="460" fill="url(#rn-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">잔차 진단 — 정규성을 묻는 도구와 자기상관을 묻는 도구를 갈라 놓는다</text>

  <rect x="20" y="36" width="352" height="290" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="34" y="57" style="fill:#8fd8ea;font-size:10.6px;font-weight:700">정규성 — 잔차가 종 모양을 따르는가 (①·②·③)</text>
  <text x="34" y="73" style="fill:#9fb0c8;font-size:8.4px">정규분포를 따르는지 보는 도구들 — 눈으로 보고, 검정으로 확인</text>

  <text x="34" y="93" style="fill:#d3e9f2;font-size:8.8px;font-weight:700">① 히스토그램</text>
  <rect x="40" y="154" width="18" height="8" rx="2" fill="#58c4dd" fill-opacity="0.6"/>
  <rect x="62" y="144" width="18" height="18" rx="2" fill="#58c4dd" fill-opacity="0.6"/>
  <rect x="84" y="130" width="18" height="32" rx="2" fill="#58c4dd" fill-opacity="0.65"/>
  <rect x="106" y="116" width="18" height="46" rx="2" fill="#58c4dd" fill-opacity="0.75"/>
  <rect x="128" y="130" width="18" height="32" rx="2" fill="#58c4dd" fill-opacity="0.65"/>
  <rect x="150" y="144" width="18" height="18" rx="2" fill="#58c4dd" fill-opacity="0.6"/>
  <rect x="172" y="154" width="18" height="8" rx="2" fill="#58c4dd" fill-opacity="0.6"/>
  <path d="M40,158 C64,156 78,138 96,120 C104,110 110,108 115,108 C120,108 126,110 134,120 C152,138 166,156 190,158" fill="none" stroke="#8fd8ea" stroke-width="1.4" stroke-dasharray="4 3"/>
  <line x1="36" y1="162" x2="196" y2="162" stroke="#7c8aa8" stroke-width="1"/>
  <text x="34" y="178" style="fill:#9fb0c8;font-size:8.2px">좌우 대칭 종 모양인지 눈으로</text>

  <text x="240" y="93" style="fill:#d3e9f2;font-size:8.8px;font-weight:700">② 정규 Q-Q 플롯</text>
  <line x1="252" y1="162" x2="358" y2="162" stroke="#7c8aa8" stroke-width="1"/>
  <line x1="252" y1="162" x2="252" y2="96" stroke="#7c8aa8" stroke-width="1"/>
  <line x1="254" y1="160" x2="356" y2="94" stroke="#8fd8ea" stroke-width="1.2" stroke-dasharray="4 3"/>
  <circle cx="260" cy="156" r="2.3" fill="#83c167"/>
  <circle cx="272" cy="147" r="2.3" fill="#83c167"/>
  <circle cx="284" cy="141" r="2.3" fill="#83c167"/>
  <circle cx="296" cy="131" r="2.3" fill="#83c167"/>
  <circle cx="308" cy="125" r="2.3" fill="#83c167"/>
  <circle cx="322" cy="115" r="2.3" fill="#83c167"/>
  <circle cx="334" cy="110" r="2.3" fill="#83c167"/>
  <circle cx="346" cy="101" r="2.3" fill="#83c167"/>
  <text x="240" y="178" style="fill:#9fb0c8;font-size:8.2px">점이 대각선에 붙으면 정규</text>

  <text x="34" y="204" style="fill:#d3e9f2;font-size:8.6px;font-weight:700">③ 샤피로-윌크 검정 — 정규성 가설을 수치로 검정</text>
  <text x="34" y="221" style="fill:#c3ccdf;font-size:8.4px">귀무가설 '정규분포를 따른다' · p ≥ 0.05 → 기각 못 함(정규성 OK)</text>
  <text x="34" y="237" style="fill:#c3ccdf;font-size:8.4px">p &lt; 0.05 → 정규성 기각 · 콜모고로프-스미르노프 검정도 같은 목적</text>
  <text x="34" y="259" style="fill:#9fb0c8;font-size:8.2px">히스토그램·Q-Q는 눈으로, 샤피로-윌크는 수치로 확인한다</text>
  <text x="34" y="275" style="fill:#9fb0c8;font-size:8.2px">정규성을 크게 벗어나면 t·F 검정과 신뢰구간의 신뢰도가 떨어진다</text>
  <text x="34" y="303" style="fill:#8fd8ea;font-size:8.4px;font-weight:700">①·②·③은 모두 같은 질문 — "잔차가 종 모양인가?"</text>

  <rect x="388" y="36" width="352" height="290" rx="12" fill="#fc6255" fill-opacity="0.04" stroke="#fc6255" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="402" y="57" style="fill:#ff9b91;font-size:10.6px;font-weight:700">자기상관 — 이웃한 잔차가 닮았는가 (④)</text>
  <text x="402" y="73" style="fill:#9fb0c8;font-size:8.4px">독립성 가정을 보는 도구 — 시간 순서가 의미 있을 때</text>

  <text x="402" y="93" style="fill:#d3e9f2;font-size:8.8px;font-weight:700">④ 더빈-왓슨 — 잔차를 시간 순으로 늘어놓고 이웃과 비교</text>
  <line x1="404" y1="140" x2="730" y2="140" stroke="#7c8aa8" stroke-width="1" stroke-dasharray="4 3"/>
  <polyline points="416,158 444,152 472,150 500,156 528,130 556,118 584,112 612,118 640,132 668,152 696,160 716,156" fill="none" stroke="#fc6255" stroke-width="1.5"/>
  <circle cx="416" cy="158" r="2.4" fill="#fc6255"/>
  <circle cx="444" cy="152" r="2.4" fill="#fc6255"/>
  <circle cx="472" cy="150" r="2.4" fill="#fc6255"/>
  <circle cx="500" cy="156" r="2.4" fill="#fc6255"/>
  <circle cx="528" cy="130" r="2.4" fill="#fc6255"/>
  <circle cx="556" cy="118" r="2.4" fill="#fc6255"/>
  <circle cx="584" cy="112" r="2.4" fill="#fc6255"/>
  <circle cx="612" cy="118" r="2.4" fill="#fc6255"/>
  <circle cx="640" cy="132" r="2.4" fill="#fc6255"/>
  <circle cx="668" cy="152" r="2.4" fill="#fc6255"/>
  <circle cx="696" cy="160" r="2.4" fill="#fc6255"/>
  <circle cx="716" cy="156" r="2.4" fill="#fc6255"/>
  <text x="404" y="175" style="fill:#9fb0c8;font-size:8px">한쪽 부호로 몰렸다가 다음 부호로 — 이웃이 닮으면 양의 자기상관</text>

  <text x="402" y="198" style="fill:#d3e9f2;font-size:8.4px;font-family:ui-monospace,monospace">d = Σ(e_t - e_t-1)² / Σ e_t²      0 ≤ d ≤ 4</text>
  <text x="402" y="217" style="fill:#c3ccdf;font-size:8.4px">d ≈ 2 → 자기상관 없음 (잔차가 서로 독립)</text>
  <text x="402" y="233" style="fill:#c3ccdf;font-size:8.4px">d ≈ 0 → 양의 자기상관 (이웃끼리 같은 부호로 뭉침)</text>
  <text x="402" y="249" style="fill:#c3ccdf;font-size:8.4px">d ≈ 4 → 음의 자기상관 (부호가 + − + − 번갈아)</text>
  <text x="402" y="271" style="fill:#ff9b91;font-size:8.6px;font-weight:700">잔차의 '정규성'을 판정하는 통계량이 아니다</text>
  <text x="402" y="287" style="fill:#9fb0c8;font-size:8.2px">d ≈ 2(1 − r) — r은 잔차의 1차 자기상관</text>
  <text x="402" y="309" style="fill:#ff9b91;font-size:8.8px;font-weight:700">→ 보기 ④가 옳지 않은 설명 = 정답</text>

  <rect x="20" y="342" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="365" style="fill:#8fd8ea;font-size:9.6px;font-weight:700">① 히스토그램 종 모양</text>
  <text x="34" y="384" style="fill:#c3ccdf;font-size:8.2px">잔차 분포를 눈으로 본다</text>
  <text x="34" y="401" style="fill:#9fb0c8;font-size:8.2px">→ 정규성 확인 방법 ○</text>

  <rect x="203" y="342" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="217" y="365" style="fill:#8fd8ea;font-size:9.6px;font-weight:700">② Q-Q 대각선에 붙음</text>
  <text x="217" y="384" style="fill:#c3ccdf;font-size:8.2px">정규분위수와 잔차를 비교</text>
  <text x="217" y="401" style="fill:#9fb0c8;font-size:8.2px">→ 정규성 확인 방법 ○</text>

  <rect x="386" y="342" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="365" style="fill:#8fd8ea;font-size:9.6px;font-weight:700">③ 샤피로-윌크 검정</text>
  <text x="400" y="384" style="fill:#c3ccdf;font-size:8.2px">정규성 가설을 검정한다</text>
  <text x="400" y="401" style="fill:#9fb0c8;font-size:8.2px">→ 정규성 확인 방법 ○</text>

  <rect x="569" y="342" width="171" height="78" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="583" y="365" style="fill:#b9dcab;font-size:9.6px;font-weight:700">④ 더빈-왓슨 통계량</text>
  <text x="726" y="365" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">정답</text>
  <text x="583" y="384" style="fill:#c3ccdf;font-size:8.2px">자기상관(독립성)을 잰다</text>
  <text x="583" y="401" style="fill:#b9dcab;font-size:8.2px">→ 정규성 판정용 ✕ (정답)</text>

  <text x="380" y="444" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">정답 ④ — 더빈-왓슨은 잔차의 자기상관(독립성)을 보는 통계량이라 정규성 판정에 쓰지 않는다</text>
</svg>
<figcaption>그림 1 — 왼쪽 셋은 모두 "잔차가 <b>종 모양</b>인가"를 묻고, 오른쪽 하나만 "이웃 잔차와 <b>닮았는가</b>"를 묻는다. 문제가 정규성을 물으면 오른쪽 도구가 정답이다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>정규성 (①·②·③)</b> 히스토그램, 정규 Q-Q 플롯, 샤피로-윌크·콜모고로프-스미르노프 검정.</li>
<li><i style="--c:#fc6255"></i><b>자기상관 (④)</b> 더빈-왓슨 d — 이웃한 잔차가 닮았는지, 곧 독립성 가정을 본다.</li>
<li><i style="--c:#83c167"></i><b>정답 ④</b> "정규성을 판정한다"는 설명이 틀렸다 — 더빈-왓슨은 자기상관의 통계량이다.</li>
</ul>
:::

::: explain 잔차가 무엇을 따르는지 — 정규성과 자기상관을 가르는 진단
## 1단계 — 회귀 가정과 잔차

회귀모형은 관측값을 예측값과 잔차로 나눈다.

::: formula
$$y_i = \hat{y}_i + e_i, \qquad e_i = y_i - \hat{y}_i = y_i - (\hat{\beta}_0 + \hat{\beta}_1 x_i)$$
:::

회귀모형이 성립한다고 믿으려면 잔차가 네 가지를 지켜야 한다고 가정한다. **진단 도구**는 저마다 이 네 가정 중 하나를 본다.

| 가정 | 무엇을 묻나 | 대표 진단 도구 |
| --- | --- | --- |
| **정규성** | 잔차가 정규분포를 따르는가 | 히스토그램, 정규 Q-Q 플롯, **샤피로-윌크**, 콜모고로프-스미르노프 검정 |
| **독립성** | 잔차끼리 서로 상관되지 않았는가 (특히 시간 순) | **더빈-왓슨**, 잔차 대 시간 순서 산점도 |
| **등분산성** | 잔차의 퍼짐이 예측값의 크기와 무관한가 | 잔차 대 예측값 산점도, 브루쉬-페이지·화이트 검정 |
| **선형성** | 잔차에 남는 패턴 없이 무작위로 흩어지는가 | 잔차 대 예측값 산점도 |

오늘의 문제는 이 표에서 **정규성** 줄만 묻는다. 이 줄에 없는 도구가 정답이다.

## 2단계 — 정규성을 보는 세 도구

| 도구 | 무엇을 보나 | 정규에 가깝다는 신호 |
| --- | --- | --- |
| **히스토그램** | 잔차를 구간별로 세어 분포의 모양을 본다 | 좌우 대칭인 **종 모양**, 꼬리가 한쪽으로 쏠리지 않음 |
| **정규 Q-Q 플롯** | 가로에 이론적 정규분위수, 세로에 정렬한 잔차를 찍는다 | 점들이 **45° 대각선**에 가까이 붙는다 |
| **샤피로-윌크 검정** | "표본이 정규분포를 따른다"는 귀무가설을 검정한다 | **p ≥ α(보통 0.05)** → 귀무가설을 기각하지 못함 = 정규성 OK |

- **Q-Q 플롯**은 대각선에서 벗어나는 모양으로 이탈의 종류를 읽는다. 한쪽 꼬리만 위로 휘면 그쪽 꼬리가 두껍다(왜도)는 신호다.
- **샤피로-윌크**의 검정통계량 W는 1에 가까울수록 정규에 가깝다. 콜모고로프-스미르노프 검정도 같은 정규성 검정에 쓴다.
- 히스토그램·Q-Q는 **눈으로** 보고, 샤피로-윌크는 **수치로** 확인한다. 표본이 아주 크면 작은 이탈도 유의하게 나올 수 있어 검정 결과와 플롯을 함께 본다.

::: trap "샤피로-윌크에서 p < 0.05면 정규성을 만족한다"
반대다. 귀무가설이 "정규분포를 따른다"이므로 **p < 0.05는 정규성 기각**이다. p가 유의수준보다 크면 "기각하지 못함"이라 말한다.
:::

## 3단계 — 더빈-왓슨은 '자기상관'을 잰다

더빈-왓슨 통계량은 잔차를 **시간 순서대로 늘어놓고 이웃한 잔차가 닮았는지**를 잰다.

::: formula
$$d = \frac{\sum_{t=2}^{n}(e_t - e_{t-1})^2}{\sum_{t=1}^{n} e_t^2}, \qquad 0 \le d \le 4, \qquad d \approx 2(1 - r_1)$$
:::

여기서 $r_1$ 은 잔차의 1차 자기상관 — 이웃한 잔차 사이의 상관관계다. d가 2에서 멀어질수록 $r_1$ 이 커지거나(−) 작아진다(+).

| d의 값 | 읽는 법 | 잔차의 모습 |
| --- | --- | --- |
| **d ≈ 0** | **양의 자기상관** — 이웃 잔차가 같은 부호로 붙어 다닌다 | 한동안 +, 한동안 − 가며 물결친다 |
| **d ≈ 2** | **자기상관 없음** — 잔차가 서로 독립 | 이웃과 무관하게 흩어진다 |
| **d ≈ 4** | **음의 자기상관** — 부호가 + − + − 번갈아 뛴다 | 톱니처럼 지그재그 |

판정할 때는 표에 주어진 **하한 dL·상한 dU**와 견준다.

| 조건 | 결론 |
| --- | --- |
| `0 < d < dL` | 양의 자기상관이 있다 |
| `dU < d < 4 − dU` | 자기상관이 없다 |
| `4 − dL < d ≤ 4` | 음의 자기상관이 있다 |
| `dL ≤ d ≤ dU`, `4 − dU ≤ d ≤ 4 − dL` | 판단 보류 |

더빈-왓슨이 보는 것은 **독립성**이다. 잔차가 정규분포를 따르는지(정규성)는 이 값으로 알 수 없다. 그래서 보기 ④는 정규성을 확인하는 방법으로 **적절하지 않다**.

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 잔차의 히스토그램이 종 모양에 가까운지 살핀다 | **O** | 정규성을 눈으로 보는 방법이다 |
| ② 정규 Q-Q 플롯에서 점이 대각선에 가까이 붙는지 확인한다 | **O** | 정규성을 눈으로 보는 방법이다 |
| ③ 샤피로-윌크 검정으로 정규성 가설을 검정한다 | **O** | 대표적인 정규성 검정이다 |
| ④ **더빈-왓슨 통계량으로 잔차의 정규성을 판정한다** | **✕ → 정답** | 더빈-왓슨은 **자기상관(독립성)** 통계량이다 |

"**적절하지 않은** 것"을 묻는다. 셋이 모두 정규성 도구이므로, 정규성 도구 목록에 없는 ④가 정답이다. 정답은 **④**.

::: trap "더빈-왓슨 값이 2에 가까우면 정규성을 만족한다"
처음 보면 맞는 말처럼 들린다. 그러나 d ≈ 2는 **자기상관이 없다**는 뜻일 뿐이다. 정규성은 히스토그램·Q-Q·샤피로-윌크로 본다.
:::

::: trap "잔차의 정규성이 깨지면 회귀계수 추정값 자체가 틀린다"
최소제곱 추정량의 불편성은 정규성 가정 없이도 성립한다. 정규성이 크게 무너지면 **표준오차·t 검정·신뢰구간의 신뢰도**가 떨어져 유의성 판단이 흔들린다. (표본이 크면 중심극한정리로 정규성 요구가 완화된다.)
:::

::: trap "Q-Q 플롯 점이 대각선에서 멀수록 정규성이 강하다"
반대다. 대각선에 **가까이 붙을수록** 정규에 가깝고, 휘거나 흩어질수록 꼬리·왜도가 어긋난 것이다.
:::

::: trap "등분산성과 정규성을 섞는다"
잔차 대 예측값 산점도에서 퍼짐이 깔때기처럼 커지면 **등분산성** 위반(이분산성)이지 정규성 위반이 아니다. 도구마다 보는 가정이 다르다.
:::

::: note 한 줄 판별
**"잔차가 종 모양인가 → 히스토그램·Q-Q·샤피로-윌크(정규성) / 이웃 잔차와 닮았는가 → 더빈-왓슨(자기상관·독립성)."**
:::

::: note 함께 보기
- [「손전등을 여러 각도로 비춰 지도를 그린다 — 탐색적 데이터 분석(EDA)과 확증적 분석(CDA)」](/posts/2026-12-23-eda-vs-cda/) — 모형을 세우기 전에 데이터를 살피는 눈
- [「여섯 단계의 바퀴 위에서 — CRISP-DM과 '데이터 준비' 단계의 태스크」](/posts/2026-12-30-crisp-dm-data-preparation/) — 모델링·평가 단계로 이어지는 분석 절차
- [「여섯 칸의 준비도 — 분석 준비도 진단에서 '분석 데이터'가 묻는 것」](/posts/2026-12-25-analysis-readiness-data-area/) — 분석에 들어가기 전 데이터 상태 점검
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 회귀분석의 **잔차 진단**에 대한 설명으로 **옳은** 것은?

::: choices
잔차를 예측값에 대해 그렸을 때 퍼짐이 깔때기처럼 커지면 등분산성 가정을 만족한다.
더빈-왓슨 통계량이 2에 가까우면 잔차의 자기상관이 없다고 본다.
정규 Q-Q 플롯에서 점들이 대각선에 가까울수록 정규성 가정이 깨진 것이다.
샤피로-윌크 검정의 p값이 유의수준보다 작으면 정규성을 만족한다.
:::

::: answer 정답 2번 · 풀이
**더빈-왓슨 통계량이 2에 가까우면 잔차의 자기상관이 없다** — d ≈ 2는 자기상관이 없다(독립)는 신호다. d ≈ 0이면 양의 자기상관, d ≈ 4면 음의 자기상관이다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 깔때기처럼 퍼지면 등분산성 만족 | X | 깔때기 모양은 오히려 **이분산성**(등분산성 위반)의 신호다 |
| ② **d ≈ 2 → 자기상관 없음** | **O → 정답** | 더빈-왓슨이 재는 것은 잔차의 자기상관(독립성)이다 |
| ③ Q-Q 점이 대각선에 가까울수록 정규성이 깨진다 | X | 반대다 — 가까울수록 정규에 가깝다 |
| ④ 샤피로-윌크 p < α → 정규성 만족 | X | **귀무가설(정규분포) 기각**이다. p ≥ α여야 기각하지 못한다 |

| 도구 | 보는 가정 | 판정 방향 |
| --- | --- | --- |
| 히스토그램 · 정규 Q-Q 플롯 | 정규성 | 종 모양 · 대각선에 붙음 |
| 샤피로-윌크 · 콜모고로프-스미르노프 | 정규성 | p ≥ α → 기각 못 함 = 정규성 OK |
| **더빈-왓슨** | **독립성(자기상관)** | **d ≈ 2 → 자기상관 없음**, d ≈ 0 양의 · d ≈ 4 음의 |
| 잔차 대 예측값 산점도 | 선형성 · 등분산성 | 패턴 없음 · 퍼짐 일정 |

::: note 출처
51회 ADsP 복원 기출에서 다룬 회귀분석 잔차 진단 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
