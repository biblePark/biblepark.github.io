---
title: "선 하나가 몇 개와 이어지는가 — 관계의 차수(Cardinality)"
date: 2026-12-28
category: sqld
tags: [관계, 차수, 카디널리티, 선택성, 옵셔널리티, 방향성, 식별자 관계, 데이터 모델링, 까마귀발]
summary: "관계의 차수(Cardinality)는 한쪽 인스턴스 하나에 상대 인스턴스가 몇 개 대응하는지를 1:1, 1:N, M:N으로 나타낸다. 까마귀발 표기의 의미와 함께 차수·선택성(옵셔널리티)·방향성·식별성을 나란히 놓고, 네 보기를 하나씩 검산해 '몇 개'와 '반드시 있나'를 구분한다."
difficulty: 하
answer: 3
practice_answer: 2
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
한쪽 엔터티의 인스턴스 하나에 대응하는 상대 엔터티의 인스턴스 수를 1:1, 1:N, M:N으로 표현한 것을 무엇이라고 하는가?

::: choices
관계의 방향성
관계의 선택성(Optionality)
관계의 차수(Cardinality)
관계의 식별성
:::
:::

::: diagram 까마귀발은 '여러 개'를 뜻한다
두 엔터티를 잇는 선에는 **세 가지 질문**이 붙는다 — "상대가 **몇 개**와 이어지나(차수)", "상대가 **반드시** 있어야 하나(선택성)", "부모 키가 자식 키로 **들어가나(식별성)**". 그림 1 왼쪽처럼 고객 한 명에서 주문 세 건으로 갈라지는 까마귀발 선이 바로 **관계의 차수(Cardinality)** 다. 한 인스턴스에 대응하는 상대 인스턴스의 수를 1:1, 1:N, M:N으로 표현한다. 정답은 ③ **관계의 차수(Cardinality)** 이다.

<figure class="fig">
<svg viewBox="0 0 760 520" role="img" aria-labelledby="rc-t">
  <title id="rc-t">관계의 차수 도해. 왼쪽 위에는 고객 1명 상자에서 세 개의 주문 상자로 갈라지는 까마귀발 선이 1대 다 관계를 나타내고, 오른쪽 위에는 1대1, 1대N, M대N 세 가지 차수 모양이 정리되어 있다. 가운데에는 방향성, 선택성, 차수, 식별성 네 개념 카드가 있고 3번 차수 카드가 초록색 정답이다. 아래에 정답 3번과 용어 참고가 적혀 있다.</title>
  <defs>
    <marker id="rc-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#8fd8ea"/>
    </marker>
    <radialGradient id="rc-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="520" fill="url(#rc-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">관계의 차수(Cardinality) — 한 인스턴스에 대응하는 상대 인스턴스의 수 (1:1 · 1:N · M:N)</text>

  <rect x="20" y="36" width="360" height="214" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="34" y="58" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">고객 1명 → 주문 여러 건</text>
  <text x="34" y="75" style="fill:#9fb0c8;font-size:8.5px">까마귀발 쪽(주문)이 '여러 개'를 뜻한다</text>

  <rect x="40" y="98" width="112" height="44" rx="8" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.7" stroke-width="1.2"/>
  <text x="96" y="117" text-anchor="middle" style="fill:#d3e9f2;font-size:10px;font-weight:700">고객 1</text>
  <text x="96" y="132" text-anchor="middle" style="fill:#9fb0c8;font-size:8px">C001 김철수</text>

  <line x1="152" y1="120" x2="234" y2="120" stroke="#8fd8ea" stroke-width="1.6"/>
  <text x="193" y="112" text-anchor="middle" style="fill:#f7e39a;font-size:9.5px;font-weight:700">1 : N</text>

  <line x1="234" y1="120" x2="252" y2="98" stroke="#8fd8ea" stroke-width="1.4"/>
  <line x1="234" y1="120" x2="252" y2="132" stroke="#8fd8ea" stroke-width="1.4"/>
  <line x1="234" y1="120" x2="252" y2="166" stroke="#8fd8ea" stroke-width="1.4"/>

  <rect x="252" y="84" width="112" height="28" rx="6" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="262" y="102" style="fill:#d3e9f2;font-size:9px">주문 O-101</text>
  <rect x="252" y="118" width="112" height="28" rx="6" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="262" y="136" style="fill:#d3e9f2;font-size:9px">주문 O-102</text>
  <rect x="252" y="152" width="112" height="28" rx="6" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="262" y="170" style="fill:#d3e9f2;font-size:9px">주문 O-103</text>

  <text x="34" y="204" style="fill:#c3ccdf;font-size:8.3px">· 주문 1건은 고객 1명에게만 속한다 → 주문 → 고객은 1:1</text>
  <text x="34" y="220" style="fill:#c3ccdf;font-size:8.3px">· 고객 1명은 주문 여러 건과 이어진다 → 고객 → 주문은 1:N</text>
  <text x="34" y="238" style="fill:#f7e39a;font-size:8.8px;font-weight:700">이 '몇 개'가 바로 관계의 차수(Cardinality)</text>

  <rect x="396" y="36" width="344" height="214" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="410" y="58" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">차수의 세 가지 모양</text>

  <rect x="408" y="70" width="320" height="50" rx="7" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="424" y="100" style="fill:#f7e39a;font-size:12px;font-weight:700">1 : 1</text>
  <text x="484" y="90" style="fill:#d3e9f2;font-size:9px;font-weight:700">사원 한 명 ↔ 사원증 한 개</text>
  <text x="484" y="107" style="fill:#c3ccdf;font-size:8.3px">양쪽 모두 최대 1개씩 대응한다</text>

  <rect x="408" y="126" width="320" height="50" rx="7" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="424" y="156" style="fill:#f7e39a;font-size:12px;font-weight:700">1 : N</text>
  <text x="484" y="146" style="fill:#d3e9f2;font-size:9px;font-weight:700">고객 한 명 ↔ 주문 여러 건</text>
  <text x="484" y="163" style="fill:#c3ccdf;font-size:8.3px">한쪽만 여러 개 — 문제의 그림</text>

  <rect x="408" y="182" width="320" height="50" rx="7" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="424" y="212" style="fill:#f7e39a;font-size:12px;font-weight:700">M : N</text>
  <text x="484" y="202" style="fill:#d3e9f2;font-size:9px;font-weight:700">학생 여러 명 ↔ 강좌 여러 개</text>
  <text x="484" y="219" style="fill:#c3ccdf;font-size:8.3px">양쪽 모두 여러 개와 대응한다</text>

  <rect x="20" y="270" width="171" height="96" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="292" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">① 관계의 방향성</text>
  <text x="34" y="310" style="fill:#9fb0c8;font-size:8.3px">어느 쪽을 가리키나</text>
  <text x="34" y="332" style="fill:#c3ccdf;font-size:8.5px">관계가 읽히는 방향</text>
  <text x="34" y="349" style="fill:#c3ccdf;font-size:8.5px">예: 주문 → 고객</text>

  <rect x="203" y="270" width="171" height="96" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="217" y="292" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">② 관계의 선택성</text>
  <text x="217" y="310" style="fill:#9fb0c8;font-size:8.3px">상대가 반드시 있나</text>
  <text x="217" y="332" style="fill:#c3ccdf;font-size:8.5px">필수(Mandatory)</text>
  <text x="217" y="349" style="fill:#c3ccdf;font-size:8.5px">선택(Optional)</text>

  <rect x="386" y="270" width="171" height="96" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="400" y="292" style="fill:#b9dcab;font-size:10.5px;font-weight:700">③ 관계의 차수</text>
  <text x="547" y="292" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">정답</text>
  <text x="400" y="310" style="fill:#9fb0c8;font-size:8.3px">상대가 몇 개인가</text>
  <text x="400" y="332" style="fill:#c3ccdf;font-size:8.5px">1:1 · 1:N · M:N</text>
  <text x="400" y="349" style="fill:#c3ccdf;font-size:8.5px">Cardinality</text>

  <rect x="569" y="270" width="171" height="96" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="292" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">④ 관계의 식별성</text>
  <text x="583" y="310" style="fill:#9fb0c8;font-size:8.3px">부모 키가 자식 키로?</text>
  <text x="583" y="332" style="fill:#c3ccdf;font-size:8.5px">식별 / 비식별 관계</text>
  <text x="583" y="349" style="fill:#c3ccdf;font-size:8.5px">주식별자 상속 여부</text>

  <rect x="20" y="382" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="409" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ③ 관계의 차수(Cardinality) — 한 인스턴스에 대응하는 상대 인스턴스의 수(1:1 · 1:N · M:N)</text>

  <rect x="20" y="438" width="720" height="34" rx="9" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.45" stroke-width="1.1"/>
  <text x="36" y="459" style="fill:#f7e39a;font-size:8.5px">용어 참고 — 문헌에 따라 '차수(Degree)'를 관계에 참여하는 엔터티 수로 쓰기도 하지만, SQLD의 관계 차수(Cardinality)는 인스턴스 대응 수다.</text>

  <text x="380" y="500" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① 방향성 ✕ · ② 선택성 ✕ · ③ 차수 ○ (정답) · ④ 식별성 ✕</text>
</svg>
<figcaption>그림 1 — 고객 하나에서 주문 셋으로 갈라지는 까마귀발이 <b>1:N</b>. 선에 붙는 "몇 개인가"라는 질문이 <b>관계의 차수</b>이고, "반드시 있어야 하나"는 별개의 질문(선택성)이다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>관계의 차수 — 상대가 몇 개</b> 한 인스턴스에 대응하는 상대 인스턴스의 수를 1:1 · 1:N · M:N으로 표현한다.</li>
<li><i style="--c:#f4d03f"></i><b>까마귀발 표기</b> 선 끝이 세 갈래로 갈라진 모양이 "여러 개(多)"를 뜻한다.</li>
<li><i style="--c:#83c167"></i><b>정답 ③ 관계의 차수(Cardinality)</b> "1:1, 1:N, M:N으로 표현"이 차수의 정의 그 자체다.</li>
</ul>
:::

::: explain 네 단계로 따라가기
## 1단계 — 엔터티 사이의 선, 그 선에 붙는 질문

관계(Relationship)는 엔터티 사이의 업무적 연관이다. "고객이 주문한다"에서 고객과 주문을 잇는 선 하나를 그으면, 그 선에는 세 가지 질문이 붙는다.

| 질문 | 이름 | 답의 모양 |
| --- | --- | --- |
| 상대가 **몇 개**와 이어지나? | **관계의 차수(Cardinality)** | 1:1 · 1:N · M:N |
| 상대가 **반드시** 있어야 하나? | 선택성(Optionality) | 필수(Mandatory) · 선택(Optional) |
| 부모의 키가 자식의 키로 **들어가나?** | 식별성 | 식별 관계 · 비식별 관계 |

문제가 묻는 "1:1, 1:N, M:N으로 표현한 것"이 바로 첫 번째, **관계의 차수(Cardinality)** 다.

::: formula
$$a \in A \text{ 하나에 대응하는 } B \text{ 인스턴스의 수} \;=\; \bigl|\{\, b \in B : (a, b) \in R \,\}\bigr| \;\in\; \{\,1,\; N\,\}$$
:::

## 2단계 — 1:1 · 1:N · M:N을 읽는 법

| 차수 | 뜻 | 예 | 읽는 방향 |
| --- | --- | --- | --- |
| **1:1** | 한 인스턴스가 상대 **최대 1개**와 대응 | 사원 ↔ 사원증 | 양쪽 모두 1 |
| **1:N** | 한쪽은 **1개**, 다른 쪽은 **여러 개**와 대응 | 고객 1 ↔ 주문 N | 고객에서 주문으로 가면 1:N |
| **M:N** | **양쪽 모두 여러 개**와 대응 | 학생 M ↔ 강좌 N | 양쪽 다 多 |

세 번째, M:N 관계는 관계형 데이터베이스에서 그대로 테이블 두 개로 표현할 수 없다. 그래서 **교차(매핑) 엔터티**를 하나 끼워 M:N을 1:N 두 개로 풀어낸다 — "수강" 엔터티가 학생과 강좌 사이에 들어가는 식이다.

집합으로 말하면, $a \in A$ 하나에 대응하는 $B$ 인스턴스의 수가 $1$ 이면 1:1, $N$ 이면 1:N이다.

::: note 고객 → 주문, 주문 → 고객: 어느 쪽에서 읽는지가 중요하다
같은 1:N 관계도 **고객에서 주문을 볼 때는 1:N**, **주문에서 고객을 볼 때는 N:1** 이다. 문제에서 "한쪽 인스턴스 하나에 대응하는 상대 인스턴스의 수"라는 표현은 이 **대응하는 쪽의 수**를 묻는다. 고객 한 명에 주문이 세 개 매달렸으므로 고객에서 본 차수는 1:N이다.
:::

## 3단계 — 헷갈리는 네 단어를 나란히 놓는다

| 용어 | 묻는 질문 | 이 표에서 |
| --- | --- | --- |
| **방향성** | 관계를 어느 쪽에서 읽는가 | 주문 → 고객처럼 한쪽 방향으로 참조 |
| **선택성(Optionality)** | 상대 인스턴스가 **반드시** 있어야 하나? | "주문은 반드시 고객이 있다(필수)" / "고객은 주문이 없어도 된다(선택)" |
| **차수(Cardinality)** | 상대 인스턴스가 **몇 개**와 이어지나? | 고객 1명 ↔ 주문 여러 건 → 1:N |
| **식별성** | 부모의 주식별자가 자식의 주식별자로 **상속**되나? | 상속 → 식별 관계, 아니면 → 비식별 관계 |

::: trap "1:M의 M은 '최대 M개'일 뿐, 반드시 있어야 한다는 뜻이 아니다"
차수는 대응 수의 **최댓값**($1$ 또는 $N$)을 말한다. 주문이 **하나도 없는 고객**을 허용할지는 차수가 아니라 대응 수의 **최솟값**($0$ 인지 $1$ 인지)을 정하는 **선택성(옵셔널리티)** 이 정한다. "고객은 주문이 반드시 하나 이상 있어야 한다"는 문장은 옵셔널리티(필수) 문제이지 차수 문제가 아니다.
:::

::: trap "선택성(Optionality)과 헷갈리지 않는다"
선택성은 "상대가 **반드시** 있어야 하나?"의 질문이고, 차수는 "상대가 **몇 개**와 대응하나?"의 질문이다. 교재에 따라 선택성을 **선택사양(Optionality)** 으로 표기하기도 하는데 같은 말이다. 선택성은 관계를 맺는 두 엔터티 중 어느 쪽이 **필수**인지(예: 주문이 있으면 고객은 반드시 있어야 한다)를 따진다.

::: formula
$$\underbrace{\text{상대가 몇 개?}}_{\text{차수(Cardinality)}} \;\neq\; \underbrace{\text{없어도 되나?}}_{\text{선택성(Optionality)}} \;\neq\; \underbrace{\text{부모 키를 물려받나?}}_{\text{식별성}}$$
:::
:::

::: note '차수'라는 말이 두 가지로 쓰이는 문헌
ER 모델링 문헌에는 관계에 **참여하는 엔터티 수**를 차수(Degree)라 부르거나(둘이면 이항 관계), 인스턴스 대응 수를 차수(Cardinality)라 부르는 경우가 섞여 있다. SQLD의 **관계의 차수(Cardinality)** 는 문제의 문장 그대로 **인스턴스 간 대응 수(1:1, 1:N, M:N)** 를 뜻한다 — 시험은 이 뜻으로 묻는다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 관계의 방향성 | **X** | 관계가 가리키는 방향(어느 쪽에서 읽는지)이다. 대응 인스턴스의 수가 아니다 |
| ② 관계의 선택성(Optionality) | **X** | 상대가 반드시 있어야 하는지(필수/선택)를 나타낸다 |
| ③ **관계의 차수(Cardinality)** | **O → 정답** | 한 인스턴스에 대응하는 상대 인스턴스의 수 — 1:1, 1:N, M:N |
| ④ 관계의 식별성 | **X** | 부모의 주식별자가 자식의 주식별자로 상속되는지(식별/비식별)를 가른다 |

문제 문장의 "1:1, 1:N, M:N으로 표현"이 차수의 표기법 그 자체다. 정답은 ③이다.

::: note 한 줄 판별
**"상대가 몇 개? = 차수(Cardinality) · 없어도 되나? = 선택성(Optionality) · 부모 키를 물려받나? = 식별성."**
:::

::: note 함께 보기
- [「부모의 키가 자식의 키 안으로 들어가는가 — 식별자 관계와 비식별자 관계」](/posts/2026-12-17-identifying-vs-nonidentifying-relationship/) — 네 번째 질문(식별성)을 그림으로
- [「값이 설 자리를 미리 정해 둔다 — 속성과 도메인(Domain)」](/posts/2026-12-27-attribute-domain/) — 인스턴스·카디널리티·옵셔널리티·도메인 네 이름을 나란히 비교
- [「동그라미에서 인덱스까지 — 개념·논리·물리 3단계 모델링」](/posts/2026-12-18-three-level-data-modeling/) — 관계가 어느 단계에서 그려지는지
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 관계의 차수(Cardinality)에 대한 설명으로 **옳지 않은** 것은?

::: choices
한 고객이 여러 주문을 낼 수 있으면 고객과 주문의 관계는 1:N이다.
상대 엔터티의 인스턴스가 반드시 존재해야 하는지 여부를 나타낸다.
1:1, 1:N, M:N으로 표현한다.
한 인스턴스에 대응하는 상대 인스턴스의 수를 나타낸다.
:::

::: answer 정답 2번 · 풀이
**상대 엔터티의 인스턴스가 반드시 존재해야 하는지 여부를 나타낸다** — 이것은 차수가 아니라 **선택성(Optionality)** 이다.

차수는 **몇 개**와 대응하는지(1:1 · 1:N · M:N), 선택성은 **반드시** 있어야 하는지(필수 · 선택)를 말한다. 두 질문을 바꿔 놓은 보기가 정답이다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 고객 1명 ↔ 주문 여러 건 → 1:N | **O** | 한 인스턴스에 상대 여러 인스턴스가 대응하는 대표적인 1:N |
| ② **반드시 존재해야 하는지 여부** | **✕ → 정답** | 선택성(Optionality)의 정의다. 차수는 대응 수를 본다 |
| ③ 1:1, 1:N, M:N으로 표현 | **O** | 차수의 표기법 그 자체다 |
| ④ 대응하는 상대 인스턴스의 수 | **O** | 차수의 정의 그대로다 |

| 궁금한 것 | 답하는 개념 |
| --- | --- |
| 상대가 몇 개와 이어지나 | 차수(Cardinality) |
| 상대가 없어도 되나 | 선택성(Optionality) |
| 부모 키를 물려받나 | 식별성 |
| 어느 쪽에서 읽나 | 방향성 |

::: note 출처
55회 SQLD 복원 기출에서 다룬 관계의 차수 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
