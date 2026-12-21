---
title: "문장으로 온 데이터, 숫자로 온 데이터 — 정성적 데이터와 정량적 데이터"
date: 2026-12-22
category: adsp
tags: [정성적 데이터, 정량적 데이터, 정형, 비정형, 데이터 이해, 데이터 유형]
summary: "같은 데이터라도 어떤 모습으로 오느냐에 따라 두 갈래로 나뉜다. 언어·문자로 오면 정성적 데이터 — 비정형 비중이 높고 주관적 해석이 개입될 수 있다. 수치·도형으로 오면 정량적 데이터 — 정형이 많고 계량·통계 분석이 가능하다. 두 유형을 한 장의 도해로 나란히 놓고, 서로의 정의를 바꿔 놓는 보기와 '항상·반드시' 같은 절대어 함정을 검산한다."
difficulty: 중
answer: 4
practice_answer: 2
---

::: problem 기출 변형 · 1과목 데이터 이해
정성적 데이터와 정량적 데이터에 대한 설명으로 옳은 것은?

::: choices
정성적 데이터는 수치로 계량화되어 통계 분석에 곧바로 쓰인다.
정량적 데이터는 언어·문자로 표현되며 비정형인 경우가 많다.
정량적 데이터는 분석할 때 반드시 텍스트 마이닝만 사용해야 한다.
정성적 데이터는 주관적 해석이 개입될 수 있고, 정량적 데이터는 수치·도형으로 표현된다.
:::
:::

::: diagram 데이터라는 하나의 통 — 말로 오면 정성, 숫자로 오면 정량
현실의 현상을 **기록하는 방식**이 데이터의 두 갈래를 가른다. 왼쪽 **정성적 데이터**는 언어·문자로 저장·전송·제시되며 "배송이 늦어서 불편했어요" 같은 문장이 대표적이다. 비정형 비중이 높고, 뜻을 읽어내는 사람의 해석이 개입될 수 있다. 오른쪽 **정량적 데이터**는 수치·도형으로 표현된다. 1월 12건, 2월 18건처럼 숫자라서 표와 그래프로 바로 그려지고, 계량·통계 분석에 쓰인다. 둘은 대립하는 우열 관계가 아니라 같은 데이터를 표현하는 두 방식이다.

<figure class="fig">
<svg viewBox="0 0 760 480" role="img" aria-labelledby="qd-t">
  <title id="qd-t">정성적 데이터와 정량적 데이터 비교 도해. 왼쪽 정성적 데이터는 언어·문자로 표현된 문장 풍선들과 비정형·주관적 해석 개입 표시가 있고, 오른쪽 정량적 데이터는 수치 막대그래프와 계량·통계 분석 표시가 있다. 아래에 둘 다 데이터라는 공통점과 정답 4번을 적었다.</title>
  <defs>
    <marker id="qd-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#83c167"/>
    </marker>
    <radialGradient id="qd-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#f4d03f" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#f4d03f" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="480" fill="url(#qd-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#f7e39a;font-size:11px">데이터라는 하나의 통 — 언어·문자로 오면 정성, 수치·도형으로 오면 정량</text>
  <rect x="20" y="40" width="330" height="288" rx="12" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="36" y="66" style="fill:#f7e39a;font-size:14px;font-weight:700">정성적 데이터</text>
  <text x="36" y="84" style="fill:#9fb0c8;font-size:9.5px">언어·문자로 저장·전송·제시 — 주로 비정형</text>
  <rect x="36" y="98" width="214" height="34" rx="12" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="48" y="119" style="fill:#f6ead0;font-size:10px">배송이 늦어서 불편했어요</text>
  <rect x="120" y="140" width="196" height="34" rx="12" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="132" y="161" style="fill:#f6ead0;font-size:10px">화면이 자꾸 꺼져요</text>
  <rect x="36" y="182" width="170" height="34" rx="12" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="48" y="203" style="fill:#f6ead0;font-size:10px">가격이 착해요</text>
  <rect x="36" y="234" width="140" height="28" rx="14" fill="#fc6255" fill-opacity="0.08" stroke="#fc6255" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="106" y="252" text-anchor="middle" style="fill:#ff9b91;font-size:9.5px">주관적 해석 개입</text>
  <rect x="184" y="234" width="136" height="28" rx="14" fill="#f4d03f" fill-opacity="0.08" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="252" y="252" text-anchor="middle" style="fill:#f7e39a;font-size:9.5px">비정형 다수</text>
  <text x="36" y="288" style="fill:#c3ccdf;font-size:9.5px">예: SNS 댓글 · 서술형 설문 · 인터뷰 · 상담 기록</text>
  <text x="36" y="306" style="fill:#7c8aa8;font-size:9px">숫자로 바로 계산되지 않아 해석 단계가 필요하다</text>
  <rect x="410" y="40" width="330" height="288" rx="12" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="426" y="66" style="fill:#8fd8ea;font-size:14px;font-weight:700">정량적 데이터</text>
  <text x="426" y="84" style="fill:#9fb0c8;font-size:9.5px">수치·도형으로 저장·전송·제시 — 주로 정형</text>
  <line x1="446" y1="212" x2="712" y2="212" stroke="#7c8aa8" stroke-opacity="0.55" stroke-width="1.1"/>
  <line x1="446" y1="122" x2="446" y2="212" stroke="#7c8aa8" stroke-opacity="0.55" stroke-width="1.1"/>
  <rect x="458" y="176" width="24" height="36" rx="2" fill="#58c4dd" fill-opacity="0.45" stroke="#58c4dd" stroke-opacity="0.7" stroke-width="1"/>
  <text x="470" y="170" text-anchor="middle" style="fill:#8fd8ea;font-size:9.5px">12</text>
  <text x="470" y="228" text-anchor="middle" style="fill:#9fb0c8;font-size:9px">1월</text>
  <rect x="498" y="158" width="24" height="54" rx="2" fill="#58c4dd" fill-opacity="0.45" stroke="#58c4dd" stroke-opacity="0.7" stroke-width="1"/>
  <text x="510" y="152" text-anchor="middle" style="fill:#8fd8ea;font-size:9.5px">18</text>
  <text x="510" y="228" text-anchor="middle" style="fill:#9fb0c8;font-size:9px">2월</text>
  <rect x="538" y="185" width="24" height="27" rx="2" fill="#58c4dd" fill-opacity="0.45" stroke="#58c4dd" stroke-opacity="0.7" stroke-width="1"/>
  <text x="550" y="179" text-anchor="middle" style="fill:#8fd8ea;font-size:9.5px">9</text>
  <text x="550" y="228" text-anchor="middle" style="fill:#9fb0c8;font-size:9px">3월</text>
  <rect x="578" y="140" width="24" height="72" rx="2" fill="#58c4dd" fill-opacity="0.45" stroke="#58c4dd" stroke-opacity="0.7" stroke-width="1"/>
  <text x="590" y="134" text-anchor="middle" style="fill:#8fd8ea;font-size:9.5px">24</text>
  <text x="590" y="228" text-anchor="middle" style="fill:#9fb0c8;font-size:9px">4월</text>
  <rect x="618" y="167" width="24" height="45" rx="2" fill="#58c4dd" fill-opacity="0.45" stroke="#58c4dd" stroke-opacity="0.7" stroke-width="1"/>
  <text x="630" y="161" text-anchor="middle" style="fill:#8fd8ea;font-size:9.5px">15</text>
  <text x="630" y="228" text-anchor="middle" style="fill:#9fb0c8;font-size:9px">5월</text>
  <rect x="658" y="155" width="24" height="57" rx="2" fill="#58c4dd" fill-opacity="0.45" stroke="#58c4dd" stroke-opacity="0.7" stroke-width="1"/>
  <text x="670" y="149" text-anchor="middle" style="fill:#8fd8ea;font-size:9.5px">19</text>
  <text x="670" y="228" text-anchor="middle" style="fill:#9fb0c8;font-size:9px">6월</text>
  <rect x="426" y="240" width="110" height="28" rx="14" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="481" y="258" text-anchor="middle" style="fill:#8fd8ea;font-size:9.5px">수치 · 도형</text>
  <rect x="548" y="240" width="150" height="28" rx="14" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="623" y="258" text-anchor="middle" style="fill:#b9dcab;font-size:9.5px">계량 · 통계 분석 가능</text>
  <text x="426" y="288" style="fill:#c3ccdf;font-size:9.5px">예: 매출액 · 온도 · 판매량 · 주가 · 체중</text>
  <text x="426" y="306" style="fill:#7c8aa8;font-size:9px">표와 그래프로 바로 그려지고 계산된다</text>
  <line x1="185" y1="328" x2="185" y2="346" stroke="#83c167" stroke-width="1.5" marker-end="url(#qd-ar)"/>
  <line x1="575" y1="328" x2="575" y2="346" stroke="#83c167" stroke-width="1.5" marker-end="url(#qd-ar)"/>
  <rect x="20" y="350" width="720" height="52" rx="10" fill="#83c167" fill-opacity="0.06" stroke="#83c167" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="36" y="372" style="fill:#b9dcab;font-size:10px;font-weight:700">둘 다 '데이터'다 — 객관적 사실이라는 존재적 특성, 추론·예측의 근거라는 당위적 특성을 함께 가진다</text>
  <text x="36" y="390" style="fill:#c3ccdf;font-size:9.5px">정성적이냐 정량적이냐는 '어떻게 표현되었는가'의 구분 — 가치나 중요도의 순서가 아니다</text>
  <rect x="20" y="412" width="720" height="40" rx="8" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="437" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">정답 ④ — 정성적 데이터는 주관적 해석이 개입될 수 있고, 정량적 데이터는 수치·도형으로 표현된다</text>
  <text x="380" y="470" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ①✕ ②✕ ③✕ ④O — ①·②는 서로의 정의를 바꿔 놓았고, ③은 '반드시만'이라는 절대어가 틀렸다</text>
</svg>
<figcaption>그림 1 — 왼쪽은 <b>언어·문자</b>로 온 정성적 데이터, 오른쪽은 <b>수치·도형</b>으로 온 정량적 데이터다. 둘 다 같은 통 아래에 있는 데이터이며, 문제의 옳은 설명은 보기 ④다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#f4d03f"></i><b>정성적 데이터</b> 언어·문자 표현 — 비정형 비중이 높고 주관적 해석이 개입될 수 있다.</li>
<li><i style="--c:#58c4dd"></i><b>정량적 데이터</b> 수치·도형 표현 — 정형 비중이 높고 계량·통계 분석에 쓰인다.</li>
<li><i style="--c:#83c167"></i><b>공통점</b> 둘 다 현실의 객관적 사실을 담고, 추론·예측의 근거가 된다.</li>
</ul>

그림 1의 왼쪽 풍선에는 문장이, 오른쪽에는 막대그래프가 있다. 같은 "고객 반응"이라도 "배송이 늦어서 불편했어요"로 받으면 정성적 데이터, 1~6월 건수 12·18·9·24·15·19로 받으면 정량적 데이터다. 보기 ④가 두 정의를 정확히 짝지었다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 데이터의 두 특성, 그리고 두 갈래

데이터는 현실 세계에서 관찰이나 측정을 통해 수집한 **객관적 사실**이다(존재적 특성). 그리고 그 자체로 끝나지 않고 추론·예측·의사결정의 **근거**가 된다(당위적 특성). 이 데이터를 표현 형태에 따라 나누면 두 갈래가 나온다.

| 구분 | 정성적 데이터 (Qualitative) | 정량적 데이터 (Quantitative) |
| --- | --- | --- |
| 표현 방식 | **언어·문자** | **수치·기호·도형** |
| 데이터 형태 | 주로 **비정형** | 주로 **정형** |
| 해석 | 주관적 해석이 개입될 수 있다 | 객관적·계량적으로 다룬다 |
| 분석 | 텍스트 마이닝, 질적 분석 | 통계 분석, 시각화 |
| 예 | SNS 댓글, 서술형 설문, 인터뷰, 상담 일지 | 매출액, 온도, 판매량, 주가, 키·체중 |

표의 두 줄만 기억하면 절반은 맞힌다 — **정성적 = 언어·문자 / 정량적 = 수치·도형**.

## 2단계 — 같은 현상을 어느 쪽으로 받느냐

편의점 고객 만족도를 조사한다고 하자.

- **정성적 데이터**: "직원이 친절했어요", "계산대가 한 줄이라 오래 기다렸어요" — 서술형 응답, 인터뷰 녹취, SNS 후기.
- **정량적 데이터**: 재방문 의향 5점 만점에 4.2점, 일별 판매량 120개, 냉장고 온도 3.4℃ — 숫자와 표, 그래프.

표현이 다를 뿐 둘 다 데이터다. 그리고 서로를 보완한다. "기다렸어요"라는 문장(정성)이 왜 매출이 줄었는지(정량)를 설명해 주는 식이다.

::: formula
$$\text{정성적 데이터} \;\longrightarrow\; \text{언어·문자} \;\longrightarrow\; \text{비정형} \;\longrightarrow\; \text{해석이 개입}$$
$$\text{정량적 데이터} \;\longrightarrow\; \text{수치·도형} \;\longrightarrow\; \text{정형} \;\longrightarrow\; \text{계량·통계 분석}$$
화살표의 첫 칸이 기준이다. **어떤 형태로 저장·전송·제시되었는가**가 정성·정량을 가른다.
:::

::: note '주관적 해석이 개입될 수 있다'는 틀린 말이 아니다
정성적 데이터는 문장의 뉘앙스와 맥락을 읽어야 하므로 읽는 사람에 따라 해석이 달라질 수 있다. 그래서 "개입될 수 있다"는 표현은 옳다. 다만 "정성적 데이터는 항상 주관적이다"처럼 **항상**을 붙이면 지나친 단정이 된다. 시험 보기에서 '~할 수 있다'와 '항상·반드시'를 구분해 읽는 습관이 필요하다.
:::

## 3단계 — 함정이 숨는 세 곳

::: trap 두 정의를 서로 바꿔 놓는다
보기 ①·②는 전형적인 맞바꾸기다. "정성적 데이터가 수치로 표현되어 통계 분석에 쓰인다"면 그것은 정량적 데이터의 설명이다. "정량적 데이터가 언어·문자·비정형"이라면 그것은 정성적 데이터의 설명이다. 단어의 순서를 바꿔 놓은 보기가 보이면 **표현 방식(언어·문자 ↔ 수치·도형)** 부터 확인한다.
:::

::: trap '항상·반드시·오직'이 붙으면 의심한다
보기 ③ "정량적 데이터는 분석할 때 **반드시** 텍스트 마이닝**만** 사용해야 한다"에는 절대어가 둘(반드시, 만)이나 붙었다. 정량적 데이터의 기본 분석은 통계·시각화이고, 텍스트 마이닝은 비정형 텍스트(정성적 데이터)를 다루는 대표 기법이다. 절대어가 붙은 설명은 함정일 확률이 높다.
:::

::: trap 정성·정량을 정형·비정형과 같은 축으로 본다
**정성/정량**은 '어떤 표현으로 오는가'(언어·문자 ↔ 수치·도형), **정형/반정형/비정형**은 '데이터가 얼마나 틀에 맞게 정리되어 있는가'라는 다른 기준이다. 둘은 자주 겹치지만 같은 말이 아니다. 교재에서도 "정성적 데이터는 **주로** 비정형", "정량적 데이터는 **주로** 정형"이라고 말한다 — '항상'이 아니다.
:::

::: note 데이터 유형을 묻는 변형 문제
- "다음 중 정성적 데이터에 해당하는 것은?" → SNS 댓글, 서술형 설문 응답, 인터뷰 내용, 상담 기록.
- "다음 중 정량적 데이터에 해당하는 것은?" → 매출액, 온도, 판매 수량, 주가, 키·몸무게.
- "정량적 데이터를 분석하는 대표 기법은?" → 통계 분석, 시각화(막대·꺾은선 그래프). 텍스트 마이닝은 정성적 데이터 쪽이다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 정성적 데이터가 수치로 계량화되어 통계 분석에 쓰인다 | **X** | 수치·도형·통계 분석은 **정량적** 데이터의 설명 |
| ② 정량적 데이터가 언어·문자로 표현되며 비정형이다 | **X** | 언어·문자·비정형은 **정성적** 데이터의 설명 |
| ③ 정량적 데이터는 반드시 텍스트 마이닝만 사용한다 | **X** | 통계·시각화가 기본이고, '반드시만'은 지나친 단정 |
| ④ **정성적은 주관적 해석이 개입될 수 있고, 정량적은 수치·도형으로 표현** | **O** → **정답** | 두 유형의 정의를 정확히 짝지었다 |

정답은 ④다.

::: note 한 줄 판별
**"정성 = 말(언어·문자) → 비정형 → 해석 / 정량 = 수(수치·도형) → 정형 → 계산."**
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 나머지 셋과 성격이 다른, 즉 **정성적 데이터**에 해당하는 것은?

::: choices
센서가 1분마다 기록한 실내 온도 23.4℃
고객이 직접 쓴 "배송이 늦어 불편했다"는 서술형 후기
지난달 31일의 일별 매출액 표
상품별 판매 수량을 그린 막대그래프
:::

::: answer 정답 2번 · 풀이
**고객이 직접 쓴 "배송이 늦어 불편했다"는 서술형 후기.**

문장으로 쓰인 후기는 **언어·문자**로 표현된 비정형 데이터이므로 정성적 데이터다. 나머지 셋은 모두 숫자·표·그래프로 표현된 정량적 데이터다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 센서 온도 23.4℃ | X | 수치(정량적) — 센서가 잰 객관적 수치 |
| ② **"배송이 늦어 불편했다" 서술형 후기** | **O** | 언어·문자, 비정형, 해석이 개입하는 정성적 데이터 |
| ③ 일별 매출액 표 | X | 수치의 표(정량적) — 정형 데이터 |
| ④ 판매 수량 막대그래프 | X | 수치를 도형으로 그린 것(정량적) |

| 단서 | 판정 |
| --- | --- |
| 문장·단어·서술 | 정성적 |
| 숫자·표·그래프·온도·금액 | 정량적 |

"표"나 "그래프"라는 말이 보이면 정량적 데이터다. 반대로 따옴표 안의 문장, 인터뷰, 후기, 댓글은 정성적 데이터로 기억한다.

::: note 함께 보기
- [「평균은 아직 지식이 아니다 — DIKW 네 칸을 가르는 질문」](/posts/2026-12-15-dikw-pyramid/) — 데이터가 정보·지식으로 올라가는 과정
- [「TB 다음이 PB, 그다음은? — 데이터 크기 단위를 3자리 눈금으로」](/posts/2026-12-16-data-size-units/) — 데이터의 양을 재는 단위
:::

::: note 출처
48회 ADsP 복원 기출에서 다룬 정성적·정량적 데이터 구분(1과목 데이터 이해) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
