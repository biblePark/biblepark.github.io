---
title: "강의 상류에서 하류까지 — 기본·중심·행위, 엔터티가 태어나는 순서"
date: 2026-12-19
category: sqld
tags: [엔터티, 데이터 모델링, 기본 엔터티, 중심 엔터티, 행위 엔터티]
summary: "엔터티를 나누는 기준은 두 축이다. 생김새(유형·개념·사건)와 태어나는 시점(기본·중심·행위). 그중 발생 시점 분류를 강줄기 세 층으로 세우면 '원래부터 존재하고 부모 역할을 하는' 기본 엔터티, 기본에서 태어나 업무의 중심에 서는 중심 엔터티, 두 부모가 만나는 곳에서 이력으로 쌓이는 행위 엔터티가 한눈에 갈린다. 표준 분류에 없는 '유일 엔터티' 같은 함정도 함께 짚는다."
difficulty: 하
answer: 2
practice_answer: 3
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
업무에서 **원래부터 존재하는 정보**로서 다른 엔터티에 의존하지 않고 **독립적으로 존재**하며, 다른 엔터티의 **부모 역할**을 하는 엔터티는?

::: choices
유일 엔터티(Unique Entity)
기본 엔터티(키 엔터티)
중심 엔터티(Main Entity)
행위 엔터티(Active Entity)
:::
:::

::: diagram 샘에서 태어나 강 하류로 흐른다 — 상류·중류·하류 세 층
엔터티가 **어느 시점에 태어나는지**를 보면 세 갈래다. 물이 샘에서 솟아 흘러가듯, 다른 엔터티 없이 스스로 존재하는 **기본 엔터티**가 가장 위(상류)에 있고, 그것을 부모로 삼아 태어나는 **중심 엔터티**가 중류에, 두 부모가 합류하는 곳에서 태어나는 **행위 엔터티**가 하류에 있다. 아래로 갈수록 **의존이 깊어진다**.

<figure class="fig">
<svg viewBox="0 0 760 474" role="img" aria-labelledby="ent-t">
  <title id="ent-t">발생 시점에 따른 엔터티 분류를 강줄기 세 층으로 나타낸 도해. 상류의 기본 엔터티(고객·상품·부서)에서 중류의 중심 엔터티(주문·계약·출고)가 생기고, 하류의 행위 엔터티(주문상세·계약변경·출고이력)는 두 부모가 만나 만들어진다.</title>
  <defs>
    <marker id="ent-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <radialGradient id="ent-glow" cx="50%" cy="10%" r="75%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="474" fill="url(#ent-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">발생 시점 분류 — 엔터티는 태어나는 순서로 나뉜다</text>
  <rect x="24" y="40" width="712" height="112" rx="12" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="44" y="66" style="fill:#8fd8ea;font-size:15px;font-weight:700">상류 · 기본 엔터티</text>
  <text x="44" y="84" style="fill:#7c8aa8;font-size:9.5px">Key Entity</text>
  <text x="44" y="104" style="fill:#c3ccdf;font-size:11px">원래부터 존재 · 독립</text>
  <text x="44" y="122" style="fill:#c3ccdf;font-size:11px">다른 엔터티의 부모</text>
  <text x="240" y="70" style="fill:#7c8aa8;font-size:9px">예 · 스스로 솟는 샘</text>
  <rect x="240" y="76" width="120" height="42" rx="8" fill="#58c4dd" fill-opacity="0.13" stroke="#58c4dd" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="300" y="102" text-anchor="middle" style="fill:#d3e9f2;font-size:12.5px;font-weight:700">고객</text>
  <rect x="395" y="76" width="120" height="42" rx="8" fill="#58c4dd" fill-opacity="0.13" stroke="#58c4dd" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="455" y="102" text-anchor="middle" style="fill:#d3e9f2;font-size:12.5px;font-weight:700">상품</text>
  <rect x="550" y="76" width="120" height="42" rx="8" fill="#58c4dd" fill-opacity="0.13" stroke="#58c4dd" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="610" y="102" text-anchor="middle" style="fill:#d3e9f2;font-size:12.5px;font-weight:700">부서</text>
  <text x="455" y="140" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">다른 엔터티 없이도 존재 — 고유한 주식별자를 스스로 가진다</text>
  <line x1="300" y1="154" x2="300" y2="176" stroke="#7c8aa8" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#ent-ar)"/>
  <line x1="455" y1="154" x2="455" y2="176" stroke="#7c8aa8" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#ent-ar)"/>
  <line x1="610" y1="154" x2="610" y2="176" stroke="#7c8aa8" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#ent-ar)"/>
  <rect x="24" y="180" width="712" height="112" rx="12" fill="#83c167" fill-opacity="0.07" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="44" y="206" style="fill:#b9dcab;font-size:15px;font-weight:700">중류 · 중심 엔터티</text>
  <text x="44" y="224" style="fill:#7c8aa8;font-size:9.5px">Main Entity</text>
  <text x="44" y="244" style="fill:#c3ccdf;font-size:11px">기본 엔터티에서 발생</text>
  <text x="44" y="262" style="fill:#c3ccdf;font-size:11px">업무의 중심에 선다</text>
  <text x="240" y="210" style="fill:#7c8aa8;font-size:9px">예 · 기본이 있어야 태어난다</text>
  <rect x="240" y="216" width="120" height="42" rx="8" fill="#83c167" fill-opacity="0.13" stroke="#83c167" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="300" y="242" text-anchor="middle" style="fill:#dff0d7;font-size:12.5px;font-weight:700">주문</text>
  <rect x="395" y="216" width="120" height="42" rx="8" fill="#83c167" fill-opacity="0.13" stroke="#83c167" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="455" y="242" text-anchor="middle" style="fill:#dff0d7;font-size:12.5px;font-weight:700">계약</text>
  <rect x="550" y="216" width="120" height="42" rx="8" fill="#83c167" fill-opacity="0.13" stroke="#83c167" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="610" y="242" text-anchor="middle" style="fill:#dff0d7;font-size:12.5px;font-weight:700">출고</text>
  <text x="455" y="280" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">업무의 중심에서 많은 관계를 맺고, 행위 엔터티의 부모가 된다</text>
  <line x1="300" y1="294" x2="300" y2="316" stroke="#7c8aa8" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#ent-ar)"/>
  <line x1="455" y1="294" x2="455" y2="316" stroke="#7c8aa8" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#ent-ar)"/>
  <line x1="610" y1="294" x2="610" y2="316" stroke="#7c8aa8" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#ent-ar)"/>
  <rect x="24" y="320" width="712" height="120" rx="12" fill="#f4d03f" fill-opacity="0.08" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="44" y="346" style="fill:#f7e39a;font-size:15px;font-weight:700">하류 · 행위 엔터티</text>
  <text x="44" y="364" style="fill:#7c8aa8;font-size:9.5px">Active Entity</text>
  <text x="44" y="384" style="fill:#c3ccdf;font-size:11px">두 부모에서 발생</text>
  <text x="44" y="402" style="fill:#c3ccdf;font-size:11px">자주 바뀌고 이력이 쌓임</text>
  <text x="240" y="350" style="fill:#7c8aa8;font-size:9px">예 · 두 부모가 만나야 태어난다</text>
  <rect x="240" y="356" width="120" height="56" rx="8" fill="#f4d03f" fill-opacity="0.13" stroke="#f4d03f" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="300" y="378" text-anchor="middle" style="fill:#f7e39a;font-size:12.5px;font-weight:700">주문상세</text>
  <text x="300" y="397" text-anchor="middle" style="fill:#c3ccdf;font-size:9px">부모: 주문 · 상품</text>
  <rect x="395" y="356" width="120" height="56" rx="8" fill="#f4d03f" fill-opacity="0.13" stroke="#f4d03f" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="455" y="378" text-anchor="middle" style="fill:#f7e39a;font-size:12.5px;font-weight:700">계약변경</text>
  <text x="455" y="397" text-anchor="middle" style="fill:#c3ccdf;font-size:9px">부모: 계약 · 고객</text>
  <rect x="550" y="356" width="120" height="56" rx="8" fill="#f4d03f" fill-opacity="0.13" stroke="#f4d03f" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="610" y="378" text-anchor="middle" style="fill:#f7e39a;font-size:12.5px;font-weight:700">출고이력</text>
  <text x="610" y="397" text-anchor="middle" style="fill:#c3ccdf;font-size:9px">부모: 출고 · 사원</text>
  <text x="455" y="430" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">이력·변동이 잦고 데이터 양이 가장 빠르게 늘어난다</text>
  <line x1="704" y1="60" x2="704" y2="428" stroke="#7c8aa8" stroke-width="1.3" stroke-dasharray="5 3" marker-end="url(#ent-ar)"/>
  <text x="721" y="244" transform="rotate(90 721 244)" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">의존이 깊어진다</text>
  <text x="380" y="460" text-anchor="middle" style="fill:#7c8aa8;font-size:10.5px">발생 시점 분류는 기본 → 중심 → 행위 셋뿐 — '유일 엔터티'라는 칸은 없다</text>
</svg>
<figcaption>그림 1 — 물은 위에서 아래로만 흐른다. 기본이 먼저 있고, 중심이 그다음, 행위는 부모가 둘 이상 있어야 태어난다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>기본 엔터티</b> 업무에 원래부터 존재한다. 독립적이며 다른 엔터티의 부모가 된다.</li>
<li><i style="--c:#83c167"></i><b>중심 엔터티</b> 기본 엔터티에서 발생해 업무의 중심에 선다.</li>
<li><i style="--c:#f4d03f"></i><b>행위 엔터티</b> 두 개 이상의 부모에서 발생하고 이력이 자주 쌓인다.</li>
</ul>

그림 1의 하류 상자에는 부모가 두 개씩 적혀 있다. `주문상세`는 주문과 상품이 있어야 행이 생기고, `계약변경`은 계약과 고객이 있어야 생긴다. 반면 맨 위 `고객`·`상품`·`부서`는 **다른 상자 없이도 존재**한다. 문제가 말한 "원래부터 존재 · 독립 · 부모 역할" 세 조건이 모두 가리키는 곳은 맨 위층이다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 분류의 두 축을 나란히 놓는다

엔터티 분류에는 서로 다른 두 기준이 있다. 하나는 **유·무형**(생김새)이고, 다른 하나는 **발생 시점**(태어나는 때)이다. 시험에서 섞어 내는 이유가 바로 여기에 있다.

| 기준 | 분류 | 판단 질문 |
| --- | --- | --- |
| 유·무형 | 유형 · 개념 · 사건 | 물리적 형태가 있는가, 업무를 수행하며 생기는 사건인가 |
| **발생 시점** | **기본 · 중심 · 행위** | 다른 엔터티 없이 혼자 존재할 수 있는가, 부모가 몇 개인가 |

오늘의 문제가 묻는 것은 **발생 시점** 분류다.

| 분류 | 태어나는 때 | 부모 | 교재 예시 |
| --- | --- | --- | --- |
| **기본 엔터티** (키 엔터티, Key) | 업무에 원래부터 존재 | 없다 — 스스로 존재 | 고객, 상품, 부서, 사원 |
| **중심 엔터티** (Main) | 기본 엔터티로부터 발생 | 기본 | 주문, 계약, 매출, 청구 |
| **행위 엔터티** (Active) | 두 개 이상의 부모에서 발생 | 중심·기본 등 둘 이상 | 주문상세, 계약변경내역, 출고이력 |

기본 엔터티는 **자기 주식별자를 스스로 가진다**. 중심·행위 엔터티는 부모의 주식별자를 물려받아 자기 식별자의 일부로 쓴다.

## 2단계 — 구조로 확인하기: 부모의 키가 자식의 키가 된다

말로만 외우면 금방 섞인다. 실제 테이블 구조로 옮기면 "두 부모"라는 말이 곧 **복합 기본키**로 보인다.

```sql
CREATE TABLE 주문상세 (
  주문번호  CHAR(10) NOT NULL,   -- 부모 1: 주문(중심 엔터티)
  상품번호  CHAR(8)  NOT NULL,   -- 부모 2: 상품(기본 엔터티)
  수량      INTEGER  NOT NULL,
  PRIMARY KEY (주문번호, 상품번호),
  FOREIGN KEY (주문번호) REFERENCES 주문 (주문번호),
  FOREIGN KEY (상품번호) REFERENCES 상품 (상품번호)
);
```

- `PRIMARY KEY (주문번호, 상품번호)` — 두 부모의 키를 합친 것만이 `주문상세`의 한 행을 유일하게 가리킨다. 행위 엔터티의 전형이다.
- `FOREIGN KEY` 두 줄 — 부모가 없으면 자식 행을 넣을 수 없다. SQLite에서 실행해 존재하지 않는 주문번호로 `INSERT`하면 `FOREIGN KEY constraint failed`로 막히는 것을 확인했다.
- 반면 `고객`은 `고객번호` 하나로 자기 행을 구분하고, 다른 테이블을 참조하지 않는다. 기본 엔터티의 모습이다.

::: formula
$$\text{PK}(\text{주문상세}) \;=\; \text{PK}(\text{주문}) \;\cup\; \text{PK}(\text{상품}) \;=\; \{\text{주문번호},\ \text{상품번호}\}$$
행위 엔터티의 기본키는 부모들의 주식별자를 합친 것이다 — 부모가 둘이라는 말이 키 모양으로 드러난다.
:::

관계의 방향도 함께 본다.

| 관계 | 예 | 누가 부모인가 |
| --- | --- | --- |
| 고객 1 : N 주문 | 한 고객이 여러 주문 | 고객(기본) → 주문(중심) |
| 주문 1 : N 주문상세 | 한 주문에 여러 상품 | 주문(중심) → 주문상세(행위) |
| 상품 1 : N 주문상세 | 한 상품이 여러 주문에 등장 | 상품(기본) → 주문상세(행위) |

## 3단계 — 헷갈리는 경계 세 곳

::: trap '유일 엔터티'는 표준 분류에 없다
발생 시점 분류는 **기본·중심·행위** 셋뿐이다. '유일 엔터티(Unique Entity)'는 교재 분류에 없는 이름으로, 보기를 네 개 채우려고 끼워 넣은 오답용 그물이다. 어디서 들어 본 듯한 '유형'과 글자가 비슷해 눈에 걸리지만, 유형 엔터티는 **유·무형** 축의 분류이고 **발생 시점** 축의 정답이 될 수 없다.
:::

::: trap 기본 엔터티와 유형 엔터티는 다른 축이다
사원은 **유형 엔터티**(물리적 형태가 있다)이면서 동시에 **기본 엔터티**(원래부터 존재하고 부모가 된다)다. 두 분류는 서로 배타적이지 않다. 문제가 "발생 시점" 또는 "원래부터 존재·독립·부모"를 말하면 유형·개념·사건은 후보에서 지운다.
:::

::: trap 중심과 행위는 '부모의 수'로 갈린다
둘 다 다른 엔터티에서 생기지만, 중심 엔터티는 **기본 엔터티로부터** 발생해 업무의 중심에 서고(주문·계약·청구), 행위 엔터티는 **두 개 이상의 부모**에게서 발생해 이력·변동으로 쌓인다(주문상세·계약변경내역·출고이력). 문제에 "두 개 이상", "이력", "자주 바뀐다"가 보이면 행위 엔터티다.
:::

::: note 행위 엔터티는 뒤늦게 드러난다
행위 엔터티는 개념 설계 초기에는 잘 보이지 않고, 프로세스와 상관 모델링을 하거나 상세 설계로 내려갈 때 도출되는 경우가 많다. 그래서 "처음부터 보이던 엔터티"라는 이유로 중심 엔터티를 고르면 틀린다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 유일 엔터티(Unique Entity) | **X** | 표준 발생 시점 분류에 없는 이름 |
| ② **기본 엔터티(키 엔터티)** | **O** | 원래부터 존재 · 독립 · 다른 엔터티의 부모 → **정답** |
| ③ 중심 엔터티(Main Entity) | **X** | 기본 엔터티로부터 발생해 업무의 중심에 선다 |
| ④ 행위 엔터티(Active Entity) | **X** | 두 개 이상의 부모에서 발생하고 이력이 쌓인다 |

세 조건을 하나씩 대입해 보면 ②만 모든 조건을 만족한다. ③은 "기본 엔터티로부터 발생"이라 독립이라는 조건에서 어긋나고, ④는 "두 개 이상의 부모"라 부모 역할이라는 조건에서 어긋난다.

::: note 한 줄 판별
**"원래부터·독립·부모 → 기본 / 기본에서·업무의 중심 → 중심 / 두 부모·이력 → 행위."** 이 세 줄만 떠올리면 보기 이름이 바뀌어도 흔들리지 않는다.
:::
:::

::: practice 같은 함정, 다른 옷
주문이 들어올 때마다 그 안에 담긴 상품별 수량과 금액이 `주문상세` 테이블에 기록되고, 행이 계속 쌓여 간다. **발생 시점에 따른 분류**에서 `주문상세`에 해당하는 것은?

::: choices
기본 엔터티 — 다른 엔터티 없이 독립적으로 존재한다
중심 엔터티 — 하나의 기본 엔터티에서 발생해 업무의 중심이 된다
행위 엔터티 — 두 개 이상의 부모에서 발생하고 이력이 쌓인다
개념 엔터티 — 물리적 형태 없이 개념적으로만 존재한다
:::

::: answer 정답 3번 · 풀이
**행위 엔터티** — 두 개 이상의 부모(주문·상품)에서 발생하고, 거래마다 이력이 쌓인다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 기본 | X | 주문과 상품 두 부모가 있어야 행이 생긴다 — 독립이 아니다 |
| ② 중심 | X | 주문이 중심 엔터티이고, `주문상세`는 그 주문에 딸려 생기는 상세 기록이다 |
| ③ **행위** | **O** | 부모가 둘(주문·상품)이고, 거래마다 행이 누적된다 |
| ④ 개념 | X | 유·무형 축의 분류이며, 문제가 물은 '발생 시점' 축의 답이 아니다 |

①~③은 모두 발생 시점 축의 분류다. `주문상세`의 기본키가 `(주문번호, 상품번호)`인 것처럼 **두 부모의 키를 이어받는** 구조라면 행위 엔터티로 봐도 틀림없다. ④ 개념 엔터티는 형태가 없는 정보(조직, 보험상품 등)를 가리키는 유·무형 축의 분류로, 축 자체가 다르다.

| 분류 | 부모 수 | 예시 |
| --- | --- | --- |
| 기본 | 0 (스스로 존재) | 고객, 상품, 부서 |
| 중심 | 1 이상(기본) | 주문, 계약, 출고 |
| 행위 | **2 이상** | 주문상세, 계약변경, 출고이력 |
:::

::: note 출처
63회 SQLD 복원 기출에서 다룬 엔터티 분류(발생 시점) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·DDL은 새로 만들었습니다. `CREATE TABLE` 예시는 SQLite에서 실행해 복합 기본키와 외래키 제약이 동작하는지 확인했습니다.
:::
:::
