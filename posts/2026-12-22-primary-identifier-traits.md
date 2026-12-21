---
title: "열쇠에 빈칸은 없다 — 주식별자의 네 가지 특징과 존재성(Not Null)"
date: 2026-12-22
category: sqld
tags: [주식별자, 기본키, 존재성, 유일성, 최소성, 불변성, NOT NULL]
summary: "주식별자는 엔터티의 행을 가리키는 열쇠다. 열쇠가 갖춰야 할 특징은 유일성·최소성·불변성·존재성(Not Null) 넷이다. 'NULL 값을 가질 수 없고 반드시 값이 존재해야 한다'는 문장이 왜 존재성을 가리키는지, 네 관문을 세운 도해와 PRIMARY KEY = UNIQUE + NOT NULL 제약으로 검산한다."
difficulty: 하
answer: 2
practice_answer: 3
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
주식별자를 구성하는 속성은 NULL 값을 가질 수 없고, 반드시 값이 존재해야 한다. 주식별자의 이러한 특징을 무엇이라 하는가?

::: choices
유일성
존재성(Not Null)
최소성
불변성
:::
:::

::: diagram 네 개의 관문 — 빈칸이 있는 열쇠는 존재성에서 막힌다
주식별자는 엔터티의 행 하나하나를 가리키는 **열쇠**다. 열쇠로 쓰이려면 네 가지를 갖춰야 한다. 같은 값을 다른 행에 다시 쓸 수 없고(**유일성**), 구분에 꼭 필요한 속성만 남겨야 하고(**최소성**), 한 번 정한 값은 잘 바뀌지 않아야 하며(**불변성**), 값이 비어 있으면 안 된다(**존재성**). 왼쪽 회원 테이블의 주식별자 열 `회원번호` 에 `NULL` 이 든 새 행이 들어오려다 막히는 자리가 바로 네 번째 관문, **존재성**이다.

<figure class="fig">
<svg viewBox="0 0 760 470" role="img" aria-labelledby="pkc-t">
  <title id="pkc-t">주식별자의 네 가지 특징 도해. 왼쪽 회원 테이블의 주식별자 열 회원번호에 NULL을 가진 새 행이 들어오려다 거부되고, 오른쪽 네 장의 특징 카드 중 존재성(Not Null) 카드가 강조되어 있다. 정답은 보기 2번 존재성이다.</title>
  <defs>
    <marker id="pkc-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <marker id="pkc-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#fc6255"/>
    </marker>
    <radialGradient id="pkc-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="470" fill="url(#pkc-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">주식별자의 네 가지 특징 — NULL이 들어온 행은 '존재성'이라는 관문에서 막힌다</text>
  <rect x="20" y="44" width="310" height="200" rx="10" fill="#7c8aa8" fill-opacity="0.05" stroke="#7c8aa8" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="66" style="fill:#c3ccdf;font-size:11px;font-weight:700">회원 테이블 — 회원번호가 주식별자</text>
  <rect x="34" y="76" width="282" height="30" rx="5" fill="#58c4dd" fill-opacity="0.12" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1"/>
  <text x="120" y="95" text-anchor="middle" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">회원번호 (PK)</text>
  <text x="250" y="95" text-anchor="middle" style="fill:#c3ccdf;font-size:10.5px;font-weight:700">이름</text>
  <line x1="34" y1="136" x2="316" y2="136" stroke="#7c8aa8" stroke-opacity="0.3" stroke-width="1"/>
  <line x1="34" y1="166" x2="316" y2="166" stroke="#7c8aa8" stroke-opacity="0.3" stroke-width="1"/>
  <line x1="34" y1="196" x2="316" y2="196" stroke="#7c8aa8" stroke-opacity="0.3" stroke-width="1"/>
  <text x="120" y="126" text-anchor="middle" style="fill:#d3e9f2;font-size:12px;font-family:ui-monospace,monospace">M01</text>
  <text x="250" y="126" text-anchor="middle" style="fill:#c3ccdf;font-size:11px">김</text>
  <text x="120" y="156" text-anchor="middle" style="fill:#d3e9f2;font-size:12px;font-family:ui-monospace,monospace">M02</text>
  <text x="250" y="156" text-anchor="middle" style="fill:#c3ccdf;font-size:11px">이</text>
  <text x="120" y="186" text-anchor="middle" style="fill:#d3e9f2;font-size:12px;font-family:ui-monospace,monospace">M03</text>
  <text x="250" y="186" text-anchor="middle" style="fill:#c3ccdf;font-size:11px">박</text>
  <rect x="38" y="199" width="274" height="30" rx="4" fill="#fc6255" fill-opacity="0.08" stroke="#fc6255" stroke-opacity="0.65" stroke-width="1.2" stroke-dasharray="5 4"/>
  <text x="120" y="219" text-anchor="middle" style="fill:#ff9b91;font-size:12px;font-weight:700;font-family:ui-monospace,monospace">NULL</text>
  <text x="250" y="219" text-anchor="middle" style="fill:#ff9b91;font-size:11px">정</text>
  <rect x="34" y="272" width="282" height="50" rx="8" fill="#fc6255" fill-opacity="0.06" stroke="#fc6255" stroke-opacity="0.5" stroke-width="1.2" stroke-dasharray="5 4"/>
  <text x="46" y="292" style="fill:#ff9b91;font-size:9.5px;font-weight:700">새 행: (회원번호 = NULL, 이름 = '정')</text>
  <text x="46" y="309" style="fill:#c3ccdf;font-size:9px">회원번호가 비어 어느 행인지 가리킬 수 없다</text>
  <line x1="175" y1="272" x2="175" y2="238" stroke="#fc6255" stroke-width="1.6" marker-end="url(#pkc-arr)"/>
  <line x1="188" y1="250" x2="200" y2="262" stroke="#fc6255" stroke-width="2.2" stroke-linecap="round"/>
  <line x1="200" y1="250" x2="188" y2="262" stroke="#fc6255" stroke-width="2.2" stroke-linecap="round"/>
  <text x="206" y="261" style="fill:#ff9b91;font-size:10px;font-weight:700">거부</text>
  <text x="34" y="340" style="fill:#ff9b91;font-size:10px;font-weight:700">→ 주식별자 속성은 NULL 값을 가질 수 없다</text>
  <rect x="350" y="44" width="390" height="64" rx="9" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.2"/>
  <rect x="350" y="44" width="5" height="64" rx="2" fill="#58c4dd"/>
  <text x="366" y="66" style="fill:#8fd8ea;font-size:12px;font-weight:700">유일성</text>
  <text x="366" y="84" style="fill:#c3ccdf;font-size:9.5px">하나의 키 값은 한 행만 가리킨다 — 같은 값 둘이면 ✕</text>
  <rect x="634" y="54" width="38" height="22" rx="4" fill="#58c4dd" fill-opacity="0.12" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1"/>
  <text x="653" y="69" text-anchor="middle" style="fill:#8fd8ea;font-size:9.5px;font-family:ui-monospace,monospace">M01</text>
  <text x="682" y="70" text-anchor="middle" style="fill:#fc6255;font-size:12px;font-weight:700">✕</text>
  <rect x="692" y="54" width="38" height="22" rx="4" fill="#58c4dd" fill-opacity="0.12" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1"/>
  <text x="711" y="69" text-anchor="middle" style="fill:#8fd8ea;font-size:9.5px;font-family:ui-monospace,monospace">M01</text>
  <rect x="350" y="116" width="390" height="64" rx="9" fill="#f4d03f" fill-opacity="0.06" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.2"/>
  <rect x="350" y="116" width="5" height="64" rx="2" fill="#f4d03f"/>
  <text x="366" y="138" style="fill:#f7e39a;font-size:12px;font-weight:700">최소성</text>
  <text x="366" y="154" style="fill:#c3ccdf;font-size:9.5px">유일성을 지키는 데 꼭 필요한 속성만 남긴다</text>
  <text x="366" y="169" style="fill:#9fb0c8;font-size:9px">(주문번호, 주문일자)에서 주문번호만으로 구분되면 일자는 뺀다</text>
  <rect x="350" y="188" width="390" height="64" rx="9" fill="#c58af9" fill-opacity="0.06" stroke="#c58af9" stroke-opacity="0.5" stroke-width="1.2"/>
  <rect x="350" y="188" width="5" height="64" rx="2" fill="#c58af9"/>
  <text x="366" y="210" style="fill:#dcc4f7;font-size:12px;font-weight:700">불변성</text>
  <text x="366" y="226" style="fill:#c3ccdf;font-size:9.5px">한 번 지정한 값은 잘 바뀌지 않는다 — 바뀌면 자식 외래키까지 연쇄 변경</text>
  <text x="366" y="241" style="fill:#9fb0c8;font-size:9px">그래서 휴대폰 번호보다 회원번호 같은 값을 고른다</text>
  <rect x="350" y="260" width="390" height="88" rx="9" fill="#fc6255" fill-opacity="0.09" stroke="#fc6255" stroke-opacity="0.75" stroke-width="1.5"/>
  <rect x="350" y="260" width="5" height="88" rx="2" fill="#fc6255"/>
  <text x="366" y="283" style="fill:#ff9b91;font-size:12.5px;font-weight:700">존재성 (Not Null)</text>
  <text x="366" y="301" style="fill:#d3e9f2;font-size:9.5px">주식별자를 구성하는 속성은 NULL 값을 가질 수 없고,</text>
  <text x="366" y="316" style="fill:#d3e9f2;font-size:9.5px">반드시 값이 존재해야 한다</text>
  <text x="366" y="337" style="fill:#9fb0c8;font-size:9px">SQL에서는 NOT NULL 제약이 이 관문을 지킨다</text>
  <rect x="646" y="270" width="82" height="24" rx="12" fill="#fc6255" fill-opacity="0.18" stroke="#fc6255" stroke-opacity="0.7" stroke-width="1.2"/>
  <text x="687" y="286" text-anchor="middle" style="fill:#ff9b91;font-size:11px;font-weight:700">정답 ②</text>
  <rect x="20" y="360" width="720" height="62" rx="10" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="36" y="382" style="fill:#8fd8ea;font-size:11px;font-weight:700">정답 ② 존재성(Not Null) — 'NULL 값을 가질 수 없고 반드시 값이 존재해야 한다'</text>
  <text x="36" y="400" style="fill:#c3ccdf;font-size:9.5px">PRIMARY KEY = UNIQUE(유일성) + NOT NULL(존재성) · 최소성·불변성은 키를 고르는 설계 규칙</text>
  <text x="36" y="415" style="fill:#9fb0c8;font-size:9px">유일성은 '중복 금지', 존재성은 'NULL 금지' — 두 말을 서로 바꿔 놓은 보기가 가장 흔한 함정</text>
  <text x="380" y="448" text-anchor="middle" style="fill:#7c8aa8;font-size:10.5px">보기 ① 유일성 ✕ · ② 존재성(Not Null) O · ③ 최소성 ✕ · ④ 불변성 ✕</text>
</svg>
<figcaption>그림 1 — 왼쪽 새 행은 주식별자 값이 <code>NULL</code> 이라 네 번째 관문 <b>존재성(Not Null)</b> 에서 막힌다. 오른쪽 카드 넷이 주식별자의 네 가지 특징이다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>유일성</b> 하나의 주식별자 값은 하나의 인스턴스만 가리킨다 — 같은 값이 두 행에 나올 수 없다.</li>
<li><i style="--c:#f4d03f"></i><b>최소성</b> 유일성을 만족하는 데 꼭 필요한 속성만으로 구성한다.</li>
<li><i style="--c:#c58af9"></i><b>불변성</b> 한 번 지정된 주식별자의 값은 자주 바뀌지 않는다.</li>
<li><i style="--c:#fc6255"></i><b>존재성(Not Null)</b> 주식별자를 구성하는 속성은 NULL 값을 가질 수 없다.</li>
</ul>

그림 1의 왼쪽에서 `NULL` 이 든 새 행은 테이블 문 앞에서 거부된다. "값이 비어 있으면 어느 행인지 가리킬 수 없다"는 것이 존재성의 이유다. 오른쪽 카드 중 **존재성 (Not Null)** 카드에 붉은 테두리가 들어온 것도 같은 이유다. 문제의 문장 "NULL 값을 가질 수 없고 반드시 값이 존재해야 한다"는 이 카드의 정의를 그대로 옮긴 것이다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 주식별자는 엔터티의 행을 가리키는 대표 열쇠다

주식별자(Primary Identifier)는 엔터티의 각 인스턴스를 다른 인스턴스와 구분하기 위해 지정한 **대표 식별자**다. 모델링에서 주식별자로 고른 속성은 물리 테이블에서 **기본키(Primary Key)** 가 된다. 후보가 여럿이면 그중 하나를 주식별자(기본키)로 고르고, 나머지는 대체키가 된다. 다른 엔터티가 이 값을 참조하면 외래키가 된다.

| 구분 | 관계 | 회원·주문 예 |
| --- | --- | --- |
| 후보키 | 행을 유일하게 구분할 수 있는 속성(조합) 모두 | 회원번호, 이메일 |
| **주식별자 = 기본키** | 후보키 중 대표로 고른 하나 | **회원번호** |
| 대체키 | 주식별자로 고르지 않은 나머지 후보키 | 이메일 |
| 외래키 | 다른 엔터티의 주식별자를 참조하는 속성 | 주문.회원번호 |

주식별자가 갖춰야 할 특징은 네 가지다.

| 특징 | 묻는 것 | 위반한 예 |
| --- | --- | --- |
| **유일성** | 같은 값이 두 행에 나오지 않는가 | 회원번호 `M01` 을 두 행에 넣는다 |
| **최소성** | 유일성을 지키는 최소한의 속성인가 | `(주문번호, 주문일자)` — 주문번호만으로 충분하다 |
| **불변성** | 한 번 정한 값이 잘 바뀌지 않는가 | 키를 휴대폰번호로 정했는데 번호가 바뀐다 |
| **존재성(Not Null)** | 값이 비어 있지 않은가 | 회원번호가 `NULL` 인 행 |

## 2단계 — 존재성은 "열쇠에 빈칸이 없다"는 약속이다

문제의 문장을 다시 읽어 보자. **"주식별자를 구성하는 속성은 NULL 값을 가질 수 없고, 반드시 값이 존재해야 한다."** 이 문장은 값이 **비어 있지 않아야 한다**는 조건 하나만 말하고 있다. 바로 존재성이다.

존재성이 왜 필요할까. 주식별자는 "이 행이 다른 행과 다르다"를 증명하는 값이다. 그 값이 `NULL`, 즉 "모름"이면 비교 자체가 불가능하다. `NULL = NULL` 은 참이 아니라 `UNKNOWN` 이므로, 두 행의 키가 둘 다 `NULL` 이어도 같은 행인지 다른 행인지 판정할 수 없다. 그래서 주식별자는 비어 있으면 안 된다.

::: formula
$$\text{PRIMARY KEY} \;\equiv\; \text{UNIQUE} \;\land\; \text{NOT NULL}$$
**유일성**은 "같은 값이 두 행에 없다"를, **존재성**은 "값이 비어 있지 않다"를 지킨다. 표준 SQL에서 기본키는 이 두 제약을 함께 건다. Oracle에서는 기본키 열에 `NULL` 을 넣으면 `ORA-01400: cannot insert NULL` 오류가 난다.
:::

```sql
CREATE TABLE 회원 (
    회원번호  CHAR(4)  PRIMARY KEY,   -- UNIQUE + NOT NULL
    이름      VARCHAR2(20) NOT NULL
);

INSERT INTO 회원 VALUES (NULL, '정');  -- ORA-01400: cannot insert NULL
```

`UNIQUE` 제약만 걸었을 때는 이야기가 다르다. Oracle은 `UNIQUE` 열에 `NULL` 을 여러 행 허용한다. "중복 금지"와 "빈칸 금지"가 다른 조건이라는 점이 여기서 드러난다. 주식별자는 둘 다 지켜야 하므로 기본키(PK)에는 두 조건이 함께 붙는다.

## 3단계 — 함정이 숨는 세 곳

::: trap 유일성과 존재성을 서로 바꿔 놓는다
가장 흔한 함정이다. **유일성**은 "하나의 주식별자 값은 하나의 인스턴스에만 존재한다" — **중복 금지**다. **존재성**은 "NULL 값을 가질 수 없다" — **빈칸 금지**다. "NULL 금지"라는 말이 어느 쪽 설명인지 헷갈리지 않는다. `NULL` 은 "같은 값이 두 번 나왔다"가 아니라 "값이 없다"이므로 존재성 쪽이다.
:::

::: trap 최소성은 "속성이 하나"라는 뜻이 아니다
최소성은 주식별자를 구성하는 속성의 수가 **유일성을 만족하는 최소**라는 뜻이다. 복합 키 `(고객번호, 상품번호, 주문일자)` 도 셋을 다 봐야 주문이 구분된다면 최소성을 만족한다. 반대로 주문번호 하나만으로 주문이 구분되는데 `주문일자` 를 끼워 넣었다면 그 키는 최소성을 어겼다. "하나면 최소"가 아니라 **"어느 하나를 빼면 유일성이 깨질 만큼만"** 이다.
:::

::: trap 불변성은 "값을 바꿀 수 없다"는 법이 아니다
불변성은 주식별자의 값이 **자주 변하지 않는다**는 설계 원칙이다. 값을 바꿔야 하면 그 값을 참조하는 모든 자식 테이블의 외래키가 따라 바뀐다(연쇄 변경). 그래서 휴대폰번호·이메일처럼 바뀔 수 있는 값보다 회원번호·제품코드처럼 잘 변하지 않는 값을 고른다. "바꾸면 안 된다"가 아니라 "바꾸지 않아도 되게 고른다"로 기억한다.
:::

::: note 유일성은 있다, 존재성은? — NULL을 넣으면 유일성까지 무너지나
Oracle·MySQL·PostgreSQL 같은 DBMS에서는 기본키 열에 `NULL` 이 아예 들어가지 못하므로 존재성 위반이 먼저 막힌다. 어떤 DBMS(SQLite의 `TEXT PRIMARY KEY` 등)는 기본키 열의 `NULL` 을 예외적으로 허용하지만, 관계형 모델과 시험 기준(Oracle)의 기본키는 항상 `UNIQUE + NOT NULL` 이다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 핵심 문구 | 판정 | 근거 |
| --- | --- | --- | --- |
| ① 유일성 | 같은 값이 두 행에 나오지 않는다 | **X** | "중복 금지" — NULL과는 다른 조건 |
| ② **존재성(Not Null)** | NULL 값을 가질 수 없고 반드시 값이 존재한다 | **O** → **정답** | 문장이 정의를 그대로 옮겼다 |
| ③ 최소성 | 유일성을 지키는 최소 속성 수 | **X** | 속성 수를 줄이는 규칙 |
| ④ 불변성 | 한 번 정한 값이 잘 바뀌지 않는다 | **X** | 값의 변경 가능성에 대한 규칙 |

네 보기 가운데 "NULL"이라는 단어가 들어간 문장과 짝이 맞는 것은 **② 존재성(Not Null)** 하나다. 정답은 ②.

::: note 한 줄 판별
**"유일성 = 중복 없음 · 최소성 = 꼭 필요한 만큼만 · 불변성 = 잘 안 바뀜 · 존재성 = NULL 없음."**
:::
:::

::: practice 같은 함정, 다른 옷
온라인 서점이 주문 테이블의 주식별자를 `(주문일자, 주문번호)` 로 정했다. 그런데 `주문번호` 하나만으로도 주문을 유일하게 구분할 수 있었다. 이 설계가 어긴 주식별자의 특징은?

::: choices
유일성
불변성
최소성
존재성
:::

::: answer 정답 3번 · 풀이
**최소성** — 주문번호 하나만으로 충분한데 주문일자를 끼워 넣어 속성을 더 얹었다.

`(주문일자, 주문번호)` 는 값이 겹치지 않으므로 **유일성**은 지킨다. `NULL` 이 없다면 **존재성**도 지키고, 주문번호가 잘 바뀌지 않는다면 **불변성**도 문제없다. 깨진 곳은 **최소성**이다. "어느 하나를 빼면 유일성이 깨질 만큼만"이라는 기준에서 `주문일자` 가 남는 속성이기 때문이다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 유일성 | X | 두 값의 조합으로 주문이 겹치지 않는다 |
| ② 불변성 | X | 값이 자주 바뀐다는 이야기가 없다 |
| ③ **최소성** | **O** | 주문번호만으로 구분되는데 주문일자를 더 얹어 최소가 아니다 |
| ④ 존재성 | X | 키 값이 NULL이라는 이야기가 없다 |

| 설계 | 최소성 | 이유 |
| --- | --- | --- |
| `(주문번호)` | O | 주문을 구분하는 최소 속성 |
| `(주문일자, 주문번호)` | **X** | `주문일자` 를 빼도 `주문번호` 만으로 유일 |
| `(고객번호, 상품번호, 주문일자)` 셋 다 필요 | O | 하나라도 빼면 같은 조합이 반복될 수 있음 |

"주문번호 하나만으로 구분된다"는 문장이 보이면, 남는 속성이 끼어 있다는 뜻이므로 **최소성**을 먼저 떠올린다.

::: note 함께 보기
- [「긴 열쇠를 번호표 하나로 — 인조식별자, 바꾸면 얻는 것과 잃는 것」](/posts/2026-12-20-surrogate-identifier/) — 복합 주식별자를 짧은 번호표로 바꿀 때의 장단점
- [「부모의 키가 자식의 키 안으로 들어가는가 — 식별자 관계와 비식별자 관계」](/posts/2026-12-17-identifying-vs-nonidentifying-relationship/) — 주식별자가 외래키로 넘어가는 방식
:::

::: note 출처
63회 SQLD 복원 기출에서 다룬 주식별자의 특징(유일성·최소성·불변성·존재성) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
