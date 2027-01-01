---
title: "밑줄 하나가 아무 글자나 삼킨다 — LIKE 와일드카드와 ESCAPE 한 글자"
date: 2027-01-02
category: sqld
tags: [LIKE, ESCAPE, 와일드카드, WHERE 절, 패턴 매칭, 이스케이프, SQL 기본]
summary: "LIKE의 %는 여러 글자, _는 한 글자를 뜻하는 와일드카드다. 상품코드에 밑줄이 든 행만 찾으려고 LIKE '%_%'를 쓰면 '한 글자 이상 있는 모든 값'이 걸린다. 패턴 안의 _를 보통 글자로 굳히려면 ESCAPE로 이스케이프 문자를 지정해 LIKE '%\_%' ESCAPE '\'처럼 쓴다. ESCAPE가 없는 '%#_%'나 패턴이 아닌 '='와 비교하며 네 보기를 검산한다."
difficulty: 중
answer: 2
practice_answer: 3
---

::: problem 기출 변형 · 2과목 SQL 기본 및 활용
상품코드 값 가운데 **밑줄(`_`)이 글자로 들어간 행**(예: `SP_12`, `AC_3`)만 골라내려고 한다. 밑줄을 와일드카드가 아니라 **보통 글자**로 인식하게 하는 WHERE 조건으로 옳은 것은? (Oracle 기준)

::: choices
WHERE 상품코드 LIKE '%_%'
WHERE 상품코드 LIKE '%\_%' ESCAPE '\'
WHERE 상품코드 LIKE '%#_%'
WHERE 상품코드 = '%_%'
:::
:::

::: diagram 글자 하나가 와일드카드로 바뀌는 순간
그림 1 왼쪽처럼 패턴 `'%\_%'` 는 세 조각으로 읽는다. 앞뒤의 `%` 는 **아무 글자나 여러 개**를 뜻하는 유리구슬이지만, `ESCAPE '\'` 가 붙은 가운데 `\_` 는 **글자 `_` 하나**로 굳은 단단한 블록이다. 그래서 `SP_12`·`AC_3` 처럼 밑줄이 진짜 있는 값만 남고, 다섯 글자이면서 밑줄이 없는 `SPX12`·`SP-12` 는 빠진다. 오른쪽 위처럼 ESCAPE 없이 `LIKE '%_%'` 를 쓰면 가운데 `_` 가 "아무 한 글자"가 되어 **한 글자 이상 있는 다섯 값이 모두** 걸린다. 보기 넷 중 밑줄을 글자로 굳히는 것은 **②** 하나다.

<figure class="fig">
<svg viewBox="0 0 760 504" role="img" aria-labelledby="le-t">
  <title id="le-t">LIKE와 ESCAPE 도해. 왼쪽 패널에는 패턴 '%\_%' ESCAPE '\' 가 세 조각, 곧 % 유리구슬, 글자로 굳은 밑줄 블록, % 유리구슬로 그려져 있고 상품코드 SP_12와 AC_3는 일치, SPX12와 SP-12와 DESK는 제외된다. 오른쪽 패널에는 ESCAPE 없이 '%_%'를 쓰면 다섯 값이 모두 걸리고, '%#_%'는 값에 #이 없어 0행이며, '= %_%'는 등호라 패턴을 해석하지 않아 0행임을 보여 준다. 아래 네 보기 카드 가운데 2번이 초록색 정답이다.</title>
  <defs>
    <radialGradient id="le-glow" cx="50%" cy="5%" r="85%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="504" fill="url(#le-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">LIKE '%\_%' ESCAPE '\' — ESCAPE가 붙은 밑줄만 보통 글자로 굳는다</text>

  <rect x="20" y="38" width="400" height="330" rx="10" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="57" style="fill:#8fd8ea;font-size:9.2px;font-weight:700">① 패턴을 세 조각으로 읽는다 — LIKE '%\_%' ESCAPE '\'</text>

  <rect x="36" y="68" width="100" height="56" rx="10" fill="#58c4dd" fill-opacity="0.14" stroke="#58c4dd" stroke-opacity="0.8" stroke-width="1.4" stroke-dasharray="5 4"/>
  <text x="86" y="96" text-anchor="middle" style="fill:#8fd8ea;font-size:22px;font-weight:700;font-family:ui-monospace,monospace">%</text>
  <text x="86" y="114" text-anchor="middle" style="fill:#9fb0c8;font-size:8px">아무 글자나 여러 개</text>

  <rect x="150" y="68" width="128" height="56" rx="10" fill="#83c167" fill-opacity="0.20" stroke="#83c167" stroke-opacity="0.9" stroke-width="1.8"/>
  <text x="214" y="96" text-anchor="middle" style="fill:#b9dcab;font-size:20px;font-weight:700;font-family:ui-monospace,monospace">\_</text>
  <text x="214" y="114" text-anchor="middle" style="fill:#b9dcab;font-size:8px">ESCAPE가 붙어 글자 _ 로 굳음</text>

  <rect x="292" y="68" width="100" height="56" rx="10" fill="#58c4dd" fill-opacity="0.14" stroke="#58c4dd" stroke-opacity="0.8" stroke-width="1.4" stroke-dasharray="5 4"/>
  <text x="342" y="96" text-anchor="middle" style="fill:#8fd8ea;font-size:22px;font-weight:700;font-family:ui-monospace,monospace">%</text>
  <text x="342" y="114" text-anchor="middle" style="fill:#9fb0c8;font-size:8px">아무 글자나 여러 개</text>

  <text x="34" y="143" style="fill:#d3e9f2;font-size:8.3px">ESCAPE '\' 뒤의 _ 는 구슬에서 빠져나와 '글자 _' 블록이 된다</text>
  <text x="34" y="159" style="fill:#9fb0c8;font-size:8px">→ 값 어딘가에 밑줄이 진짜로 들어 있는 행만 남는다</text>

  <line x1="34" y1="190" x2="406" y2="190" stroke="#58c4dd" stroke-opacity="0.35" stroke-width="1"/>
  <text x="48" y="182" style="fill:#9fb0c8;font-size:7.8px">상품코드</text>
  <text x="170" y="182" style="fill:#9fb0c8;font-size:7.8px">밑줄이 있는 자리</text>
  <text x="396" y="182" text-anchor="end" style="fill:#9fb0c8;font-size:7.8px">패턴과 일치?</text>

  <text x="48" y="210" style="fill:#d3e9f2;font-size:9px;font-family:ui-monospace,monospace">SP_12</text>
  <text x="170" y="210" style="fill:#9fb0c8;font-size:8px">3번째 글자</text>
  <text x="396" y="210" text-anchor="end" style="fill:#b9dcab;font-size:8.6px;font-weight:700">✓ 일치</text>
  <line x1="34" y1="218" x2="406" y2="218" stroke="#58c4dd" stroke-opacity="0.18" stroke-width="1"/>

  <text x="48" y="234" style="fill:#d3e9f2;font-size:9px;font-family:ui-monospace,monospace">AC_3</text>
  <text x="170" y="234" style="fill:#9fb0c8;font-size:8px">3번째 글자</text>
  <text x="396" y="234" text-anchor="end" style="fill:#b9dcab;font-size:8.6px;font-weight:700">✓ 일치</text>
  <line x1="34" y1="242" x2="406" y2="242" stroke="#58c4dd" stroke-opacity="0.18" stroke-width="1"/>

  <text x="48" y="258" style="fill:#d3e9f2;font-size:9px;font-family:ui-monospace,monospace">SPX12</text>
  <text x="170" y="258" style="fill:#7c8aa8;font-size:8px">없음</text>
  <text x="396" y="258" text-anchor="end" style="fill:#ff9b91;font-size:8.6px;font-weight:700">✗ 제외</text>
  <line x1="34" y1="266" x2="406" y2="266" stroke="#58c4dd" stroke-opacity="0.18" stroke-width="1"/>

  <text x="48" y="282" style="fill:#d3e9f2;font-size:9px;font-family:ui-monospace,monospace">SP-12</text>
  <text x="170" y="282" style="fill:#7c8aa8;font-size:8px">없음</text>
  <text x="396" y="282" text-anchor="end" style="fill:#ff9b91;font-size:8.6px;font-weight:700">✗ 제외</text>
  <line x1="34" y1="290" x2="406" y2="290" stroke="#58c4dd" stroke-opacity="0.18" stroke-width="1"/>

  <text x="48" y="306" style="fill:#d3e9f2;font-size:9px;font-family:ui-monospace,monospace">DESK</text>
  <text x="170" y="306" style="fill:#7c8aa8;font-size:8px">없음</text>
  <text x="396" y="306" text-anchor="end" style="fill:#ff9b91;font-size:8.6px;font-weight:700">✗ 제외</text>
  <line x1="34" y1="314" x2="406" y2="314" stroke="#58c4dd" stroke-opacity="0.35" stroke-width="1"/>

  <text x="34" y="334" style="fill:#b9dcab;font-size:8.4px;font-weight:700">결과 2행 — SP_12, AC_3 (밑줄이 글자로 들어 있는 값)</text>
  <text x="34" y="352" style="fill:#9fb0c8;font-size:7.8px">밑줄이 없는 값은 가운데 '글자 _' 자리를 채우지 못해 빠진다</text>

  <rect x="436" y="38" width="304" height="330" rx="10" fill="#83c167" fill-opacity="0.05" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="450" y="57" style="fill:#b9dcab;font-size:9.2px;font-weight:700">② ESCAPE를 빼면 _ 는 무슨 글자든 삼킨다</text>

  <rect x="450" y="68" width="276" height="118" rx="8" fill="#fc6255" fill-opacity="0.06" stroke="#fc6255" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="462" y="86" style="fill:#ff9b91;font-size:9px;font-weight:700;font-family:ui-monospace,monospace">LIKE '%_%'   (ESCAPE 없음)</text>
  <text x="462" y="104" style="fill:#d3e9f2;font-size:8.2px">= 앞 % + (아무 한 글자) + 뒤 %</text>
  <text x="462" y="122" style="fill:#d3e9f2;font-size:8.2px">→ 한 글자 이상 있는 값은 모두 통과</text>
  <text x="462" y="140" style="fill:#ff9b91;font-size:8.2px;font-weight:700">SPX12 ✓   SP-12 ✓   DESK ✓   (5개 전부)</text>
  <text x="462" y="158" style="fill:#9fb0c8;font-size:7.8px">밑줄이 있어서가 아니라, 무슨 글자든 그 자리를 채워서 걸린다</text>
  <text x="462" y="175" style="fill:#9fb0c8;font-size:7.8px">→ '밑줄 있는 행'을 골라내지 못한다 (보기 ① 오답)</text>

  <rect x="450" y="194" width="132" height="110" rx="8" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.1"/>
  <text x="458" y="212" style="fill:#8fd8ea;font-size:8.4px;font-weight:700;font-family:ui-monospace,monospace">LIKE '%#_%'</text>
  <text x="458" y="226" style="fill:#9fb0c8;font-size:7.6px">(ESCAPE 없음)</text>
  <text x="458" y="244" style="fill:#d3e9f2;font-size:7.9px">#은 보통 글자, _는 와일드카드</text>
  <text x="458" y="261" style="fill:#d3e9f2;font-size:7.9px">값에 #이 있어야 걸린다</text>
  <text x="458" y="278" style="fill:#d3e9f2;font-size:7.9px">SP_12에 #이 없다 → 0행</text>
  <text x="458" y="296" style="fill:#9fb0c8;font-size:7.6px">보기 ③ 오답</text>

  <rect x="594" y="194" width="132" height="110" rx="8" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.1"/>
  <text x="602" y="212" style="fill:#8fd8ea;font-size:8.4px;font-weight:700;font-family:ui-monospace,monospace">= '%_%'</text>
  <text x="602" y="226" style="fill:#9fb0c8;font-size:7.6px">(등호)</text>
  <text x="602" y="244" style="fill:#d3e9f2;font-size:7.9px">패턴이 아니라 글자 그대로 비교</text>
  <text x="602" y="261" style="fill:#d3e9f2;font-size:7.9px">값이 정확히 '%_%' 인 행만</text>
  <text x="602" y="278" style="fill:#d3e9f2;font-size:7.9px">그런 상품코드 → 0행</text>
  <text x="602" y="296" style="fill:#9fb0c8;font-size:7.6px">보기 ④ 오답</text>

  <text x="450" y="326" style="fill:#f7e39a;font-size:8.2px">ESCAPE 문자는 한 글자면 무엇이든 된다 ('\' '!' '#' …)</text>
  <text x="450" y="344" style="fill:#9fb0c8;font-size:7.8px">단, 패턴 안에서 그 문자 자체를 찾을 땐 두 번 이어 쓴다</text>

  <rect x="20" y="386" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="406" style="fill:#8fd8ea;font-size:8.8px;font-weight:700;font-family:ui-monospace,monospace">① LIKE '%_%'</text>
  <text x="34" y="425" style="fill:#c3ccdf;font-size:8px">ESCAPE 없음 → _가 와일드카드</text>
  <text x="34" y="441" style="fill:#c3ccdf;font-size:8px">한 글자 이상인 값 전부</text>
  <text x="34" y="457" style="fill:#9fb0c8;font-size:8px">→ 오답 (5개 모두 걸린다)</text>

  <rect x="203" y="386" width="171" height="80" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="217" y="406" style="fill:#b9dcab;font-size:8.4px;font-weight:700;font-family:ui-monospace,monospace">② LIKE '%\_%' ESCAPE '\'</text>
  <text x="217" y="425" style="fill:#c3ccdf;font-size:8px">밑줄을 글자로 굳혀 비교</text>
  <text x="217" y="441" style="fill:#c3ccdf;font-size:8px">→ SP_12, AC_3 만</text>
  <text x="217" y="457" style="fill:#b9dcab;font-size:8px;font-weight:700">→ 정답</text>

  <rect x="386" y="386" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="406" style="fill:#8fd8ea;font-size:8.8px;font-weight:700;font-family:ui-monospace,monospace">③ LIKE '%#_%'</text>
  <text x="400" y="425" style="fill:#c3ccdf;font-size:8px">ESCAPE 없음 → #은 그냥 글자</text>
  <text x="400" y="441" style="fill:#c3ccdf;font-size:8px">_는 여전히 와일드카드</text>
  <text x="400" y="457" style="fill:#9fb0c8;font-size:8px">→ 오답 (0행)</text>

  <rect x="569" y="386" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="406" style="fill:#8fd8ea;font-size:8.8px;font-weight:700;font-family:ui-monospace,monospace">④ = '%_%'</text>
  <text x="583" y="425" style="fill:#c3ccdf;font-size:8px">등호는 패턴 매칭이 아니다</text>
  <text x="583" y="441" style="fill:#c3ccdf;font-size:8px">값이 '%_%' 그 자체인 행만</text>
  <text x="583" y="457" style="fill:#9fb0c8;font-size:8px">→ 오답 (0행)</text>

  <text x="380" y="490" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">정답 ② — ESCAPE '\' 뒤의 _ 는 와일드카드가 아니라 글자 _ 하나로 비교된다</text>
</svg>
<figcaption>그림 1 — 왼쪽: <b>LIKE '%\_%' ESCAPE '\'</b> 는 <code>%</code> · <code>\_</code>(글자) · <code>%</code> 세 조각. 밑줄이 글자로 든 <b>SP_12 · AC_3</b> 만 일치한다. 오른쪽: ESCAPE 없는 <code>'%_%'</code> 는 다섯 값 모두를 삼킨다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>와일드카드 <code>%</code> 와 <code>_</code></b> <code>%</code>는 0개 이상의 아무 문자열, <code>_</code>는 정확히 한 글자다.</li>
<li><i style="--c:#83c167"></i><b>ESCAPE '\' + <code>\_</code></b> 이스케이프 문자를 지정하면 그 문자가 붙은 와일드카드는 보통 글자로 해석된다.</li>
<li><i style="--c:#83c167"></i><b>정답 ②</b> 밑줄을 글자로 비교하는 조건은 <code>LIKE '%\_%' ESCAPE '\'</code> 뿐이다.</li>
</ul>
:::

::: explain 글자 하나가 와일드카드로 바뀌는 순간 — LIKE와 ESCAPE
## 1단계 — LIKE의 두 와일드카드: % 와 _

LIKE는 값 전체가 아니라 **패턴**과 비교한다. 패턴 안에서 두 글자만 특별한 뜻을 가진다.

| 기호 | 뜻 | 예 | 걸리는 값 (예시 중) |
| --- | --- | --- | --- |
| `%` | 길이 0 이상의 아무 문자열 | `LIKE 'SP%'` | SP_12, SPX12, SP-12 |
| `_` | 정확히 한 글자 | `LIKE 'SP_12'` | SP_12, SPX12, SP-12 |
| 보통 글자 | 그 글자 그대로 | `LIKE 'DESK'` | DESK |

- `_` 는 "글자 하나" 자리표시자다. `LIKE 'SP_12'` 는 앞 두 글자가 `SP`, 다섯째 글자가 `2` 인 **다섯 글자 값**을 모두 찾는다. 밑줄이 진짜 들어 있는지는 보지 않는다 — `SPX12` 도 `SP-12` 도 여기엔 걸린다.
- `%` 는 "아무 글자나 여러 개"다. `LIKE '%_%'` 는 앞뒤로 아무 글자나 와도 좋고 **가운데 한 글자가 있기만** 하면 되므로, 사실상 "한 글자 이상인 모든 값"이다.

## 2단계 — ESCAPE: 와일드카드에서 빠져나오기

`_` 를 와일드카드가 아닌 **글자 그대로** 비교하려면 ESCAPE 절로 "이 문자 뒤에 오는 것은 특별 취급하지 마라"고 알려 준다.

```sql
-- Oracle / SQLite 공통 문법
SELECT 상품코드
FROM 상품
WHERE 상품코드 LIKE '%\_%' ESCAPE '\';
```

패턴 `'%\_%'` 를 세 조각으로 읽으면 이렇다.

| 조각 | 해석 |
| --- | --- |
| `%` | 앞쪽은 아무 글자나 (0개 이상) |
| `\_` | ESCAPE 문자 `\` 가 붙었으니 **보통 글자 `_` 하나** |
| `%` | 뒤쪽은 아무 글자나 (0개 이상) |

$$ \underbrace{\%}_{\text{앞: 0자 이상}}\;\underbrace{\backslash\_}_{\text{글자 } \_}\;\underbrace{\%}_{\text{뒤: 0자 이상}} \quad\Longrightarrow\quad \text{밑줄이 낀 값만 일치} $$

ESCAPE 문자는 `\` 일 필요가 없다. **한 글자면 `!`, `#`, `/` 어느 것이든 된다.** 예를 들어 `LIKE '%!_%' ESCAPE '!'` 도 같은 뜻이다. 다만 패턴 안에서 ESCAPE 문자 자체를 글자로 찾아야 하면 두 번 이어 쓴다.

::: note ESCAPE 절을 꼭 적어야 하는 이유
`LIKE '%\_%'` 라고만 쓰고 `ESCAPE '\'` 를 빼면, 서버는 `\` 를 그냥 보통 글자로 보고 `_` 는 여전히 와일드카드로 본다. 그러면 "글자 `\` 뒤에 아무 한 글자"를 찾는 패턴이 되어, 밑줄과는 상관없는 값만 걸린다.
:::

## 3단계 — 다섯 값에 실제로 돌려 보면

상품코드 다섯 값을 넣고 같은 조건을 실행한 결과다(SQLite에서 확인).

| 상품코드 | `LIKE '%\_%' ESCAPE '\'` | `LIKE '%_%'` | 비고 |
| --- | --- | --- | --- |
| SP_12 | ✓ | ✓ | 3번째 글자가 밑줄 |
| AC_3 | ✓ | ✓ | 3번째 글자가 밑줄 |
| SPX12 | ✗ | ✓ | 밑줄 없음 — `'%_%'` 에는 걸린다 |
| SP-12 | ✗ | ✓ | 밑줄 없음 — `'%_%'` 에는 걸린다 |
| DESK | ✗ | ✓ | 밑줄 없음 — `'%_%'` 에는 걸린다 |

- ESCAPE를 붙인 조건은 **2행**(`SP_12`, `AC_3`)만 돌려준다.
- ESCAPE를 뺀 `LIKE '%_%'` 는 **5행 전부**를 돌려준다. 밑줄이 있어서가 아니라, 글자가 하나라도 있으니 가운데 `_` 자리를 채워서다.
- `LIKE '%#_%'` 는 ESCAPE가 없으니 `#` 을 보통 글자로 찾고 `_` 는 와일드카드로 본다. 이 다섯 값에는 `#` 이 없어 **0행**이다. (값에 `#` 이 낀 `SP#1` 이 있다면 `#` 뒤 한 글자가 맞아 걸리지만, 여전히 밑줄과는 무관하다.)
- `= '%_%'` 는 패턴을 해석하지 않고 문자열이 정확히 `%_%` 인 값만 찾으므로 **0행**이다.

## 4단계 — 함정 다섯 가지

::: trap "`'%#_%'` 는 #을 이스케이프 문자로 쓴 것이다"
ESCAPE 절을 적지 않으면 이스케이프 문자도 없다. `#` 은 그저 글자 `#` 이고 `_` 는 여전히 와일드카드다. 이스케이프 문자는 `ESCAPE '#'` 처럼 **따로 선언**해야 효력을 낸다.
:::

::: trap "Oracle에서는 백슬래시가 기본 이스케이프 문자다"
Oracle의 LIKE에는 기본 이스케이프 문자가 없다. `\` 를 이스케이프로 쓰려면 반드시 `ESCAPE '\'` 라고 적어야 한다. 문자열 리터럴에서 `\` 를 특수 취급하는 것은 MySQL 등 다른 DBMS 이야기다.
:::

::: trap "`= '%_%'` 로 비교하면 밑줄을 찾을 수 있다"
`=` 는 패턴을 해석하지 않는다. 문자열이 글자 그대로 `%_%` 인 행만 찾으므로 상품코드에서는 0행이다. 패턴 매칭은 LIKE에서만 일어난다.
:::

::: trap "`LIKE '\_%'` 도 밑줄을 찾는다"
`LIKE '\_%'` 는 값이 밑줄로 **시작하는** 경우만 찾는다. 값 어디에든 밑줄이 있는지 보려면 양쪽에 `%` 를 둔 `'%\_%'` 여야 한다.
:::

::: trap "앞에 %가 붙어도 인덱스는 그대로 탄다"
앞쪽 `%` 는 시작 글자를 모르게 하므로 보통 B-트리 인덱스의 범위 검색을 쓰기 어렵다. 결과는 맞아도 큰 테이블에서는 느려진다 — 와일드카드 위치는 정확성과 성능 모두에 영향을 준다.
:::

## 5단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① `WHERE 상품코드 LIKE '%_%'` | **✕** | ESCAPE 없음. `%` + 한 글자 + `%` → 한 글자 이상인 모든 값(5행)이 걸린다 |
| ② `WHERE 상품코드 LIKE '%\_%' ESCAPE '\'` | **O → 정답** | `\_` 가 글자 `_` 로 굳어, 밑줄이 들어 있는 `SP_12`·`AC_3` 만 남는다 |
| ③ `WHERE 상품코드 LIKE '%#_%'` | **✕** | ESCAPE 절이 없으니 `#` 은 보통 글자, `_` 는 와일드카드. 밑줄을 글자로 보지 않는다 |
| ④ `WHERE 상품코드 = '%_%'` | **✕** | 등호는 글자 그대로 비교. 값이 정확히 `%_%` 인 행만 찾는다 |

문제의 열쇠말은 "**밑줄을 와일드카드가 아니라 보통 글자로**"다. 패턴 안에서 `_` 를 글자로 굳히는 보기는 **②** 하나다.

::: note 한 줄 판별
**"와일드카드를 글자로 만들려면 ESCAPE 한 글자 선언, 그리고 패턴 안에서 그 글자를 와일드카드 앞에 붙인다 — `\_` + `ESCAPE '\'`."**
:::

::: note 함께 보기
- [「입력칸의 따옴표 하나가 조건절을 바꾼다 — SQL 인젝션과 준비된 구문」](/posts/2026-12-31-sql-injection-prepared-statement/) — 값이 구문의 의미를 바꾸는 같은 뿌리. 여기서는 `_` 가 값이 아니라 패턴 기호로 해석된다
- [「값이 설 자리를 미리 정해 둔다 — 속성과 도메인(Domain)」](/posts/2026-12-27-attribute-domain/) — 코드에 허용할 문자·형식을 도메인으로 묶어 두는 관점
:::
:::

::: practice 다른 기호, 같은 함정
상품명 값에 **퍼센트 기호(`%`)가 들어간 행**(예: `사과 100%`)만 찾으려 한다. `ESCAPE '!'` 를 쓸 때, 이 조건으로 옳은 것은?

::: choices
WHERE 상품명 LIKE '%%%'
WHERE 상품명 LIKE '%_%'
WHERE 상품명 LIKE '%!%%' ESCAPE '!'
WHERE 상품명 = '%'
:::

::: answer 정답 3번 · 풀이
**③ `WHERE 상품명 LIKE '%!%%' ESCAPE '!'`** — 패턴 `'%!%%'` 를 세 조각으로 읽으면 `%`(앞 아무 글자) + `!%`(글자 `%` 하나) + `%`(뒤 아무 글자)다. 그래서 값 어딘가에 글자 `%` 가 들어 있으면 걸린다.

| 보기 | 읽는 법 | 상품명 4개 중 |
| --- | --- | --- |
| ① `LIKE '%%%'` | `%` 세 개 = 모든 값 | 4행 전부 |
| ② `LIKE '%_%'` | `%` + 아무 한 글자 + `%` = 한 글자 이상 모든 값 | 4행 전부 |
| ③ **`LIKE '%!%%' ESCAPE '!'`** | `%` + 글자 `%` + `%` | **`사과 100%`, `%` 2행 — 정답** |
| ④ `= '%'` | 등호 = 글자 그대로 비교 | 정확히 `%` 인 1행뿐 |

- ③에서 `!%` 는 ESCAPE `!` 가 붙었으니 **글자 `%`** 이고, 맨 앞과 맨 뒤의 `%` 는 ESCAPE가 안 붙었으니 **와일드카드**다. 같은 글자 `%` 라도 ESCAPE가 붙었는지에 따라 뜻이 갈린다.
- ②의 `'%_%'` 는 밑줄이 아니라 `%` 두 개 사이의 `_` 가 와일드카드로 남아, `%` 가 없는 `사과`·`100원` 까지 걸린다.
- ④는 글자 `%` 하나로만 이루어진 값 하나만 찾는다.

::: note 출처
SQLD 63회 복원 기출에서 다룬 LIKE·ESCAPE 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다. 질의 결과는 SQLite 메모리 DB에 값을 넣어 직접 실행해 확인했습니다.
:::
:::
:::
