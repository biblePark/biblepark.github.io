---
title: "값이 설 자리를 미리 정해 둔다 — 속성과 도메인(Domain)"
date: 2026-12-27
category: sqld
tags: [도메인, 속성, 데이터 타입, 허용 값, 카디널리티, 옵셔널리티, 데이터 모델링]
summary: "속성 하나가 가질 수 있는 값의 범위를 미리 정해 둔 것이 도메인이다. 데이터 타입·길이·허용 값 목록이 울타리를 만들고, 그 밖의 값은 컬럼에 들어오지 못한다. 인스턴스·카디널리티·옵셔널리티와 무엇이 다른지, 관계의 차수까지 나란히 놓고 구분한다."
difficulty: 하
answer: 2
practice_answer: 3
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
속성이 가질 수 있는 값의 범위를 데이터 타입, 길이, 허용되는 값 목록 등으로 정해 둔 것을 무엇이라고 하는가?

::: choices
인스턴스(Instance)
도메인(Domain)
카디널리티(Cardinality)
옵셔널리티(Optionality)
:::
:::

::: diagram 속성 하나의 값이 설 수 있는 울타리
**속성(Attribute)** 은 업무에서 관리하는 데이터의 성질을 나타내는 최소 단위이고, 그 속성에 **어떤 값이 들어올 수 있는지**를 미리 정해 둔 것이 **도메인(Domain)** 이다. 그림 1 왼쪽처럼 `등급` 컬럼은 `CHAR(1)` 이라는 타입과 1자라는 길이, 그리고 `'A'` · `'B'` · `'C'` 라는 허용 값 목록으로 둘러싸인다. 울타리 밖의 `'D'` 는 값이 될 수 없다. 문제가 묻는 "값의 범위"가 바로 이 울타리다. 정답은 ② **도메인**이다.

<figure class="fig">
<svg viewBox="0 0 760 510" role="img" aria-labelledby="ad-t">
  <title id="ad-t">도메인 도해. 왼쪽 위 등급 속성 컬럼이 노란 점선 울타리 안의 허용 값 A, B, C 로 이어지고, 울타리 밖의 값 D 는 빨간 표시로 막혀 있다. 오른쪽에는 인스턴스·카디널리티·옵셔널리티·도메인 네 개념이 한 줄씩 정리되어 있고 도메인이 초록색 정답으로 표시된다. 아래 네 카드에서 2번 도메인이 초록색 정답이다.</title>
  <defs>
    <marker id="ad-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#8fd8ea"/>
    </marker>
    <marker id="ad-rd" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#fc6255"/>
    </marker>
    <radialGradient id="ad-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="510" fill="url(#ad-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">도메인(Domain) — 속성 하나의 값이 설 수 있는 범위를 미리 정해 둔다</text>

  <rect x="20" y="36" width="360" height="296" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="34" y="58" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">속성 하나 · 등급</text>
  <text x="34" y="74" style="fill:#9fb0c8;font-size:8.5px">컬럼에 어떤 값이 들어올 수 있는지 정해 둔 것이 도메인</text>

  <rect x="42" y="88" width="180" height="38" rx="7" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="132" y="105" text-anchor="middle" style="fill:#d3e9f2;font-size:10px;font-weight:700">등급  CHAR(1)</text>
  <text x="132" y="119" text-anchor="middle" style="fill:#9fb0c8;font-size:8px">속성(Attribute)</text>

  <line x1="132" y1="126" x2="132" y2="146" stroke="#8fd8ea" stroke-width="1.5" marker-end="url(#ad-ar)"/>

  <rect x="42" y="150" width="316" height="112" rx="10" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.7" stroke-width="1.4" stroke-dasharray="6 5"/>
  <text x="54" y="168" style="fill:#f7e39a;font-size:9.5px;font-weight:700">도메인 D(등급) = CHAR(1) × { 'A', 'B', 'C' }</text>

  <rect x="58" y="180" width="76" height="36" rx="6" fill="#f4d03f" fill-opacity="0.12" stroke="#f4d03f" stroke-opacity="0.7" stroke-width="1.1"/>
  <text x="96" y="203" text-anchor="middle" style="fill:#f7e39a;font-size:12px;font-weight:700">'A'</text>
  <rect x="144" y="180" width="76" height="36" rx="6" fill="#f4d03f" fill-opacity="0.12" stroke="#f4d03f" stroke-opacity="0.7" stroke-width="1.1"/>
  <text x="182" y="203" text-anchor="middle" style="fill:#f7e39a;font-size:12px;font-weight:700">'B'</text>
  <rect x="230" y="180" width="76" height="36" rx="6" fill="#f4d03f" fill-opacity="0.12" stroke="#f4d03f" stroke-opacity="0.7" stroke-width="1.1"/>
  <text x="268" y="203" text-anchor="middle" style="fill:#f7e39a;font-size:12px;font-weight:700">'C'</text>

  <text x="54" y="236" style="fill:#c3ccdf;font-size:8.5px">허용 값 목록 — 타입(문자형)과 길이(1자)가 함께 울타리를 이룬다</text>
  <text x="54" y="252" style="fill:#9fb0c8;font-size:8px">'A' · 'B' · 'C' 셋만 값이 될 수 있다</text>

  <rect x="150" y="276" width="48" height="28" rx="6" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.7" stroke-width="1.2"/>
  <text x="174" y="295" text-anchor="middle" style="fill:#ff9b91;font-size:12px;font-weight:700">'D'</text>
  <line x1="174" y1="276" x2="174" y2="266" stroke="#fc6255" stroke-width="1.5" marker-end="url(#ad-rd)"/>
  <line x1="166" y1="270" x2="182" y2="262" stroke="#fc6255" stroke-width="2.2"/>
  <text x="210" y="288" style="fill:#ff9b91;font-size:8.5px;font-weight:700">울타리 밖 값 → 도메인 위반</text>
  <text x="210" y="302" style="fill:#c3ccdf;font-size:8px">허용 목록에 없어 컬럼에 들어오지 못한다</text>

  <text x="34" y="322" style="fill:#9fb0c8;font-size:8px">※ NULL 은 값이 아니라 '값이 없음' — 별도로 NOT NULL 제약이 정한다</text>

  <rect x="396" y="36" width="344" height="296" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="410" y="58" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">이름이 비슷한 네 가지 — 묻는 질문이 다르다</text>

  <rect x="408" y="70" width="320" height="50" rx="7" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="420" y="88" style="fill:#d3e9f2;font-size:9.5px;font-weight:700">인스턴스 Instance — 엔터티의 한 건(행)</text>
  <text x="420" y="106" style="fill:#c3ccdf;font-size:8.5px">예: 고객 'C001 김철수' 한 명</text>

  <rect x="408" y="126" width="320" height="50" rx="7" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="420" y="144" style="fill:#d3e9f2;font-size:9.5px;font-weight:700">카디널리티 Cardinality — 상대가 몇 개와 대응하나</text>
  <text x="420" y="162" style="fill:#c3ccdf;font-size:8.5px">예: 고객 1명 ↔ 주문 여러 건 → 1:M</text>

  <rect x="408" y="182" width="320" height="50" rx="7" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="420" y="200" style="fill:#d3e9f2;font-size:9.5px;font-weight:700">옵셔널리티 Optionality — 반드시 있어야 하나</text>
  <text x="420" y="218" style="fill:#c3ccdf;font-size:8.5px">예: 주문 없는 고객도 허용 → 선택(Optional)</text>

  <rect x="408" y="238" width="320" height="62" rx="7" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="420" y="257" style="fill:#b9dcab;font-size:9.5px;font-weight:700">도메인 Domain — 속성 값의 범위</text>
  <text x="718" y="257" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">정답</text>
  <text x="420" y="275" style="fill:#c3ccdf;font-size:8.5px">데이터 타입 · 길이 · 허용 값 목록으로 정한다</text>
  <text x="420" y="291" style="fill:#c3ccdf;font-size:8.5px">예: 등급은 'A' · 'B' · 'C' 중 하나</text>

  <text x="410" y="320" style="fill:#9fb0c8;font-size:8px">관계의 차수(Degree) = 관계에 참여하는 엔터티의 수 (2개면 이항 관계)</text>

  <rect x="20" y="346" width="171" height="70" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="367" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">① 인스턴스</text>
  <text x="34" y="385" style="fill:#c3ccdf;font-size:8.5px">엔터티의 실제 한 건</text>
  <text x="34" y="400" style="fill:#c3ccdf;font-size:8.5px">예: 고객 한 명</text>

  <rect x="203" y="346" width="171" height="70" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="217" y="367" style="fill:#b9dcab;font-size:10.5px;font-weight:700">② 도메인(Domain)</text>
  <text x="360" y="367" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">정답</text>
  <text x="217" y="385" style="fill:#c3ccdf;font-size:8.5px">속성 값의 범위</text>
  <text x="217" y="400" style="fill:#c3ccdf;font-size:8.5px">타입·길이·허용 값</text>

  <rect x="386" y="346" width="171" height="70" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="367" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">③ 카디널리티</text>
  <text x="400" y="385" style="fill:#c3ccdf;font-size:8.5px">상대 인스턴스의 수</text>
  <text x="400" y="400" style="fill:#c3ccdf;font-size:8.5px">1:1 · 1:M · M:N</text>

  <rect x="569" y="346" width="171" height="70" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="367" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">④ 옵셔널리티</text>
  <text x="583" y="385" style="fill:#c3ccdf;font-size:8.5px">상대가 반드시 있어야 하나</text>
  <text x="583" y="400" style="fill:#c3ccdf;font-size:8.5px">필수 · 선택</text>

  <rect x="20" y="430" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="457" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ② 도메인 — 속성이 가질 수 있는 값의 범위를 타입·길이·허용 값으로 정해 둔 것</text>
  <text x="380" y="494" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① 인스턴스 ✕ · ② 도메인 ○ (정답) · ③ 카디널리티 ✕ · ④ 옵셔널리티 ✕</text>
</svg>
<figcaption>그림 1 — <code>등급</code> 컬럼 아래의 노란 점선 울타리가 <b>도메인</b>이다. 타입·길이·허용 값 목록이 값의 범위를 정하고, <code>'D'</code> 처럼 목록 밖의 값은 들어오지 못한다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#f4d03f"></i><b>도메인 — 값의 울타리</b> 데이터 타입, 길이, 허용 값 목록이 속성 하나의 값 범위를 정한다.</li>
<li><i style="--c:#fc6255"></i><b>도메인 위반</b> 허용 값 목록 밖의 값은 컬럼에 들어오지 못한다.</li>
<li><i style="--c:#83c167"></i><b>정답 ② 도메인</b> "데이터 타입, 길이, 허용되는 값 목록" 이 도메인의 정의다.</li>
</ul>
:::

::: explain 네 단계로 따라가기
## 1단계 — 속성과 도메인: 컬럼과 그 아래 울타리

**속성(Attribute)** 은 업무에서 관리하려는 인스턴스의 성질을 나타내는 가장 작은 데이터 단위다. 고객 엔터티의 `고객명`, `등급`, `가입일` 이 모두 속성이다. 속성 하나는 **하나의 값**만 가진다 — 그래서 `등급` 컬럼에는 `'A'` 하나만, `고객명` 에는 한 사람의 이름 하나만 들어간다.

그 컬럼에 **어떤 값이 들어올 수 있는지**를 미리 정해 둔 것이 **도메인(Domain)** 이다.

| 구성 요소 | 하는 일 | 예 (`등급` 속성) |
| --- | --- | --- |
| 데이터 타입 | 값의 종류를 정한다 | 문자형 `CHAR` |
| 길이 | 값이 차지하는 길이를 정한다 | `1` 자 |
| 허용 값 목록 | 실제로 허용되는 값의 집합 | `'A'`, `'B'`, `'C'` |
| 형식·제약 | 값이 지켜야 하는 모양·범위 | `CHECK` 조건 등 |

::: formula
$$D(\text{등급}) = \{\, x \in \text{CHAR}(1) : x \in \{\text{'A'}, \text{'B'}, \text{'C'}\} \,\}$$
:::

이 울타리 안에 있는 값만 속성 값이 될 수 있다. 값 하나하나가 아니라 **후보 전체의 범위**를 정해 둔다는 점이 핵심이다.

## 2단계 — 도메인은 데이터 타입 하나가 아니다

"도메인 = 데이터 타입"이라고 기억하면 함정에 빠진다. `CHAR(1)` 은 "한 글자 문자"라는 **형식**만 말할 뿐, `'D'` 나 `'Z'` 가 들어오는 것은 막지 못한다. 도메인은 **타입 + 길이 + 허용 값(과 형식)** 을 모두 묶은 범위다.

```sql
CREATE TABLE 고객 (
  고객번호  NUMBER(8)    PRIMARY KEY,
  고객명    VARCHAR2(20) NOT NULL,                       -- 타입·길이
  등급      CHAR(1)      CHECK (등급 IN ('A','B','C')),  -- 허용 값 목록
  가입일    DATE                                         -- 날짜 형식
);
```

표준 SQL에는 재사용 가능한 도메인을 만드는 `CREATE DOMAIN` 문도 있다(PostgreSQL 등에서 지원).

```sql
CREATE DOMAIN 등급코드 AS CHAR(1)
  CHECK (VALUE IN ('A', 'B', 'C'));
```

문법은 달라도 하는 일은 같다 — **한 속성의 값 세계를 미리 잘라 두는 것**이다.

::: trap "도메인이 NULL 허용 여부까지 정한다"
`NULL` 은 도메인 $D$ 안의 값이 아니라 "**값이 없음**"을 나타내는 특별한 표지다. 도메인은 값의 범위를 정하고, `NULL` 을 허용할지는 `NOT NULL` 제약이 따로 정한다. "도메인에 NULL 이 포함된다/안 된다"는 문장은 정확하지 않다.
:::

::: trap "타입만 맞으면 도메인 안이다"
`이름 VARCHAR2(20)` 에 21자를 넣으면 타입은 문자형으로 같지만 **길이 조건**을 벗어난 값이다. `등급 CHAR(1)` 에 `'D'` 를 넣으면 타입과 길이는 맞지만 **허용 값 목록**을 벗어났다. 어느 하나라도 어기면 도메인 위반이다 — 정리하면 $x \in D(\text{등급})$ 인 값만 저장되고, $x \notin D(\text{등급})$ 인 값은 거부된다.
:::

## 3단계 — 헷갈리는 세 단어와 나란히 놓는다

| 용어 | 묻는 질문 | 답의 모양 | 이 표에서 |
| --- | --- | --- | --- |
| **인스턴스(Instance)** | 엔터티의 실제 데이터는? | 한 건(행) | 고객 `C001 김철수` 한 명 |
| **카디널리티(Cardinality)** | 한 인스턴스가 상대 인스턴스 **몇 개**와 대응하나? | 1:1 · 1:M · M:N | 고객 한 명은 주문 여러 건 → 1:M |
| **옵셔널리티(Optionality)** | 상대 인스턴스가 **반드시** 있어야 하나? | 필수(Mandatory) / 선택(Optional) | 주문 없는 고객도 허용 → 선택 |
| **도메인(Domain)** | 속성이 가질 수 있는 **값의 범위**는? | 타입 · 길이 · 허용 값 | 등급은 `'A'`, `'B'`, `'C'` 중 하나 |

::: note 관계 차수(Degree)도 이름이 비슷하다
관계에 참여하는 엔터티의 수가 **차수(Degree)**(둘이면 이항 관계), 한 인스턴스에 대응하는 상대 인스턴스의 수가 **카디널리티(Cardinality)**, 대응이 비어도 되는지가 **옵셔널리티(Optionality)** 다. 세 단어가 모두 "관계" 쪽 용어라서 **도메인(속성 값의 범위)** 과 섞이지 않게 구분해 둔다.
:::

::: formula
$$\underbrace{\text{속성 값의 범위}}_{\text{도메인}} \;\neq\; \underbrace{\text{실제 데이터 한 건}}_{\text{인스턴스}} \;\neq\; \underbrace{\text{상대 몇 개} \cdot \text{필수/선택}}_{\text{카디널리티} \cdot \text{옵셔널리티}}$$
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 인스턴스(Instance) | **X** | 엔터티의 실제 한 건(행)이다. 값의 범위가 아니다 |
| ② **도메인(Domain)** | **O → 정답** | 속성이 가질 수 있는 값의 범위 — 데이터 타입, 길이, 허용 값 목록 |
| ③ 카디널리티(Cardinality) | **X** | 관계에서 한 인스턴스에 대응하는 상대 인스턴스의 수(1:1, 1:M, M:N)다 |
| ④ 옵셔널리티(Optionality) | **X** | 관계에서 상대 엔터티가 반드시 있어야 하는지(필수/선택)를 나타낸다 |

문제 문장의 "데이터 타입, 길이, 허용되는 값 목록" 세 단어가 모두 도메인의 정의에 들어 있다. 정답은 ②다.

::: note 한 줄 판별
**"속성 값의 울타리 = 도메인 · 엔터티의 한 건 = 인스턴스 · 상대 몇 개 = 카디널리티 · 반드시 있어야 하나 = 옵셔널리티."**
:::

::: note 함께 보기
- [「현장에서 오는 속성, 설계자가 붙이는 속성, 계산해 나오는 속성 — 기본·설계·파생 속성」](/posts/2026-12-23-basic-designed-derived-attributes/) — 속성을 값이 생기는 방식으로 나누기
- [「열쇠에 빈칸은 없다 — 주식별자의 네 가지 특징과 존재성(Not Null)」](/posts/2026-12-22-primary-identifier-traits/) — 속성 중에서 키가 되는 것의 조건
- [「긴 열쇠를 번호표 하나로 — 인조식별자, 바꾸면 얻는 것과 잃는 것」](/posts/2026-12-20-surrogate-identifier/) — 속성 값으로 키를 삼는 문제
:::
:::

::: practice 같은 함정, 다른 옷
학생 테이블의 `성적` 컬럼은 값이 `'A'`, `'B'`, `'C'` 뿐이고, `이름` 컬럼은 최대 20자의 문자열이다. 이 테이블의 도메인에 대한 설명으로 **옳지 않은** 것은?

::: choices
`성적` 속성의 도메인은 문자형 길이 1, 허용 값 목록 `{'A','B','C'}` 로 정의된다.
`이름` 컬럼에 21자 문자열을 넣는 것은 도메인의 길이 조건을 벗어난 값이다.
관계에서 상대 엔터티가 반드시 있어야 하는지(필수/선택)도 도메인이 정한다.
`성적` 컬럼에 `'D'` 를 넣으면 허용 값 목록에 없으므로 도메인을 벗어난 값이다.
:::

::: answer 정답 3번 · 풀이
**관계에서 상대 엔터티가 반드시 있어야 하는지(필수/선택)도 도메인이 정한다** — 이것은 도메인이 아니라 **옵셔널리티(Optionality)** 다.

도메인은 **속성 하나**가 가질 수 있는 값의 범위다. 어느 엔터티와 어떤 관계로 이어지는지, 상대 인스턴스가 반드시 있어야 하는지는 관계의 성질(옵셔널리티)이지 속성 값의 범위가 아니다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 성적 = CHAR(1) + {'A','B','C'} | **O** | 타입·길이·허용 값 목록을 모두 합친 도메인이다 |
| ② 이름 21자 → 길이 조건 위반 | **O** | 최대 20자라는 도메인의 길이를 넘는다 |
| ③ **필수/선택도 도메인이 정한다** | **✕ → 정답** | 필수/선택은 관계의 **옵셔널리티**다. 도메인은 값의 범위만 정한다 |
| ④ 성적 'D' → 허용 값 목록 위반 | **O** | 목록 밖의 값이므로 도메인을 벗어난다 |

| 궁금한 것 | 답하는 개념 |
| --- | --- |
| 어떤 값이 들어올 수 있나 | 도메인 |
| 한 건의 데이터가 무엇인가 | 인스턴스 |
| 상대가 몇 개와 이어지나 | 카디널리티 |
| 상대가 없어도 되나 | 옵셔널리티 |

::: note 출처
59회 SQLD 복원 기출에서 다룬 속성·도메인 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
