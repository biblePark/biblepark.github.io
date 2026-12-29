---
title: "계산해서 나오는 값에는 주인이 따로 있다 — 파생 속성(Derived Attribute)"
date: 2026-12-30
category: sqld
tags: [파생 속성, 속성의 분류, 기본 속성, 설계 속성, 데이터 모델링, 정합성, 반정규화]
summary: "파생 속성은 다른 속성 값을 계산·집계해 얻어지는 속성이다. 주문 단가와 수량, 할인액에서 결제 금액이 나오는 것처럼 원천 값이 바뀌면 결과도 따라 움직이므로 정합성 관리가 필요하다. 발생 시점에 따른 세 갈래(기본·설계·파생) 속에서 파생 속성만 골라내고, 네 보기를 하나씩 검산한다."
difficulty: 하
answer: 4
practice_answer: 2
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
온라인 서점의 주문 시스템을 모델링한다. 다음 중 다른 속성 값을 계산하거나 집계해 얻는 **파생 속성**에 해당하는 것은?

::: choices
고객이 회원가입 화면에서 직접 입력한 생년월일
상품을 구분하려고 모델링 과정에서 새로 부여한 상품 일련번호
배송을 맡은 택배 기사 성명
주문 단가 × 주문 수량 − 할인액으로 구해지는 주문 결제 금액
:::
:::

::: diagram 다른 속성에서 계산되어 흘러 들어오는 칸
속성은 **어디서 왔는가**에 따라 기본·설계·파생 셋으로 나뉜다. 그중 파생 속성은 현장 문서에 적혀 있던 값도, 설계자가 규칙으로 붙인 코드도 아니라 **다른 속성 값을 계산·집계해 만들어 낸 값**이다. 그림 1 위쪽처럼 주문 단가 12,000원 · 수량 3개 · 할인액 2,000원 세 칸에서 화살표가 모여 결제 금액 34,000원 칸이 만들어진다. 네 보기 가운데 이 구조에 들어가는 것은 ④ 주문 결제 금액뿐이다.

<figure class="fig">
<svg viewBox="0 0 760 540" role="img" aria-labelledby="da-t">
  <title id="da-t">파생 속성 도해. 왼쪽 원천 속성 세 칸(주문 단가 12,000원, 주문 수량 3개, 할인액 2,000원)에서 화살표가 모여 오른쪽 파생 속성 칸인 결제 금액 34,000원이 계산된다. 아래에는 기본·설계·파생 세 갈래 분류와 정합성 안내가 있고, 맨 아래 네 보기 카드 가운데 4번 주문 결제 금액 카드가 초록색 정답이다.</title>
  <defs>
    <marker id="da-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#8fd8ea"/>
    </marker>
    <radialGradient id="da-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="540" fill="url(#da-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">파생 속성 — 다른 칸의 값에서 계산되어 흘러 들어오는 속성</text>

  <text x="24" y="48" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">원천 속성 (기본 속성) — 업무 현장에서 그대로 온 값</text>

  <rect x="24" y="58" width="210" height="56" rx="9" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="38" y="80" style="fill:#d3e9f2;font-size:10px;font-weight:700">주문 단가</text>
  <text x="38" y="102" style="fill:#c3ccdf;font-size:13px;font-weight:700">12,000원</text>

  <rect x="24" y="128" width="210" height="56" rx="9" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="38" y="150" style="fill:#d3e9f2;font-size:10px;font-weight:700">주문 수량</text>
  <text x="38" y="172" style="fill:#c3ccdf;font-size:13px;font-weight:700">3개</text>

  <rect x="24" y="198" width="210" height="56" rx="9" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="38" y="220" style="fill:#d3e9f2;font-size:10px;font-weight:700">할인액</text>
  <text x="38" y="242" style="fill:#c3ccdf;font-size:13px;font-weight:700">2,000원</text>

  <line x1="234" y1="86" x2="396" y2="118" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#da-ar)"/>
  <line x1="234" y1="156" x2="396" y2="156" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#da-ar)"/>
  <line x1="234" y1="226" x2="396" y2="196" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#da-ar)"/>
  <text x="316" y="148" text-anchor="middle" style="fill:#9fb0c8;font-size:8.5px">계산</text>

  <rect x="400" y="88" width="336" height="150" rx="12" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.85" stroke-width="1.6"/>
  <text x="416" y="112" style="fill:#b9dcab;font-size:11.5px;font-weight:700">파생 속성 (Derived Attribute)</text>
  <text x="722" y="112" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">정답 · 보기 ④</text>
  <text x="416" y="158" style="fill:#d3e9f2;font-size:26px;font-weight:700">34,000원</text>
  <text x="416" y="184" style="fill:#c3ccdf;font-size:9.5px">단가 × 수량 − 할인액 = 12,000 × 3 − 2,000</text>
  <text x="416" y="206" style="fill:#9fb0c8;font-size:8.6px">원천 값이 바뀌면 이 칸도 다시 계산해야 한다</text>
  <text x="416" y="224" style="fill:#9fb0c8;font-size:8.6px">→ 저장해 두면 값이 어긋날 수 있다 (정합성)</text>

  <text x="24" y="272" style="fill:#8fd8ea;font-size:11px;font-weight:700">발생 시점으로 보면 세 갈래 — 기본 · 설계 · 파생</text>

  <rect x="24" y="282" width="228" height="52" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="38" y="303" style="fill:#8fd8ea;font-size:10px;font-weight:700">기본 속성</text>
  <text x="38" y="322" style="fill:#c3ccdf;font-size:8.3px">업무 현장 문서에 이미 적힌 값</text>

  <rect x="266" y="282" width="228" height="52" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="280" y="303" style="fill:#8fd8ea;font-size:10px;font-weight:700">설계 속성</text>
  <text x="280" y="322" style="fill:#c3ccdf;font-size:8.3px">모델링에서 규칙으로 새로 부여한 코드</text>

  <rect x="508" y="282" width="228" height="52" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.4"/>
  <text x="522" y="303" style="fill:#b9dcab;font-size:10px;font-weight:700">파생 속성 — 정답</text>
  <text x="522" y="322" style="fill:#c3ccdf;font-size:8.3px">다른 속성 값을 계산·집계한 값</text>

  <rect x="24" y="348" width="720" height="58" rx="10" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.2" stroke-dasharray="4 3"/>
  <text x="40" y="371" style="fill:#d3e9f2;font-size:8.8px">할인액이 3,000원으로 바뀌면? 12,000 × 3 − 3,000 = 33,000원 — 파생 값도 따라 움직여야 한다</text>
  <text x="40" y="391" style="fill:#9fb0c8;font-size:8.8px">그래서 파생 속성은 원천과 어긋나지 않게 다시 계산·검증하는 '정합성' 관리가 필요하다</text>

  <rect x="20" y="420" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="443" style="fill:#8fd8ea;font-size:10px;font-weight:700">① 고객 생년월일</text>
  <text x="34" y="462" style="fill:#c3ccdf;font-size:8.3px">회원가입 화면에 직접 입력</text>
  <text x="34" y="479" style="fill:#9fb0c8;font-size:8.3px">→ 기본 속성</text>

  <rect x="203" y="420" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="217" y="443" style="fill:#8fd8ea;font-size:10px;font-weight:700">② 상품 일련번호</text>
  <text x="217" y="462" style="fill:#c3ccdf;font-size:8.3px">구분하려고 모델링에서 부여</text>
  <text x="217" y="479" style="fill:#9fb0c8;font-size:8.3px">→ 설계 속성</text>

  <rect x="386" y="420" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="443" style="fill:#8fd8ea;font-size:10px;font-weight:700">③ 택배 기사 성명</text>
  <text x="400" y="462" style="fill:#c3ccdf;font-size:8.3px">현장에서 그대로 확인하는 값</text>
  <text x="400" y="479" style="fill:#9fb0c8;font-size:8.3px">→ 기본 속성</text>

  <rect x="569" y="420" width="171" height="78" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="583" y="443" style="fill:#b9dcab;font-size:10px;font-weight:700">④ 주문 결제 금액</text>
  <text x="726" y="443" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">정답</text>
  <text x="583" y="462" style="fill:#c3ccdf;font-size:8.3px">단가 × 수량 − 할인액</text>
  <text x="583" y="479" style="fill:#b9dcab;font-size:8.3px">→ 파생 속성 (정답)</text>

  <text x="380" y="521" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">정답 ④ — 다른 속성 값을 계산·집계해 얻는 값이 파생 속성이다</text>
</svg>
<figcaption>그림 1 — 왼쪽 위 세 칸은 <b>업무 현장에서 그대로 오는 기본 속성</b>, 오른쪽 초록 칸은 그 값들을 계산해 만든 <b>파생 속성</b>이다. 원천 값이 바뀌면 파생 값도 다시 맞춰야 한다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>기본 속성</b> 업무 현장 문서·화면에 이미 적혀 있는 값. 생년월일, 기사 성명.</li>
<li><i style="--c:#58c4dd"></i><b>설계 속성</b> 모델링 과정에서 규칙을 반영해 새로 부여한 코드·일련번호. 상품 일련번호.</li>
<li><i style="--c:#83c167"></i><b>파생 속성 — 정답 ④</b> 다른 속성 값을 계산·집계해 얻는 값. 결제 금액 = 단가 × 수량 − 할인액.</li>
</ul>
:::

::: explain 계산식이 있는 칸에는 주인이 따로 있다
## 1단계 — 속성은 '어디서 왔는가'로 세 갈래다

속성은 업무에서 **발생하는 시점**에 따라 기본·설계·파생 셋으로 나뉜다. 시험에서 자주 묻는 것은 "이 속성이 어느 갈래에 들어가나"이고, 가르는 기준은 모양이 아니라 **값이 태어난 곳**이다.

| 갈래 | 값이 태어나는 곳 | 판별 질문 | 대표 예 |
| --- | --- | --- | --- |
| **기본 속성** | 업무 현장(문서·화면·영수증) | "업무 담당자가 이미 적고 있나?" | 고객명, 생년월일, 주문일자, 배송지 |
| **설계 속성** | 모델링 과정의 업무 규칙 | "시스템이 구분하려고 새로 붙였나?" | 상품 일련번호, 고객 코드, 주문 번호 |
| **파생 속성** | 다른 속성의 계산·집계 | "다른 칸을 더하거나 곱해서 나오나?" | 결제 금액, 잔액, 평균, 누적 합계 |

::: formula
$$\text{결제 금액} = \text{단가} \times \text{수량} - \text{할인액} = 12{,}000 \times 3 - 2{,}000 = 34{,}000$$
:::

## 2단계 — 파생 속성은 '계산 결과'를 담는 칸이다

파생 속성은 다른 속성에 **영향을 받아** 발생한 값이다. 그림 1처럼 단가 12,000원·수량 3개·할인액 2,000원이라는 원천 값이 정해지면 결제 금액은 34,000원으로 따라 나온다. 할인액이 3,000원으로 오르면 결제 금액은 33,000원이 되어야 한다.

문제는 이 값을 **데이터베이스에 저장해 둘 때** 생긴다. 원천 값만 고치고 파생 값을 다시 계산하지 않으면 같은 주문인데 두 값이 서로 어긋난다. 이른바 **정합성** 문제다. 그래서 파생 속성은 다른 속성보다 관리 부담이 크다.

| 저장 방식 | 장점 | 대가 |
| --- | --- | --- |
| **조회할 때마다 계산**(뷰·계산식) | 항상 원천과 맞는다 | 조회마다 계산 비용, 느린 조회 |
| **칼럼으로 저장** | 조회가 빠르다 | 원천이 바뀔 때마다 재계산·검증 필요 (반정규화) |

(조회 성능을 위해 계산 값을 칼럼으로 저장해 두는 것은 **반정규화**의 한 형태다.)

::: note '새로 만든 값'이라고 다 파생 속성은 아니다
**설계 속성**도 현장에 없던 값을 새로 만든다. 갈림길은 **어디서 나왔는가**다. 업무 규칙으로 부여한 일련번호·코드는 설계 속성, 다른 속성에서 계산해 나온 값은 파생 속성이다.
:::

## 3단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 회원가입 화면에서 직접 입력한 생년월일 | **✕** | 현장에서 그대로 온 **기본 속성** |
| ② 모델링 과정에서 새로 부여한 상품 일련번호 | **✕** | 규칙으로 부여한 **설계 속성** |
| ③ 배송을 맡은 택배 기사 성명 | **✕** | 현장에서 그대로 오는 **기본 속성** |
| ④ **단가 × 수량 − 할인액으로 구해지는 주문 결제 금액** | **O → 정답** | 다른 속성에서 계산해 나온 **파생 속성** |

"파생 속성"을 묻고 있고, 보기 가운데 다른 칸의 값을 계산해 만드는 것은 ④뿐이다. 정답은 ④.

::: trap "새로 만드는 값이면 다 파생 속성이다"
**설계 속성**(일련번호·코드)과 **파생 속성**(계산값)을 뒤섞는 것이 단골 함정이다. 설계 속성은 "규칙으로 부여", 파생 속성은 "다른 값에서 계산"이다.
:::

::: trap "파생 속성은 저장할 수 없다"
파생 속성도 칼럼으로 저장할 수 있다. 다만 원천이 바뀌면 **다시 계산해 정합성을 맞춰야** 한다. "저장 불가"라는 보기는 틀린 설명이다.
:::

::: trap "이름만 보고 고른다"
이름보다 **계산 과정**을 봐야 한다. "총액·합계·잔액·평균·누적"처럼 다른 값을 더하거나 곱해서 나온다는 표지가 있으면 파생 속성이다. "이름·일자·주소·코드"처럼 현장에 그대로 적히는 값은 기본 속성이다.
:::

::: trap "회원 번호·주문 번호는 파생 속성이다"
번호·코드처럼 시스템이 붙인 것은 **설계 속성**이다. 계산한 것이 아니라 규칙으로 부여한 것이다.
:::

::: note 한 줄 판별
**"현장에서 그대로 → 기본 · 규칙으로 새로 부여 → 설계 · 다른 칸을 계산 → 파생."**
:::

::: note 함께 보기
- [「현장에서 오는 속성, 설계자가 붙이는 속성, 계산해 나오는 속성 — 기본·설계·파생 속성」](/posts/2026-12-23-basic-designed-derived-attributes/) — 세 갈래를 한 장에 놓고 본 글
- [「값이 설 자리를 미리 정해 둔다 — 속성과 도메인(Domain)」](/posts/2026-12-27-attribute-domain/) — 속성이 담을 수 있는 값의 범위
- [「정규화를 되돌려 조회를 빠르게 — 반정규화와 그 대가」](/posts/2026-12-24-denormalization-tradeoff/) — 파생 값을 저장해 두는 설계의 대가
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 **파생 속성**에 대한 설명으로 **옳은** 것은?

::: choices
업무 현장 문서에 이미 적혀 있어 그대로 뽑아 쓰는 속성이다.
원천 값이나 계산 규칙이 바뀌면 값이 달라지므로 정합성 관리가 필요하다.
다른 속성에서 유도된 값이므로 데이터베이스 테이블에 칼럼으로 저장할 수 없다.
일련번호나 코드처럼 모델링 과정에서 새로 부여하는 속성이다.
:::

::: answer 정답 2번 · 풀이
**원천 값이나 계산 규칙이 바뀌면 값이 달라지므로 정합성 관리가 필요하다.**

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 현장 문서에 이미 적혀 그대로 뽑아 쓴다 | X | **기본 속성**의 설명이다 |
| ② **바뀌면 값이 달라지므로 정합성 관리가 필요** | **O → 정답** | 파생 속성은 원천에 영향을 받아 다시 계산해야 한다 |
| ③ 유도된 값이라 칼럼으로 저장할 수 없다 | X | 저장할 수 있다. 다만 재계산·검증이 필요하다 |
| ④ 일련번호·코드처럼 새로 부여한다 | X | **설계 속성**의 설명이다 |

| 갈래 | 어디서 오나 | 예 |
| --- | --- | --- |
| 기본 속성 | 업무 현장 문서·화면 | 고객명, 생년월일, 주문일자 |
| 설계 속성 | 모델링의 업무 규칙 | 상품 일련번호, 고객 코드 |
| 파생 속성 | 다른 속성의 계산·집계 | 결제 금액, 잔액, 누적 합계 |

::: note 출처
47회 SQLD 복원 기출에서 다룬 파생 속성 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
