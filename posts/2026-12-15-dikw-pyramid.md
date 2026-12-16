---
title: "평균은 아직 지식이 아니다 — DIKW 네 칸을 가르는 질문"
date: 2026-12-15
category: adsp
tags: [DIKW, 데이터, 지식, 지혜]
summary: "같은 센서 로그가 어떤 문장에서는 데이터가 되고 어떤 문장에서는 지식이 된다. 층을 올리는 것은 계산의 양이 아니라 '무엇이 붙는가'다. 네 칸의 피라미드와 실제 센서 기록으로 그 경계를 정리한다."
difficulty: 하
answer: 3
practice_answer: 2
---

::: problem 기출 변형 · 1과목 데이터 이해
어느 물류센터가 압축기 고장을 줄이려고 센서 기록을 정리했다. 아래 네 줄은 같은 프로젝트에서 나온 기록이다.

| 구분 | 기록 |
| --- | --- |
| A | 압축기 온도 센서가 1분마다 남긴 값 — `23.4`, `23.9`, `24.1`, `24.6` … |
| B | 이번 주 평균 온도는 24.6℃, 지난주보다 0.8℃ 높다 |
| C | 평균이 25℃를 넘은 주에는 사흘 안에 고장이 네 배로 늘어난다 |
| D | 고장은 온도가 아니라 하루 3℃가 넘는 급격한 변화에서 시작된다는 원리를 세우고, 정비 주기를 온도가 아닌 변화율 기준으로 다시 짠다 |

**네 기록을 DIKW 피라미드의 아래층에서 위층으로 올라가는 순서로 늘어놓은 것은?**

::: choices
A → B → D → C
B → A → C → D
A → B → C → D
A → C → D → B
:::
:::

::: diagram 같은 숫자, 네 개의 층
피라미드가 아래가 넓은 이유는 **아래층이 위층의 재료**이기 때문이다. 데이터를 가공해야 정보가 되고, 정보의 패턴을 읽어야 지식이 되고, 지식을 꿰뚫어야 지혜가 된다. 재료 없이 위층은 만들어지지 않는다.

<figure class="fig">
<svg viewBox="0 0 760 430" role="img" aria-labelledby="dikw-t">
  <title id="dikw-t">DIKW 피라미드. 아래부터 데이터, 정보, 지식, 지혜 순으로 쌓이고 위로 갈수록 폭이 좁아진다.</title>
  <defs>
    <marker id="dikw-up" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#9a7bff"/>
    </marker>
    <marker id="dikw-down" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#58c4dd"/>
    </marker>
  </defs>

  <line x1="64" y1="372" x2="64" y2="68" stroke="#9a7bff" stroke-width="1.5" stroke-opacity="0.8" marker-end="url(#dikw-up)"/>
  <text transform="rotate(-90 40 220)" x="40" y="220" text-anchor="middle" style="fill:#b9a4ff;font-size:12.5px">맥락 · 판단 · 가치</text>

  <line x1="696" y1="60" x2="696" y2="366" stroke="#58c4dd" stroke-width="1.5" stroke-opacity="0.8" marker-end="url(#dikw-down)"/>
  <text transform="rotate(90 722 216)" x="722" y="216" text-anchor="middle" style="fill:#8fd8ea;font-size:12.5px">다루는 양</text>

  <g class="region">
    <polygon points="179,295 581,295 640,380 120,380" fill="#58c4dd" fill-opacity="0.13" stroke="#58c4dd" stroke-width="1.4"/>
    <polygon points="237,210 523,210 581,295 179,295" fill="#83c167" fill-opacity="0.13" stroke="#83c167" stroke-width="1.4"/>
    <polygon points="296,125 464,125 523,210 237,210" fill="#f4d03f" fill-opacity="0.13" stroke="#f4d03f" stroke-width="1.4"/>
    <polygon points="354,40 406,40 464,125 296,125" fill="#9a7bff" fill-opacity="0.16" stroke="#9a7bff" stroke-width="1.4"/>
  </g>

  <text x="380" y="338" text-anchor="middle" style="fill:#8fd8ea;font-size:21px;font-weight:700">데이터</text>
  <text x="380" y="360" text-anchor="middle" style="fill:#7fa6b5;font-size:11.5px">1분 값 · 1년이면 525,600개</text>

  <text x="380" y="253" text-anchor="middle" style="fill:#a9d69a;font-size:21px;font-weight:700">정보</text>
  <text x="380" y="275" text-anchor="middle" style="fill:#84a67f;font-size:11.5px">일 평균 · 365개</text>

  <text x="380" y="168" text-anchor="middle" style="fill:#f4d03f;font-size:21px;font-weight:700">지식</text>
  <text x="380" y="190" text-anchor="middle" style="fill:#b09b46;font-size:11.5px">규칙 · 1개</text>

  <text x="380" y="84" text-anchor="middle" style="fill:#b9a4ff;font-size:19px;font-weight:700">지혜</text>
  <text x="380" y="104" text-anchor="middle" style="fill:#9184c9;font-size:11px">원리 · 1개</text>
</svg>
<figcaption>그림 1 — 위로 갈수록 폭이 좁아진다. 좁아지는 것은 <b>양</b>, 넓어지는 것은 <b>맥락과 판단</b>이다.</figcaption>
</figure>

그런데 이 그림은 층이 있다는 것만 말해 준다. 시험을 가르는 것은 **경계**다. 특히 지식과 지혜 사이의 한 칸이 그렇다.

<figure class="fig">
<svg viewBox="0 0 760 300" role="img" aria-labelledby="kj-t">
  <title id="kj-t">왼쪽은 관측한 범위 안에서 다음 값을 맞히는 지식, 오른쪽은 그 범위를 넘어 원리로 확장하는 지혜.</title>
  <defs>
    <marker id="kj-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#f4d03f"/>
    </marker>
    <marker id="kj-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#fc6255"/>
    </marker>
  </defs>

  <rect x="50" y="64" width="300" height="186" rx="12" fill="#f4d03f" fill-opacity="0.04" stroke="#6f7d96" stroke-width="1.3" stroke-dasharray="6 6"/>
  <text x="68" y="94" style="fill:#f4d03f;font-size:19px;font-weight:700">지식</text>
  <g class="rows" style="fill:#58c4dd">
    <circle cx="92" cy="196" r="5"/>
    <circle cx="122" cy="176" r="5"/>
    <circle cx="156" cy="192" r="5"/>
    <circle cx="196" cy="170" r="5"/>
    <circle cx="232" cy="186" r="5"/>
  </g>
  <path d="M110,168 L324,112" fill="none" stroke="#f4d03f" stroke-width="1.8" stroke-dasharray="5 6" marker-end="url(#kj-a)"/>

  <rect x="410" y="64" width="300" height="186" rx="12" fill="#fc6255" fill-opacity="0.04" stroke="#6f7d96" stroke-width="1.3" stroke-dasharray="6 6"/>
  <text x="428" y="94" style="fill:#fc6255;font-size:19px;font-weight:700">지혜</text>
  <g class="rows" style="fill:#58c4dd">
    <circle cx="452" cy="196" r="5"/>
    <circle cx="482" cy="176" r="5"/>
    <circle cx="516" cy="192" r="5"/>
    <circle cx="556" cy="170" r="5"/>
    <circle cx="592" cy="186" r="5"/>
  </g>
  <path d="M474,198 L738,42" fill="none" stroke="#fc6255" stroke-width="1.8" marker-end="url(#kj-b)"/>
  <text x="380" y="278" text-anchor="middle" style="fill:#8b9ab3;font-size:11px">점 = 관측한 값 · 점선 상자 = 관측한 범위</text>
</svg>
<figcaption>그림 2 — 점선 상자가 관측한 범위다. <b>지식</b>은 그 안에서 다음 값을 맞히는 화살표, <b>지혜</b>는 상자 밖으로 뻗는 화살표다.</figcaption>
</figure>
:::

::: explain 세 단계로 따라가기
## 1단계 — 층을 올리는 것은 '붙는 것'이다

데이터는 가공 전의 사실이다. A는 센서가 남긴 값 그 자체라서, 그 숫자만 보고는 이 압축기가 괜찮은지 알 수 없다.

정보가 되려면 **가공과 맥락**이 붙어야 한다. B는 1분 값들을 하루 단위로 모아 평균을 내고, 지난주와 비교해 증감까지 붙였다. 여기서 비로소 "이번 주가 더 덥다"는 의미가 생긴다. 집계·비교·결합이 정보를 만드는 대표적인 손질이다.

지식이 되려면 정보 사이의 **패턴을 이해해 다음을 예측**해야 한다. C는 "25℃ 초과"라는 조건과 "사흘 안에 고장 네 배"라는 결과를 이어 붙여, 아직 일어나지 않은 일을 맞히는 규칙을 세웠다. 예측이 붙었으니 지식이다.

지혜가 되려면 관측한 범위를 넘어 **근본 원리**까지 내려가야 한다. D는 온도라는 지표 자체를 의심했다. "온도가 아니라 변화율이 원인"이라는 원리를 세우면, 관측한 적 없는 다른 라인이나 다른 계절에도 같은 기준을 적용할 수 있다. 원리로 범위를 넓혔으니 지혜다.

| 층 | 여기서 붙는 것 | 이 문제의 기록 | 시험에 자주 나오는 표현 |
| --- | --- | --- | --- |
| 데이터 | (없음) 사실 그 자체 | A | 객관적 사실, 가공 전의 순수한 수치·기호 |
| 정보 | 가공 · 맥락 | B | 의미 부여, 패턴 인식, 비교·집계 |
| 지식 | 패턴 이해 → 예측 | C | 정보를 구조화, 경험과 결합, 예측한 결과물 |
| 지혜 | 근본 원리 → 확장 | D | 창의적 아이디어, 미래 예측, 원리에 대한 깊은 이해 |

정답은 **3번, A → B → C → D** 다.

## 2단계 — 위로 갈수록 양은 줄고 밀도는 올라간다

센서가 1분마다 값을 남기면 하루에 1,440개, 1년이면 525,600개다. 이것이 일 평균 365개로 줄고, 규칙 하나로 줄고, 마지막에는 원리 하나가 된다.

| 층 | 이 문제에서의 단위 | 1년치 개수 |
| --- | --- | --- |
| 데이터 | 1분 값 | 525,600 |
| 정보 | 일 평균 | 365 |
| 지식 | 규칙 | 1 |
| 지혜 | 원리 | 1 |

::: formula
$$\frac{N_{\text{Data}}}{N_{\text{Wisdom}}} = \frac{365 \times 24 \times 60}{1} = 525{,}600$$
:::

숫자 52만 개가 원리 하나에 담긴다. 대신 위로 갈수록 **사람의 몫**이 커진다. 평균을 내고 그래프를 그리는 일은 기계가 대신하지만, "온도가 아니라 변화율이 원인일지 모른다"고 의심하는 일은 아직 사람이 한다.

::: note 마지막 한 칸은 압축이 아니다
지식에서 지혜로 갈 때 개수가 1에서 0.1로 줄어드는 것이 아니다. **종류가 바뀐다.** 서로 다른 규칙을 열 개 모아도 지혜가 되지 않는다. 원리를 세워야 지혜가 된다. 그래서 "데이터를 많이 모으면 지혜가 나온다"는 문장은 틀렸다. 양은 재료일 뿐이고, 재료의 양과 요리의 완성도는 다른 문제다.
:::

## 3단계 — 시험이 흔드는 세 군데

::: trap 정보와 지식의 경계 — 계산이 복잡해도 정보
평균, 합계, 증감률, 순위, 교차표는 아무리 계산이 복잡해도 **정보**다. 손질의 결과일 뿐, 다음을 예측하지 않기 때문이다. "그래서 어떻게 된다" 또는 "그래서 무엇을 한다"가 붙는 순간 지식이 된다.
:::

::: trap 지식과 지혜의 경계 — 상자 안이면 지식, 밖이면 지혜
교과서의 고전 예시를 그대로 기억하면 편하다. "A마트 연필이 B마트보다 싸다"는 정보, "A마트에서 사야겠다"는 지식, "A마트의 다른 상품도 쌀 것이다"는 지혜다. 마지막 문장이 지혜인 이유는 **관측하지 않은 품목까지 넘어갔기** 때문이다. 구매 결정처럼 보여도 관측한 범위 안의 판단이면 지식이다. 그림 2의 점선 상자가 그 경계다.
:::

::: trap 순서 뒤집기와 '위층은 자동화가 쉽다'
보기 네 개 중 셋은 순서만 흔들어 만든다. 데이터를 빼고 정보부터 시작하거나, 지혜를 지식 아래에 두거나, 정보를 건너뛰고 데이터 다음에 지식을 붙인다. 이 문제에서 2번은 데이터 없이 정보로 시작했고, 1번은 지혜(D)를 지식(C) 아래에 두었고, 4번은 정보(B)를 맨 위로 올렸다. 또 하나 자주 나오는 오답이 "위층으로 갈수록 자동화하기 쉽다"인데, 실제로는 반대다. 집계는 기계가 잘하고 원리 세우기는 사람이 한다.
:::

::: note DIKW와 SECI는 다른 축이다
1과목에는 지식 이야기가 두 번 나온다. DIKW는 **무엇이 무엇이 되는가**(층위), SECI는 **암묵지와 형식지가 어떻게 오가는가**(변환 경로: 공통화 · 표출화 · 연결화 · 내면화)다. "DIKW의 지식 단계가 암묵지를 형식지로 바꾸는 단계다" 같은 문장은 두 모형을 섞은 오답이다.
:::
:::

::: practice 같은 함정, 다른 옷
아래 네 문장 중 **지식**에 해당하는 것만 고른 것은?

| 구분 | 문장 |
| --- | --- |
| ㄱ | 1호 매장 POS에 어제 찍힌 결제 기록 — 시각, 상품, 금액 |
| ㄴ | 이번 주 따뜻한 음료 매출이 지난주보다 12% 늘었다 |
| ㄷ | 기온이 5℃ 떨어지면 따뜻한 음료 판매가 12% 늘어난다 |
| ㄹ | 잘 팔리는 이유는 기온이 아니라 출근 시간대 유동인구라는 원리를 찾아, 여름 메뉴 개편에도 같은 원리를 적용한다 |

::: choices
ㄱ, ㄴ
ㄷ
ㄴ, ㄷ
ㄷ, ㄹ
:::

::: answer 정답 2번 · 풀이
**ㄷ 하나뿐이다.**

| 문장 | 층 | 가른 근거 |
| --- | --- | --- |
| ㄱ | 데이터 | 집계도 비교도 없는 기록 그 자체 |
| ㄴ | 정보 | 가공과 비교로 의미를 붙였지만, 다음을 예측하지는 않는다 |
| ㄷ | 지식 | 조건과 결과를 이어 "기온이 떨어지면 판매가 는다"는 예측 규칙을 세웠다 |
| ㄹ | 지혜 | 관측한 음료를 넘어 원리를 뽑아 여름 메뉴라는 새 범위에 적용했다 |

가장 많이 흔들리는 것은 ㄴ과 ㄷ이다. 둘 다 숫자가 있고 "12%"가 겹치지만, ㄴ은 **지난 일의 요약**, ㄷ은 **앞으로의 예측**이다. 12%라는 숫자가 붙었다고 지식이 되지 않는다.

ㄹ을 지식으로 고르는 실수도 잦다. ㄹ은 "무엇을 할지"가 아니라 "왜 그런지"를 찾아 다른 영역으로 옮겼으므로 지혜 쪽이다. 이 문제처럼 **지식과 지혜를 한 보기에 나란히** 놓고 하나만 고르게 하는 형태가 경계를 가장 잘 시험한다.
:::

::: note 출처
51회 복원 기출에서 다룬 DIKW 피라미드 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·수치는 새로 만들었습니다. 교과서별로 지식과 지혜의 예시가 조금씩 다르므로, 응시하는 교재의 예시 표기를 함께 확인하세요.
:::
:::
