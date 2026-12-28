---
title: "사용자마다 다른 창, 하나의 통합 지도 — 3단계 스키마와 데이터 독립성"
date: 2026-12-29
category: sqld
tags: [스키마, 3단계 스키마, 외부 스키마, 개념 스키마, 내부 스키마, 데이터 독립성, 논리적 독립성, 물리적 독립성, 데이터 모델링]
summary: "데이터베이스 스키마는 보는 사람에 따라 세 층으로 나뉜다. 사용자·응용마다 다른 외부 스키마, 조직 전체를 통합한 개념 스키마, 데이터가 물리적으로 저장되는 구조와 접근 경로를 정의하는 내부 스키마다. 두 개의 사상(mapping)이 각각 논리적·물리적 독립성을 만든다. 네 보기 중 내부 스키마에 해당하는 설명을 골라낸다."
difficulty: 중
answer: 3
practice_answer: 2
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
데이터베이스의 3단계 스키마 구조에서 **내부 스키마**에 대한 설명으로 가장 적절한 것은?

::: choices
사용자나 응용 프로그램마다 보이는 개별 관점의 스키마다.
모든 사용자의 관점을 통합한 조직 전체의 논리적 구조다.
데이터가 물리적으로 어떻게 저장되고 어떤 접근 경로를 쓰는지 정의한다.
데이터베이스 사용자의 권한과 보안 등급을 정의한다.
:::
:::

::: diagram 세 층의 지도 — 창, 통합 지도, 저장 배치도
같은 데이터베이스를 보더라도 **보는 층**이 다르다. 그림 1 맨 위처럼 응용 프로그램마다 자기에게 필요한 부분만 보는 **외부 스키마**가 여러 개 있고, 가운데에서 그것들을 하나로 합친 조직 전체의 논리 지도가 **개념 스키마**다. 맨 아래에서 "디스크 어디에, 어떤 구조로, 어떤 길로 읽을지"를 정하는 것이 **내부 스키마**다. "데이터가 물리적으로 어떻게 저장되고 어떤 접근 경로를 쓰는지 정의한다"가 바로 내부 스키마의 설명이므로 정답은 ③이다.

<figure class="fig">
<svg viewBox="0 0 760 600" role="img" aria-labelledby="ts-t">
  <title id="ts-t">3단계 스키마 구조 도해. 위쪽에 사용자·응용별 외부 스키마 카드 세 개가 있고, 외부/개념 사상 막대를 지나 가운데 조직 전체의 논리 구조를 담은 개념 스키마 상자, 개념/내부 사상 막대를 지나 아래쪽 물리 저장 구조와 접근 경로를 담은 내부 스키마 상자가 있다. 맨 아래 네 보기 카드 가운데 3번 내부 스키마 카드가 초록색 정답이다.</title>
  <defs>
    <marker id="ts-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#8fd8ea"/>
    </marker>
    <radialGradient id="ts-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="600" fill="url(#ts-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">3단계 스키마 — 사용자별 창(외부) · 통합 논리(개념) · 물리 저장(내부)</text>

  <text x="34" y="52" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">외부 스키마 — 사용자·응용 프로그램마다 보이는 개별 관점 (여러 개)</text>

  <rect x="20" y="62" width="232" height="70" rx="9" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="32" y="84" style="fill:#d3e9f2;font-size:10px;font-weight:700">응용 A · 회원 조회 화면</text>
  <text x="32" y="104" style="fill:#c3ccdf;font-size:8.3px">필요한 속성만 골라 보인다</text>
  <text x="32" y="120" style="fill:#9fb0c8;font-size:8.3px">외부 스키마 ①</text>

  <rect x="264" y="62" width="232" height="70" rx="9" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="276" y="84" style="fill:#d3e9f2;font-size:10px;font-weight:700">응용 B · 주문 처리</text>
  <text x="276" y="104" style="fill:#c3ccdf;font-size:8.3px">자기 관점의 스키마를 가진다</text>
  <text x="276" y="120" style="fill:#9fb0c8;font-size:8.3px">외부 스키마 ②</text>

  <rect x="508" y="62" width="232" height="70" rx="9" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="520" y="84" style="fill:#d3e9f2;font-size:10px;font-weight:700">응용 C · 통계 보고</text>
  <text x="520" y="104" style="fill:#c3ccdf;font-size:8.3px">사용자·응용마다 하나씩</text>
  <text x="520" y="120" style="fill:#9fb0c8;font-size:8.3px">외부 스키마 ③</text>

  <line x1="136" y1="132" x2="136" y2="146" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#ts-ar)"/>
  <line x1="380" y1="132" x2="380" y2="146" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#ts-ar)"/>
  <line x1="624" y1="132" x2="624" y2="146" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#ts-ar)"/>

  <rect x="60" y="148" width="640" height="28" rx="7" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.2" stroke-dasharray="4 3"/>
  <text x="380" y="166" text-anchor="middle" style="fill:#8fd8ea;font-size:9px;font-weight:700">외부/개념 사상 — 논리적 독립성 : 논리 구조가 바뀌어도 응용 프로그램은 그대로</text>

  <line x1="380" y1="176" x2="380" y2="206" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#ts-ar)"/>

  <rect x="60" y="210" width="640" height="90" rx="12" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.65" stroke-width="1.4"/>
  <text x="76" y="232" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">개념 스키마 — 모든 사용자 관점을 통합한 조직 전체의 논리 구조 (하나만 존재)</text>

  <rect x="76" y="248" width="146" height="32" rx="7" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="149" y="268" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px">엔터티 · 관계 · 속성</text>
  <rect x="230" y="248" width="146" height="32" rx="7" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="303" y="268" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px">무결성 제약 조건</text>
  <rect x="384" y="248" width="146" height="32" rx="7" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="457" y="268" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px">보안 · 권한 규칙</text>
  <rect x="538" y="248" width="146" height="32" rx="7" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="611" y="268" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px">전사에 하나 (통합)</text>

  <line x1="380" y1="300" x2="380" y2="306" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#ts-ar)"/>

  <rect x="60" y="308" width="640" height="28" rx="7" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.2" stroke-dasharray="4 3"/>
  <text x="380" y="326" text-anchor="middle" style="fill:#8fd8ea;font-size:9px;font-weight:700">개념/내부 사상 — 물리적 독립성 : 저장 구조·인덱스가 바뀌어도 논리 구조는 그대로</text>

  <line x1="380" y1="336" x2="380" y2="368" stroke="#8fd8ea" stroke-width="1.4" marker-end="url(#ts-ar)"/>

  <rect x="60" y="372" width="640" height="90" rx="12" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.65" stroke-width="1.4"/>
  <text x="76" y="394" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">내부 스키마 — 데이터가 물리적으로 저장되는 구조와 접근 경로</text>

  <rect x="76" y="410" width="196" height="32" rx="7" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="174" y="430" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px">테이블스페이스 · 파일 · 블록</text>
  <rect x="280" y="410" width="200" height="32" rx="7" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="380" y="430" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px">인덱스 · 접근 경로</text>
  <rect x="488" y="410" width="196" height="32" rx="7" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="586" y="430" text-anchor="middle" style="fill:#d3e9f2;font-size:8.5px">물리 저장 방식 · 배치</text>

  <rect x="20" y="480" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="501" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">① 외부 스키마</text>
  <text x="34" y="520" style="fill:#c3ccdf;font-size:8.3px">사용자·응용별 관점</text>
  <text x="34" y="537" style="fill:#9fb0c8;font-size:8.3px">→ 외부 스키마 설명</text>

  <rect x="203" y="480" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="217" y="501" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">② 개념 스키마</text>
  <text x="217" y="520" style="fill:#c3ccdf;font-size:8.3px">조직 전체 통합 논리 구조</text>
  <text x="217" y="537" style="fill:#9fb0c8;font-size:8.3px">→ 개념 스키마 설명</text>

  <rect x="386" y="480" width="171" height="80" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="400" y="501" style="fill:#b9dcab;font-size:10.5px;font-weight:700">③ 내부 스키마</text>
  <text x="545" y="501" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">정답</text>
  <text x="400" y="520" style="fill:#c3ccdf;font-size:8.3px">물리 저장 구조·접근 경로</text>
  <text x="400" y="537" style="fill:#b9dcab;font-size:8.3px">→ 정답</text>

  <rect x="569" y="480" width="171" height="80" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="501" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">④ 권한·보안 등급</text>
  <text x="583" y="520" style="fill:#c3ccdf;font-size:8.3px">물리 저장 방식이 아니다</text>
  <text x="583" y="537" style="fill:#9fb0c8;font-size:8.3px">→ 내부 스키마 아님</text>

  <text x="380" y="582" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">정답 ③ — 내부 스키마는 '어디에 어떻게 저장하고, 어떤 경로로 읽는가'를 정의한다</text>
</svg>
<figcaption>그림 1 — 외부 스키마는 <b>사용자·응용별 창</b>으로 여러 개, 개념 스키마는 <b>조직 전체의 통합 논리 지도</b> 하나, 내부 스키마는 <b>디스크 위의 저장 배치도</b>다. 두 사상이 각각 논리적·물리적 독립성을 만든다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>외부 스키마 — 여러 개</b> 사용자·응용 프로그램마다 보이는 개별 관점. 필요한 엔터티·속성만 담는다.</li>
<li><i style="--c:#58c4dd"></i><b>개념 스키마 — 하나</b> 모든 외부 스키마의 관점을 통합한 조직 전체의 논리적 구조와 제약.</li>
<li><i style="--c:#83c167"></i><b>내부 스키마 — 정답 ③</b> 물리적 저장 구조, 인덱스, 접근 경로처럼 "어떻게 저장하고 어떻게 읽는가".</li>
</ul>
:::

::: explain 세 층으로 나누는 이유는 '독립성'이다
## 1단계 — 스키마를 왜 세 층으로 나누나

데이터베이스는 사용자마다 보는 관점이 다르고, 같은 관점이라도 저장 방식(인덱스·파일 배치)은 자주 바뀐다. 이 둘을 한 덩어리로 묶어 두면 **인덱스 하나 바꿀 때마다 모든 응용 프로그램을 고쳐야 한다.** 그래서 ANSI/SPARC는 스키마를 세 층으로 나누고, 층 사이에 **사상(mapping)** 을 두어 아래층이 바뀌어도 위층이 영향을 받지 않게 했다. 이것이 **데이터 독립성**이다.

| 층 | 무엇을 정의하나 | 개수 | 대표 질문 |
| --- | --- | --- | --- |
| **외부 스키마** | 사용자·응용 프로그램별 개별 관점 | 여러 개 | "이 응용은 무엇을 보나?" |
| **개념 스키마** | 모든 관점을 통합한 조직 전체의 논리 구조 | 하나 | "조직 전체의 데이터는 어떻게 생겼나?" |
| **내부 스키마** | 물리적 저장 구조, 인덱스, 접근 경로 | 하나 | "어디에, 어떤 구조로 저장하고 어떻게 읽나?" |

::: formula
$$\underbrace{\text{외부 스키마}}_{\text{여러 개 · 사용자별}}\;\overset{\text{외부/개념 사상}}{\longleftrightarrow}\;\underbrace{\text{개념 스키마}}_{\text{하나 · 통합 논리}}\;\overset{\text{개념/내부 사상}}{\longleftrightarrow}\;\underbrace{\text{내부 스키마}}_{\text{하나 · 물리 저장}}$$
:::

## 2단계 — 세 층의 주인은 누구인가

**외부 스키마**는 응용 프로그램이나 사용자 그룹이 **자기에게 필요한 부분만** 본 것이다. 회원 조회 화면은 회원 엔터티의 몇 개 속성만, 통계 화면은 다른 조합만 본다. 그래서 **여러 개**가 공존한다.

**개념 스키마**는 그 여러 관점을 모두 합쳐 **중복을 걷어낸 하나의 논리적 설계**다. 엔터티·관계·속성, 무결성 제약, 권한·보안 규칙처럼 조직 전체가 지켜야 할 규칙이 여기에 담긴다. 조직에 **하나만** 존재한다.

**내부 스키마**는 개념 스키마가 말한 데이터를 **실제 저장 매체 위에 어떻게 놓을지**를 정한다. 테이블스페이스·파일·블록 같은 저장 구조, 어떤 칼럼에 어떤 **인덱스**를 만들어 어떤 **접근 경로**로 읽을지가 여기에 들어간다.

## 3단계 — 두 개의 사상, 두 가지 독립성

| 사상 | 무엇 사이를 잇나 | 제공하는 독립성 | 바뀌어도 위층이 그대로인 것 |
| --- | --- | --- | --- |
| **외부/개념 사상** | 외부 스키마 ↔ 개념 스키마 | **논리적 독립성** | 개념 스키마(논리 구조)를 바꿔도 외부 스키마·응용 프로그램은 그대로 |
| **개념/내부 사상** | 개념 스키마 ↔ 내부 스키마 | **물리적 독립성** | 저장 구조·인덱스·접근 경로를 바꿔도 개념 스키마는 그대로 |

::: note 사상의 방향을 외우는 한 가지 방법
사상은 **위층과 아래층을 잇는 다리**다. 다리 바로 **위쪽을 바꾸면 아래쪽이 안 흔들린다**고 기억하면 된다 — 외부/개념 사상 위쪽은 개념(논리)이니 **논리적** 독립성, 개념/내부 사상 아래쪽이 내부(물리)이니 **물리적** 독립성이다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 사용자·응용 프로그램마다 보이는 개별 관점 | **✕** | **외부 스키마**의 설명이다 |
| ② 모든 사용자 관점을 통합한 조직 전체의 논리적 구조 | **✕** | **개념 스키마**의 설명이다 |
| ③ **데이터가 물리적으로 어떻게 저장되고 어떤 접근 경로를 쓰는지 정의** | **O → 정답** | **내부 스키마**의 정의다 |
| ④ 사용자의 권한과 보안 등급을 정의 | **✕** | 물리 저장 방식이 아니라 개념 스키마의 제약·보안 규칙 영역이다 |

"내부 스키마에 대한 설명"을 묻는다. ③만 물리 저장 구조와 접근 경로를 말하고, ①은 외부, ②는 개념 스키마다. 정답은 ③이다.

::: trap "스키마는 데이터베이스에 하나뿐이다"
**개념 스키마와 내부 스키마**는 하나지만, **외부 스키마는 사용자·응용 프로그램마다 여러 개**다. "스키마 = 하나"라고만 기억하면 ①을 유혹처럼 고르게 된다.
:::

::: trap "개념 스키마 = 물리 저장 구조"
개념 스키마는 **논리** 구조다. 테이블스페이스·파일·블록·인덱스 같은 **물리** 이야기가 나오면 그 순간 내부 스키마다.
:::

::: trap "논리적 독립성은 개념/내부 사상이 준다"
거꾸로다. **외부/개념 사상 → 논리적 독립성**, **개념/내부 사상 → 물리적 독립성**. 사상의 이름과 독립성의 이름을 바꿔 놓는 것이 단골 함정이다.
:::

::: trap "인덱스를 바꾸면 응용 프로그램도 고쳐야 한다"
인덱스는 **내부 스키마**의 요소다. 개념/내부 사상이 **물리적 독립성**을 보장하므로, 저장 구조를 바꿔도 개념 스키마와 그 위의 응용 프로그램은 그대로 둘 수 있다.
:::

::: note 한 줄 판별
**"외부 = 사용자별 창(여러 개) · 개념 = 통합 논리(하나) · 내부 = 물리 저장·접근 경로(하나). 외부/개념 사상 → 논리적 독립성, 개념/내부 사상 → 물리적 독립성."**
:::

::: note 함께 보기
- [「동그라미에서 인덱스까지 — 개념·논리·물리 3단계 모델링」](/posts/2026-12-18-three-level-data-modeling/) — 이름은 비슷하지만 '모델링의 단계'와 '스키마의 층'은 다른 축이다
- [「값이 설 자리를 미리 정해 둔다 — 속성과 도메인(Domain)」](/posts/2026-12-27-attribute-domain/) — 개념 스키마를 이루는 속성과 값의 범위
- [「정규화를 되돌려 조회를 빠르게 — 반정규화와 그 대가」](/posts/2026-12-24-denormalization-tradeoff/) — 논리 구조와 물리 설계가 부딪히는 지점
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 데이터베이스의 3단계 스키마 구조와 두 사상에 대한 설명으로 **옳은** 것은?

::: choices
외부 스키마는 조직 전체의 데이터를 하나의 논리 구조로 통합한 스키마다.
외부 스키마와 개념 스키마 사이의 사상은 응용 프로그램을 고치지 않고 논리 구조를 바꿀 수 있게 하는 논리적 독립성을 제공한다.
개념 스키마와 내부 스키마 사이의 사상은 논리적 독립성을 제공한다.
내부 스키마는 사용자나 응용 프로그램마다 서로 다른 데이터 관점을 정의한다.
:::

::: answer 정답 2번 · 풀이
**외부 스키마와 개념 스키마 사이의 사상은 응용 프로그램을 고치지 않고 논리 구조를 바꿀 수 있게 하는 논리적 독립성을 제공한다.**

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 외부 스키마가 조직 전체를 통합한 논리 구조 | X | **개념 스키마**의 설명이다. 외부 스키마는 사용자·응용별 개별 관점 |
| ② **외부/개념 사상이 논리적 독립성을 제공** | **O → 정답** | 논리 구조가 바뀌어도 외부 스키마·응용 프로그램은 그대로 |
| ③ 개념/내부 사상이 논리적 독립성을 제공 | X | 개념/내부 사상은 **물리적 독립성**을 제공한다 |
| ④ 내부 스키마가 사용자별 관점을 정의 | X | 사용자별 관점은 **외부 스키마**, 내부 스키마는 물리 저장 구조와 접근 경로 |

| 층 | 개수 | 핵심 내용 | 연결된 사상 |
| --- | --- | --- | --- |
| 외부 스키마 | 여러 개 | 사용자·응용별 개별 관점 | 외부/개념 사상 → 논리적 독립성 |
| 개념 스키마 | 하나 | 조직 전체의 통합 논리 구조·제약 | — |
| 내부 스키마 | 하나 | 물리 저장 구조·인덱스·접근 경로 | 개념/내부 사상 → 물리적 독립성 |

::: note 출처
55회 SQLD 복원 기출에서 다룬 3단계 스키마 구조 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
