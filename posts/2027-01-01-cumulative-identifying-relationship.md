---
title: "조인은 줄고 열쇠는 길어진다 — 식별자 관계를 A→B→C로 이어 붙이면"
date: 2027-01-01
category: sqld
tags: [식별자 관계, 누적 식별자 관계, 주식별자, 조인 경로, 비식별자 관계, 복합키, 데이터 모델링]
summary: "고객 A → 주문 B → 주문상세 C가 모두 1:N 식별자 관계로 이어지면, 부모의 주식별자가 자식의 주식별자 안으로 계속 내려와 C의 키는 고객번호·주문번호·주문상세번호 세 열이 된다. 자손이 조상의 열쇠를 들고 있으니 C에서 A로 곧장 조인할 수 있어 경로는 짧아지지만, 키가 길어진 만큼 인덱스·입력·조인 조건이 무거워져 SQL은 오히려 복잡해진다. 그래서 중간 고리를 비식별자 관계로 끊어 키를 줄인다. 네 보기를 하나씩 검산한다."
difficulty: 상
answer: 3
practice_answer: 4
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
A → B → C가 각각 1:N 식별자 관계로 연결되어 있을 때, 이 구조에 대한 설명으로 **가장 적절하지 않은 것은**?

::: choices
C의 주식별자는 A와 B의 주식별자를 모두 포함할 수 있다.
1:N 식별자 관계를 여러 단계 이어 붙이면 자식의 주식별자 속성 수가 늘어난다.
식별자 관계를 이어 붙이면 조인 경로는 짧아지지만 SQL이 단순해진다.
필요한 경우 중간 단계를 비식별자 관계로 바꾸어 키 구성을 단순화할 수 있다.
:::
:::

::: diagram 얻는 것과 치르는 대가 — 조인은 한 번에 끝나지만 열쇠는 세 개가 된다
식별자 관계는 부모의 주식별자를 자식의 **주식별자 안**으로 넘긴다. A → B → C가 모두 1:N 식별자 관계면, B의 열쇠 `고객번호 + 주문번호`가 C의 열쇠 안으로 한 번 더 들어가 C의 주식별자는 세 열이 된다. 그림 1 왼쪽처럼 단계마다 열쇠가 한 개씩 길어진다. 그 대신 오른쪽 위처럼 C가 이미 `고객번호`를 들고 있어 **B를 건너뛰고 A로 곧장 조인**할 수 있다 — 이것이 "조인 경로가 짧아진다"는 말의 정체다. 그러나 오른쪽 아래처럼 열쇠가 길어진 대가는 인덱스·입력·조인 조건이 모두 무거워지는 것이어서, **SQL이 단순해지지는 않는다**. 정답은 **③**.

<figure class="fig">
<svg viewBox="0 0 760 426" role="img" aria-labelledby="cir-t">
  <title id="cir-t">식별자 관계 누적 도해. 왼쪽에 A 고객(주식별자 고객번호 한 개), B 주문(고객번호와 주문번호 두 개), C 주문상세(고객번호, 주문번호, 주문상세번호 세 개)가 1:N 식별자 관계 화살표로 이어지며 열쇠가 단계마다 늘어난다. 오른쪽 위에는 누적 덕분에 주문상세에서 고객으로 한 번에 조인하는 경로가, 아래에는 열쇠가 길어져 SQL이 복잡해진다는 대가가 적혀 있다. 아래 네 보기 카드 가운데 3번 조인 경로는 짧아지지만 SQL이 단순해진다는 설명이 옳지 않아 초록색 정답이다.</title>
  <defs>
    <marker id="cir-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#8fd8ea"/>
    </marker>
    <radialGradient id="cir-glow" cx="30%" cy="8%" r="85%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="426" fill="url(#cir-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">식별자 관계의 누적 — 열쇠는 A → B → C로 길어지고, 조인은 한 번에 끝난다</text>

  <rect x="20" y="40" width="270" height="52" rx="9" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="32" y="59" style="fill:#9fe4f5;font-size:9.8px;font-weight:700">A · 고객 (부모)</text>
  <text x="278" y="59" text-anchor="end" style="fill:#9fb0c8;font-size:8.2px">열쇠 1개</text>
  <text x="32" y="80" style="fill:#d3e9f2;font-size:8.8px;font-family:ui-monospace,monospace">PK: 고객번호</text>

  <line x1="155" y1="94" x2="155" y2="108" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#cir-ar)"/>
  <text x="165" y="105" style="fill:#7c8aa8;font-size:8px">1:N 식별자 관계</text>

  <rect x="20" y="110" width="270" height="66" rx="9" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="32" y="129" style="fill:#9fe4f5;font-size:9.8px;font-weight:700">B · 주문</text>
  <text x="278" y="129" text-anchor="end" style="fill:#9fb0c8;font-size:8.2px">열쇠 2개</text>
  <text x="32" y="150" style="fill:#d3e9f2;font-size:8.6px;font-family:ui-monospace,monospace">PK: 고객번호 + 주문번호</text>
  <text x="32" y="167" style="fill:#9fb0c8;font-size:8px">A의 열쇠를 물려받아 두 열이 되었다</text>

  <line x1="155" y1="178" x2="155" y2="194" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#cir-ar)"/>
  <text x="165" y="191" style="fill:#7c8aa8;font-size:8px">1:N 식별자 관계</text>

  <rect x="20" y="198" width="270" height="88" rx="9" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.75" stroke-width="1.4"/>
  <text x="32" y="217" style="fill:#9fe4f5;font-size:9.8px;font-weight:700">C · 주문상세</text>
  <text x="278" y="217" text-anchor="end" style="fill:#f7e39a;font-size:8.2px">열쇠 3개</text>
  <text x="32" y="238" style="fill:#d3e9f2;font-size:8.4px;font-family:ui-monospace,monospace">PK: 고객번호 + 주문번호 + 주문상세번호</text>
  <text x="32" y="258" style="fill:#9fb0c8;font-size:8px">→ A의 열쇠와 B의 열쇠가 모두 C의 주식별자 안에</text>
  <text x="32" y="274" style="fill:#9fb0c8;font-size:8px">→ 그래서 C만 보고도 고객번호를 안다</text>

  <rect x="310" y="40" width="430" height="112" rx="10" fill="#83c167" fill-opacity="0.06" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="324" y="60" style="fill:#b9dcab;font-size:9.6px;font-weight:700">얻는 것 — 조인 경로가 짧아진다 (주문상세에서 고객명 찾기)</text>
  <text x="324" y="82" style="fill:#d3e9f2;font-size:8.3px">관계선을 따라감:  주문상세 → 주문 → 고객      · JOIN 2번</text>
  <text x="324" y="100" style="fill:#b9dcab;font-size:8.3px;font-weight:700">식별자 누적:      주문상세 → 고객              · JOIN 1번</text>
  <text x="324" y="120" style="fill:#d3e9f2;font-size:8.2px;font-family:ui-monospace,monospace">ON 주문상세.고객번호 = 고객.고객번호   ← 열쇠가 C 안에 이미 있다</text>
  <text x="324" y="138" style="fill:#9fb0c8;font-size:8px">주문을 거쳐 갈 때 필요했던 조인 한 번을 건너뛴다</text>

  <rect x="310" y="162" width="430" height="124" rx="10" fill="#fc6255" fill-opacity="0.05" stroke="#fc6255" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="324" y="182" style="fill:#ff9b91;font-size:9.6px;font-weight:700">치르는 대가 — 열쇠가 길어지고 SQL은 복잡해진다</text>
  <text x="324" y="204" style="fill:#d3e9f2;font-size:8.2px">· PK 열쇠 수: A 1열 → B 2열 → C 3열 (단계마다 부모 키가 붙는다)</text>
  <text x="324" y="222" style="fill:#d3e9f2;font-size:8.2px">· INSERT·인덱스마다 긴 복합키를 통째로 실어야 한다</text>
  <text x="324" y="240" style="fill:#d3e9f2;font-size:8.2px">· 조인 조건도 여러 열을 AND로 묶는다 — 경로는 짧아도 문장은 무거워진다</text>
  <text x="324" y="262" style="fill:#f7e39a;font-size:8.2px">→ 그래서 중간 고리를 비식별자 관계로 끊어 키를 줄인다 (보기 ④)</text>
  <text x="324" y="278" style="fill:#9fb0c8;font-size:8px">"경로가 짧아졌다"와 "SQL이 단순해졌다"는 다른 이야기다</text>

  <rect x="20" y="306" width="171" height="82" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="328" style="fill:#8fd8ea;font-size:9.4px;font-weight:700">① A·B 키를 모두 포함</text>
  <text x="34" y="347" style="fill:#c3ccdf;font-size:8px">C의 주식별자는 A와 B의</text>
  <text x="34" y="362" style="fill:#c3ccdf;font-size:8px">주식별자를 모두 포함한다</text>
  <text x="34" y="379" style="fill:#9fb0c8;font-size:8px">→ 맞다 (C의 키 3열)</text>

  <rect x="203" y="306" width="171" height="82" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="217" y="328" style="fill:#8fd8ea;font-size:9.4px;font-weight:700">② 단계마다 키가 늘어남</text>
  <text x="217" y="347" style="fill:#c3ccdf;font-size:8px">이어 붙일수록 자식의</text>
  <text x="217" y="362" style="fill:#c3ccdf;font-size:8px">주식별자 속성 수가 는다</text>
  <text x="217" y="379" style="fill:#9fb0c8;font-size:8px">→ 맞다 (1열 → 2열 → 3열)</text>

  <rect x="386" y="306" width="171" height="82" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="400" y="328" style="fill:#b9dcab;font-size:9.4px;font-weight:700">③ SQL이 단순해진다</text>
  <text x="543" y="328" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">정답</text>
  <text x="400" y="347" style="fill:#c3ccdf;font-size:8px">경로는 짧아지지만 키가</text>
  <text x="400" y="362" style="fill:#c3ccdf;font-size:8px">길어져 SQL은 더 복잡해진다</text>
  <text x="400" y="379" style="fill:#b9dcab;font-size:8px">→ 옳지 않다 (정답)</text>

  <rect x="569" y="306" width="171" height="82" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="328" style="fill:#8fd8ea;font-size:9.4px;font-weight:700">④ 중간 고리를 끊는다</text>
  <text x="583" y="347" style="fill:#c3ccdf;font-size:8px">중간을 비식별자 관계로</text>
  <text x="583" y="362" style="fill:#c3ccdf;font-size:8px">바꿔 키 구성을 단순화한다</text>
  <text x="583" y="379" style="fill:#9fb0c8;font-size:8px">→ 맞다 (키를 줄일 수 있다)</text>

  <text x="380" y="412" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">정답 ③ — 조인 경로는 짧아지지만, 열쇠는 길어지고 SQL은 오히려 복잡해진다</text>
</svg>
<figcaption>그림 1 — 왼쪽: <b>1:N 식별자 관계</b>가 이어질 때마다 자식의 주식별자에 부모의 열쇠가 붙어 <b>1열 → 2열 → 3열</b>로 길어진다. 오른쪽 위: 그 덕분에 <b>C → A</b>로 바로 조인한다. 오른쪽 아래: 그 대가는 <b>길어진 키</b>다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>A → B → C, 열쇠가 한 개씩 늘어난다</b> 식별자 관계는 부모의 주식별자를 자식의 주식별자 안으로 넘긴다.</li>
<li><i style="--c:#83c167"></i><b>얻는 것 — 조인 경로 단축</b> C가 <code>고객번호</code>를 이미 들고 있어 중간의 B를 건너뛰고 A로 곧장 조인한다.</li>
<li><i style="--c:#fc6255"></i><b>치르는 대가 — 복합키 비대화</b> 키가 길어질수록 인덱스·입력·조인 조건이 무거워져 SQL은 복잡해진다. 정답 ③.</li>
</ul>
:::

::: explain 열쇠가 자식의 키 안으로 내려온다 — 식별자 관계가 누적될 때
## 1단계 — 식별자 관계가 이어지면 키가 그대로 물려 내려온다

식별자 관계는 **부모의 주식별자가 자식의 주식별자 구성 속성으로 들어오는** 관계다. ERD에서는 실선으로 그린다. 1:N 식별자 관계가 A → B → C로 이어지면 키는 이렇게 변한다.

| 엔터티 | 들어온 관계 | 주식별자 | 열쇠(속성) 수 |
| --- | --- | --- | --- |
| **A · 고객** | — | 고객번호 | 1 |
| **B · 주문** | A → B (1:N 식별자) | 고객번호 + **주문번호** | 2 |
| **C · 주문상세** | B → C (1:N 식별자) | 고객번호 + 주문번호 + **주문상세번호** | 3 |

$$PK(C) \;=\; \underbrace{PK(A)}_{\text{고객번호}} \;\cup\; \{\text{주문번호}\} \;\cup\; \{\text{주문상세번호}\}, \qquad |PK(C)| = 1 + 1 + 1 = 3$$

- B의 주식별자는 A의 `고객번호`에 자기 열쇠 `주문번호`를 더한 두 열이다.
- C는 B의 주식별자(이미 `고객번호`를 품고 있다)를 통째로 물려받고, 자기 열쇠 `주문상세번호`를 더한다.
- 그래서 **C의 주식별자 안에는 A의 주식별자와 B의 주식별자가 모두 들어 있다** — 보기 ①이 맞는 이유다. 단계가 늘수록 자식의 주식별자 속성 수가 는다 — 보기 ②도 맞다.

::: note 왜 '축약'이 아니고 '누적'인가
비식별자 관계라면 부모의 주식별자가 자식의 **일반 속성(외래키)** 자리로 내려와 키를 키우지 않는다. 식별자 관계로 이어 붙일 때만 부모의 열쇠가 자식의 **주식별자 상자 안**에 들어와 자리를 차지한다. 그래서 "식별자 관계의 누적"이라는 말을 쓴다.
:::

## 2단계 — 얻는 것: 조상의 열쇠를 들고 있어 조인을 건너뛴다

C의 주식별자 안에 `고객번호`가 이미 있으므로, 주문상세에서 고객명을 알고 싶을 때 **주문(B)을 거치지 않고** 고객(A)과 곧장 붙일 수 있다.

```sql
-- 식별자 관계 누적: C가 고객번호를 이미 들고 있다 → B를 건너뛰고 A로 바로 조인 (JOIN 1번)
SELECT d.주문상세번호, d.상품명, a.고객명
FROM 주문상세 d
JOIN 고객 a ON a.고객번호 = d.고객번호
WHERE d.주문번호 = 'O100';
```

SQLite에서 `고객(고객번호 PK)` → `주문(고객번호 + 주문번호 PK)` → `주문상세(고객번호 + 주문번호 + 주문상세번호 PK)` 세 테이블을 만들고 위 질의를 실행하면, `D01 등산화 김고객` 처럼 `주문` 테이블을 전혀 읽지 않고 결과가 나온다. `PRAGMA table_info(주문상세)`로 보면 `고객번호`·`주문번호`가 주식별자 1·2번 열(경로 ①)로 들어 있음을 확인할 수 있다.

관계선 A—B—C를 따라가는 질의라면 `주문상세 → 주문` 조인에 `주문 → 고객` 조인까지 **JOIN 2번**이 필요하다. 누적된 식별자 관계에서는 이 중 한 번을 건너뛴다. 이것이 "조인 경로가 짧아진다"는 말의 뜻이다.

## 3단계 — 치르는 대가: 열쇠가 길수록 무거워진다

그런데 그 짧아진 경로의 값은 **키가 길어지는 것**으로 치른다.

| 보는 곳 | 1단계(A) | 2단계(B) | 3단계(C) |
| --- | --- | --- | --- |
| 주식별자 열 수 | 1 | 2 | 3 |
| 행 하나를 넣을 때 함께 적는 키 값 | 1개 | 2개 | 3개 |
| 인덱스 크기(같은 행 수 기준) | 작다 | 커진다 | 가장 크다 |
| 조인 조건에 묶이는 열 | 1개 | 2개 | 3개 |

- **입력 부담**: `주문상세` 한 행을 넣을 때마다 `고객번호`·`주문번호`·`주문상세번호`를 모아서 적어야 한다.
- **인덱스·저장 공간**: 주식별자로 만든 인덱스마다 긴 복합키가 들어가 키 크기와 비교 비용이 함께 는다.
- **SQL 문장**: 조인 조건이 여러 열을 `AND`로 묶어야 하므로 짧아진 경로만큼 문장이 무거워진다. 게다가 "조인 경로가 짧아진다"는 장점만 보고 식별자 관계를 계속 이어 붙이기 쉽다.

::: formula
$$\text{조인 경로가 짧아진다} \;\; \nRightarrow \;\; \text{SQL이 단순해진다}$$
:::

조인이 한 번 줄었다고 해서 SQL이 단순해지는 것은 아니다. 키가 여러 열로 길어지면 조인 조건·`SELECT` 열·인덱스가 함께 불어나 **오히려 읽기 어려운 SQL**이 된다. 그래서 보기 ③ "조인 경로는 짧아지지만 SQL이 단순해진다"는 앞 절반은 맞고 뒤 절반이 틀린, 이 문제가 노린 옳지 않은 설명이다.

## 4단계 — 그래서 고리를 하나 끊는다: 비식별자 관계로의 전환

키가 너무 길어졌다 싶으면 중간 단계의 관계를 **비식별자 관계**로 바꾼다. B→C를 비식별자 관계로 바꾸면 B의 키는 C의 주식별자 상자 밖(일반 외래키 속성)으로 내려가고, C의 주식별자는 자기 열쇠 `주문상세번호`만으로 구성된다.

| 구분 | 모두 식별자 관계 (누적) | B→C를 비식별자 관계로 |
| --- | --- | --- |
| C의 주식별자 | 고객번호 + 주문번호 + 주문상세번호 (3열) | 주문상세번호 (1열) |
| B의 키가 C에서 있는 자리 | 주식별자 안 (PK 구성) | 일반 속성(외래키) |
| 조인 경로 | 열쇠가 PK 안에 있어 C → A로 곧장 | 관계를 따라 C → B → A |
| 키 길이·입력 부담 | 길고 무겁다 | 짧고 가볍다 |

현업 지침도 **식별자 관계는 꼭 필요한 곳에만 쓰고, 기본은 비식별자 관계로 두어 조인 경로와 키 복잡도를 조율**하라는 쪽이다. 보기 ④가 "필요한 경우 중간 단계를 비식별자 관계로 바꾸어 키 구성을 단순화할 수 있다"고 한 이유다.

::: trap "조인 경로가 짧아지니까 SQL도 단순해진다"
줄어든 것은 **조인 횟수**다. 키가 길어지면 조인 조건과 인덱스가 무거워져 **문장은 오히려 복잡해진다**. '조인 경로 단축'과 'SQL 단순화'를 같은 말로 바꿔 놓는 것이 이 문제의 함정이다.
:::

::: trap "식별자 관계로 다 이어야 조인이 짧아서 좋다"
짧아진 경로는 그럴듯하지만, 단계마다 열쇠가 한 개씩 붙어 3단계만 넘어가도 키가 세 열이 된다. 키가 길면 인덱스·입력·조인 조건이 모두 무거워지므로 **적절히 섞는 것**이 설계다.
:::

::: trap "비식별자 관계로 바꾸면 조인을 아예 안 해도 된다"
아니다. 비식별자 관계에서도 부모의 키는 자식에 **외래키**로 남는다. 바뀌는 것은 그 키가 자식의 주식별자 상자 **안**에 있느냐 **밖**에 있느냐, 그리고 그 결과 키 길이와 조인 방식이 어떻게 달라지느냐다.
:::

::: trap "'C는 A와 B의 주식별자를 포함할 수 있다'의 '수 있다'가 어색하다"
포함할 수 있다는 표현은 맞다. 오히려 "모두 포함한다"로 읽어도 성립한다. C의 주식별자 세 열 가운데 앞의 두 열이 정확히 A와 B의 주식별자다.
:::

## 5단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① C의 주식별자는 A와 B의 주식별자를 모두 포함할 수 있다 | **O** | C의 PK는 `고객번호`(A의 PK) + `주문번호`(B의 PK 구성) + `주문상세번호` 세 열이다 |
| ② 이어 붙이면 자식의 주식별자 속성 수가 늘어난다 | **O** | 1열 → 2열 → 3열. 단계마다 부모의 열쇠가 하나씩 붙는다 |
| ③ 조인 경로는 짧아지지만 SQL이 단순해진다 | **✕ → 정답** | 경로는 짧아지지만 키가 길어져 조건·인덱스·입력이 무거워진다. SQL은 복잡해진다 |
| ④ 중간을 비식별자 관계로 바꿔 키 구성을 단순화할 수 있다 | **O** | 비식별자 관계로 끊으면 자식의 주식별자가 자기 열쇠만으로 줄어든다 |

문제는 "가장 적절하지 않은 것"을 고르는 것이다. ③은 앞 절반(조인 경로 단축)이 맞아서 그럴듯하게 읽히지만, 뒤 절반(SQL이 단순해진다)이 정반대이므로 정답은 **③**이다.

::: note 한 줄 판별
**"식별자 관계 누적 = 열쇠 누적. 조인은 줄지만 키가 길어져 SQL은 복잡해진다 · 키가 부담되면 중간 고리를 비식별자 관계로 끊는다."**
:::

::: note 함께 보기
- [「부모의 키가 자식의 키 안으로 들어가는가 — 식별자 관계와 비식별자 관계」](/posts/2026-12-17-identifying-vs-nonidentifying-relationship/) — 두 관계의 기본 구분. 이 글은 그 관계를 세 단계로 이어 붙였을 때를 다룬다
- [「긴 열쇠를 번호표 하나로 — 인조식별자, 바꾸면 얻는 것과 잃는 것」](/posts/2026-12-20-surrogate-identifier/) — 길어진 복합키를 대리키 하나로 줄이는 선택지
- [「일이 일어날 때마다 한 줄씩 쌓인다 — 행위 엔터티, 두 부모가 만나는 기록의 장부」](/posts/2026-12-31-active-entity-ledger/) — 두 부모의 키를 함께 물려받는 복합 식별자의 예
:::
:::

::: practice 다른 단계, 같은 계산
고객(A) → 주문(B) → 주문상세(C) → 배송(D)이 각각 **1:N 식별자 관계**로 이어져 있고, 각 엔터티는 자기만의 식별자 속성을 하나씩 더 가진다(고객번호 · 주문번호 · 주문상세번호 · 배송번호). 이때 **D의 주식별자**는 모두 몇 개의 속성으로 구성되는가?

::: choices
1개
2개
3개
4개
:::

::: answer 정답 4번 · 풀이
**4개** — 고객번호 + 주문번호 + 주문상세번호 + 배송번호.

| 엔터티 | 주식별자 | 속성 수 |
| --- | --- | --- |
| A · 고객 | 고객번호 | 1 |
| B · 주문 | 고객번호 + 주문번호 | 2 |
| C · 주문상세 | 고객번호 + 주문번호 + 주문상세번호 | 3 |
| D · 배송 | 고객번호 + 주문번호 + 주문상세번호 + **배송번호** | **4** |

식별자 관계가 한 단계 이어질 때마다 부모의 주식별자가 통째로 자식의 주식별자 안으로 들어오고, 자식은 자기 열쇠를 하나 더한다. 그래서 단계 수만큼(여기서는 A·B·C·D 네 개) 열쇠가 하나씩 늘어 4개가 된다. 같은 이유로 ④의 "중간을 비식별자 관계로 바꾼다"는 선택은 이 사슬을 3개나 2개로 줄이는 설계 조치가 된다.

::: note 출처
SQLD 47회 복원 기출에서 다룬 식별자 관계의 누적 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다. 조인 경로 단축은 SQLite에서 세 테이블을 만들어 직접 질의해 확인했습니다.
:::
:::
:::
