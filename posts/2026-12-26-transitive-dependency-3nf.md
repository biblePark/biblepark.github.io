---
title: "신청번호 → 강사번호 → 강사명 — 사슬을 끊는 제3정규형"
date: 2026-12-26
category: sqld
tags: [제3정규형, 이행적 함수 종속, 정규화, 함수 종속, 데이터 모델링]
summary: "수강신청 테이블에서 신청번호는 강사번호를 정하고, 강사번호는 다시 강사명·연락처를 정한다. 두 고리를 건너 결정하는 이행적 함수 종속은 기본키가 아닌 속성이 다른 일반 속성을 결정하는 상태로, 제3정규형이 끊는 대상이다. 제1~4정규형 사다리 위에서 이 사슬이 어디에 걸리는지, 강사 테이블로 떼어 낼 때 무손실 분해와 이상 현상이 어떻게 정리되는지 검산한다."
difficulty: 중
answer: 2
practice_answer: 3
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
수강신청 테이블의 기본키는 `신청번호` 하나이며, 한 신청에는 강사 한 명만 배정된다. 이 테이블에는 다음 함수 종속이 성립한다.

- `신청번호` → `수강생번호`, `강좌코드`, `강사번호`
- `강사번호` → `강사명`, `강사연락처`

`강사명`·`강사연락처` 가 기본키가 아닌 다른 일반 속성(`강사번호`)에 종속되는 **이행적 함수 종속**을 제거해, 일반 속성끼리의 결정 관계를 없애려면 어떤 정규형을 적용해야 하는가?

::: choices
제1정규형
제3정규형
제2정규형
제4정규형
:::
:::

::: diagram 두 고리를 건너는 결정, 가운데를 끊는다
수강신청 테이블의 기본키는 `신청번호` 하나다. 그래서 `신청번호` 가 모든 속성을 정하는 것은 **정상**이다. 문제는 그다음이다 — `강사번호` 가 정해지면 `강사명`·`강사연락처` 도 따라 정해진다. 그림 1의 위쪽 사슬처럼 `신청번호 → 강사번호 → 강사명` 이 이어지면 `신청번호 → 강사명` 도 성립하는데, 이처럼 **중간 속성을 거쳐 따라오는 종속**이 **이행적 함수 종속**이다. 일반 속성(`강사번호`)이 또 다른 일반 속성(`강사명`)을 결정하게 두지 않는 정규형이 **제3정규형**이다. 정답은 ②.

<figure class="fig">
<svg viewBox="0 0 760 520" role="img" aria-labelledby="tn-t">
  <title id="tn-t">이행적 함수 종속과 제3정규형 도해. 위쪽에 신청번호(PK)에서 강사번호로, 강사번호에서 강사명·연락처로 이어지는 결정 사슬이 있고, 강사번호에서 강사명·연락처로 가는 두 번째 화살표가 빨간 대각선으로 끊겨 있다. 왼쪽에는 정규화 전 수강신청 테이블로 S001과 S002 두 행에 같은 강사 I10 김강사와 전화번호가 반복되어 있다. 오른쪽에는 제3정규형으로 분해한 강사 테이블(강사번호 PK, 강사명, 연락처)과 수강신청 테이블(신청번호 PK, 강사번호 FK)이 있다. 아래 네 카드에서 2번 제3정규형이 초록색 정답으로 표시되어 있다.</title>
  <defs>
    <marker id="tn-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#8fd8ea"/>
    </marker>
    <marker id="tn-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#fc6255"/>
    </marker>
    <radialGradient id="tn-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="520" fill="url(#tn-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">이행적 함수 종속 A → B → C — 가운데 고리를 끊고 강사를 떼어낸다</text>

  <rect x="24" y="36" width="150" height="48" rx="8" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="99" y="65" text-anchor="middle" style="fill:#d3e9f2;font-size:11px;font-weight:700">신청번호 (PK)</text>

  <line x1="178" y1="60" x2="282" y2="60" stroke="#8fd8ea" stroke-width="1.6" marker-end="url(#tn-ar)"/>
  <text x="230" y="52" text-anchor="middle" style="fill:#8fd8ea;font-size:8.5px">결정</text>
  <text x="230" y="80" text-anchor="middle" style="fill:#7c8aa8;font-size:8px">직접 종속 · 정상</text>

  <rect x="286" y="36" width="150" height="48" rx="8" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="361" y="65" text-anchor="middle" style="fill:#d3e9f2;font-size:11px;font-weight:700">강사번호</text>

  <line x1="440" y1="60" x2="542" y2="60" stroke="#fc6255" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#tn-arr)"/>
  <line x1="462" y1="42" x2="480" y2="78" stroke="#fc6255" stroke-width="2.4"/>
  <text x="502" y="52" text-anchor="middle" style="fill:#ff9b91;font-size:8.5px">결정</text>

  <rect x="548" y="36" width="188" height="48" rx="8" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="642" y="65" text-anchor="middle" style="fill:#d3e9f2;font-size:11px;font-weight:700">강사명 · 연락처</text>
  <text x="491" y="100" text-anchor="middle" style="fill:#ff9b91;font-size:8.5px">일반 속성 → 일반 속성 : 이행 종속 — 끊는다</text>

  <rect x="20" y="112" width="348" height="228" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="34" y="134" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">정규화 전 — 수강신청 한 테이블</text>
  <text x="34" y="151" style="fill:#9fb0c8;font-size:8.5px">같은 강사의 이름·연락처가 신청마다 반복된다</text>

  <rect x="30" y="160" width="328" height="112" rx="7" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <rect x="34" y="166" width="320" height="22" rx="4" fill="#58c4dd" fill-opacity="0.10"/>
  <text x="40" y="181" style="fill:#8fd8ea;font-size:8.5px;font-weight:700">신청번호(PK)</text>
  <text x="122" y="181" style="fill:#8fd8ea;font-size:8.5px;font-weight:700">강사번호</text>
  <text x="190" y="181" style="fill:#8fd8ea;font-size:8.5px;font-weight:700">강사명</text>
  <text x="246" y="181" style="fill:#8fd8ea;font-size:8.5px;font-weight:700">연락처</text>
  <line x1="36" y1="190" x2="352" y2="190" stroke="#58c4dd" stroke-opacity="0.3" stroke-width="1"/>

  <rect x="34" y="192" width="320" height="26" rx="3" fill="#f4d03f" fill-opacity="0.08"/>
  <rect x="34" y="218" width="320" height="26" rx="3" fill="#f4d03f" fill-opacity="0.08"/>

  <text x="40" y="209" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">S001</text>
  <text x="122" y="209" style="fill:#f4d03f;font-size:8.5px;font-family:ui-monospace,monospace">I10</text>
  <text x="190" y="209" style="fill:#d3e9f2;font-size:8.5px">김강사</text>
  <text x="246" y="209" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">010-1111-2222</text>

  <text x="40" y="235" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">S002</text>
  <text x="122" y="235" style="fill:#f4d03f;font-size:8.5px;font-family:ui-monospace,monospace">I10</text>
  <text x="190" y="235" style="fill:#d3e9f2;font-size:8.5px">김강사</text>
  <text x="246" y="235" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">010-1111-2222</text>

  <text x="40" y="261" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">S003</text>
  <text x="122" y="261" style="fill:#f4d03f;font-size:8.5px;font-family:ui-monospace,monospace">I21</text>
  <text x="190" y="261" style="fill:#d3e9f2;font-size:8.5px">박강사</text>
  <text x="246" y="261" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">010-3333-4444</text>

  <text x="34" y="292" style="fill:#c3ccdf;font-size:8.5px">· 강사명·연락처는 신청번호가 아니라 강사번호에 딸려 있다</text>
  <text x="34" y="309" style="fill:#f4d03f;font-size:8.5px">· I10 의 이름·연락처가 두 행에 복제 — 수정 이상의 씨앗</text>
  <text x="34" y="326" style="fill:#c3ccdf;font-size:8.5px">· 신청번호 → 강사번호 → 강사명 : 두 고리를 건너 결정</text>

  <rect x="380" y="112" width="360" height="228" rx="12" fill="#83c167" fill-opacity="0.03" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.3"/>
  <text x="394" y="134" style="fill:#b9dcab;font-size:11.5px;font-weight:700">분해 후 — 강사 테이블을 떼어 낸다</text>
  <text x="394" y="151" style="fill:#9fb0c8;font-size:8.5px">수강신청에는 강사번호만 남기고, 강사 정보는 강사 표 한 곳에</text>

  <rect x="392" y="160" width="336" height="80" rx="7" fill="#83c167" fill-opacity="0.05" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="402" y="175" style="fill:#b9dcab;font-size:10px;font-weight:700">강사</text>
  <text x="402" y="190" style="fill:#b9dcab;font-size:8.5px;font-weight:700">강사번호(PK)</text>
  <text x="490" y="190" style="fill:#b9dcab;font-size:8.5px;font-weight:700">강사명</text>
  <text x="552" y="190" style="fill:#b9dcab;font-size:8.5px;font-weight:700">연락처</text>
  <line x1="398" y1="195" x2="722" y2="195" stroke="#83c167" stroke-opacity="0.3" stroke-width="1"/>
  <text x="402" y="211" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">I10</text>
  <text x="490" y="211" style="fill:#d3e9f2;font-size:8.5px">김강사</text>
  <text x="552" y="211" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">010-1111-2222</text>
  <text x="402" y="231" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">I21</text>
  <text x="490" y="231" style="fill:#d3e9f2;font-size:8.5px">박강사</text>
  <text x="552" y="231" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">010-3333-4444</text>

  <rect x="392" y="246" width="336" height="88" rx="7" fill="#83c167" fill-opacity="0.05" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="402" y="261" style="fill:#b9dcab;font-size:10px;font-weight:700">수강신청</text>
  <text x="402" y="276" style="fill:#b9dcab;font-size:8.5px;font-weight:700">신청번호(PK)</text>
  <text x="530" y="276" style="fill:#f7e39a;font-size:8.5px;font-weight:700">강사번호(FK)</text>
  <line x1="398" y1="281" x2="722" y2="281" stroke="#83c167" stroke-opacity="0.3" stroke-width="1"/>
  <text x="402" y="295" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">S001</text>
  <text x="530" y="295" style="fill:#f4d03f;font-size:8.5px;font-family:ui-monospace,monospace">I10</text>
  <text x="402" y="311" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">S002</text>
  <text x="530" y="311" style="fill:#f4d03f;font-size:8.5px;font-family:ui-monospace,monospace">I10</text>
  <text x="402" y="327" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">S003</text>
  <text x="530" y="327" style="fill:#f4d03f;font-size:8.5px;font-family:ui-monospace,monospace">I21</text>

  <rect x="20" y="352" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="374" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">① 제1정규형</text>
  <text x="34" y="394" style="fill:#c3ccdf;font-size:9px">모든 속성이 원자값</text>
  <text x="34" y="410" style="fill:#c3ccdf;font-size:9px">반복 값·복수 값을 분리</text>

  <rect x="203" y="352" width="171" height="76" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="217" y="374" style="fill:#b9dcab;font-size:10.5px;font-weight:700">② 제3정규형</text>
  <text x="360" y="374" text-anchor="end" style="fill:#b9dcab;font-size:9px;font-weight:700">정답</text>
  <text x="217" y="394" style="fill:#c3ccdf;font-size:9px">이행적 함수 종속 제거</text>
  <text x="217" y="410" style="fill:#c3ccdf;font-size:9px">강사 정보를 따로 분리</text>

  <rect x="386" y="352" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="374" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">③ 제2정규형</text>
  <text x="400" y="394" style="fill:#c3ccdf;font-size:9px">부분 함수 종속 제거</text>
  <text x="400" y="410" style="fill:#c3ccdf;font-size:9px">복합키 일부 종속을 분리</text>

  <rect x="569" y="352" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="374" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">④ 제4정규형</text>
  <text x="583" y="394" style="fill:#c3ccdf;font-size:9px">다치 함수 종속 제거</text>
  <text x="583" y="410" style="fill:#c3ccdf;font-size:9px">독립적 다중 값을 분리</text>

  <rect x="20" y="438" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="465" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ② 제3정규형 — 신청번호 → 강사번호 → 강사명 사슬을 끊어 강사를 별도 테이블로 뗀다</text>
  <text x="380" y="502" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① 제1정규형 ✕ · ② 제3정규형 ○ (정답) · ③ 제2정규형 ✕ · ④ 제4정규형 ✕</text>
</svg>
<figcaption>그림 1 — <b>신청번호 → 강사번호 → 강사명</b> 사슬의 가운데 고리를 끊는다. 강사 정보를 <b>강사</b> 테이블로 떼어 내면, 수강신청에는 <b>강사번호(FK)</b> 만 남는다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>직접 종속 · 정상</b> 기본키 <code>신청번호</code> 가 <code>강사번호</code> 를 정하는 것 — 아무 문제 없다.</li>
<li><i style="--c:#fc6255"></i><b>이행적 함수 종속</b> 일반 속성 <code>강사번호</code> 가 다른 일반 속성 <code>강사명</code>·<code>연락처</code> 를 정하는 것 — 끊어야 한다.</li>
<li><i style="--c:#83c167"></i><b>정답 ② 제3정규형</b> 기본키가 아닌 속성이 다른 일반 속성을 결정하지 못하게 만드는 정규형.</li>
</ul>
:::

::: explain 네 단계로 따라가기
## 1단계 — 함수 종속을 사슬로 그려 본다

**함수 종속** $X \to Y$ 는 "$X$ 값 하나가 정해지면 $Y$ 값도 오직 하나로 정해진다"는 뜻이다. 이 표의 종속을 이으면 세 줄이 나온다.

| 종속 | 뜻 | 성격 |
| --- | --- | --- |
| `신청번호` → `강사번호` | 신청 하나에 강사 한 명이 배정된다 | 기본키 → 일반 속성 (**정상**) |
| `강사번호` → `강사명`, `강사연락처` | 강사 한 명의 이름·연락처는 하나뿐이다 | 일반 속성 → 일반 속성 (**이행**) |
| `신청번호` → `강사명`, `강사연락처` | 위 둘을 거쳐 따라온 결과 | **이행적 함수 종속** |

::: formula
$$\text{신청번호} \to \text{강사번호}, \quad \text{강사번호} \to \text{강사명} \quad \Longrightarrow \quad \text{신청번호} \to \text{강사명}$$
:::

이행(transitive)은 "건너서 닿는다"는 뜻이다. $A \to B$ 이고 $B \to C$ 이면 $A \to C$ 가 성립하는데, 정규화에서 문제 삼는 것은 **결정하는 쪽($B$)이 기본키가 아닌 일반 속성**일 때다. 기본키가 아닌 속성이 다른 일반 속성을 좌우하면, 그 정보가 한 행에만 있지 않고 여러 행에 **복제**되기 때문이다.

## 2단계 — 정규형 사다리 위에서 이 사슬이 걸리는 칸

| 정규형 | 조건 | 없애는 종속 | 이 표 |
| --- | --- | --- | --- |
| 제1정규형 | 모든 속성이 원자값 | 반복 그룹·복수 값 | 통과 (한 칸에 값 하나) |
| 제2정규형 | 기본키 **전체**에 완전 함수 종속 | 부분 함수 종속 | 통과 (기본키가 `신청번호` 하나) |
| **제3정규형** | 기본키가 아닌 속성이 다른 일반 속성을 결정하지 않음 | **이행적 함수 종속** | **위반 → 이 문제가 묻는 단계** |
| BCNF | 모든 결정자가 후보키 | 후보키가 아닌 결정자 | `강사번호 → 강사명` 이 여기서도 걸린다 |
| 제4정규형 | BCNF + 다치 종속 없음 | 다치 종속 | 해당 없음 |

::: formula
$$\text{제3정규형} : \quad \text{모든 } X \to Y \text{ 에 대해 } X \text{ 가 슈퍼키이거나 } Y \text{ 가 소속(prime) 속성}$$
:::

`강사번호 → 강사명` 에서 `강사번호` 는 슈퍼키가 아니고 `강사명` 은 소속 속성(어떤 후보키에도 든 속성)이 아니므로 이 조건을 어긴다. 그래서 **제3정규형 위반**이다.

::: trap "기본키가 하나니까 2정규형, 답은 ② 제2정규형?"
**제2정규형은 부분 함수 종속**(복합 기본키의 **일부**에만 종속)을 없애는 단계다. 기본키가 `신청번호` 하나뿐이면 키의 일부라는 것이 없으므로 2정규형은 이미 통과다. "일반 속성이 일반 속성을 결정"하는 이행 종속은 한 칸 위인 **제3정규형**의 몫이다. 문제 문장에 "이행적 함수 종속"이라는 말이 있으면 3정규형이 곧바로 연결된다.
:::

::: trap "'제3정규형이면 BCNF까지 만족한다'"
제3정규형은 BCNF보다 **약하다**. 대표 반례가 `(학생, 과목, 교수)` 표인데, `(학생, 과목) → 교수` 이고 `교수 → 과목` 이면 결정자 `교수` 는 슈퍼키가 아니지만 `과목` 이 소속 속성이라 제3정규형은 만족하고 BCNF는 어긴다. 이 문제의 `강사번호 → 강사명` 은 결정자·피결정자 모두 일반 속성이라 3NF·BCNF를 함께 어긴다 — 어느 정규형을 묻든 고칠 방향은 같다.
:::

## 3단계 — 분해: 강사 테이블을 떼어 낸다

이행 종속 $A \to B \to C$ 를 끊는 방법은 **$B$ 를 키로 하는 별도 테이블**을 만들고, 원래 테이블에는 $B$ 만 남기는 것이다.

```sql
-- 분해 전 : 이행 종속이 살아 있다
수강신청(신청번호 PK, 수강생번호, 강좌코드, 강사번호, 강사명, 강사연락처)

-- 분해 후 : 강사 정보는 강사 표 한 곳에서만
강사(강사번호 PK, 강사명, 강사연락처)
수강신청(신청번호 PK, 수강생번호, 강좌코드, 강사번호 FK)
```

두 테이블을 `강사번호` 로 다시 이어 붙이면(a natural join) 원래 표가 그대로 복원된다. 공통 속성 `강사번호` 가 새 테이블 `강사` 의 **기본키**라서 한 신청 행이 여러 강사 행으로 불어나지 않기 때문이다 — **무손실 분해**다. 또 `신청번호 → 강사번호` 는 수강신청에, `강사번호 → 강사명·연락처` 는 강사에 그대로 남으므로 **종속도 보존**된다.

| 이상 현상 | 분해 전 | 분해 후 |
| --- | --- | --- |
| 수정 이상 | I10 의 연락처가 바뀌면 S001·S002 두 행을 모두 고쳐야 한다 (하나를 빠뜨리면 같은 강사가 두 번호로 남는다) | `강사` 의 I10 한 행만 고친다 |
| 삽입 이상 | 신청이 아직 없는 강사는 `신청번호` 가 없어 넣을 수 없다 | `강사` 에 먼저 등록할 수 있다 |
| 삭제 이상 | S003 한 건을 지우면 마지막으로 남아 있던 I21 강사 정보까지 사라진다 | `강사` 에 I21 이 그대로 남는다 |

::: formula
$$\text{중복 셀} : \; 3\text{행}\times 2\text{열}=6 \;\longrightarrow\; 2\text{행}\times 2\text{열}=4 \qquad (\text{신청이 } n\text{건이면 } 2n \to 2\times\text{강사 수})$$
:::

신청이 100건이면 연락처는 $100$ 행에 복제되지만, 분해하면 강사 수만큼만 저장한다. 조회할 때는 조인이 한 번 붙는다 — 이 비용을 되사는 것이 [「정규화를 되돌려 조회를 빠르게 — 반정규화와 그 대가」](/posts/2026-12-24-denormalization-tradeoff/)의 이야기다.

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 제1정규형 | **X** | 모든 속성이 원자값이면 되는 단계다. 이 표는 이미 통과했고 이행 종속은 그대로 남는다 |
| ② **제3정규형** | **O → 정답** | 기본키가 아닌 `강사번호` 가 `강사명`·`연락처` 를 결정하는 이행 종속을 제거한다 |
| ③ 제2정규형 | **X** | 부분 함수 종속(복합키의 일부에만 종속)을 제거하는 단계다. 기본키가 `신청번호` 하나라 잡을 부분 종속이 없다 |
| ④ 제4정규형 | **X** | 다치 종속(한 속성이 여러 값 집합을 독립적으로 갖는 것)을 제거한다. 이 표에는 다치 종속이 없다 |

문제에서 "이행적 함수 종속을 제거"라고 못 박았고, 그 조건이 제3정규형의 정의다. 정답은 ②다.

::: note 한 줄 판별
**"A → B → C 사슬에서 B가 기본키가 아니면 B를 별도 테이블로 — 제3정규형."**
:::

::: note 함께 보기
- [「상품명은 주문이 아니라 상품에 딸려 있다 — 제2정규형과 부분 함수 종속」](/posts/2026-12-16-partial-dependency-2nf/) — 한 칸 아래, 복합 기본키의 일부에만 종속된 속성 떼어 내기
- [「정규화를 되돌려 조회를 빠르게 — 반정규화와 그 대가」](/posts/2026-12-24-denormalization-tradeoff/) — 분해한 테이블을 일부러 다시 합칠 때 치르는 값
- [「긴 열쇠를 번호표 하나로 — 인조식별자, 바꾸면 얻는 것과 잃는 것」](/posts/2026-12-20-surrogate-identifier/) — 기본키가 하나뿐인 표의 이점과 함정
:::
:::

::: practice 같은 함정, 다른 옷
배송 테이블은 기본키가 `운송장번호` 하나다. 한 운송장에는 수령인 한 명이 붙고, 수령인의 주소·연락처는 `수령인번호` 가 정해지면 하나로 정해진다. 이 테이블을 제3정규형으로 분해한 결과로 가장 적절한 것은?

::: choices
배송(운송장번호, 수령인번호, 주소, 연락처) — 이행적 종속이 없으므로 그대로 둔다
배송(운송장번호, 수령인번호)과 주소(주소, 연락처) — 주소를 키로 묶어 두 테이블로 나눈다
수령인(수령인번호, 주소, 연락처)을 따로 떼고, 배송(운송장번호, 수령인번호)은 수령인번호만 남긴다
배송(운송장번호, 주소)과 수령인(수령인번호, 연락처) — 주소와 연락처를 서로 다른 표로 나눈다
:::

::: answer 정답 3번 · 풀이
**수령인(수령인번호, 주소, 연락처)을 따로 떼고, 배송(운송장번호, 수령인번호)은 수령인번호만 남긴다**

`운송장번호 → 수령인번호 → 주소·연락처` 사슬에서 가운데 속성 `수령인번호` 를 새 테이블의 기본키로 삼는다. 그러면 배송 표에는 외래키 `수령인번호` 만 남고, 주소·연락처는 수령인 한 행에만 저장된다. 공통 속성 `수령인번호` 가 `수령인` 의 기본키이므로 다시 조인해도 행이 늘지 않는다 — 무손실 분해다.

| 단계 | 판정 |
| --- | --- |
| 제1정규형 | 한 칸에 값 하나 — 통과 |
| 제2정규형 | 기본키가 `운송장번호` 하나 — 부분 종속 없음, 통과 |
| 제3정규형 | `운송장번호 → 수령인번호 → 주소·연락처` 이행 종속 — 위반, 분해가 필요하다 |

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 그대로 둔다 | X | 이행 종속이 살아 있어 같은 수령인의 주소가 배송마다 복제된다 |
| ② 배송 + 주소(주소, 연락처) | X | `주소` 는 수령인을 구분하는 키가 될 수 없고(같은 주소에 여러 수령인), `연락처` 가 주소에 종속된다는 근거도 없다 — 원래 종속 사슬(`수령인번호 → 주소·연락처`)을 자른다 |
| ③ **수령인 분리 + 배송에 수령인번호** | **O → 정답** | 이행 종속의 가운데 속성 `수령인번호` 를 새 테이블의 키로 삼는다 |
| ④ 배송(운송장번호, 주소) + 수령인(수령인번호, 연락처) | X | `연락처` 는 `수령인번호` 에 종속되지 `주소` 에 종속되지 않는다. 게다가 배송에서 `수령인번호` 가 사라져 수령인과 이어 줄 키가 없다 |

::: note 출처
59회 SQLD 복원 기출에서 다룬 이행적 함수 종속과 제3정규형 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
