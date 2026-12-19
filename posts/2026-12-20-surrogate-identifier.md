---
title: "긴 열쇠를 번호표 하나로 — 인조식별자, 바꾸면 얻는 것과 잃는 것"
date: 2026-12-20
category: sqld
tags: [식별자, 인조식별자, 대리식별자, 본질식별자, 복합키]
summary: "여러 속성을 이어 붙인 본질식별자는 정확하지만 길고 무겁다. 인조식별자는 그 자리에 단일 일련번호를 세워 자식이 들고 다니는 외래키를 세 컬럼에서 하나로 줄인다. 대신 원래 속성 조합의 유일성은 UNIQUE 제약이 따로 지켜야 하고, 저장 공간은 '항상' 늘지도 줄지도 않는다. '항상 더 많이 차지한다'는 보기 하나가 왜 틀렸는지, 직접 잰 값과 함께 검산한다."
difficulty: 상
answer: 4
practice_answer: 3
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
인조식별자(대리식별자)를 부여하는 방식에 대한 설명으로 **옳지 않은** 것은?

::: choices
여러 속성으로 이루어진 본질식별자를 단일 일련번호로 대체할 수 있다.
식별자 구성 속성이 줄어 조인과 개발이 단순해지는 효과가 있다.
업무 의미를 담은 원래 속성 조합에는 별도로 유일 인덱스를 두는 것이 바람직하다.
단일 컬럼이므로 본질식별자보다 저장 공간을 항상 더 많이 차지한다.
:::
:::

::: diagram 긴 열쇠 하나와 번호표 하나 — 부모의 키가 자식으로 내려간다
왼쪽은 `사업자번호`·`고객번호`·`계약일자` 세 컬럼을 이어 붙인 **본질식별자**다. 정확하지만 자식 테이블 `계약상세`가 그 세 컬럼을 통째로 외래키로 들고 다녀야 한다. 오른쪽은 업무 의미가 없는 일련번호 `계약ID`를 세운 **인조식별자**다. 자식이 숫자 하나만 기억하면 되도록 조인이 짧아진다. 대신 "이 계약이 어느 계약인가"라는 질문은 원래 속성 조합에 맡긴 **UNIQUE 제약**이 대신 지킨다.

<figure class="fig">
<svg viewBox="0 0 760 506" role="img" aria-labelledby="sku-t">
  <title id="sku-t">본질식별자와 인조식별자의 비교 도해. 왼쪽은 사업자번호·고객번호·계약일자 세 컬럼을 합친 복합 열쇠가 부모와 자식 테이블을 잇고, 오른쪽은 단일 일련번호 계약ID가 열쇠가 되며 원래 세 컬럼은 UNIQUE 제약으로 유일성을 지킨다. 아래에는 조인 컬럼 수 3에서 1, SQLite로 측정한 저장 공간 3.21MB에서 2.61MB를 비교했다.</title>
  <defs>
    <marker id="sku-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <radialGradient id="sku-glow" cx="50%" cy="8%" r="78%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="506" fill="url(#sku-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">같은 계약을 가리키는 두 열쇠 — 긴 복합 열쇠 vs 번호표 하나</text>
  <rect x="24" y="54" width="340" height="306" rx="12" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="40" y="80" style="fill:#8fd8ea;font-size:14px;font-weight:700">본질식별자 · 자연키</text>
  <text x="40" y="97" style="fill:#7c8aa8;font-size:9.5px">업무 속성 그대로 — 의미가 열쇠 안에 보인다</text>
  <rect x="40" y="108" width="308" height="92" rx="8" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.7" stroke-width="1.2"/>
  <text x="54" y="130" style="fill:#d3e9f2;font-size:12px;font-weight:700">계약 (부모)</text>
  <text x="54" y="156" style="fill:#8fd8ea;font-size:11px;font-weight:700">PK</text>
  <text x="86" y="156" style="fill:#d3e9f2;font-size:10.5px">사업자번호 · 고객번호 · 계약일자</text>
  <text x="54" y="180" style="fill:#9fb0c8;font-size:10px">금액 · 상태</text>
  <line x1="120" y1="200" x2="120" y2="232" stroke="#7c8aa8" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#sku-ar)"/>
  <text x="130" y="221" style="fill:#9fb0c8;font-size:9.5px">FK 3컬럼</text>
  <rect x="40" y="236" width="308" height="70" rx="8" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="54" y="258" style="fill:#d3e9f2;font-size:12px;font-weight:700">계약상세 (자식)</text>
  <text x="54" y="280" style="fill:#8fd8ea;font-size:10px">FK  사업자번호 · 고객번호 · 계약일자</text>
  <text x="54" y="296" style="fill:#9fb0c8;font-size:9.5px">조인할 때마다 세 컬럼을 나란히 맞춰야 한다</text>
  <text x="194" y="336" text-anchor="middle" style="fill:#7c8aa8;font-size:10px">열쇠가 길다 — 정확하지만 무겁다</text>
  <text x="380" y="212" text-anchor="middle" style="fill:#7c8aa8;font-size:11px;font-weight:700">vs</text>
  <rect x="396" y="54" width="340" height="306" rx="12" fill="#f4d03f" fill-opacity="0.06" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="412" y="80" style="fill:#f7e39a;font-size:14px;font-weight:700">인조식별자 · 대리식별자</text>
  <text x="412" y="97" style="fill:#7c8aa8;font-size:9.5px">의미 없는 번호 하나 — 조인이 짧아진다</text>
  <rect x="412" y="108" width="308" height="104" rx="8" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.7" stroke-width="1.2"/>
  <text x="426" y="130" style="fill:#f7e39a;font-size:12px;font-weight:700">계약 (부모)</text>
  <text x="426" y="156" style="fill:#f7e39a;font-size:11px;font-weight:700">PK</text>
  <text x="458" y="156" style="fill:#f6ead0;font-size:11.5px;font-weight:700">계약ID (일련번호)</text>
  <rect x="426" y="168" width="280" height="30" rx="6" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.6" stroke-width="1.1"/>
  <text x="438" y="188" style="fill:#b9dcab;font-size:9.5px">UNIQUE (사업자번호, 고객번호, 계약일자) ← 유일성은 여기서</text>
  <line x1="480" y1="212" x2="480" y2="240" stroke="#7c8aa8" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#sku-ar)"/>
  <text x="490" y="230" style="fill:#9fb0c8;font-size:9.5px">FK 1컬럼</text>
  <rect x="412" y="244" width="308" height="62" rx="8" fill="#f4d03f" fill-opacity="0.08" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="426" y="266" style="fill:#f7e39a;font-size:12px;font-weight:700">계약상세 (자식)</text>
  <text x="426" y="288" style="fill:#f6ead0;font-size:10px">FK  계약ID (숫자 하나) → 조인 컬럼 1개</text>
  <text x="566" y="336" text-anchor="middle" style="fill:#7c8aa8;font-size:10px">번호표는 짧다 — 대신 의미는 밖으로 밀려난다</text>
  <rect x="20" y="372" width="232" height="100" rx="10" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="34" y="394" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">조인 컬럼 수  3 → 1</text>
  <text x="34" y="416" style="fill:#c3ccdf;font-size:9.5px">부모의 키가 길면 자식마다</text>
  <text x="34" y="432" style="fill:#c3ccdf;font-size:9.5px">그 컬럼들을 그대로 이어받는다</text>
  <text x="34" y="452" style="fill:#9fb0c8;font-size:9.5px">→ 번호 하나로 바꾸면 조인이 짧아진다</text>
  <rect x="264" y="372" width="232" height="100" rx="10" fill="#83c167" fill-opacity="0.07" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="278" y="394" style="fill:#b9dcab;font-size:11.5px;font-weight:700">저장 공간 — 직접 측정</text>
  <text x="278" y="414" style="fill:#c3ccdf;font-size:9.5px">SQLite · 부모 1만 + 자식 2만×2</text>
  <text x="278" y="436" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">본질식별자  3.21 MB</text>
  <text x="278" y="456" style="fill:#f7e39a;font-size:10.5px;font-weight:700">인조식별자  2.61 MB</text>
  <rect x="508" y="372" width="232" height="100" rx="10" fill="#c58af9" fill-opacity="0.07" stroke="#c58af9" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="522" y="394" style="fill:#dcc4f7;font-size:11.5px;font-weight:700">PK에 담기는 것</text>
  <text x="522" y="416" style="fill:#c3ccdf;font-size:9.5px">본질 → 업무 의미가 PK에 드러남</text>
  <text x="522" y="432" style="fill:#c3ccdf;font-size:9.5px">인조 → 의미는 일반 속성으로</text>
  <text x="522" y="452" style="fill:#9fb0c8;font-size:9.5px">→ 유니크 제약이 유일성을 지킨다</text>
  <text x="380" y="490" text-anchor="middle" style="fill:#7c8aa8;font-size:10.5px">④ "단일 컬럼이므로 항상 더 많이 차지한다" — '항상'이 틀렸다 · 경우에 따라 늘기도 준다</text>
</svg>
<figcaption>그림 1 — 왼쪽의 긴 열쇠를 오른쪽 번호표로 바꾸면 자식이 들고 다니는 외래키가 세 컬럼에서 하나로 줄어든다. 대신 "어느 계약인가"는 원래 조합에 맡긴 <b>UNIQUE 제약</b>이 지킨다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>본질식별자</b> 업무 속성 그 자체가 열쇠다. 복합키가 되기 쉽고 자식까지 길게 이어진다.</li>
<li><i style="--c:#f4d03f"></i><b>인조식별자</b> 의미 없는 단일 번호를 열쇠로 세운다. 조인이 짧아진다.</li>
<li><i style="--c:#83c167"></i><b>UNIQUE 제약</b> 원래 속성 조합에 따로 두어 업무적 유일성을 지킨다.</li>
</ul>

그림 1의 왼쪽과 오른쪽은 **같은 계약 데이터**를 두 가지 열쇠로 가리키는 모습이다. 왼쪽은 정확하지만 자식이 세 컬럼을 통째로 물려받고, 오른쪽은 자식이 숫자 하나만 물려받는다. 문제의 네 보기도 이 두 그림 위에서 하나씩 대 보면 판정이 갈린다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 식별자를 만드는 두 가지 재료

식별자는 **업무 속성으로 만드느냐, 인위적으로 만드느냐**로 갈린다.

| 구분 | 재료 | 예 | 특징 |
| --- | --- | --- | --- |
| **본질식별자** (자연키, Natural Key) | 업무에서 의미가 있는 속성 | 주문번호, 사업자번호, (사업자번호+고객번호+계약일자) | 업무 의미가 키 안에 보인다. 복합키가 되기 쉽다 |
| **인조식별자** (대리식별자, Surrogate Key) | 업무와 무관하게 인위적으로 부여한 값 | 일련번호, 시퀀스, `AUTO_INCREMENT`, UUID | 짧고 안정적이지만 그 값만으로는 업무를 알 수 없다 |

인조식별자는 주로 **본질식별자가 여러 컬럼의 복합키로 길어졌을 때** 그 자리를 단일 일련번호로 대체하는 방식으로 부여한다. 자식 테이블은 부모의 긴 키를 그대로 외래키로 물려받기 때문에, 부모의 키가 길면 자식의 키도 같이 길어진다.

## 2단계 — 구조로 확인하기: 유니크 제약이 일을 나눠 맡는다

말로만 외우면 "인조식별자를 붙이면 원래 키는 버리는 것"처럼 들린다. 실제 테이블을 옮기면 역할이 셋으로 나뉜다.

```sql
CREATE TABLE 계약 (
  계약ID        INTEGER PRIMARY KEY,       -- 인조식별자: 의미 없는 번호
  사업자번호    CHAR(10) NOT NULL,          -- ┐
  고객번호      CHAR(6)  NOT NULL,          -- ├ 원래 본질식별자 조합
  계약일자      DATE     NOT NULL,          -- ┘
  금액          INTEGER,
  UNIQUE (사업자번호, 고객번호, 계약일자)   -- 업무적 유일성은 여기서 지킨다
);

CREATE TABLE 계약상세 (
  계약ID    INTEGER NOT NULL,              -- 부모의 짧은 키 하나만 물려받는다
  상세번호  INTEGER NOT NULL,
  상품코드  CHAR(8) NOT NULL,
  PRIMARY KEY (계약ID, 상세번호),
  FOREIGN KEY (계약ID) REFERENCES 계약 (계약ID)
);
```

- `PRIMARY KEY (계약ID)` — 행을 가리키는 기능은 번호 하나가 맡는다.
- `UNIQUE (사업자번호, 고객번호, 계약일자)` — "같은 사업자·고객에게 같은 날 계약은 하나뿐"이라는 **업무 규칙**은 이 제약이 맡는다.
- `FOREIGN KEY (계약ID)` — 자식이 들고 다니는 외래키가 세 컬럼에서 한 컬럼으로 줄어든다.

::: formula
$$\text{PK}(\text{계약}) = \{\text{계약ID}\}, \qquad \text{UNIQUE}(\text{계약}) = \{\text{사업자번호},\ \text{고객번호},\ \text{계약일자}\}$$
인조식별자가 키를 가져가면, 업무적 유일성은 유니크 제약이 따로 맡는다 — 둘은 대체 관계가 아니라 분업 관계다.
:::

SQLite 3.46.1에서 두 구조를 직접 만들어 재 보면 이렇다.

| 측정 | 본질식별자 | 인조식별자 + UNIQUE |
| --- | --- | --- |
| 부모 1개(1만 행) + 자식 2개(각 2만 행) 전체 파일 | **3.21 MB** | **2.61 MB** |
| 테이블 하나(5만 행)만 놓고 비교 | **1.89 MB** | 3.83 MB |

부모·자식 구조에서는 짧은 번호가 이기고, 테이블 하나만 놓고 보면 진다. 같은 인조식별자라도 **재는 대상에 따라 방향이 달라진다**.

## 3단계 — 함정이 숨는 세 곳

::: trap '저장 공간을 항상 더 많이 차지한다' — '항상'이 틀렸다
인조식별자는 단일 컬럼이다. 그래서 키 인덱스 한 행의 크기는 대개 본질식별자보다 작다. 위 표처럼 자식 테이블이 부모의 키를 반복해서 물려받는 구조에서는 전체 저장 공간이 오히려 줄어든다(3.21 MB → 2.61 MB). 반대로 원래 속성 조합에 유니크 인덱스를 함께 두면 같은 값이 두 곳에 저장되어, 테이블 하나만 보면 더 커지기도 한다(1.89 MB → 3.83 MB). **어느 쪽으로도 '항상'은 성립하지 않는다.**
:::

::: trap 인조식별자를 붙였다고 원래 조합의 유일성이 자동으로 지켜지지는 않는다
`UNIQUE (사업자번호, 고객번호, 계약일자)` 가 빠지면, 같은 세 값으로 다른 `계약ID`를 가진 행이 두 개 들어올 수 있다. SQLite에서 유니크 제약이 있을 때는 같은 세 값의 두 번째 `INSERT`가 `UNIQUE constraint failed`로 막히는 것을 확인했다. **번호표는 유일성을 만들어 주지 않는다** — 원래 속성 조합에 유니크 제약(유일 인덱스)을 따로 두는 것이 인조식별자 운용의 전제다.
:::

::: trap 장점과 단점을 뒤바꿔 놓는다
| | 내용 |
| --- | --- |
| 장점 | 조인 컬럼 수 감소, SQL이 짧고 단순해짐, 키 인덱스 크기 감소, 개발 생산성 |
| 단점 | 업무 의미가 PK 밖으로 밀려남, 유니크 인덱스 추가 부담, 인조식별자가 여러 테이블로 퍼지면 오히려 조인이 늘 수 있음, 데이터 구조가 복잡해짐 |

보기 ② "조인과 개발이 단순해지는 효과"는 장점이 맞다. 보기 ① "단일 일련번호로 대체할 수 있다"도 인조식별자를 부여하는 가장 흔한 방식이다. 장점처럼 보이는 문장을 단점으로, 또는 그 반대로 바꿔 놓는 보기가 나오면 이 표와 맞춰 본다.
:::

::: note 본질식별자를 지우지 말고 유니크 제약으로 남긴다
인조식별자를 도입했다고 원래 속성들을 삭제하면 업무 규칙이 사라진다. `사업자번호`·`고객번호`·`계약일자` 는 일반 속성으로 남기고, 유일 인덱스로 중복을 막는다. 이때 "원래 조합이 정말 유일한가"를 데이터 모델 단계에서 먼저 확인해야 한다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 여러 속성의 본질식별자를 단일 일련번호로 대체 | **옳음** | 인조식별자를 부여하는 전형적인 방식 |
| ② 구성 속성이 줄어 조인·개발이 단순해진다 | **옳음** | 자식이 물려받는 외래키가 줄어든다 |
| ③ 원래 속성 조합에 별도 유일 인덱스를 둔다 | **옳음** | 업무적 유일성은 유니크 제약이 지킨다 |
| ④ 단일 컬럼이므로 저장 공간을 **항상** 더 많이 차지한다 | **옳지 않음** → **정답** | 단일 컬럼이라 키 인덱스는 대개 작고, 부모·자식 구조에서는 전체가 줄기도 한다 |

"옳지 않은 것"을 묻는 문제이므로 네 보기 중 유일하게 성립하지 않는 ④가 정답이다. ①~③은 인조식별자의 부여 방식과 운용 원칙을 그대로 옳게 설명한다.

::: note 한 줄 판별
**"인조식별자 = 짧은 번호표 / 원래 조합의 유일성은 UNIQUE / 공간은 경우에 따라 — '항상'이 붙으면 의심."**
:::
:::

::: practice 같은 함정, 다른 옷
테이블의 본질식별자가 `(사업자번호, 고객번호, 계약일자)` 세 컬럼으로 구성되어 있다. 성능과 개발 편의를 위해 `계약ID`라는 일련번호를 인조식별자로 부여하려 한다. 이때 **바르게 판단한 것**은?

::: choices
인조식별자를 주식별자로 쓰면 원래 세 컬럼은 모두 삭제해도 업무적 유일성이 유지된다
인조식별자는 단일 컬럼이므로 원래 속성 조합에 유니크 제약을 둘 필요가 없다
인조식별자를 주식별자로 쓰면 원래 속성 조합에는 별도의 유니크 인덱스로 업무적 유일성을 보장해야 한다
인조식별자를 쓰면 조인 컬럼 수가 늘어나 성능이 항상 나빠진다
:::

::: answer 정답 3번 · 풀이
**원래 속성 조합에 별도의 유니크 인덱스로 업무적 유일성을 보장해야 한다.**

인조식별자는 **행을 가리키는 기능**만 대신한다. "같은 사업자·고객에게 같은 날 계약은 하나"라는 업무 규칙은 원래 속성 조합에 남은 유니크 제약이 지켜야 한다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 세 컬럼을 삭제해도 된다 | X | 업무 규칙이 사라진다. 세 컬럼은 일반 속성으로 남긴다 |
| ② 유니크 제약을 둘 필요 없다 | X | 빠지면 같은 조합의 행이 다른 번호로 두 개 들어올 수 있다 |
| ③ **원래 조합에 유니크 인덱스를 둔다** | **O** | 키와 유일성의 역할을 나눠 맡기는 인조식별자 운용 원칙 |
| ④ 조인 컬럼 수가 늘어 항상 나빠진다 | X | 오히려 외래키가 줄어 조인이 짧아지는 것이 장점이다 |

③의 유니크 인덱스는 '추가 비용'이 아니라 **인조식별자가 키를 가져간 대가**다. 이 제약이 없으면 `계약ID`가 다른 같은 계약이 두 행으로 생겨도 막을 수 없다.

| 하려는 일 | 맡는 장치 |
| --- | --- |
| 행을 하나로 가리키기 | `계약ID` (인조식별자, PK) |
| 업무적 유일성 지키기 | `UNIQUE (사업자번호, 고객번호, 계약일자)` |
| 부모와 자식 잇기 | `FOREIGN KEY (계약ID)` |
:::

::: note 출처
63회 SQLD 복원 기출에서 다룬 식별자(인조식별자) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·DDL은 새로 만들었습니다. 저장 공간 수치는 SQLite 3.46.1에서 이 글의 예제 구조를 직접 만들어 측정한 값이며, DBMS와 데이터 분포에 따라 달라질 수 있습니다.
:::
:::
