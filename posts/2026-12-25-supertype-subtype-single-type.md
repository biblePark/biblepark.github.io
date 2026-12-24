---
title: "여러 서브타입을 한 상자에 — Single Type 변환과 세 가지 방법"
date: 2026-12-25
category: sqld
tags: [슈퍼타입, 서브타입, Single Type, OneToOne Type, Plus Type, 데이터 모델링]
summary: "논리 모델의 사원·정규직·계약직·인턴을 관계형 DBMS 테이블로 옮겨야 한다. 상속이 없는 DBMS에서 슈퍼타입과 서브타입을 접는 방법은 세 가지 — OneToOne·Plus·Single Type이다. 슈퍼타입과 모든 서브타입을 하나의 테이블로 합치고 구분 컬럼을 두는 Single Type을 중심으로, 세 방식의 테이블 수·조인·NULL·유리한 트랜잭션과 NULL 비율 계산까지 검산한다."
difficulty: 상
answer: 3
practice_answer: 2
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
물리 데이터 모델링에서 슈퍼타입 `사원` 아래의 서브타입 `정규직`(`연봉`), `계약직`(`계약종료일`), `인턴`(`지도사원`)을 테이블로 옮긴다. 슈퍼타입과 모든 서브타입의 속성을 한 테이블에 모으고, 어느 서브타입의 행인지 구분할 수 있는 컬럼을 두는 변환 방식은?

::: choices
OneToOne Type
Plus Type
Single Type
Partition Type
:::
:::

::: diagram 세 개의 상자가 하나의 표가 된다
논리 모델에서 `사원` 은 사번·이름·입사일처럼 **모든 사원이 공유하는 속성**만 가진다. `정규직`·`계약직`·`인턴` 은 사원을 상속받아 **자기에게만 있는 속성**(연봉, 계약종료일, 지도사원)을 하나씩 얹는다. 문제는 관계형 DBMS에 이 상속이 없다는 것이다. 그래서 물리 테이블로 옮길 때 **어느 쪽을 기준으로 접을 것인가**를 정해야 한다 — 그림 1의 왼쪽이 논리 모델, 오른쪽이 이번 문제의 방식인 **Single Type**이다. 정답은 ③.

<figure class="fig">
<svg viewBox="0 0 760 500" role="img" aria-labelledby="st-t">
  <title id="st-t">슈퍼타입/서브타입 변환 도해. 왼쪽은 공통 속성 사번·이름·입사일을 가진 슈퍼타입 사원 아래에 정규직(연봉), 계약직(계약종료일), 인턴(지도사원) 서브타입이 상속으로 연결된 논리 모델이다. 오른쪽은 이를 하나의 사원 테이블로 합친 Single Type으로, 공통 컬럼과 세 서브타입의 컬럼을 모두 두고 구분 컬럼으로 유형을 가른다. 각 행은 자기 유형의 컬럼만 채우고 나머지는 NULL이다. 아래 네 카드에서 3번 Single Type이 정답이다.</title>
  <defs>
    <marker id="st-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#f4d03f"/>
    </marker>
    <radialGradient id="st-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="500" fill="url(#st-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">논리 모델(슈퍼/서브타입) → 물리 모델: 하나의 테이블 + 구분 컬럼</text>

  <rect x="20" y="42" width="340" height="270" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="36" y="64" style="fill:#8fd8ea;font-size:12px;font-weight:700">① 논리 모델 — 슈퍼타입 / 서브타입</text>
  <text x="36" y="80" style="fill:#9fb0c8;font-size:9px">공통은 위로, 유형마다 다른 속성은 아래로</text>

  <rect x="48" y="92" width="284" height="64" rx="7" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="60" y="110" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">사원 (슈퍼타입)</text>
  <line x1="56" y1="116" x2="324" y2="116" stroke="#58c4dd" stroke-opacity="0.35" stroke-width="1"/>
  <text x="60" y="132" style="fill:#7c8aa8;font-size:8.5px">사번 (PK)</text>
  <text x="140" y="132" style="fill:#7c8aa8;font-size:8.5px">이름</text>
  <text x="210" y="132" style="fill:#7c8aa8;font-size:8.5px">입사일</text>
  <text x="60" y="148" style="fill:#c3ccdf;font-size:8.5px">공통 속성 — 모든 서브타입이 상속받는다</text>

  <line x1="190" y1="156" x2="80" y2="196" stroke="#7c8aa8" stroke-width="1.4"/>
  <line x1="190" y1="156" x2="192" y2="196" stroke="#7c8aa8" stroke-width="1.4"/>
  <line x1="190" y1="156" x2="304" y2="196" stroke="#7c8aa8" stroke-width="1.4"/>
  <text x="196" y="180" style="fill:#7c8aa8;font-size:8px">is-a</text>

  <rect x="30" y="196" width="100" height="76" rx="7" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="80" y="216" text-anchor="middle" style="fill:#d3e9f2;font-size:10px;font-weight:700">정규직</text>
  <line x1="38" y1="223" x2="122" y2="223" stroke="#58c4dd" stroke-opacity="0.3" stroke-width="1"/>
  <text x="80" y="241" text-anchor="middle" style="fill:#7c8aa8;font-size:8px">고유 속성</text>
  <text x="80" y="258" text-anchor="middle" style="fill:#9fe4f5;font-size:9.5px">연봉</text>

  <rect x="142" y="196" width="100" height="76" rx="7" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="192" y="216" text-anchor="middle" style="fill:#d3e9f2;font-size:10px;font-weight:700">계약직</text>
  <line x1="150" y1="223" x2="234" y2="223" stroke="#58c4dd" stroke-opacity="0.3" stroke-width="1"/>
  <text x="192" y="241" text-anchor="middle" style="fill:#7c8aa8;font-size:8px">고유 속성</text>
  <text x="192" y="258" text-anchor="middle" style="fill:#9fe4f5;font-size:9.5px">계약종료일</text>

  <rect x="254" y="196" width="100" height="76" rx="7" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="304" y="216" text-anchor="middle" style="fill:#d3e9f2;font-size:10px;font-weight:700">인턴</text>
  <line x1="262" y1="223" x2="346" y2="223" stroke="#58c4dd" stroke-opacity="0.3" stroke-width="1"/>
  <text x="304" y="241" text-anchor="middle" style="fill:#7c8aa8;font-size:8px">고유 속성</text>
  <text x="304" y="258" text-anchor="middle" style="fill:#9fe4f5;font-size:9.5px">지도사원</text>

  <text x="36" y="294" style="fill:#9fb0c8;font-size:8.5px">관계형 DBMS에는 상속이 없다 → 변환 방식을 골라야 한다</text>

  <line x1="362" y1="172" x2="396" y2="172" stroke="#f4d03f" stroke-width="1.6" marker-end="url(#st-ar)"/>
  <text x="379" y="160" text-anchor="middle" style="fill:#f4d03f;font-size:7.5px;font-weight:700">Single</text>
  <text x="379" y="188" text-anchor="middle" style="fill:#f4d03f;font-size:7.5px;font-weight:700">Type</text>

  <rect x="400" y="42" width="340" height="270" rx="12" fill="#f4d03f" fill-opacity="0.04" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.3"/>
  <text x="416" y="64" style="fill:#f7e39a;font-size:12px;font-weight:700">② 물리 모델 — Single Type 테이블 하나</text>
  <text x="416" y="80" style="fill:#9fb0c8;font-size:9px">서브타입 속성을 모두 모으고 구분 컬럼으로 유형을 가른다</text>

  <rect x="410" y="92" width="320" height="150" rx="7" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="422" y="110" style="fill:#f7e39a;font-size:10.5px;font-weight:700">사원</text>
  <text x="570" y="110" text-anchor="middle" style="fill:#f4d03f;font-size:8.5px;font-weight:700">구분 컬럼</text>
  <rect x="546" y="120" width="44" height="104" rx="5" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1" stroke-dasharray="4 4"/>

  <text x="422" y="136" style="fill:#7c8aa8;font-size:8.5px">사번</text>
  <text x="456" y="136" style="fill:#7c8aa8;font-size:8.5px">이름</text>
  <text x="486" y="136" style="fill:#7c8aa8;font-size:8.5px">입사일</text>
  <text x="551" y="136" style="fill:#f4d03f;font-size:8.5px">구분</text>
  <text x="598" y="136" style="fill:#7c8aa8;font-size:8.5px">연봉</text>
  <text x="640" y="136" style="fill:#7c8aa8;font-size:8.5px">계약종료</text>
  <text x="688" y="136" style="fill:#7c8aa8;font-size:8.5px">지도사원</text>
  <line x1="418" y1="143" x2="722" y2="143" stroke="#f4d03f" stroke-opacity="0.3" stroke-width="1"/>

  <text x="422" y="162" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">E01</text>
  <text x="456" y="162" style="fill:#d3e9f2;font-size:8.5px">김</text>
  <text x="486" y="162" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">2021-03</text>
  <text x="551" y="162" style="fill:#f4d03f;font-size:8.5px">정규직</text>
  <text x="598" y="162" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">5200</text>
  <text x="640" y="162" style="fill:#7c8aa8;font-size:8.5px;font-family:ui-monospace,monospace">NULL</text>
  <text x="688" y="162" style="fill:#7c8aa8;font-size:8.5px;font-family:ui-monospace,monospace">NULL</text>

  <text x="422" y="188" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">E02</text>
  <text x="456" y="188" style="fill:#d3e9f2;font-size:8.5px">이</text>
  <text x="486" y="188" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">2024-02</text>
  <text x="551" y="188" style="fill:#f4d03f;font-size:8.5px">계약직</text>
  <text x="598" y="188" style="fill:#7c8aa8;font-size:8.5px;font-family:ui-monospace,monospace">NULL</text>
  <text x="640" y="188" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">2026-12</text>
  <text x="688" y="188" style="fill:#7c8aa8;font-size:8.5px;font-family:ui-monospace,monospace">NULL</text>

  <text x="422" y="214" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">E03</text>
  <text x="456" y="214" style="fill:#d3e9f2;font-size:8.5px">박</text>
  <text x="486" y="214" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">2025-07</text>
  <text x="551" y="214" style="fill:#f4d03f;font-size:8.5px">인턴</text>
  <text x="598" y="214" style="fill:#7c8aa8;font-size:8.5px;font-family:ui-monospace,monospace">NULL</text>
  <text x="640" y="214" style="fill:#7c8aa8;font-size:8.5px;font-family:ui-monospace,monospace">NULL</text>
  <text x="688" y="214" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">E01</text>

  <text x="416" y="262" style="fill:#c3ccdf;font-size:8.5px">· 조인 없음 — 한 테이블에서 정규직·계약직·인턴을 모두 읽는다</text>
  <text x="416" y="278" style="fill:#c3ccdf;font-size:8.5px">· 서브타입 컬럼이 한곳에 모여 NULL 셀이 늘어난다</text>
  <text x="416" y="294" style="fill:#c3ccdf;font-size:8.5px">· 이 행이 어느 서브타입인지는 구분 컬럼 값이 가린다</text>

  <rect x="20" y="336" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="358" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">① OneToOne Type</text>
  <text x="34" y="378" style="fill:#c3ccdf;font-size:9px">슈퍼·서브 각각 별도 테이블</text>
  <text x="34" y="394" style="fill:#c3ccdf;font-size:9px">1:1 연결 · 조인 많음 · NULL 적음</text>

  <rect x="203" y="336" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="217" y="358" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">② Plus Type</text>
  <text x="217" y="378" style="fill:#c3ccdf;font-size:9px">서브타입마다 슈퍼+서브 합침</text>
  <text x="217" y="394" style="fill:#c3ccdf;font-size:9px">테이블 N개 · 슈퍼 표 없음</text>

  <rect x="386" y="336" width="171" height="76" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="400" y="358" style="fill:#b9dcab;font-size:10.5px;font-weight:700">③ Single Type</text>
  <text x="543" y="358" text-anchor="end" style="fill:#b9dcab;font-size:9px;font-weight:700">정답</text>
  <text x="400" y="378" style="fill:#c3ccdf;font-size:9px">전체를 한 테이블로 통합</text>
  <text x="400" y="394" style="fill:#c3ccdf;font-size:9px">구분 컬럼 · 조인 0 · NULL 많음</text>

  <rect x="569" y="336" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="358" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">④ Partition Type</text>
  <text x="583" y="378" style="fill:#c3ccdf;font-size:9px">키로 나누는 파티셔닝은</text>
  <text x="583" y="394" style="fill:#c3ccdf;font-size:9px">별개 기법 — 변환 방식 아님</text>

  <rect x="20" y="422" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="449" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ③ Single Type — 슈퍼·서브를 한 테이블로 합치고 구분 컬럼으로 서브타입을 가른다</text>
  <text x="380" y="484" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① OneToOne ✕ · ② Plus ✕ · ③ Single ○ (정답) · ④ Partition ✕</text>
</svg>
<figcaption>그림 1 — 왼쪽의 상속 구조를 오른쪽 <b>Single Type</b> 은 테이블 하나로 접는다. 공통 속성과 세 서브타입의 속성이 한 표에 모이고, <b>구분 컬럼</b> 값이 각 행의 유형을 가리킨다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>논리 모델</b> <code>사원</code> 이 공통 속성을 갖고, 서브타입이 고유 속성을 상속받는다 — is-a 관계.</li>
<li><i style="--c:#f4d03f"></i><b>구분 컬럼</b> 통합한 표에서 각 행이 어느 서브타입인지 가리키는 컬럼 — Single Type의 필수 부품.</li>
<li><i style="--c:#83c167"></i><b>정답 ③ Single Type</b> 전체를 하나의 테이블로 합치는 변환 방식(All in One Type).</li>
</ul>
:::

::: explain 네 단계로 따라가기
## 1단계 — 슈퍼타입·서브타입은 "이다(is-a)" 관계다

| 구분 | 뜻 | 이번 예 |
| --- | --- | --- |
| 슈퍼타입 | 여러 엔터티가 공유하는 **공통 속성**을 모은 상위 엔터티 | `사원` — 사번, 이름, 입사일 |
| 서브타입 | 슈퍼타입을 상속받아 **서로 다른 속성**을 가진 하위 엔터티 | `정규직`(연봉), `계약직`(계약종료일), `인턴`(지도사원) |

이렇게 공통과 차이를 나눠 표현한 논리 모델을 **Extended ER 모델**이라고 한다. 분석·논리 모델링 단계에서는 자연스럽지만, 관계형 DBMS에는 상속이 없으므로 물리 모델로 옮길 때 변환 방식을 골라야 한다.

::: formula
$$|\text{사원}| \;=\; |\text{정규직}| + |\text{계약직}| + |\text{인턴}| \qquad (\text{완전·배타 서브타입이면})$$
:::

한 사원 인스턴스는 셋 중 **정확히 하나**에 속한다. 이 "어느 서브타입인가"를 행마다 남기는 컬럼이 **구분 컬럼(discriminator)** 이다.

## 2단계 — 변환 방식은 세 가지다

| 방식 | 테이블 수 | 구조 | 조인 | NULL | 유리한 트랜잭션 |
| --- | --- | --- | --- | --- | --- |
| **OneToOne Type** (1:1 타입) | 1 + n | 슈퍼타입과 서브타입을 **각각 별도 테이블**로, 슈퍼타입 PK를 서브타입이 1:1로 상속 | 많다 | 적다 | 서브타입별로 **개별** 발생 |
| **Plus Type** (슈퍼+서브 타입) | n | **서브타입마다** 슈퍼타입 속성 + 자기 속성을 합친 테이블 (슈퍼타입 테이블 없음) | 서브타입 안에서는 없다 · 전체는 UNION | 적다 | **슈퍼+서브**를 한꺼번에 처리 |
| **Single Type** (All in One 타입) | 1 | 전체를 **하나의 테이블**로 합치고 **구분 컬럼**으로 유형을 가른다 | 없다 | 많다 | 전체를 **통합**해 일괄 처리 |

그림 1 오른쪽의 Single Type 표를 보면 사원 세 명이 각자 자기 유형의 컬럼만 채우고 나머지는 `NULL` 이다. 대신 `SELECT * FROM 사원` 한 문장으로 정규직·계약직·인턴을 모두 읽는다 — 조인이 없다.

::: trap "Single Type은 구분 컬럼이 없어도 된다"
통합하면 어느 행이 정규직이고 어느 행이 인턴인지 **컬럼 이름으로는 알 수 없다**. 그래서 값이 `'정규직'`·`'계약직'`·`'인턴'` 중 하나인 **구분 컬럼**이 반드시 따라온다. 이 컬럼이 없으면 서브타입을 구분할 수단 자체가 사라진다.
:::

::: trap "Plus Type은 슈퍼타입 테이블을 따로 두고 서브타입과 조인한다"
그건 OneToOne Type이다. Plus Type은 슈퍼타입의 속성을 **각 서브타입 테이블 안에 포함시켜** 슈퍼타입 테이블을 없앤다. "슈퍼 + 서브 = Plus"로 기억하면 방향이 헷갈리지 않는다.
:::

## 3단계 — 트랜잭션의 모양이 방식을 고른다

변환을 잘못 고르면 성능이 무너진다.

- 트랜잭션이 항상 **전체를 일괄** 처리하는데 테이블이 나뉘어 있으면 → `UNION` 연산이 붙는다 → **Single Type**.
- 트랜잭션이 항상 **슈퍼+서브**를 함께 처리하는데 테이블이 나뉘거나 하나로 뭉쳐 있으면 → 조인이나 불필요한 컬럼까지 읽는다 → **Plus Type**.
- 트랜잭션이 **서브타입별로 따로** 일어나는데 하나로 통합되어 있으면 → 다른 서브타입의 행·컬럼까지 끌어온다 → **OneToOne Type**.

Single Type의 대가는 빈칸이다. 구분 컬럼은 행마다 항상 채워지므로 빼고 세면, 서브타입마다 고유 컬럼이 1개씩이고 속성 컬럼은 총 $K=6$ 개다. 유형 $i$ 의 행은 자기가 채우는 컬럼 $k_i=4$ 개(공통 3 + 고유 1)만 채우고 나머지 2개가 빈다. 유형별 비율을 $p_i$ 라 하면

::: formula
$$\text{NULL 비율} \;=\; \sum_i p_i\,\frac{K - k_i}{K}, \qquad K = 3_{\text{공통}} + 1 + 1 + 1 = 6$$
:::

정규직 70%, 계약직 25%, 인턴 5%라면 $\;0.7\cdot\frac{2}{6}+0.25\cdot\frac{2}{6}+0.05\cdot\frac{2}{6}=\frac{1}{3}$ — 표 셀의 **3분의 1이 NULL** 이 된다.

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① OneToOne Type | **X** | 슈퍼타입·서브타입을 각각 별도 테이블로 만든다 — 통합이 아니다 |
| ② Plus Type | **X** | 서브타입마다 슈퍼+서브를 합친 테이블을 만든다 — 테이블이 하나가 아니다 |
| ③ **Single Type** | **O → 정답** | 슈퍼·서브 전체를 하나의 테이블로 통합하고 **구분 컬럼**을 둔다 |
| ④ Partition Type | **X** | 슈퍼/서브타입 변환 방식이 아니다. 파티셔닝은 PK 값 범위·목록·해시로 테이블을 **나누는** 별개 기법 |

"무엇인가"를 고르는 문제다. "하나의 테이블 + 구분 컬럼"이 정확히 Single Type의 정의이므로 정답은 ③이다.

::: note 한 줄 판별
**"전체를 하나로 + 구분 컬럼 = Single Type(All in One) · 슈퍼+서브 합쳐 서브타입별로 = Plus Type · 슈퍼·서브 각각 = OneToOne Type."**
:::
:::

::: practice 같은 함정, 다른 옷
`사원` 슈퍼타입과 `정규직`·`계약직` 서브타입을 물리 테이블로 옮긴다. 공통 속성은 슈퍼타입 테이블 한 곳에서 관리하면서 서브타입별 트랜잭션은 각자 독립적으로 처리하는 일이 많을 때, 가장 적절한 변환 방식은?

::: choices
Single Type — 모든 속성을 한 테이블에 모으고 구분 컬럼으로 유형을 가른다
OneToOne Type — 슈퍼타입과 각 서브타입을 별도 테이블로 두고 슈퍼타입의 PK를 1:1로 상속한다
Plus Type — 서브타입마다 슈퍼타입 속성을 복사해 넣어 슈퍼타입 테이블을 없앤다
Partition Type — 슈퍼타입 PK 값의 범위로 테이블을 수평 분할한다
:::

::: answer 정답 2번 · 풀이
**OneToOne Type** — 공통 속성은 슈퍼타입 한 곳에, 서브타입별 처리는 각자 테이블에서 한다.

슈퍼타입과 서브타입 사이에 1:1 관계를 두고, 각 서브타입 테이블은 슈퍼타입의 PK(사번)를 자신의 PK로 상속받는다. 공통 속성은 `사원` 테이블에만 있으므로 **한 곳에서 관리**되고, 서브타입별 트랜잭션은 자기 테이블만 읽으므로 다른 유형의 컬럼·행을 끌어오지 않는다. NULL도 생기지 않는다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① Single Type | X | 전체 일괄 처리에 유리하지만, 서브타입별 독립 처리에서는 다른 유형의 행·컬럼까지 읽어 I/O가 커진다 |
| ② **OneToOne Type** | **O → 정답** | 슈퍼타입 한 곳에서 공통 속성을 관리하고, 서브타입별 처리는 각 테이블에서 독립적으로 한다 |
| ③ Plus Type | X | 슈퍼타입 속성을 서브타입 테이블마다 복사하므로 공통 속성이 **여러 곳**에 흩어진다 — "한 곳에서 관리"에 어긋난다 |
| ④ Partition Type | X | 슈퍼/서브타입 변환 방식이 아니라 PK 값 기준으로 테이블을 나누는 별개 기법이다 |

| 방식 | 공통 속성 보관 | 서브타입별 독립 처리 | 공통 속성 중복 |
| --- | --- | --- | --- |
| OneToOne Type | 슈퍼타입 테이블 한 곳 | 좋음 (자기 테이블만) | 없음 |
| Plus Type | 서브타입 테이블마다 복사 | 좋음 | 있음 (유형 수만큼) |
| Single Type | 통합 테이블 안 | 나쁨 (다른 유형 행까지) | 없음 (대신 NULL) |

::: note 출처
63회 SQLD 복원 기출에서 다룬 슈퍼타입/서브타입 변환 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
