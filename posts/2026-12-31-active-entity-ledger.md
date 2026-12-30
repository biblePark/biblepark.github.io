---
title: "일이 일어날 때마다 한 줄씩 쌓인다 — 행위 엔터티, 두 부모가 만나는 기록의 장부"
date: 2026-12-31
category: sqld
tags: [행위 엔터티, Active Entity, 엔터티 분류, 복합 식별자, 이력, 데이터 모델링, 통계]
summary: "행위 엔터티는 두 개 이상의 부모 엔터티가 만나는 자리에서 업무가 처리될 때마다 한 행씩 쌓이는 기록의 장부다. 도서관 대출이력처럼 같은 회원이 같은 책을 다시 빌리면 대출일자까지 키에 들어가 복합 식별자가 되고, 행이 쌓일수록 이력·통계 분석의 원천이 된다. '코드만 담는 참조 표', '속성을 묶은 가상의 것(뷰)' 같은 오답과 가르며 네 보기를 검산한다."
difficulty: 중
answer: 2
practice_answer: 4
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
**행위 엔터티(Active Entity)**에 대한 설명으로 가장 적절한 것은?

::: choices
업무에서 독립적으로 존재하며 다른 엔터티의 부모가 되는 엔터티다.
두 개 이상의 부모 엔터티로부터 발생하며 업무 처리 과정의 기록을 담는 엔터티다.
코드 값만을 저장하는 작은 참조 엔터티다.
다른 엔터티의 속성을 논리적으로 묶어 놓은 가상 엔터티다.
:::
:::

::: diagram 일이 일어난 자리에서 두 부모의 키가 한 행으로 합쳐진다
**행위 엔터티**는 업무가 처리되는 순간에 태어난다. 그림 1 왼쪽처럼 `회원`과 `도서`라는 두 부모가 있고, 회원이 책을 빌릴 때마다 그 사이에서 `대출이력` 한 행이 만들어진다. 부모가 둘이니 식별자도 둘에서 빌려 오고, 같은 회원이 같은 책을 다시 빌릴 수 있으므로 "언제"라는 행위 시점(`대출일자`)까지 키에 붙는다. 오른쪽 장부처럼 시간이 갈수록 행이 쌓이고, 그 쌓인 기록이 이력·통계 분석의 원천이 된다. 보기 가운데 이 구조를 말하는 것은 **②**뿐이다.

<figure class="fig">
<svg viewBox="0 0 760 460" role="img" aria-labelledby="ae-t">
  <title id="ae-t">행위 엔터티 도해. 왼쪽 두 부모 엔터티인 회원(기본 엔터티, PK 회원번호)과 도서(기본 엔터티, PK 도서번호)에서 화살표가 모여 가운데 노란 상자 행위 엔터티 대출이력이 만들어지고, 기본키는 회원번호와 도서번호에 대출일자를 더한 복합 식별자다. 오른쪽에는 대출이력 행이 시간 순으로 쌓이는 장부가 있고, 아래 네 보기 카드 가운데 2번 두 부모에서 발생·업무 처리 기록 카드가 초록색 정답이다.</title>
  <defs>
    <marker id="ae-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#f4d03f"/>
    </marker>
    <radialGradient id="ae-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#f4d03f" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#f4d03f" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="460" fill="url(#ae-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#f7e39a;font-size:11px">행위 엔터티 — 두 부모가 만나는 곳에서 일어난 '일'을 한 줄씩 기록한다</text>

  <rect x="24" y="64" width="164" height="58" rx="9" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="36" y="86" style="fill:#8fd8ea;font-size:10px;font-weight:700">부모 1 · 회원</text>
  <text x="36" y="106" style="fill:#c3ccdf;font-size:8.4px">기본 엔터티 · PK 회원번호</text>

  <rect x="24" y="178" width="164" height="58" rx="9" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="36" y="200" style="fill:#8fd8ea;font-size:10px;font-weight:700">부모 2 · 도서</text>
  <text x="36" y="220" style="fill:#c3ccdf;font-size:8.4px">기본 엔터티 · PK 도서번호</text>

  <line x1="188" y1="93" x2="248" y2="122" stroke="#f4d03f" stroke-width="1.5" marker-end="url(#ae-ar)"/>
  <line x1="188" y1="207" x2="248" y2="178" stroke="#f4d03f" stroke-width="1.5" marker-end="url(#ae-ar)"/>
  <text x="196" y="128" style="fill:#7c8aa8;font-size:8.2px">발생</text>

  <rect x="252" y="86" width="214" height="130" rx="12" fill="#f4d03f" fill-opacity="0.12" stroke="#f4d03f" stroke-opacity="0.85" stroke-width="1.6"/>
  <text x="266" y="108" style="fill:#f7e39a;font-size:10.5px;font-weight:700">행위 엔터티 · 대출이력</text>
  <text x="266" y="123" style="fill:#9fb0c8;font-size:8.2px">Active Entity</text>
  <text x="266" y="146" style="fill:#d3e9f2;font-size:8.4px;font-weight:700">PK = 회원번호 + 도서번호</text>
  <text x="266" y="162" style="fill:#d3e9f2;font-size:8.4px;font-weight:700">      + 대출일자(언제 빌렸나)</text>
  <text x="266" y="186" style="fill:#9fb0c8;font-size:8px">같은 회원이 같은 책을 또 빌리면</text>
  <text x="266" y="200" style="fill:#9fb0c8;font-size:8px">대출일자가 달라야 한 행이 유일하다</text>

  <text x="492" y="70" style="fill:#f7e39a;font-size:10px;font-weight:700">기록은 시간 순으로 쌓인다</text>
  <text x="492" y="86" style="fill:#9fb0c8;font-size:8.2px">업무가 일어날 때마다 INSERT 한 줄</text>

  <rect x="486" y="96" width="254" height="28" rx="6" fill="#f4d03f" fill-opacity="0.08" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="496" y="114" style="fill:#d3e9f2;font-size:8.2px;font-family:ui-monospace,monospace">12-01 · M00001 · B0000001 · 반납 –</text>

  <rect x="486" y="130" width="254" height="28" rx="6" fill="#f4d03f" fill-opacity="0.08" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="496" y="148" style="fill:#d3e9f2;font-size:8.2px;font-family:ui-monospace,monospace">12-15 · M00001 · B0000001 · 반납 12-20</text>

  <rect x="486" y="164" width="254" height="28" rx="6" fill="#f4d03f" fill-opacity="0.08" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="496" y="182" style="fill:#d3e9f2;font-size:8.2px;font-family:ui-monospace,monospace">12-16 · M00003 · B0000007 · 반납 –</text>

  <rect x="486" y="198" width="254" height="28" rx="6" fill="none" stroke="#f4d03f" stroke-opacity="0.45" stroke-width="1.1" stroke-dasharray="4 3"/>
  <text x="496" y="216" style="fill:#9fb0c8;font-size:8.2px">12-17 · 다음 대출도 또 한 줄 …</text>

  <text x="492" y="246" style="fill:#c3ccdf;font-size:8.4px">행이 쌓일수록 데이터 양이 빠르게 늘어난다</text>
  <text x="492" y="262" style="fill:#9fb0c8;font-size:8.4px">→ 이력·통계 분석의 기반 (COUNT · GROUP BY)</text>

  <rect x="20" y="278" width="720" height="52" rx="10" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1" stroke-dasharray="4 3"/>
  <text x="36" y="300" style="fill:#d3e9f2;font-size:8.8px">표지 ① 부모가 둘 이상   ② 업무 행위가 일어날 때 생성   ③ 자주 바뀌고 데이터량이 빠르게 증가</text>
  <text x="36" y="318" style="fill:#9fb0c8;font-size:8.8px">→ 개념 모델링 초기보다 프로세스·상관 모델링, 상세 설계에서 뒤늦게 드러나는 경우가 많다</text>

  <rect x="20" y="342" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="365" style="fill:#8fd8ea;font-size:9.6px;font-weight:700">① 독립 존재 · 부모 역할</text>
  <text x="34" y="384" style="fill:#c3ccdf;font-size:8.2px">혼자 존재하고 남의 부모가 된다</text>
  <text x="34" y="401" style="fill:#9fb0c8;font-size:8.2px">→ 기본 엔터티의 설명</text>

  <rect x="203" y="342" width="171" height="78" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="217" y="365" style="fill:#b9dcab;font-size:9.6px;font-weight:700">② 두 부모의 기록</text>
  <text x="360" y="365" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">정답</text>
  <text x="217" y="384" style="fill:#c3ccdf;font-size:8.2px">두 부모 + 업무 처리 기록</text>
  <text x="217" y="401" style="fill:#b9dcab;font-size:8.2px">→ 행위 엔터티 (정답)</text>

  <rect x="386" y="342" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="365" style="fill:#8fd8ea;font-size:9.6px;font-weight:700">③ 코드만 담는 참조 표</text>
  <text x="400" y="384" style="fill:#c3ccdf;font-size:8.2px">기준 코드 값만 모아 둔 표</text>
  <text x="400" y="401" style="fill:#9fb0c8;font-size:8.2px">→ 행위 엔터티가 아니다</text>

  <rect x="569" y="342" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="365" style="fill:#8fd8ea;font-size:9.6px;font-weight:700">④ 속성을 묶은 가상체</text>
  <text x="583" y="384" style="fill:#c3ccdf;font-size:8.2px">다른 엔터티 속성을 묶었다</text>
  <text x="583" y="401" style="fill:#9fb0c8;font-size:8.2px">→ 뷰(view)와 섞은 오답</text>

  <text x="380" y="442" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">정답 ② — 두 개 이상의 부모에서 발생해 업무 처리 과정의 기록을 담는 엔터티다</text>
</svg>
<figcaption>그림 1 — 왼쪽 두 부모(<b>회원</b>·<b>도서</b>)의 키가 가운데 <b>대출이력</b>으로 모이고, 오른쪽 장부에 대출이 일어날 때마다 한 줄씩 쌓인다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>부모 엔터티 둘</b> 회원과 도서 — 어느 하나만으로는 대출 기록이 태어나지 않는다.</li>
<li><i style="--c:#f4d03f"></i><b>행위 엔터티 · 대출이력</b> 두 부모의 키를 물려받고, 대출일자까지 더해 한 행을 유일하게 만든다.</li>
<li><i style="--c:#83c167"></i><b>정답 ②</b> "두 개 이상의 부모에서 발생" + "업무 처리 과정의 기록" 두 표지가 모두 맞다.</li>
</ul>
:::

::: explain 장부에 한 줄씩 적히는 기록 — 행위 엔터티
## 1단계 — 행위 엔터티는 '업무가 일어난 기록'을 담는다

엔터티는 태어나는 시점으로 기본·중심·행위 셋으로 나뉜다. 그중 **행위 엔터티**는 다른 엔터티와 달리 **업무가 실제로 처리될 때** 태어난다. 회원이 책을 빌리고, 주문에 상품이 담기고, 계약이 바뀌는 그 순간마다 한 행이 생긴다.

| 물어볼 것 | 행위 엔터티의 답 | 스스로 묻는 판별 질문 |
| --- | --- | --- |
| 부모가 몇인가 | **두 개 이상**의 부모 엔터티로부터 발생 | "이 행은 누구와 누구 사이에서 태어났나?" |
| 무엇을 담나 | 업무 처리 과정의 **기록**(이력) | "무슨 일이 언제 있었는지 적나?" |
| 크기는 | 자주 생겨 **데이터 양이 빠르게 늘어난다** | "거래마다 행이 하나씩 쌓이나?" |
| 언제 드러나나 | 프로세스·상관 모델링, 상세 설계에서 | "개념 모델링 초기부터 보였나?" |
| 예 | 대출이력, 주문상세, 계약변경이력, 출고이력 | |

**중심 엔터티**와 헷갈리지 않는다. 중심 엔터티는 업무의 중심에 서는 하나의 실체(주문·계약)이고, 행위 엔터티는 그 사이에서 벌어진 **일의 기록**이다. 부모 수(둘 이상)와 성격(기록)이 다르다.

## 2단계 — 부모가 둘이면 키도 합쳐진다

행위 엔터티의 성질은 테이블 모양에 그대로 드러난다. 도서관의 `대출이력`을 직접 만들어 보자.

```sql
CREATE TABLE 대출이력 (
  회원번호  CHAR(6) NOT NULL,   -- 부모 1: 회원(기본 엔터티)
  도서번호  CHAR(8) NOT NULL,   -- 부모 2: 도서(기본 엔터티)
  대출일자  DATE    NOT NULL,   -- 언제 빌렸나 (행위 시점)
  반납일자  DATE,
  PRIMARY KEY (회원번호, 도서번호, 대출일자),
  FOREIGN KEY (회원번호) REFERENCES 회원 (회원번호),
  FOREIGN KEY (도서번호) REFERENCES 도서 (도서번호)
);
```

- **기본키가 세 칸인 이유** — 같은 회원이 같은 책을 다른 날 또 빌릴 수 있다. `(회원번호, 도서번호)`만으로는 두 번째 대출을 구분하지 못하므로, **행위가 일어난 날**인 `대출일자`까지 키에 들어간다.
- SQLite에서 같은 `(회원번호, 도서번호, 대출일자)`를 두 번 넣으면 `UNIQUE constraint failed`, 대출일자를 바꿔 넣으면 정상 저장되는 것을 확인했다. 없는 회원번호를 넣으면 `FOREIGN KEY constraint failed`로 막힌다.
- 부모 행이 없으면 자식 행을 만들 수 없다는 점(외래키)이 "부모로부터 발생한다"는 말의 구조적 근거다.

::: formula
$$\text{PK}(\text{대출이력}) \;=\; \text{PK}(\text{회원}) \;\cup\; \text{PK}(\text{도서}) \;\cup\; \{\text{대출일자}\} \;=\; \{\text{회원번호},\ \text{도서번호},\ \text{대출일자}\}$$
:::

시험에서 "두 개 이상의 부모"라는 말은 곧 **복합 식별자**로 나타나고, 행위가 반복되면 **행위 시점**이 키에 붙는다는 것까지 엮어 두면 좋다.

| 테이블 | PK 모양 | 무엇을 말하나 |
| --- | --- | --- |
| 회원(기본) | 회원번호 | 스스로 존재 — 부모 없음 |
| 대출이력(행위) | 회원번호 + 도서번호 + 대출일자 | 부모 둘 + 행위 시점 |

## 3단계 — 경계에 서는 함정

::: trap "코드 값만 저장하는 작은 참조 표도 행위 엔터티다"
도서 분류 코드, 주문 상태 코드처럼 **기준 값을 모아 둔 표**는 업무가 일어날 때마다 행이 생기는 기록이 아니다. 두 부모(두 개 이상의 부모)에서 태어나지도 않는다. 이름이 '코드 엔터티'라는 말도 표준 발생 시점 분류(기본·중심·행위)에 없다.
:::

::: trap "다른 엔터티의 속성을 논리적으로 묶은 가상의 것 = 행위 엔터티"
여러 테이블의 속성을 이어 붙여 **보여 주기만 하는 가상의 표**는 **뷰(view)**다. 엔터티는 업무가 관리하는 정보의 집합이고, 뷰는 데이터를 저장하지 않는 질의 결과다. "가상 엔터티"라는 발생 시점 분류도 없다.
:::

::: trap "중심 엔터티 다음 단계니까 이름만 다르다"
중심 엔터티는 업무의 중심에 서는 실체(주문·계약)로, 부모로는 기본 엔터티를 둔다. 행위 엔터티는 그 중심 엔터티를 포함해 **둘 이상의 부모** 사이에서 벌어진 일의 기록이다. 부모 수와 내용이 다르다.
:::

::: trap "행위 엔터티는 개념 모델링에서 먼저 보인다"
실제로는 개념 모델링 초기엔 잘 드러나지 않고, **프로세스·상관 모델링이나 상세 설계** 단계에서 도출되는 경우가 많다. "데이터가 적다"는 설명도 틀렸다 — 거래가 반복될수록 **가장 빠르게** 늘어날 수 있다.
:::

::: note 한 줄 판별
**"두 부모 · 업무 기록 · 이력이 쌓임 → 행위 엔터티."** 독립·부모 역할이면 기본, 기본에서 생겨 업무의 중심에 서면 중심이다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 업무에서 독립적으로 존재하며 다른 엔터티의 부모가 되는 엔터티 | **✕** | **기본 엔터티**의 설명이다 |
| ② **두 개 이상의 부모 엔터티로부터 발생하며 업무 처리 과정의 기록을 담는 엔터티** | **O → 정답** | 행위 엔터티의 두 표지(복수 부모 · 업무 기록)를 모두 말한다 |
| ③ 코드 값만을 저장하는 작은 참조 엔터티 | **✕** | 기준 코드를 모아 둔 참조용 표는 업무 행위의 기록이 아니고, 발생 시점 분류에도 없다 |
| ④ 다른 엔터티의 속성을 논리적으로 묶어 놓은 가상 엔터티 | **✕** | 속성을 묶어 보여 주는 **뷰(view)**와 섞은 오답이다 |

"행위 엔터티에 대한 설명"을 묻는다. ①은 기본 엔터티, ④는 뷰, ③은 어디에도 맞지 않는다. 정답은 **②**.

::: note 함께 보기
- [「강의 상류에서 하류까지 — 기본·중심·행위, 엔터티가 태어나는 순서」](/posts/2026-12-19-entity-types-by-origin/) — 세 갈래를 강줄기로 한눈에 본 글
- [「부모의 키가 자식의 키 안으로 들어가는가 — 식별자 관계와 비식별자 관계」](/posts/2026-12-17-identifying-vs-nonidentifying-relationship/) — 부모의 키를 물려받는 구조
- [「열쇠에 빈칸은 없다 — 주식별자의 네 가지 특징과 존재성(Not Null)」](/posts/2026-12-22-primary-identifier-traits/) — 복합 식별자를 이루는 주식별자의 성질
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 **행위 엔터티**에 대한 설명으로 **옳지 않은** 것은?

::: choices
두 개 이상의 부모 엔터티로부터 발생하며, 업무가 처리될 때마다 새 행이 쌓인다.
부모의 주식별자를 물려받아 복합 식별자를 이루는 경우가 많다.
업무 행위가 반복되면 데이터 양이 빠르게 늘어나 이력·통계 분석의 기반이 된다.
개념 모델링 초기 단계에서 다른 엔터티보다 먼저 도출되어 업무의 중심에 선다.
:::

::: answer 정답 4번 · 풀이
**개념 모델링 초기 단계에서 다른 엔터티보다 먼저 도출되어 업무의 중심에 선다.** — 이것이 옳지 않다. 행위 엔터티는 개념 모델링 초기엔 잘 보이지 않고 **프로세스·상관 모델링이나 상세 설계**에서 드러나는 경우가 많다. "업무의 중심에 선다"는 말도 **중심 엔터티**의 설명이다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 두 부모에서 발생, 업무 처리 때마다 새 행 | O | 행위 엔터티의 발생 시점과 내용 |
| ② 부모의 주식별자를 물려받아 복합 식별자 | O | 부모가 둘이면 키도 합쳐진다 |
| ③ 데이터 양이 빠르게 늘어 이력·통계의 기반 | O | 거래마다 한 행씩 쌓이기 때문이다 |
| ④ **개념 모델링 초기부터 먼저 도출되어 중심에 선다** | **✕ 옳지 않음 → 정답** | 도출 시점도, "중심에 선다"도 중심 엔터티 쪽 설명이다 |

| 구분 | 기본 엔터티 | 중심 엔터티 | 행위 엔터티 |
| --- | --- | --- | --- |
| 부모 | 없음(스스로 존재) | 기본 엔터티 | **둘 이상** |
| 내용 | 업무에 원래 존재 | 업무의 중심 실체 | **업무 처리의 기록** |
| 데이터 양 | 비교적 안정 | 꾸준히 증가 | **빠르게 증가** |
| 도출 시점 | 초기에 보임 | 초기에 보임 | 프로세스·상관 모델링, 상세 설계 |

::: note 출처
47회 SQLD 복원 기출에서 다룬 행위 엔터티 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·DDL은 새로 만들었습니다. `CREATE TABLE` 예시는 SQLite에서 실행해 복합 기본키·외래키 제약이 동작하는지 확인했습니다.
:::
:::
:::
