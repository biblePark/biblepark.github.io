---
title: "동그라미에서 인덱스까지 — 개념·논리·물리 3단계 모델링"
date: 2026-12-18
category: sqld
tags: [데이터 모델링, 개념적 모델링, 논리적 모델링, 물리적 모델링, 반정규화]
summary: "모델링은 한 번에 그리는 그림이 아니라 위층에서 아래층으로 내려가는 세 단계다. 업무 요건에서 엔터티를 처음 뽑는 3층(개념), 식별자·정규화로 구조를 확정하는 2층(논리), DBMS의 타입·인덱스·저장 구조를 정하는 1층(물리)을 한 장으로 세워 두고, '반정규화는 어느 층인가'처럼 층을 헷갈리게 만드는 함정을 정리한다."
difficulty: 중
answer: 4
practice_answer: 2
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
**물리적 데이터 모델링**에 대한 설명으로 **옳지 않은 것은?**

::: choices
논리적 데이터 모델을 특정 DBMS가 처리할 수 있는 형태로 변환하는 단계다
데이터 타입과 길이, 제약조건, 인덱스, 저장 구조를 결정한다
성능과 저장 공간을 고려해 파티셔닝이나 반정규화를 검토한다
업무 요건을 분석해 후보 엔터티와 관계를 처음 도출하는 단계다
:::
:::

::: diagram 세 층짜리 건물 — 위층은 동그라미, 아래층은 인덱스
모델링 단계는 **무엇을 보느냐**로 갈린다. 3층은 업무를 보며 동그라미(엔터티)와 선(관계)을 그리고, 2층은 그 동그라미 안을 열어 키와 속성을 확정하며, 1층은 그것을 DBMS가 실제로 저장할 수 있는 격자와 나무로 바꾼다. 아래로 내려갈수록 **추상화 수준이 낮아지고**, DBMS라는 특정 제품에 가까워진다.

<figure class="fig">
<svg viewBox="0 0 760 430" role="img" aria-labelledby="mdl-t">
  <title id="mdl-t">데이터 모델링의 세 단계를 3층 건물로 나타낸 도해. 3층 개념 모델링은 업무 요건에서 엔터티와 관계를 도출하고, 2층 논리 모델링은 식별자·속성·정규화로 표 구조를 확정하며, 1층 물리 모델링은 DBMS의 테이블·인덱스·파티션으로 구현한다.</title>
  <defs>
    <marker id="mdl-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <radialGradient id="mdl-glow" cx="50%" cy="18%" r="70%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="430" fill="url(#mdl-glow)"/>
  <text x="330" y="24" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">위층에서 아래층으로 내려가며 구체화된다</text>
  <rect x="30" y="44" width="620" height="104" rx="12" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="50" y="74" style="fill:#8fd8ea;font-size:15px;font-weight:700">3층 · 개념 모델링</text>
  <text x="50" y="97" style="fill:#9fb0c8;font-size:11px">무엇이 업무에 존재하는가</text>
  <text x="50" y="120" style="fill:#c3ccdf;font-size:11px">업무 요건 → 엔터티와 관계 도출</text>
  <circle cx="430" cy="96" r="25" fill="#58c4dd" fill-opacity="0.12" stroke="#58c4dd" stroke-opacity="0.85" stroke-width="1.5"/>
  <text x="430" y="100" text-anchor="middle" style="fill:#cfe9f3;font-size:11px">고객</text>
  <text x="485" y="76" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">관계</text>
  <line x1="456" y1="96" x2="513" y2="96" stroke="#58c4dd" stroke-width="1.5"/>
  <circle cx="540" cy="96" r="25" fill="#58c4dd" fill-opacity="0.12" stroke="#58c4dd" stroke-opacity="0.85" stroke-width="1.5"/>
  <text x="540" y="100" text-anchor="middle" style="fill:#cfe9f3;font-size:11px">주문</text>
  <text x="485" y="124" text-anchor="middle" style="fill:#7c8aa8;font-size:9px">동그라미와 선</text>
  <line x1="330" y1="148" x2="330" y2="158" stroke="#7c8aa8" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#mdl-ar)"/>
  <rect x="30" y="158" width="620" height="104" rx="12" fill="#83c167" fill-opacity="0.07" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="50" y="188" style="fill:#b9dcab;font-size:15px;font-weight:700">2층 · 논리 모델링</text>
  <text x="50" y="211" style="fill:#9fb0c8;font-size:11px">그것이 어떤 구조로 얽히는가</text>
  <text x="50" y="234" style="fill:#c3ccdf;font-size:11px">식별자·속성·정규화 → PK/FK 확정</text>
  <rect x="400" y="172" width="210" height="74" rx="6" fill="#0e1116" fill-opacity="0.55" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <line x1="400" y1="196" x2="610" y2="196" stroke="#83c167" stroke-opacity="0.45" stroke-width="1"/>
  <line x1="500" y1="172" x2="500" y2="246" stroke="#83c167" stroke-opacity="0.35" stroke-width="1"/>
  <line x1="400" y1="221" x2="610" y2="221" stroke="#83c167" stroke-opacity="0.3" stroke-width="1"/>
  <text x="450" y="190" text-anchor="middle" style="fill:#b9dcab;font-size:10px;font-weight:700">PK 고객번호</text>
  <text x="555" y="190" text-anchor="middle" style="fill:#b9dcab;font-size:10px">고객명</text>
  <text x="450" y="214" text-anchor="middle" style="fill:#c3ccdf;font-size:10px">C001</text>
  <text x="555" y="214" text-anchor="middle" style="fill:#c3ccdf;font-size:10px">한서준</text>
  <text x="450" y="239" text-anchor="middle" style="fill:#c3ccdf;font-size:10px">C002</text>
  <text x="555" y="239" text-anchor="middle" style="fill:#c3ccdf;font-size:10px">오세린</text>
  <text x="400" y="258" style="fill:#7c8aa8;font-size:9px">아직 DBMS를 정하지 않은 표</text>
  <line x1="330" y1="262" x2="330" y2="272" stroke="#7c8aa8" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#mdl-ar)"/>
  <rect x="30" y="272" width="620" height="104" rx="12" fill="#f4d03f" fill-opacity="0.08" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="50" y="302" style="fill:#f7e39a;font-size:15px;font-weight:700">1층 · 물리 모델링</text>
  <text x="50" y="325" style="fill:#9fb0c8;font-size:11px">DBMS가 실제로 어떻게 저장하는가</text>
  <text x="50" y="348" style="fill:#c3ccdf;font-size:11px">타입·길이·제약·인덱스·파티셔닝·반정규화</text>
  <rect x="400" y="284" width="100" height="28" rx="6" fill="#f4d03f" fill-opacity="0.14" stroke="#f4d03f" stroke-opacity="0.8" stroke-width="1.2"/>
  <text x="450" y="302" text-anchor="middle" style="fill:#f7e39a;font-size:10px">고객 테이블</text>
  <rect x="512" y="284" width="100" height="28" rx="6" fill="#f4d03f" fill-opacity="0.07" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="562" y="302" text-anchor="middle" style="fill:#f7e39a;font-size:10px">IDX_고객명</text>
  <text x="392" y="354" text-anchor="end" style="fill:#7c8aa8;font-size:9px">저장 단위</text>
  <rect x="400" y="334" width="78" height="30" rx="4" fill="none" stroke="#7c8aa8" stroke-opacity="0.7" stroke-width="1.1" stroke-dasharray="5 3"/>
  <text x="439" y="353" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px">P1 2025</text>
  <rect x="486" y="334" width="78" height="30" rx="4" fill="none" stroke="#7c8aa8" stroke-opacity="0.7" stroke-width="1.1" stroke-dasharray="5 3"/>
  <text x="525" y="353" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px">P2 2026</text>
  <rect x="572" y="334" width="78" height="30" rx="4" fill="none" stroke="#7c8aa8" stroke-opacity="0.7" stroke-width="1.1" stroke-dasharray="5 3"/>
  <text x="611" y="353" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px">P3 2027</text>
  <line x1="690" y1="56" x2="690" y2="368" stroke="#7c8aa8" stroke-width="1.4" marker-end="url(#mdl-ar)"/>
  <text x="716" y="212" transform="rotate(90 716 212)" text-anchor="middle" style="fill:#7c8aa8;font-size:10px">구체화 · DBMS 종속</text>
  <text x="380" y="404" text-anchor="middle" style="fill:#7c8aa8;font-size:10.5px">④ "후보 엔터티와 관계를 처음 도출"은 3층(개념)의 일이다 — 1층의 설명이 아니다</text>
</svg>
<figcaption>그림 1 — ④가 가리키는 일은 맨 위층에 있다. 1층은 이미 정해진 구조를 DBMS의 저장 문법으로 옮기는 단계다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>개념</b> 업무 용어로 엔터티·관계를 도출한다. 추상화 수준이 가장 높다.</li>
<li><i style="--c:#83c167"></i><b>논리</b> 식별자·속성·관계를 확정하고 정규화한다. 아직 DBMS에 종속되지 않는다.</li>
<li><i style="--c:#f4d03f"></i><b>물리</b> 타입·길이·제약·인덱스·파티션까지 정해 실제 저장 구조를 만든다.</li>
</ul>

그림 1의 1층에는 "성능"과 "저장 공간"이라는 단어가 붙어 있다. ④는 층을 하나 올라가 3층의 일을 1층 설명에 끼워 넣은 보기다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 세 단계를 한 문장씩

| 단계 | 관점 | 하는 일 | 산출물 |
| --- | --- | --- | --- |
| **개념적 모델링** | 사용자·업무 | 업무 요건에서 **엔터티와 관계를 처음 도출**, 핵심만 추린다 | 개념 ERD (동그라미·선) |
| **논리적 모델링** | 데이터 | **식별자·속성·관계를 확정**, 정규화, M:N 해소, PK/FK 결정 | 논리 ERD (속성까지 채운 표) |
| **물리적 모델링** | DBMS | **타입·길이·제약·인덱스·저장 구조** 결정, 성능·공간 고려 | 물리 ERD · DDL · 인덱스·파티션 설계 |

세 단계는 순서가 고정이다. 업무를 모르는 채 테이블부터 만들면 없는 컬럼이 생기고, 논리가 틀린 채 물리 튜닝을 하면 성능 문제를 구조 문제로 착각하게 된다.

## 2단계 — 추상화 수준이라는 축

같은 "고객이 상품을 주문한다"가 층마다 다른 언어로 적힌다.

| 층 | 적히는 모습 |
| --- | --- |
| 개념 | 고객 —(주문한다)— 상품 |
| 논리 | 고객(**고객번호**, 이름, 등급) · 주문(**주문번호**, *고객번호*, 주문일자) · 주문상세(**주문번호**, **상품번호**, 수량) |
| 물리 | `VARCHAR2(20)`, `NUMBER(10)`, `NOT NULL`, 외래키 제약, 인덱스, 파티션 |

개념과 논리의 차이는 "속성과 키를 채웠느냐", 논리와 물리의 차이는 **"DBMS라는 제품을 정했느냐"** 로 요약된다. 아래는 1층에서 만들 수 있는 산출물의 예시다.

```sql
CREATE TABLE 주문 (
  주문번호   NUMBER(12)    NOT NULL,
  고객번호   VARCHAR2(10)  NOT NULL,
  주문일자   DATE          DEFAULT SYSDATE NOT NULL,
  CONSTRAINT PK_주문 PRIMARY KEY (주문번호),
  CONSTRAINT FK_주문_고객 FOREIGN KEY (고객번호) REFERENCES 고객 (고객번호)
);
CREATE INDEX IDX_주문_고객 ON 주문 (고객번호);
```

`NUMBER(12)`라는 길이, `DEFAULT SYSDATE`, 외래키 제약, 인덱스 이름까지 — 이 줄들은 모두 물리적 모델링에서 정해진 결과다. 논리 모델에는 "주문번호가 키다"까지만 있고 "숫자 12자리다"는 없다.

## 3단계 — 경계에 놓인 일들

단계별로 자주 헷갈리는 작업을 정리하면 다음과 같다.

| 작업 | 단계 | 이유 |
| --- | --- | --- |
| 엔터티·관계 최초 도출 | **개념** | 업무 요건에서 뽑는 첫 그림 |
| M:N 관계 해소, 교차 엔터티 도출 | **논리** | 관계를 데이터 구조로 확정하는 일 |
| 식별자 확정, 정규화 | **논리** | 키와 속성을 다듬는 일 |
| **반정규화(성능을 위한 의도적 중복)** | **물리** | 조회 성능·저장 구조를 고려해야 판단할 수 있다 |
| 파티셔닝, 인덱스, 테이블스페이스 | **물리** | DBMS의 저장 방식에 직접 붙는다 |

::: trap 반정규화는 논리 단계의 일이 아니다
반정규화는 "정규화를 거꾸로 한다"는 말 때문에 논리 단계로 오해하기 쉽다. 그러나 반정규화는 **성능과 저장 공간을 근거로** 중복을 일부러 허용하는 결정이다. 성능·저장 구조를 다루는 **물리적 모델링**에서 검토한다. 문제에 "성능과 저장 공간을 고려해 반정규화를 검토한다"가 나오면 그것은 물리 단계의 설명이 맞다.
:::

::: trap 논리 모델도 아직 DBMS에 종속되지 않는다
"논리니까 DBMS를 정했겠지"라고 넘기면 안 된다. DBMS 종속은 **물리 단계에서 시작**된다. 논리 모델은 정규화와 키 확정까지만 하고, 어떤 제품을 쓰든 같은 모습이어야 한다. Oracle이든 PostgreSQL이든 논리 ERD는 같고, DDL에서만 타입과 문법이 갈린다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 논리 모델을 DBMS가 처리할 수 있는 형태로 변환 | O | 물리적 모델링의 정의 그 자체 |
| ② 타입·길이·제약조건·인덱스·저장 구조 결정 | O | 물리 단계에서 확정하는 항목 |
| ③ 성능·저장 공간을 고려한 파티셔닝·반정규화 검토 | O | 1층의 대표 작업 |
| ④ 업무 요건에서 후보 엔터티와 관계를 처음 도출 | **X** | 3층(개념)의 일 → **정답** |

①~③은 모두 "이미 정해진 논리 구조를 DBMS의 저장 문법으로 옮기는" 일이다. ④만 방향이 반대다. 구조를 **처음 만드는** 일이므로 물리 단계가 아니라 개념 단계다.

::: note 순서를 기억하는 한 줄
**"업무는 동그라미, 데이터는 표, DBMS는 격자."** 동그라미를 그리는 층이 개념, 표를 채우는 층이 논리, 격자와 나무(인덱스)를 세우는 층이 물리다.
:::
:::

::: practice 같은 함정, 다른 옷
아래 설명에 해당하는 데이터 모델링 단계는?

```text
· 식별자를 확정하고 M:N 관계를 해소한다.
· 정규화를 통해 속성을 상세화한다.
· 특정 DBMS의 물리적 저장 구조와 성능은 아직 고려하지 않는다.
```

::: choices
개념적 모델링
논리적 모델링
물리적 모델링
반정규화 모델링
:::

::: answer 정답 2번 · 풀이
**논리적 모델링**

세 문장이 층을 정확히 가리킨다.

| 문장 | 가리키는 층 |
| --- | --- |
| 식별자 확정, M:N 해소 | 개념 다음, 물리 이전 → **논리** |
| 정규화로 속성 상세화 | **논리** |
| DBMS 저장 구조·성능은 고려하지 않음 | 물리가 아직 아님 → **논리** |

1번 개념적 모델링은 엔터티와 관계를 도출하는 단계로, 아직 식별자와 속성을 확정하지 않는다. 3번 물리적 모델링이라면 타입·길이·인덱스·파티션이 설명에 반드시 등장해야 한다. 4번 반정규화는 단계 이름이 아니라 물리 단계에서 검토하는 **작업**이다. 보기에 단계처럼 끼어든 이물질이므로 고르면 안 된다.

| 단계 | 키·정규화 | DBMS 저장 구조 |
| --- | --- | --- |
| 개념 | 하지 않음 | 고려하지 않음 |
| 논리 | **확정** | 고려하지 않음 |
| 물리 | 확정된 것을 전제 | **결정** |
:::

::: note 출처
63회 SQLD 복원 기출에서 다룬 3단계 데이터 모델링 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·DDL 예시는 새로 만들었습니다. `CREATE TABLE` 문법은 Oracle 기준으로 작성했습니다.
:::
:::
