---
title: "부모의 키가 자식의 키 안으로 들어가는가 — 식별자 관계와 비식별자 관계"
date: 2026-12-17
category: sqld
tags: [관계, 식별자 관계, 비식별자 관계, 주식별자, 외래키]
summary: "부모 엔터티의 주식별자가 자식 엔터티로 내려갈 때, 자식의 주식별자 상자 안에 들어가면 식별자 관계(실선), 일반 속성 칸에 머물면 비식별자 관계(점선)다. 두 관계가 키·조인·SQL에 어떤 차이를 만드는지 그림으로 비교하고, '필수/선택'이 관계 종류와 별개의 축이라는 함정까지 정리한다."
difficulty: 상
answer: 4
practice_answer: 1
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
고객 엔터티의 주식별자는 `고객번호` 이고, 주문 엔터티가 고객을 참조한다. **부모 엔터티의 주식별자가 자식 엔터티로 전달되는 방식**으로 두 엔터티의 관계를 설명한 것 중 **옳지 않은 것은?**

::: choices
부모의 주식별자를 자식의 외래키이자 주식별자 구성 속성으로 물려주는 것이 식별자 관계다
부모의 주식별자를 자식의 일반 속성(외래키)으로만 물려주는 것이 비식별자 관계다
식별자 관계는 조인 경로가 짧아지는 대신 자식의 주식별자가 복잡해진다
비식별자 관계는 부모 값이 없어도 자식 행이 존재할 수 없도록 항상 필수 관계가 된다
:::
:::

::: diagram 부모 키가 자식의 '키 상자' 안에 있느냐, 밖에 있느냐
관계 모델에서 부모의 주식별자가 자식에게 건너가는 길은 하나지만, **도착하는 자리**가 두 가지다. 자식의 주식별자 상자 안이면 식별자 관계, 상자 밖의 일반 속성 칸이면 비식별자 관계다. ERD에서는 전자를 실선, 후자를 점선으로 그린다.

<figure class="fig">
<svg viewBox="0 0 760 400" role="img" aria-labelledby="idr-t">
  <title id="idr-t">부모 고객 엔터티의 주식별자 고객번호가 위쪽 자식에서는 주식별자 상자 안(식별자 관계, 실선)으로, 아래쪽 자식에서는 일반 속성 칸(비식별자 관계, 점선)으로 들어가는 대비.</title>
  <defs>
    <marker id="idr-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#fc6255"/>
    </marker>
    <marker id="idr-ay" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#f4d03f"/>
    </marker>
    <radialGradient id="idr-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect x="0" y="0" width="760" height="400" fill="url(#idr-glow)" opacity="0.6"/>

  <text x="380" y="16" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">같은 부모 키, 도착하는 자리가 다르다</text>

  <!-- 부모 엔터티 -->
  <rect x="20" y="140" width="180" height="150" rx="10" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.4"/>
  <line x1="20" y1="170" x2="200" y2="170" stroke="#58c4dd" stroke-opacity="0.3" stroke-width="1"/>
  <text x="110" y="160" text-anchor="middle" style="fill:#9fe4f5;font-size:12.5px">부모 엔터티 · 고객</text>

  <rect x="34" y="182" width="152" height="36" rx="6" fill="#58c4dd" fill-opacity="0.2" stroke="#58c4dd" stroke-opacity="0.75" stroke-width="1.3"/>
  <text x="110" y="205" text-anchor="middle" style="fill:#d7f4fb;font-size:13px;font-weight:700">고객번호  PK</text>

  <rect x="34" y="226" width="152" height="32" rx="6" fill="#7c8aa8" fill-opacity="0.12" stroke="#7c8aa8" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="110" y="247" text-anchor="middle" style="fill:#c3ccdf;font-size:12px">고객명</text>

  <text x="110" y="278" text-anchor="middle" style="fill:#7c8aa8;font-size:10px">주식별자 = 고객번호</text>

  <!-- 자식: 식별자 관계 -->
  <rect x="450" y="20" width="290" height="170" rx="10" fill="#fc6255" fill-opacity="0.07" stroke="#fc6255" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="595" y="42" text-anchor="middle" style="fill:#ff9b91;font-size:12.5px">자식 · 주문 — 식별자 관계 (실선)</text>

  <rect x="464" y="54" width="262" height="62" rx="6" fill="#fc6255" fill-opacity="0.17" stroke="#fc6255" stroke-opacity="0.8" stroke-width="1.4"/>
  <text x="472" y="68" style="fill:#c98d86;font-size:9px">PK 상자</text>
  <text x="595" y="80" text-anchor="middle" style="fill:#ffd2cd;font-size:13px;font-weight:700">고객번호  PK · FK</text>
  <text x="595" y="102" text-anchor="middle" style="fill:#ffd2cd;font-size:13px;font-weight:700">주문일련번호  PK</text>

  <rect x="464" y="126" width="262" height="32" rx="6" fill="#7c8aa8" fill-opacity="0.12" stroke="#7c8aa8" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="595" y="147" text-anchor="middle" style="fill:#c3ccdf;font-size:12px">주문일자</text>

  <text x="595" y="178" text-anchor="middle" style="fill:#c98d86;font-size:10.5px">부모 키가 자식의 주식별자 안으로 들어간다</text>

  <!-- 자식: 비식별자 관계 -->
  <rect x="450" y="218" width="290" height="166" rx="10" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.45" stroke-width="1.4"/>
  <text x="595" y="240" text-anchor="middle" style="fill:#f7e39a;font-size:12.5px">자식 · 주문 — 비식별자 관계 (점선)</text>

  <rect x="464" y="252" width="262" height="34" rx="6" fill="#83c167" fill-opacity="0.17" stroke="#83c167" stroke-opacity="0.7" stroke-width="1.3"/>
  <text x="595" y="274" text-anchor="middle" style="fill:#b9dcab;font-size:13px;font-weight:700">주문ID  PK</text>

  <rect x="464" y="294" width="262" height="34" rx="6" fill="#f4d03f" fill-opacity="0.2" stroke="#f4d03f" stroke-opacity="0.8" stroke-width="1.3"/>
  <text x="595" y="316" text-anchor="middle" style="fill:#f7e39a;font-size:12.5px;font-weight:700">고객번호  FK (일반 속성)</text>

  <rect x="464" y="334" width="262" height="30" rx="6" fill="#7c8aa8" fill-opacity="0.12" stroke="#7c8aa8" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="595" y="354" text-anchor="middle" style="fill:#c3ccdf;font-size:12px">주문일자</text>

  <text x="595" y="378" text-anchor="middle" style="fill:#c9bd86;font-size:10.5px">부모 키는 키 상자 밖, 일반 속성 칸에 머문다</text>

  <!-- 화살표 -->
  <path d="M186,200 C300,200 310,85 462,85" fill="none" stroke="#fc6255" stroke-width="2" marker-end="url(#idr-ar)"/>
  <path d="M186,200 C300,200 310,311 462,311" fill="none" stroke="#f4d03f" stroke-width="1.8" stroke-dasharray="6 5" marker-end="url(#idr-ay)"/>

  <text x="316" y="126" text-anchor="middle" style="fill:#ff9b91;font-size:10.5px">키로 상속</text>
  <text x="316" y="242" text-anchor="middle" style="fill:#f7e39a;font-size:10.5px">일반 속성으로 상속</text>
</svg>
<figcaption>그림 1 — 부모의 주식별자는 어느 쪽 자식에게도 내려간다. 다른 것은 <b>도착지</b>다. 위는 자식의 주식별자 상자 안(실선), 아래는 일반 속성 칸(점선).</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#fc6255"></i><b>식별자 관계</b> 부모의 주식별자가 자식의 주식별자 구성 속성이자 외래키가 된다. ERD에서 실선으로 표시한다.</li>
<li><i style="--c:#f4d03f"></i><b>비식별자 관계</b> 부모의 주식별자가 자식의 일반 속성(외래키)으로만 내려온다. ERD에서 점선으로 표시한다.</li>
</ul>

위 그림에서 위 자식은 주식별자가 `(고객번호, 주문일련번호)` 두 열의 조합이 되었고, 아래 자식은 `주문ID` 하나로 독립한 주식별자다. 이 차이가 보기 1·2·3번이 말하는 내용이고, **4번은 관계의 종류(식별자/비식별자)와 필수/선택을 섞어 놓은 함정**이다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 관계를 가르는 기준은 "부모 키가 자식의 어디에 들어가는가"

| 구분 | 식별자 관계 | 비식별자 관계 |
| --- | --- | --- |
| 부모 키를 받는 자리 | 자식의 **주식별자** 구성 속성 | 자식의 **일반 속성**(외래키) |
| 자식의 주식별자 | 부모 키 + 자기 키 (복합) | 자기 키만으로 독립 |
| ERD 표기 | **실선** | **점선** |
| 조인 경로 | 부모 키가 자식 안에 있어 짧아진다 | 부모를 쓰려면 조인이 필요하다 |
| 대가 | 자식 키가 길고 복잡해진다 | 조인 횟수가 늘어난다 |

정의를 식으로 쓰면 더 분명하다. $PK_{\text{자식}}$ 은 자식의 주식별자, $FK_{\text{부모}}$ 는 부모의 주식별자에서 내려온 외래키다.

::: formula
$$\text{식별자 관계}:\quad FK_{\text{부모}} \subseteq PK_{\text{자식}}$$
$$\text{비식별자 관계}:\quad FK_{\text{부모}} \subseteq A_{\text{자식}} \setminus PK_{\text{자식}}$$
:::

즉 식별자 관계는 부모의 키를 **키 집합 안으로** 끌어들이고, 비식별자 관계는 **키가 아닌 일반 속성**으로 둔다. 그림 1의 위쪽 상자(PK 상자)와 아래쪽 노란 칸(일반 속성)이 그 식의 모습이다.

## 2단계 — 표기법을 읽는 세 가지 눈금: 관계명 · 관계차수 · 관계선택사양

ERD에서 관계는 세 가지로 읽는다.

| 눈금 | 묻는 것 | 예 |
| --- | --- | --- |
| 관계명 | 두 엔터티가 어떤 업무 관계인가 | "고객이 주문한다" |
| 관계차수 | 한쪽이 몇 개와 짝짓는가 | 1:1, 1:M, M:N |
| 관계선택사양 | 짝이 꼭 있어야 하는가 | 필수, 선택 |

여기서 **선 모양(실선/점선)은 식별자 관계 여부**를 나타내고, **필수/선택은 관계 끝에 붙는 표시**로 따로 나타낸다. crow's foot 표기법을 쓰면 선의 모양 외에 끝의 마크로 차수와 선택사양을 표현한다.

| 표시 | 뜻 |
| --- | --- |
| 세로 막대 하나 | 필수 (반드시 하나) |
| 동그라미 | 선택 (없을 수도 있음) |
| 까마귀발(세 갈래) | 다수 (여러 개) |
| 실선 | 식별자 관계 |
| 점선 | 비식별자 관계 |

그래서 "점선 = 선택"처럼 외우면 틀린다. 점선(비식별자 관계)이면서 끝에 세로 막대가 붙은 **필수** 관계도 얼마든지 있다.

## 3단계 — 식별자 관계를 남발하면 키가 길어진다

식별자 관계는 부모 키가 자식의 키 안에 이미 들어 있으므로 부모와 자식을 바로 잇는 길이 자식 안에 있다. 그래서 **조인 경로가 짧아진다**. 보기 3번의 앞부분이 이것이다.

대가는 자식의 주식별자가 복잡해진다는 점이다. 자식에게 또 자식이 생기면 키가 꼬리를 물고 전파된다.

| 세대 | 식별자 관계로 이어지는 경우 | 주식별자 |
| --- | --- | --- |
| 고객 | — | `고객번호` |
| 주문 | 고객 → 주문 | `(고객번호, 주문일련번호)` |
| 주문상세 | 주문 → 주문상세 | `(고객번호, 주문일련번호, 상품코드)` |

세대가 내려갈수록 키가 세 열, 네 열로 불어난다. 키가 길어지면 인덱스·조인·SQL 문장이 모두 무거워지고, 같은 부모 키가 여러 테이블에 중복되어 저장된다. 그래서 실무에서는 **비식별자 관계를 기본**으로 두고, 부모 없이는 존재할 수 없는 종속적 엔터티(예: 주문과 주문상세)처럼 꼭 필요한 곳에만 식별자 관계를 쓴다. 식별자 관계를 비식별자 관계로 바꾸는 것을 **관계 조정**이라고 한다.

::: trap 식별자 관계라도 조인이 '없어지는' 것은 아니다
부모 키가 자식 안에 있으니 조인 경로가 짧아질 뿐, 부모의 다른 속성(예: 고객명)을 함께 읽으려면 조인은 여전히 필요하다. "식별자 관계는 조인이 필요 없다"는 말은 틀리다. 줄어드는 것은 조인을 거쳐야 하는 **단계 수**다.
:::

## 4단계 — 필수/선택은 관계 종류와 별개의 축이다

보기 4번이 틀린 이유가 여기 있다. **"부모 없이 자식이 존재할 수 없다"는 것은 필수 관계의 성질**이지, 비식별자 관계의 정의가 아니다. 두 축을 나란히 놓고 보면 분명해진다.

| | 부모가 반드시 있어야 (필수) | 부모가 없어도 될 수 있음 (선택) |
| --- | --- | --- |
| **식별자 관계** | 자식 PK에 부모 키가 들어가 비울 수 없으므로 **항상 필수** | 불가능 (PK는 NULL이 될 수 없다) |
| **비식별자 관계** | FK에 `NOT NULL`을 걸면 **필수가 된다** | FK에 `NULL`을 허용하면 **선택이 된다** |

비식별자 관계의 외래키는 자식의 일반 속성이므로 비워 둘 수 있고, 업무 규칙만 정하면 선택 관계로 설계할 수 있다. 예를 들어 "가입은 했지만 아직 주문이 없는 고객"을 표현하려면 고객-주문 관계는 비식별자 관계의 **선택** 쪽이어야 한다. 반대로 "주문은 반드시 고객이 있어야 한다"면 같은 비식별자 관계에 `NOT NULL`을 걸어 필수로 만들면 된다.

::: note 보기 3번은 왜 맞는가
식별자 관계에서는 부모의 키가 자식의 키 안에 있어 연결 고리가 이미 자식 안에 있다(조인 경로가 짧아진다). 반면 자식의 주식별자는 `(부모 키 + 자기 키)`의 복합키가 되어 길고 복잡해진다. 앞의 이점과 뒤의 비용을 한 문장에 담은 것이 보기 3번이라 옳은 설명이다.
:::

::: trap "식별자 관계 = 필수, 비식별자 관계 = 선택"이라는 공식
식별자 관계가 항상 필수인 것은 맞지만, 그 역은 성립하지 않는다. 비식별자 관계도 필수가 될 수 있다. 시험은 이 비대칭을 노려 "비식별자 관계는 항상 선택" 또는 "항상 필수" 같은 단정 문장을 보기로 넣는다. **단정("항상", "반드시")이 보이면 두 축을 분리해서 다시 본다.**
:::
:::

::: practice 같은 함정, 다른 옷
고객 엔터티의 주식별자 `고객번호` 를 자식 엔터티 `상담이력` 이 물려받아, `상담이력` 의 주식별자를 `(고객번호, 상담일련번호)` 로 구성했다. 이 관계에 대한 설명으로 옳은 것은?

::: choices
식별자 관계다 — 부모의 주식별자가 자식의 주식별자 구성 속성으로 상속됐고, ERD에서는 실선으로 표시한다
비식별자 관계다 — 부모의 주식별자가 자식의 일반 속성으로만 상속됐고, ERD에서는 점선으로 표시한다
식별자 관계지만 자식의 주식별자는 상담일련번호 하나로 축소된다
비식별자 관계이며 부모 고객 행이 없어도 상담이력 행을 만들 수 있다
:::

::: answer 정답 1번 · 풀이
**식별자 관계다 — 부모의 주식별자가 자식의 주식별자 구성 속성으로 상속됐고, ERD에서는 실선으로 표시한다**

`상담이력` 의 주식별자가 `(고객번호, 상담일련번호)` 라는 것은 부모 키 `고객번호` 가 자식의 **주식별자 상자 안**에 들어갔다는 뜻이다. 그림 1 위쪽과 같은 모양이므로 식별자 관계이고 실선으로 그린다.

| 판정 | 결과 |
| --- | --- |
| 부모 주식별자 | 고객번호 |
| 자식 주식별자 | (고객번호, 상담일련번호) — 부모 키 포함 |
| 관계 종류 | 식별자 관계 (실선) |
| 선택사양 | 항상 필수 — 고객번호가 PK에 들어가 NULL 불가 |

오답을 하나씩 보면, 2번은 부모 키가 일반 속성으로만 내려온 경우를 설명한 것이다. 이 문제에서는 `고객번호` 가 PK의 구성 속성이므로 해당하지 않는다. 3번은 식별자 관계인 것은 맞지만, 부모 키가 PK에 들어간 만큼 `상담일련번호` 하나로 줄어들 수 없다. 4번은 비식별자 관계의 **선택** 사양을 설명한 것으로, 관계 종류 자체를 잘못 짚었다.

| 새 관계 | 부모 키 위치 | 주식별자 | ERD |
| --- | --- | --- | --- |
| 식별자 관계 (이 문제) | 자식의 PK 안 | (고객번호, 상담일련번호) | 실선 |
| 비식별자 관계 | 자식의 일반 속성 | 상담ID (독립) | 점선 |
:::

::: note 출처
63회 SQLD 복원 기출에서 다룬 관계(식별자 관계·비식별자 관계) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·표·보기는 새로 만들었습니다.
:::
:::
