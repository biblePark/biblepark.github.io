---
title: "JOIN은 집합이다 — LEFT JOIN이 INNER JOIN이 되는 그 한 줄"
date: 2026-12-15
category: sqld
tags: [JOIN, 집합, NULL, 실행 순서]
summary: "LEFT OUTER JOIN에 WHERE 조건을 하나 붙였을 뿐인데 결과 행이 사라진다. 두 테이블을 집합으로 놓고 보면 그 이유가 한 번에 보인다. 조인 네 가지를 벤다이어그램으로 다시 그리고, NULL과 COUNT가 만드는 함정까지 짚는다."
difficulty: 중
---

::: problem 기출 변형 · 2과목 SQL 활용
아래 두 테이블이 있다. 회원은 4명, 주문은 4건이며, `M09` 는 회원 테이블에 없는 회원ID다.

| 회원ID | 이름 | 등급 |
| --- | --- | --- |
| M01 | 김 | A |
| M02 | 이 | B |
| M03 | 박 | (NULL) |
| M04 | 최 | C |

| 주문ID | 회원ID | 금액 |
| --- | --- | --- |
| O-1 | M01 | 12000 |
| O-2 | M01 | 8000 |
| O-3 | M03 | (NULL) |
| O-4 | M09 | 5000 |

**다음 SQL의 실행 결과로 옳은 것은?**

```sql
SELECT COUNT(*) AS CNT
FROM 회원 R LEFT OUTER JOIN 주문 O
     ON R.회원ID = O.회원ID
WHERE O.금액 > 3000 ;
```

::: choices
1행
2행
3행
4행
:::
:::

::: diagram 두 개의 원, 그리고 한 줄의 WHERE
조인은 **두 집합을 키로 이어 붙이는 일**이다. 회원을 왼쪽 원 $A$, 주문을 오른쪽 원 $B$ 로 두면, 모든 조인은 "이 두 원 중 어느 부분을 결과로 남길 것인가"라는 한 가지 질문으로 바뀐다.

<figure class="fig">
<svg viewBox="0 0 760 400" role="img" aria-labelledby="fig1-t">
  <title id="fig1-t">회원 A 4행과 주문 B 4행의 벤다이어그램. 교집합 3행, A만 2행, B만 1행. LEFT JOIN 결과는 회원 전체 5행.</title>
  <defs>
    <clipPath id="lens-h"><circle cx="470" cy="210" r="125"/></clipPath>
    <mask id="onlyB-h">
      <rect x="0" y="0" width="760" height="400" fill="#fff"/>
      <circle cx="290" cy="210" r="125" fill="#000"/>
    </mask>
    <radialGradient id="glow-h" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.26"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect x="0" y="0" width="760" height="400" fill="url(#glow-h)" opacity="0.5"/>

  <g class="region">
    <circle cx="290" cy="210" r="125" fill="#58c4dd" fill-opacity="0.10"/>
    <circle cx="470" cy="210" r="125" fill="#58c4dd" fill-opacity="0.10" clip-path="url(#lens-h)"/>
  </g>

  <g mask="url(#onlyB-h)" class="dropped">
    <circle cx="470" cy="210" r="125" fill="#fc6255" fill-opacity="0.055"/>
    <circle cx="470" cy="210" r="125" fill="none" stroke="#fc6255" stroke-opacity="0.45"
            stroke-width="1.4" stroke-dasharray="5 7"/>
  </g>

  <circle cx="290" cy="210" r="125" fill="none" stroke="#58c4dd" stroke-width="2.2" class="ring"/>
  <circle cx="470" cy="210" r="125" fill="none" stroke="#7c8aa8" stroke-width="1.8" class="ring"/>

  <g class="rows" style="fill:#7fe0f5">
    <circle cx="232" cy="188" r="6.5"/>
    <circle cx="262" cy="215" r="6.5"/>
  </g>
  <g class="rows" style="fill:#f4d03f">
    <circle cx="364" cy="193" r="6"/>
    <circle cx="382" cy="212" r="6"/>
    <circle cx="400" cy="193" r="6"/>
  </g>
  <g class="rows" style="fill:#fc6255">
    <circle cx="516" cy="205" r="6.5" fill-opacity="0.85"/>
  </g>

  <text x="250" y="70" text-anchor="middle" style="fill:#9fe4f5;font-size:13px;font-weight:600">회원 A · 4행</text>
  <text x="516" y="70" text-anchor="middle" style="fill:#c3ccdf;font-size:13px;font-weight:600">주문 B · 4행</text>

  <text x="238" y="290" text-anchor="middle" style="fill:#58c4dd;font-size:26px;font-weight:700">2</text>
  <text x="238" y="312" text-anchor="middle" style="fill:#6e7a94;font-size:11px">A에만</text>

  <text x="380" y="292" text-anchor="middle" style="fill:#f4d03f;font-size:26px;font-weight:700">3</text>
  <text x="380" y="312" text-anchor="middle" style="fill:#6e7a94;font-size:11px">조인 성립</text>

  <text x="516" y="290" text-anchor="middle" style="fill:#fc6255;font-size:26px;font-weight:700">1</text>
  <text x="516" y="312" text-anchor="middle" style="fill:#6e7a94;font-size:11px">B에만</text>

  <path d="M290 335 L290 358" stroke="#58c4dd" stroke-width="1.2"/>
  <text x="290" y="376" text-anchor="middle" style="fill:#58c4dd;font-size:12.5px">LEFT JOIN 결과 = 2 + 3 = <tspan style="font-weight:700">5행</tspan></text>

  <path d="M516 335 L516 358" stroke="#fc6255" stroke-width="1.2" stroke-dasharray="3 3"/>
  <text x="516" y="376" text-anchor="middle" style="fill:#fc6255;font-size:12.5px">오른쪽에만 있는 1행은 버려진다</text>

  <text x="60" y="212" text-anchor="middle" style="fill:#4d5872;font-size:22px;font-family:monospace">A</text>
  <text x="640" y="212" text-anchor="middle" style="fill:#4d5872;font-size:22px;font-family:monospace">B</text>
</svg>
<figcaption>그림 1 — 조인은 집합 연산이다. LEFT JOIN은 왼쪽 원 전체를 남긴다.</figcaption>
</figure>

왼쪽 원 전체(2 + 3 = 5행)가 `LEFT JOIN` 의 결과다. 오른쪽에만 있는 1행(`O-4`, 회원ID `M09`)은 왼쪽에 짝이 없으므로 **결과에 끼지 못한다**. 조인 네 가지는 이 그림에서 남길 영역만 바꾼 것이다.

<div class="fig-grid">
<figure class="mini">
<svg viewBox="0 0 200 130" role="img" aria-label="INNER JOIN: 교집합만 남는다">
<defs><clipPath id="lens-i"><circle cx="118" cy="58" r="42"/></clipPath></defs>
<circle class="region" cx="82" cy="58" r="42" fill="#f4d03f" fill-opacity="0.3" clip-path="url(#lens-i)"/>
<circle cx="82" cy="58" r="42" fill="none" stroke="#7c8aa8" stroke-width="1.5"/>
<circle cx="118" cy="58" r="42" fill="none" stroke="#7c8aa8" stroke-width="1.5"/>
<text x="82" y="14" text-anchor="middle" style="font-size:10px">A</text>
<text x="118" y="14" text-anchor="middle" style="font-size:10px">B</text>
</svg>
<figcaption>INNER · 3행</figcaption>
</figure>
<figure class="mini is-active">
<svg viewBox="0 0 200 130" role="img" aria-label="LEFT JOIN: 왼쪽 원 전체가 남는다">
<circle class="region" cx="82" cy="58" r="42" fill="#58c4dd" fill-opacity="0.22"/>
<circle cx="82" cy="58" r="42" fill="none" stroke="#58c4dd" stroke-width="1.6"/>
<circle cx="118" cy="58" r="42" fill="none" stroke="#7c8aa8" stroke-width="1.5"/>
<text x="82" y="14" text-anchor="middle" style="font-size:10px">A</text>
<text x="118" y="14" text-anchor="middle" style="font-size:10px">B</text>
</svg>
<figcaption>LEFT · 5행</figcaption>
</figure>
<figure class="mini">
<svg viewBox="0 0 200 130" role="img" aria-label="RIGHT JOIN: 오른쪽 원 전체가 남는다">
<circle class="region" cx="118" cy="58" r="42" fill="#83c167" fill-opacity="0.22"/>
<circle cx="82" cy="58" r="42" fill="none" stroke="#7c8aa8" stroke-width="1.5"/>
<circle cx="118" cy="58" r="42" fill="none" stroke="#83c167" stroke-width="1.6"/>
<text x="82" y="14" text-anchor="middle" style="font-size:10px">A</text>
<text x="118" y="14" text-anchor="middle" style="font-size:10px">B</text>
</svg>
<figcaption>RIGHT · 4행</figcaption>
</figure>
<figure class="mini">
<svg viewBox="0 0 200 130" role="img" aria-label="FULL OUTER JOIN: 두 원 전체가 남는다">
<circle class="region" cx="82" cy="58" r="42" fill="#9a7bff" fill-opacity="0.2"/>
<circle class="region" cx="118" cy="58" r="42" fill="#9a7bff" fill-opacity="0.2"/>
<circle cx="82" cy="58" r="42" fill="none" stroke="#9a7bff" stroke-width="1.5"/>
<circle cx="118" cy="58" r="42" fill="none" stroke="#9a7bff" stroke-width="1.5"/>
<text x="82" y="14" text-anchor="middle" style="font-size:10px">A</text>
<text x="118" y="14" text-anchor="middle" style="font-size:10px">B</text>
</svg>
<figcaption>FULL · 6행</figcaption>
</figure>
</div>

색이 칠해진 영역이 결과다. `INNER` 는 교집합 3행, `LEFT` 는 왼쪽 전체 5행, `RIGHT` 는 오른쪽 전체 4행, `FULL` 은 둘 다 6행. 여기까지는 누구나 맞힌다. **문제는 그다음 줄, `WHERE` 다.**
:::

::: explain 세 단계로 따라가기
## 1단계 — 조인은 "짝을 지어 늘어놓기"다

조인의 결과는 키가 같은 행끼리 짝지어진 **새로운 표**다. 왼쪽 4행, 오른쪽 4행이라도 키가 겹치면 행 수가 늘어난다. `M01` 은 주문이 2건이므로 조인 결과에서 **2행으로 복제**된다.

| 결과 행 | 회원ID | 이름 | 주문ID | 금액 |
| --- | --- | --- | --- | --- |
| 1 | M01 | 김 | O-1 | 12000 |
| 2 | M01 | 김 | O-2 | 8000 |
| 3 | M03 | 박 | O-3 | (NULL) |
| 4 | M02 | 이 | (NULL) | (NULL) |
| 5 | M04 | 최 | (NULL) | (NULL) |

`LEFT JOIN` 은 왼쪽에 짝이 없는 행(`M02`, `M04`)을 **버리지 않고 NULL로 채워서** 남긴다. 그래서 4번·5번 행이 생기고, 총 5행이 된다. (표의 행 순서는 이해를 돕기 위한 것이고, 실제 조회 결과의 순서는 보장되지 않는다. 순서가 필요하면 `ORDER BY` 를 써야 한다.)

::: note 조인 결과의 행 수를 세는 식
키가 같은 행이 $n$ 개 있으면 $n$ 행으로 늘어난다. 그래서 조인 결과의 크기는 "행 수의 합"이 아니라 **짝의 개수**로 정해진다.

::: formula
$$|A \bowtie B| = \sum_{a \in A} \bigl|\{\, b \in B : a.k = b.k \,\}\bigr|$$
:::

여기에 "짝이 없는 왼쪽 행"을 더한 것이 `LEFT JOIN` 이다. 이 합이 5가 되는 순간, 원본 4행짜리 표가 5행이 되는 이유가 설명된다.
:::

## 2단계 — WHERE는 조인이 끝난 뒤에 온다

SQL이 적힌 순서(`SELECT` → `FROM` → `WHERE`)와 **실제로 계산되는 순서**는 다르다. `WHERE` 는 언제나 조인 결과 위에서 실행된다.

<figure class="fig">
<svg viewBox="0 0 760 168" role="img" aria-label="SQL 실행 순서: FROM, JOIN, WHERE, GROUP BY, HAVING, SELECT, ORDER BY. WHERE가 조인 뒤에 온다.">
  <g style="font-family:monospace">
    <rect x="16" y="46" width="88" height="38" rx="7" fill="#172033" stroke="#33415c"/>
    <text x="60" y="70" text-anchor="middle" style="fill:#b9c3da;font-size:12px">FROM</text>

    <rect x="120" y="46" width="88" height="38" rx="7" fill="#172033" stroke="#33415c"/>
    <text x="164" y="70" text-anchor="middle" style="fill:#b9c3da;font-size:12px">JOIN</text>

    <rect x="224" y="40" width="104" height="50" rx="8" fill="#2a1417" stroke="#fc6255" stroke-width="1.6"/>
    <text x="276" y="70" text-anchor="middle" style="fill:#fc6255;font-size:12.5px;font-weight:700">WHERE</text>

    <rect x="344" y="46" width="104" height="38" rx="7" fill="#172033" stroke="#33415c"/>
    <text x="396" y="70" text-anchor="middle" style="fill:#b9c3da;font-size:11.5px">GROUP BY</text>

    <rect x="464" y="46" width="88" height="38" rx="7" fill="#172033" stroke="#33415c"/>
    <text x="508" y="70" text-anchor="middle" style="fill:#b9c3da;font-size:11.5px">HAVING</text>

    <rect x="568" y="46" width="80" height="38" rx="7" fill="#172033" stroke="#33415c"/>
    <text x="608" y="70" text-anchor="middle" style="fill:#b9c3da;font-size:12px">SELECT</text>

    <rect x="664" y="46" width="80" height="38" rx="7" fill="#172033" stroke="#33415c"/>
    <text x="704" y="70" text-anchor="middle" style="fill:#b9c3da;font-size:11px">ORDER BY</text>

    <g stroke="#3d4a66" stroke-width="1.2">
      <path d="M104 65 L118 65"/><path d="M328 65 L342 65"/><path d="M448 65 L462 65"/>
      <path d="M552 65 L566 65"/><path d="M648 65 L662 65"/>
    </g>
    <g fill="#3d4a66">
      <polygon points="118,65 113,62 113,68"/><polygon points="342,65 337,62 337,68"/>
      <polygon points="462,65 457,62 457,68"/><polygon points="566,65 561,62 561,68"/>
      <polygon points="662,65 657,62 657,68"/>
    </g>
  </g>
  <path d="M276 90 L276 112" stroke="#fc6255" stroke-width="1.2" stroke-dasharray="3 3"/>
  <text x="276" y="132" text-anchor="middle" style="fill:#fc6255;font-size:11.5px">방금 만든 NULL 행이 여기서 걸러진다</text>
</svg>
<figcaption>그림 2 — 작성 순서와 계산 순서. <code>WHERE</code> 는 조인 뒤, <code>GROUP BY</code> 앞.</figcaption>
</figure>

`M02`·`M04` 행은 조인 단계에서 살아남았지만, `O.금액` 이 `NULL` 이다. `WHERE O.금액 > 3000` 은 이 두 행을 통과시키지 못한다. **결과적으로 LEFT JOIN으로 살려낸 행을 WHERE가 다시 지워버린 셈**이다.

## 3단계 — NULL 비교는 참도 거짓도 아니다

`NULL` 은 값이 아니라 "모름"이다. 그래서 `NULL > 3000` 의 결과는 `FALSE` 가 아니라 **`UNKNOWN`** 이고, `WHERE` 는 `UNKNOWN` 을 거짓과 똑같이 취급한다. `M03`(`금액 NULL`)도 같은 이유로 빠진다.

남는 행은 `M01` 의 두 건뿐이다. `12000 > 3000` 참, `8000 > 3000` 참. 따라서 **`COUNT(*)` = 2, 정답은 2행(2번)**이다.

::: trap 조건을 WHERE에 쓰면 LEFT가 INNER가 된다
"왼쪽은 무조건 살린다"는 약속은 **`ON` 절 안에서만** 유효하다. 오른쪽 테이블에 조건을 걸어야 한다면 위치를 옮겨야 한다.

```sql
-- 의도: 금액 3000 초과 주문이 있는 회원만, 없으면 NULL로
SELECT R.회원ID, O.주문ID, O.금액
FROM 회원 R LEFT OUTER JOIN 주문 O
     ON R.회원ID = O.회원ID
    AND O.금액 > 3000 ;   -- 조건은 ON 절에
```

`ON` 에 쓴 조건은 **짝을 고르는 기준**이 되고, `WHERE` 에 쓴 조건은 **결과를 거르는 기준**이 된다. 같은 문장인데 결과 행 수가 달라지는 이유가 여기에 있다.
:::

::: trap NULL을 비교 연산자로 잡으려 하지 말 것
`= NULL`, `<> NULL` 은 모두 `UNKNOWN` 이다. `NULL` 을 찾을 때는 `IS NULL` / `IS NOT NULL` 을 쓴다. `NOT IN` 목록에 `NULL` 이 섞이면 전체가 `UNKNOWN` 이 되어 **한 행도 반환되지 않는** 함정도 같은 뿌리다.
:::

::: note COUNT(*)와 COUNT(열)의 차이
`COUNT(*)` 는 행의 개수, `COUNT(열)` 은 그 열이 `NULL` 이 아닌 행의 개수다. 위 결과에 `COUNT(*)` 를 물으면 5, `COUNT(O.주문ID)` 를 물으면 3이다. 조인 문제에서 "행 수"와 "값이 있는 행 수"를 바꿔 놓는 것이 가장 흔한 오답 유도다.
:::
:::

::: practice 같은 함정, 다른 옷
아래 SQL의 두 결과 `A`, `B` 의 값으로 옳은 것은?

```sql
SELECT COUNT(*)       AS A,
       COUNT(O.금액)  AS B
FROM 회원 R LEFT OUTER JOIN 주문 O
     ON R.회원ID = O.회원ID ;
```

::: choices
A = 4, B = 4
A = 5, B = 2
A = 5, B = 3
A = 6, B = 3
:::

::: answer 정답 2번 · 풀이
**A = 5, B = 2**

`WHERE` 가 없으므로 LEFT JOIN 결과가 그대로 남는다. 1단계 표의 5행이 전부 살아 있으니 `COUNT(*)` 는 **5**.

`COUNT(O.금액)` 은 `O.금액` 이 `NULL` 이 아닌 행만 센다. 5행 중 `O.금액` 에 값이 있는 행은 `O-1`(12000), `O-2`(8000) 둘뿐이다. `O-3` 은 원래 `NULL` 이고, `M02`·`M04` 는 짝이 없어 NULL로 채워졌다. 따라서 **2**.

| 회원ID | O.금액 | COUNT(*) | COUNT(O.금액) |
| --- | --- | --- | --- |
| M01 | 12000 | 1 | 1 |
| M01 | 8000 | 1 | 1 |
| M03 | (NULL) | 1 | 0 |
| M02 | (NULL) | 1 | 0 |
| M04 | (NULL) | 1 | 0 |
| **합계** |  | **5** | **2** |

`COUNT(*)` 와 `COUNT(열)` 은 조인 문제에서 거의 항상 같이 나온다. 행 수를 묻는지, 값이 채워진 행 수를 묻는지 먼저 확인하는 습관이 오답을 막는다.
:::
:::
