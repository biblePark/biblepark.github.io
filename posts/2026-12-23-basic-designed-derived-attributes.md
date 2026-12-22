---
title: "현장에서 오는 속성, 설계자가 붙이는 속성, 계산해 나오는 속성 — 기본·설계·파생 속성"
date: 2026-12-23
category: sqld
tags: [속성, 기본 속성, 설계 속성, 파생 속성, 데이터 모델링, 속성의 분류]
summary: "속성은 어디서 왔는가에 따라 기본·설계·파생 셋으로 나뉜다. 업무 현장 문서에서 그대로 뽑히면 기본 속성, 모델링 과정에서 규칙을 반영해 새로 부여한 코드·일련번호면 설계 속성, 다른 속성 값을 계산해 나오면 파생 속성이다. 세 갈래가 태어나는 곳을 한 장의 도해로 놓고, '새로 만들어 내는 속성'이라는 말에 숨은 설계 속성과 파생 속성의 함정을 검산한다."
difficulty: 중
answer: 1
practice_answer: 3
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
(ㄱ)은 업무 현장에서 직접 확인·추출할 수 있는 속성이고, (ㄴ)은 데이터 모델링 과정에서 업무 규칙을 반영하기 위해 새로 부여하는 속성(예: 일련번호, 코드)이다. (ㄱ)과 (ㄴ)을 바르게 짝지은 것은?

::: choices
(ㄱ) 기본 속성 — (ㄴ) 설계 속성
(ㄱ) 설계 속성 — (ㄴ) 기본 속성
(ㄱ) 파생 속성 — (ㄴ) 설계 속성
(ㄱ) 기본 속성 — (ㄴ) 파생 속성
:::
:::

::: diagram 속성이 태어나는 세 곳 — 현장·설계·계산
속성은 **어디서 왔는가**에 따라 세 갈래로 나뉜다. 왼쪽 **기본 속성**은 주문서·영수증 같은 업무 현장 문서에 이미 적혀 있는 값이다. 고객명, 주문일자, 배송지가 그대로 속성이 된다. 가운데 **설계 속성**은 현장에 없던 값을 모델링 과정에서 새로 붙인 것이다. 상품명만 있는 현실에 시스템이 구분하기 쉬운 상품코드와 일련번호를 설계자가 부여한다. 오른쪽 **파생 속성**은 단가와 수량을 곱해 주문금액을 만드는 것처럼 다른 속성에서 계산해 나온 값이다. 문제의 (ㄱ)은 왼쪽, (ㄴ)은 가운데 카드에 해당한다.

<figure class="fig">
<svg viewBox="0 0 760 480" role="img" aria-labelledby="att-t">
  <title id="att-t">속성의 세 갈래 도해. 왼쪽 기본 속성은 업무 현장 문서에서 바로 뽑혀 나오고, 가운데 설계 속성은 모델링 과정에서 새로 부여한 코드·일련번호이며, 오른쪽 파생 속성은 단가와 수량 같은 다른 속성에서 계산된다. 정답은 보기 1번으로 (ㄱ) 기본 속성, (ㄴ) 설계 속성이다.</title>
  <defs>
    <marker id="att-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <radialGradient id="att-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="480" fill="url(#att-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">속성이 태어나는 세 곳 — 현장에서 오면 기본, 설계자가 붙이면 설계, 계산해 나오면 파생</text>

  <rect x="20" y="44" width="230" height="268" rx="12" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="34" y="68" style="fill:#8fd8ea;font-size:14px;font-weight:700">기본 속성</text>
  <text x="34" y="86" style="fill:#9fb0c8;font-size:9.5px">(ㄱ) 업무 현장에서 바로 확인</text>
  <rect x="34" y="100" width="86" height="66" rx="6" fill="#c3ccdf" fill-opacity="0.05" stroke="#7c8aa8" stroke-opacity="0.6" stroke-width="1"/>
  <text x="77" y="116" text-anchor="middle" style="fill:#c3ccdf;font-size:9px;font-weight:700">주문서</text>
  <line x1="44" y1="126" x2="110" y2="126" stroke="#7c8aa8" stroke-opacity="0.45" stroke-width="1"/>
  <line x1="44" y1="138" x2="102" y2="138" stroke="#7c8aa8" stroke-opacity="0.45" stroke-width="1"/>
  <line x1="44" y1="150" x2="106" y2="150" stroke="#7c8aa8" stroke-opacity="0.45" stroke-width="1"/>
  <line x1="122" y1="133" x2="148" y2="133" stroke="#7c8aa8" stroke-width="1.4" marker-end="url(#att-ar)"/>
  <rect x="154" y="103" width="82" height="22" rx="5" fill="#58c4dd" fill-opacity="0.12" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1"/>
  <text x="195" y="118" text-anchor="middle" style="fill:#d3e9f2;font-size:9.5px">고객명</text>
  <rect x="154" y="131" width="82" height="22" rx="5" fill="#58c4dd" fill-opacity="0.12" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1"/>
  <text x="195" y="146" text-anchor="middle" style="fill:#d3e9f2;font-size:9.5px">주문일자</text>
  <rect x="154" y="159" width="82" height="22" rx="5" fill="#58c4dd" fill-opacity="0.12" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1"/>
  <text x="195" y="174" text-anchor="middle" style="fill:#d3e9f2;font-size:9.5px">배송지</text>
  <text x="34" y="200" style="fill:#c3ccdf;font-size:9.5px">업무 분석으로 이미 존재가 확인되는 값</text>
  <text x="34" y="217" style="fill:#7c8aa8;font-size:9px">보고서·영수증·설문에 그대로 적혀 있다</text>
  <rect x="34" y="232" width="202" height="62" rx="8" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.35" stroke-width="1"/>
  <text x="46" y="252" style="fill:#8fd8ea;font-size:9.5px;font-weight:700">예</text>
  <text x="46" y="268" style="fill:#c3ccdf;font-size:9.5px">고객명 · 주문일자 · 배송지</text>
  <text x="46" y="283" style="fill:#c3ccdf;font-size:9.5px">상품명 · 전화번호 · 가격</text>

  <rect x="265" y="44" width="230" height="268" rx="12" fill="#f4d03f" fill-opacity="0.06" stroke="#f4d03f" stroke-opacity="0.8" stroke-width="1.6"/>
  <text x="279" y="68" style="fill:#f7e39a;font-size:14px;font-weight:700">설계 속성</text>
  <text x="481" y="67" text-anchor="end" style="fill:#f7e39a;font-size:11px;font-weight:700">(ㄴ)</text>
  <text x="279" y="86" style="fill:#9fb0c8;font-size:9.5px">모델링 과정에서 새로 부여</text>
  <rect x="279" y="100" width="202" height="26" rx="6" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1"/>
  <text x="291" y="117" style="fill:#f6ead0;font-size:9.5px">상품코드</text>
  <text x="469" y="117" text-anchor="end" style="fill:#f7e39a;font-size:10px;font-family:ui-monospace,monospace">A-001</text>
  <rect x="279" y="132" width="202" height="26" rx="6" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1"/>
  <text x="291" y="149" style="fill:#f6ead0;font-size:9.5px">주문번호</text>
  <text x="469" y="149" text-anchor="end" style="fill:#f7e39a;font-size:10px;font-family:ui-monospace,monospace">ORD-0001</text>
  <rect x="279" y="164" width="202" height="26" rx="6" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1"/>
  <text x="291" y="181" style="fill:#f6ead0;font-size:9.5px">일련번호</text>
  <text x="469" y="181" text-anchor="end" style="fill:#f7e39a;font-size:10px;font-family:ui-monospace,monospace">0001</text>
  <text x="279" y="210" style="fill:#c3ccdf;font-size:9.5px">현장에 그대로 있는 값이 아니라</text>
  <text x="279" y="227" style="fill:#c3ccdf;font-size:9.5px">업무 규칙과 식별을 위해 설계자가</text>
  <text x="279" y="244" style="fill:#c3ccdf;font-size:9.5px">코드표·채번 규칙으로 만들어 낸다</text>
  <rect x="279" y="256" width="202" height="40" rx="8" fill="#f4d03f" fill-opacity="0.07" stroke="#f4d03f" stroke-opacity="0.4" stroke-width="1"/>
  <text x="291" y="273" style="fill:#f7e39a;font-size:9.5px;font-weight:700">예</text>
  <text x="291" y="288" style="fill:#c3ccdf;font-size:9.5px">상품코드 · 일련번호 · 예약번호</text>

  <rect x="510" y="44" width="230" height="268" rx="12" fill="#c58af9" fill-opacity="0.05" stroke="#c58af9" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="524" y="68" style="fill:#dcc4f7;font-size:14px;font-weight:700">파생 속성</text>
  <text x="524" y="86" style="fill:#9fb0c8;font-size:9.5px">다른 속성에서 계산·유도</text>
  <rect x="524" y="100" width="202" height="50" rx="8" fill="#c58af9" fill-opacity="0.09" stroke="#c58af9" stroke-opacity="0.5" stroke-width="1"/>
  <text x="536" y="120" style="fill:#dcc4f7;font-size:10px;font-weight:700">주문금액 = 단가 × 수량</text>
  <text x="536" y="139" style="fill:#dcc4f7;font-size:10px;font-weight:700">잔액 = 입금 − 출금</text>
  <rect x="524" y="160" width="64" height="24" rx="12" fill="#c58af9" fill-opacity="0.1" stroke="#c58af9" stroke-opacity="0.45" stroke-width="1"/>
  <text x="556" y="176" text-anchor="middle" style="fill:#dcc4f7;font-size:9px">합계</text>
  <rect x="596" y="160" width="64" height="24" rx="12" fill="#c58af9" fill-opacity="0.1" stroke="#c58af9" stroke-opacity="0.45" stroke-width="1"/>
  <text x="628" y="176" text-anchor="middle" style="fill:#dcc4f7;font-size:9px">평균</text>
  <rect x="668" y="160" width="58" height="24" rx="12" fill="#c58af9" fill-opacity="0.1" stroke="#c58af9" stroke-opacity="0.45" stroke-width="1"/>
  <text x="697" y="176" text-anchor="middle" style="fill:#dcc4f7;font-size:9px">잔액</text>
  <text x="524" y="210" style="fill:#c3ccdf;font-size:9.5px">계산식이 있으면 이쪽 — 다른 속성</text>
  <text x="524" y="227" style="fill:#c3ccdf;font-size:9.5px">값이 바뀌면 결과도 따라 바뀐다</text>
  <text x="524" y="244" style="fill:#7c8aa8;font-size:9px">저장 여부는 설계에서 정한다(반정규화)</text>

  <rect x="20" y="326" width="720" height="54" rx="10" fill="#7c8aa8" fill-opacity="0.05" stroke="#7c8aa8" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="36" y="348" style="fill:#c3ccdf;font-size:9.5px;font-weight:700">업무 현장에서 관찰 → 기본 속성</text>
  <text x="272" y="348" style="fill:#f7e39a;font-size:9.5px;font-weight:700">모델링에서 규칙화 → 설계 속성</text>
  <text x="512" y="348" style="fill:#dcc4f7;font-size:9.5px;font-weight:700">다른 속성에서 유도 → 파생 속성</text>
  <text x="36" y="366" style="fill:#7c8aa8;font-size:9px">(ㄱ) "업무 현장에서 직접 추출"</text>
  <text x="272" y="366" style="fill:#7c8aa8;font-size:9px">(ㄴ) "규칙을 반영해 새로 부여" · 예: 일련번호, 코드</text>

  <rect x="20" y="392" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="419" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ① — (ㄱ) 기본 속성 · (ㄴ) 설계 속성</text>
  <text x="380" y="458" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① O · ② ✕ (자리 바꿈) · ③ ✕ (파생은 계산) · ④ ✕ (설계↔파생 바꿈)</text>
</svg>
<figcaption>그림 1 — 왼쪽 <b>기본 속성</b>은 업무 현장 문서에서 그대로 뽑히고, 가운데 <b>설계 속성</b>은 모델링 과정에서 새로 부여하며, 오른쪽 <b>파생 속성</b>은 다른 속성 값을 계산해 나온다. 문제의 (ㄱ)은 기본, (ㄴ)은 설계 속성이다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>기본 속성</b> 업무 현장에서 직접 추출·확인할 수 있는 속성 — 고객명, 주문일자, 배송지.</li>
<li><i style="--c:#f4d03f"></i><b>설계 속성</b> 모델링 과정에서 업무 규칙을 반영해 새로 부여하는 속성 — 상품코드, 일련번호.</li>
<li><i style="--c:#c58af9"></i><b>파생 속성</b> 다른 속성의 값을 계산해 만드는 속성 — 주문금액, 합계, 잔액.</li>
</ul>

그림 1의 가운데 카드에서 설계자가 붙이는 `상품코드 A-001`, `주문번호 ORD-0001`, `일련번호 0001`은 업무 현장 문서에는 없는 값이다. 문제의 (ㄴ) "모델링 과정에서 업무 규칙을 반영하려고 새로 만들어 내는 속성(일련번호, 코드)"이 바로 이 카드다. (ㄱ) "업무 현장에서 직접 추출해 낼 수 있는 속성"은 왼쪽 기본 속성 카드이고, 정답은 ①이다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 속성은 '어디서 왔는가'로 세 갈래다

**속성(Attribute)** 은 업무에서 의미상 더 이상 쪼개지지 않는 최소의 정보 단위다. 이 속성을 **발생 원천**에 따라 나누면 세 가지가 나온다.

| 분류 | 어디서 오나 | 한 줄 정의 | 예 |
| --- | --- | --- | --- |
| **기본 속성** | 업무 현장 | 업무 분석으로 이미 존재를 확인할 수 있는 속성 | 고객명, 주문일자, 배송지, 전화번호 |
| **설계 속성** | 모델링 과정 | 업무 규칙을 반영하려고 새로 부여·변형한 속성 | 상품코드, 주문번호(일련번호), 예약번호 |
| **파생 속성** | 다른 속성의 계산 | 다른 속성의 값을 계산해 만드는 속성 | 주문금액(단가 × 수량), 합계, 평균, 잔액 |

속성을 나누는 기준은 이것 말고도 여럿 있다. 주식별자·외래키 여부(PK/FK 속성), 속성의 개수(단일 속성·복합 속성), 값의 구조(단순 속성·복합 속성) 등이다. 시험에서 **"기본·설계·파생"** 세 이름이 함께 나오면 기준은 **발생 원천**이다.

## 2단계 — (ㄱ)과 (ㄴ)이 어느 카드인지

- **(ㄱ) 업무 현장에서 직접 확인·추출** → 주문서에 적힌 주문일자, 회원가입서에 적힌 고객명. 누군가 만들어 낸 것이 아니라 업무 현장에 이미 존재하는 값이다 → **기본 속성**.
- **(ㄴ) 모델링 과정에서 업무 규칙을 반영해 새로 부여** → 현실에는 '상품명'만 있을 뿐 '상품코드'는 없다. 시스템이 상품을 유일하게 구분하고 다른 테이블이 참조하기 쉽도록 설계자가 코드표·채번 규칙으로 붙인다 → **설계 속성**.
- **파생 속성**은 다른 속성에서 계산으로 나오는 값이다(합계, 평균, 잔액). 문제의 (ㄴ)은 "새로 만들어 내는"이라는 말 때문에 파생 속성처럼 보일 수 있지만, **계산식이 아니라 부여 규칙**으로 만들어지는 값이라는 점이 다르다.

::: formula
$$\text{기본 속성} = \text{관찰}, \qquad \text{설계 속성} = \text{부여(채번)}, \qquad \text{파생 속성} = \text{계산}$$
(ㄱ) "업무 현장에서 직접 추출"은 **관찰**, (ㄴ) "일련번호·코드를 새로 부여"는 **부여**, "합계·잔액"은 **계산**이다.
:::

```sql
CREATE TABLE 주문 (
    주문번호  CHAR(12)    PRIMARY KEY,  -- 설계 속성: 채번 규칙으로 새로 부여
    주문일자  DATE        NOT NULL,     -- 기본 속성: 주문서에 이미 있다
    단가      NUMBER(10)  NOT NULL,     -- 기본 속성
    수량      NUMBER(5)   NOT NULL,     -- 기본 속성
    주문금액  NUMBER(12)                -- 파생 속성: 단가 × 수량
);
```

`주문금액`처럼 파생 속성은 물리 테이블에 **저장**해 둘 수도 있고(반정규화), 뷰나 생성 열로 조회할 때 계산할 수도 있다. 저장하면 조회가 빠른 대신 `단가`나 `수량`이 바뀌었을 때 값이 어긋나지 않도록 맞춰 주어야 한다.

## 3단계 — 함정이 숨는 세 곳

::: trap 설계 속성과 파생 속성을 바꿔 놓는다
"새로 만들어 내는 속성"이라는 말에 **계산**을 떠올리면 파생 속성과 헷갈린다. 갈림길은 **그 값이 다른 속성에서 계산되는가**다. 식이 있으면 파생(단가 × 수량 = 주문금액), 설계자가 정한 규칙으로 붙이면 설계(주문마다 순서대로 채번)다. 일련번호·코드는 계산식이 아니라 **부여 규칙**이다.
:::

::: trap 기본 속성과 설계 속성을 자리 바꿔 놓는다
(ㄱ)은 "업무 현장에서 직접 추출" — 기본 속성, (ㄴ)은 "모델링 과정에서 새로 부여" — 설계 속성이다. 보기 ②처럼 둘을 맞바꾼 조합이 가장 흔한 함정이다.
:::

::: trap 파생 속성은 "저장하지 않는 속성"이 아니다
파생 속성은 계산해 얻을 수 있다는 점이 핵심이지, 저장 금지가 아니다. 조회 성능을 위해 물리 테이블에 저장하기도 한다. 다만 원천 속성이 바뀌면 함께 갱신해야 하므로(불일치 위험), 저장 여부는 설계에서 정하는 판단이다.
:::

::: note 속성 분류의 다른 기준과 섞지 않기
- **PK/FK 속성**: 주식별자인가, 외래키인가 — 키의 역할에 따른 구분
- **단일/복합 속성**: 속성을 이루는 속성의 수(주소 → 시·구·동)
- **단순/복합 속성**: 값의 구조가 하나인가 여럿인가

기본·설계·파생은 이 기준들과 별개다. 같은 `고객명`이라도 역할에 따라 PK 속성이 될 수 있고, 원천에 따라 기본 속성이다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 짝 | 판정 | 근거 |
| --- | --- | --- | --- |
| ① | (ㄱ) 기본 속성 — (ㄴ) 설계 속성 | **O** → **정답** | 현장에서 그대로 → 기본, 새로 부여 → 설계 |
| ② | (ㄱ) 설계 속성 — (ㄴ) 기본 속성 | **X** | 둘의 자리를 맞바꿨다 |
| ③ | (ㄱ) 파생 속성 — (ㄴ) 설계 속성 | **X** | (ㄱ)은 계산해 나오는 값이 아니다 |
| ④ | (ㄱ) 기본 속성 — (ㄴ) 파생 속성 | **X** | (ㄴ) 일련번호·코드는 계산이 아니라 부여 |

정답은 ①이다.

::: note 한 줄 판별
**"현장에 있으면 기본 · 설계자가 붙이면 설계 · 계산하면 파생."**
:::
:::

::: practice 같은 함정, 다른 옷
온라인 몰의 주문 테이블에 `단가`와 `수량`이 있고, 이 둘을 곱해 `주문금액`이라는 속성을 두었다. 이 `주문금액` 속성의 분류는?

::: choices
기본 속성
설계 속성
파생 속성
복합 속성
:::

::: answer 정답 3번 · 풀이
**파생 속성** — 다른 속성(`단가`, `수량`)의 값을 계산해 만든 속성이다.

`단가`와 `수량`은 주문서에서 바로 확인되는 기본 속성이고, `주문금액`은 그 둘의 **계산 결과**다. 계산식이 보이면 파생 속성이다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 기본 속성 | X | 업무 현장에서 그대로 추출되는 값이 아니다 |
| ② 설계 속성 | X | 채번·코드 부여 규칙으로 새로 붙인 값이 아니다 |
| ③ **파생 속성** | **O** | 단가 × 수량이라는 계산으로 나온다 |
| ④ 복합 속성 | X | 속성이 여러 값의 묶음(예: 주소 = 시·구·동)이라는 뜻 — 분류 기준이 다르다 |

| 속성 | 원천 | 판정 |
| --- | --- | --- |
| `고객명`, `주문일자` | 주문서에 그대로 적힘 | 기본 속성 |
| `주문번호` (채번 규칙으로 부여) | 설계자가 부여 | 설계 속성 |
| `주문금액` (단가 × 수량) | 다른 속성에서 계산 | 파생 속성 |

"= 단가 × 수량"처럼 **계산식이 붙은 속성**은 파생 속성으로 기억한다.

::: note 함께 보기
- [「강의 상류에서 하류까지 — 기본·중심·행위, 엔터티가 태어나는 순서」](/posts/2026-12-19-entity-types-by-origin/) — 속성이 속하는 엔터티의 분류
- [「같은 업무, 세 개의 렌즈 — 데이터·프로세스·상관 관점」](/posts/2026-12-21-modeling-three-perspectives/) — 속성을 찾고 정리하는 모델링 관점
- [「열쇠에 빈칸은 없다 — 주식별자의 네 가지 특징과 존재성(Not Null)」](/posts/2026-12-22-primary-identifier-traits/) — 속성 중에서 주식별자로 고르는 기준
:::

::: note 출처
63회 SQLD 복원 기출에서 다룬 속성의 분류(기본·설계·파생 속성) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
