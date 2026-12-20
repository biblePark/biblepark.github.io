---
title: "같은 업무, 세 개의 렌즈 — 데이터·프로세스·상관 관점"
date: 2026-12-21
category: sqld
tags: [데이터 모델링, 데이터 관점, 프로세스 관점, 상관 관점, 모델링 관점]
summary: "데이터 모델링은 업무를 한 방향에서만 보지 않는다. 무엇이 저장되는지를 묻는 데이터 관점(What), 어떻게 처리되는지를 묻는 프로세스 관점(How), 처리 방식이 데이터에 어떤 영향을 주는지 함께 보는 상관 관점(Interaction)이 있다. 같은 도서관 대출 업무를 세 렌즈로 나눠 보고, 보기의 '객체 관점'이 왜 이 분류에 없는지 검산한다."
difficulty: 중
answer: 2
practice_answer: 3
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
업무가 어떤 데이터와 관련이 있고, 데이터와 데이터 사이의 관계가 어떠한지에 초점을 두어 모델링하는 관점은?

::: choices
프로세스 관점
데이터 관점
상관 관점
객체 관점
:::
:::

::: diagram 하나의 업무 위에 겹쳐 보는 세 렌즈 — 표, 흐름, 그리고 둘 사이의 영향
같은 **도서관 대출** 업무를 세 방향에서 본다. 왼쪽 **데이터 관점**은 업무가 다루는 데이터(회원·도서·대출)와 그 사이의 관계가 초점이다. 가운데 **프로세스 관점**은 업무가 실제로 처리되는 일의 순서, 즉 해야 하는 일의 흐름이 초점이다. 오른쪽 **상관 관점**은 그 처리 방식이 데이터를 어떻게 바꾸는지 — 기한 내 반납이면 상태가 `정상`, 기한을 넘기면 연체일과 등급이 달라지는 — 영향에 초점을 둔다.

<figure class="fig">
<svg viewBox="0 0 760 500" role="img" aria-labelledby="m3p-t">
  <title id="m3p-t">모델링의 세 관점 비교 도해. 왼쪽 데이터 관점은 회원·도서·대출 테이블과 1대N 관계를, 가운데 프로세스 관점은 대출 신청 접수에서 반납 확인까지의 절차를, 오른쪽 상관 관점은 반납 결과에 따라 대출 상태와 연체일·회원 등급이 바뀌는 영향을 보여 준다. 맨 아래에 데이터 관점이 정답임을 적었다.</title>
  <defs>
    <marker id="m3p-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <marker id="m3p-ar-y" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#f4d03f"/>
    </marker>
    <radialGradient id="m3p-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="500" fill="url(#m3p-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">같은 '도서관 대출' 업무 — 세 렌즈가 서로 다른 질문을 던진다</text>
  <rect x="20" y="38" width="720" height="30" rx="7" fill="#7c8aa8" fill-opacity="0.07" stroke="#7c8aa8" stroke-opacity="0.4" stroke-width="1"/>
  <text x="380" y="57" text-anchor="middle" style="fill:#c3ccdf;font-size:10.5px">하나의 업무: 회원이 책을 빌리고, 기한이 지나면 연체가 된다</text>
  <rect x="20" y="82" width="228" height="290" rx="12" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="34" y="106" style="fill:#8fd8ea;font-size:13px;font-weight:700">① 데이터 관점 · What</text>
  <text x="34" y="122" style="fill:#7c8aa8;font-size:9.5px">무엇을 저장하는가 — 데이터와 관계</text>
  <rect x="34" y="134" width="180" height="44" rx="7" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="46" y="153" style="fill:#d3e9f2;font-size:11.5px;font-weight:700">회원</text>
  <text x="46" y="168" style="fill:#9fb0c8;font-size:9px">회원번호 · 이름 · 등급</text>
  <rect x="34" y="188" width="180" height="44" rx="7" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="46" y="207" style="fill:#d3e9f2;font-size:11.5px;font-weight:700">도서</text>
  <text x="46" y="222" style="fill:#9fb0c8;font-size:9px">도서번호 · 제목 · 보유 권수</text>
  <rect x="34" y="242" width="180" height="60" rx="7" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="46" y="261" style="fill:#d3e9f2;font-size:11.5px;font-weight:700">대출</text>
  <text x="46" y="276" style="fill:#9fb0c8;font-size:9px">대출번호 · 회원번호 · 도서번호</text>
  <text x="46" y="291" style="fill:#9fb0c8;font-size:9px">대출일 · 반납예정일</text>
  <path d="M214,156 L225,156 L225,262 L214,262 M214,210 L225,210" fill="none" stroke="#58c4dd" stroke-opacity="0.75" stroke-width="1.1"/>
  <text x="232" y="214" text-anchor="middle" style="fill:#8fd8ea;font-size:8.5px">1:N</text>
  <text x="134" y="326" text-anchor="middle" style="fill:#9fb0c8;font-size:9.5px">데이터와 데이터 사이의 관계까지</text>
  <rect x="266" y="82" width="228" height="290" rx="12" fill="#f4d03f" fill-opacity="0.06" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="280" y="106" style="fill:#f7e39a;font-size:13px;font-weight:700">② 프로세스 관점 · How</text>
  <text x="280" y="122" style="fill:#7c8aa8;font-size:9.5px">어떻게 처리되는가 — 업무의 흐름</text>
  <rect x="290" y="136" width="180" height="34" rx="7" fill="#f4d03f" fill-opacity="0.09" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="380" y="157" text-anchor="middle" style="fill:#f6ead0;font-size:10.5px">① 대출 신청 접수</text>
  <line x1="380" y1="170" x2="380" y2="181" stroke="#f4d03f" stroke-width="1.4" marker-end="url(#m3p-ar-y)"/>
  <rect x="290" y="183" width="180" height="34" rx="7" fill="#f4d03f" fill-opacity="0.09" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="380" y="204" text-anchor="middle" style="fill:#f6ead0;font-size:10.5px">② 회원 자격 확인</text>
  <line x1="380" y1="217" x2="380" y2="228" stroke="#f4d03f" stroke-width="1.4" marker-end="url(#m3p-ar-y)"/>
  <rect x="290" y="230" width="180" height="34" rx="7" fill="#f4d03f" fill-opacity="0.09" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="380" y="251" text-anchor="middle" style="fill:#f6ead0;font-size:10.5px">③ 대출 등록 · 책 인계</text>
  <line x1="380" y1="264" x2="380" y2="275" stroke="#f4d03f" stroke-width="1.4" marker-end="url(#m3p-ar-y)"/>
  <rect x="290" y="277" width="180" height="34" rx="7" fill="#f4d03f" fill-opacity="0.09" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="380" y="298" text-anchor="middle" style="fill:#f6ead0;font-size:10.5px">④ 반납 확인 · 연체 점검</text>
  <text x="380" y="326" text-anchor="middle" style="fill:#9fb0c8;font-size:9.5px">업무가 실제로 하는 일의 순서</text>
  <rect x="512" y="82" width="228" height="290" rx="12" fill="#83c167" fill-opacity="0.06" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="526" y="106" style="fill:#b9dcab;font-size:13px;font-weight:700">③ 상관 관점 · Interaction</text>
  <text x="526" y="122" style="fill:#7c8aa8;font-size:9.5px">처리가 데이터에 주는 영향</text>
  <rect x="526" y="138" width="84" height="40" rx="7" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="568" y="155" text-anchor="middle" style="fill:#d3e9f2;font-size:9.5px">기한 내</text>
  <text x="568" y="169" text-anchor="middle" style="fill:#d3e9f2;font-size:9.5px">반납</text>
  <line x1="612" y1="158" x2="642" y2="158" stroke="#83c167" stroke-width="1.4" marker-end="url(#m3p-ar)"/>
  <rect x="646" y="138" width="84" height="40" rx="7" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="688" y="155" text-anchor="middle" style="fill:#b9dcab;font-size:9.5px">대출 상태</text>
  <text x="688" y="169" text-anchor="middle" style="fill:#b9dcab;font-size:9.5px">= 정상</text>
  <rect x="526" y="192" width="84" height="40" rx="7" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="568" y="209" text-anchor="middle" style="fill:#d3e9f2;font-size:9.5px">기한 초과</text>
  <text x="568" y="223" text-anchor="middle" style="fill:#d3e9f2;font-size:9.5px">반납</text>
  <line x1="612" y1="212" x2="642" y2="212" stroke="#83c167" stroke-width="1.4" marker-end="url(#m3p-ar)"/>
  <rect x="646" y="192" width="84" height="40" rx="7" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="688" y="209" text-anchor="middle" style="fill:#b9dcab;font-size:9.5px">연체일 +1</text>
  <text x="688" y="223" text-anchor="middle" style="fill:#b9dcab;font-size:9.5px">등급 하락</text>
  <path d="M688,232 L688,250 Q688,256 682,256 L574,256 Q568,256 568,250 L568,232" fill="none" stroke="#fc6255" stroke-opacity="0.7" stroke-width="1.2" stroke-dasharray="4 3" marker-end="url(#m3p-ar)"/>
  <text x="626" y="274" text-anchor="middle" style="fill:#9fb0c8;font-size:8.5px">데이터 상태가 다음 처리의 조건이 된다</text>
  <text x="626" y="326" text-anchor="middle" style="fill:#9fb0c8;font-size:9.5px">처리 방식에 따라 데이터가 어떻게 변하나</text>
  <rect x="20" y="388" width="720" height="64" rx="10" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="36" y="412" style="fill:#8fd8ea;font-size:11px;font-weight:700">데이터 관점 — 업무가 어떤 데이터와 관련이 있고, 데이터와 데이터 사이의 관계가 어떤지 모델링  →  정답 ②</text>
  <text x="36" y="434" style="fill:#c3ccdf;font-size:10px">프로세스 관점 — 업무가 실제로 처리되는 일(무엇을 해야 하는가)의 흐름  ·  상관 관점 — 처리 방법이 데이터에 주는 영향</text>
  <text x="380" y="482" text-anchor="middle" style="fill:#7c8aa8;font-size:10.5px">보기 ④ '객체 관점'은 세 관점 분류에 없다 — 세 관점은 데이터 · 프로세스 · 상관뿐</text>
</svg>
<figcaption>그림 1 — 같은 업무라도 왼쪽은 <b>데이터와 그 관계</b>(What), 가운데는 <b>처리 흐름</b>(How), 오른쪽은 <b>처리가 데이터에 주는 영향</b>(Interaction)을 본다. 문제의 문장은 왼쪽 렌즈의 정의다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>데이터 관점</b> 업무가 어떤 데이터와 관련 있는지, 데이터 사이의 관계는 무엇인지(What).</li>
<li><i style="--c:#f4d03f"></i><b>프로세스 관점</b> 업무가 실제로 처리되는 일의 흐름과 해야 하는 일(How).</li>
<li><i style="--c:#83c167"></i><b>상관 관점</b> 처리 방법에 따라 데이터가 어떤 영향을 받는지(Interaction).</li>
</ul>

그림 1의 세 패널은 서로 다른 업무가 아니라 **같은 하나의 업무**를 다르게 본 것이다. 왼쪽은 표와 관계, 가운데는 절차의 화살표, 오른쪽은 "그래서 데이터가 어떻게 바뀌는가"라는 화살표다. 문제가 물은 것은 "업무가 어떤 데이터와 관련이 있는지, 데이터와 데이터 사이의 관계"이므로 왼쪽 패널 — **데이터 관점**이다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 모델링은 업무를 추상화하는 일, 그때 고르는 렌즈가 셋이다

데이터 모델링은 정보 시스템을 구축하기 위해 업무에서 필요로 하는 데이터를 분석하고, 현실 세계의 데이터를 약속된 표기법으로 표현하는 과정이다. 이때 업무를 바라보는 방향은 세 가지로 나뉜다.

| 관점 | 던지는 질문 | 영문 키워드 | 도서관 대출 예 |
| --- | --- | --- | --- |
| **데이터 관점** | 업무가 어떤 데이터와 관련이 있고, 데이터 사이의 관계는 무엇인가 | What · Data | 회원·도서·대출 테이블과 1:N 관계 |
| **프로세스 관점** | 업무가 실제로 하고 있는 일은 무엇이고, 무엇을 해야 하는가 | How · Process | 접수 → 자격 확인 → 등록 → 반납 |
| **데이터와 프로세스의 상관 관점** | 업무를 처리하는 방법에 따라 데이터는 어떻게 영향을 받는가 | Interaction | 반납 결과가 대출 상태·연체일·등급을 바꾼다 |

- 데이터 관점은 "무엇을 저장할 것인가"에, 프로세스 관점은 "어떤 일을 어떤 순서로 처리할 것인가"에, 상관 관점은 "그 처리가 데이터를 어떻게 바꾸는가"에 답한다.
- 세 관점 중 하나를 고르는 것이지, 다른 관점을 버리는 것이 아니다. 같은 업무를 세 각도에서 각각 모델링할 수 있다.

## 2단계 — 같은 '도서관 대출' 업무를 세 렌즈로 옮겨 본다

**데이터 관점.** 회원, 도서, 대출이라는 데이터가 있고, 회원 한 명이 여러 건을 대출하므로 `회원 1 : N 대출`, 도서 한 권이 여러 번 대출되므로 `도서 1 : N 대출`이라는 관계가 나온다. 데이터 모델링이라는 말이 보통 이 관점을 가리키며, 앞서 정리한 [「동그라미에서 인덱스까지 — 개념·논리·물리 3단계 모델링」](/posts/2026-12-18-three-level-data-modeling/)도 이 데이터 관점의 작업이다.

**프로세스 관점.** "누가, 무엇을, 어떤 순서로 처리하는가"를 본다. 대출 신청 접수 → 회원 자격 확인 → 대출 등록과 책 인계 → 반납 확인과 연체 점검처럼 시간 순서의 절차가 중심이다. 데이터가 무엇인지는 판단 대상이 아니다.

**상관 관점.** 프로세스가 데이터에 주는 영향을 본다. 기한 안에 반납하면 대출 상태가 `정상`으로 끝나지만, 기한을 넘기면 연체일수가 1 늘고 회원 등급이 내려간다. 이렇게 "어떤 처리를 하면 어떤 데이터가 변하는가"를 표로 정리한 것이 **CRUD 매트릭스**(프로세스 × 데이터에 생성 C·조회 R·수정 U·삭제 D 표시)다.

| 프로세스 \ 데이터 | 회원 | 도서 | 대출 |
| --- | --- | --- | --- |
| 대출 접수 | R | R | **C** |
| 반납 확인 | — | **U** (권수) | **U** (상태) |
| 연체 정산 | **U** (등급) | — | **U** (연체일) |

::: formula
$$\underbrace{\text{데이터}}_{\text{What}} \;+\; \underbrace{\text{프로세스}}_{\text{How}} \;\Longrightarrow\; \underbrace{\text{상관 관점}}_{\text{Interaction}}$$
상관 관점은 데이터도 프로세스도 아닌, **둘 사이의 영향**을 모델링한다. "프로세스가 변하면 데이터가 어떻게 되는가"가 이 관점의 질문이다.
:::

## 3단계 — 함정이 숨는 세 곳

::: trap "데이터와 데이터 사이의 관계"라는 말이 나오면 데이터 관점
데이터 관점의 정의에는 **데이터**와 **데이터 사이의 관계**가 함께 나온다. 프로세스 관점은 "실제로 처리되는 일의 흐름", 상관 관점은 "처리 방법에 따른 데이터의 영향"이므로, 문장에 '관계'가 보인다고 상관 관점으로 넘어가면 안 된다. 상관 관점의 관계는 데이터와 데이터가 아니라 **프로세스와 데이터** 사이의 관계다.
:::

::: trap 상관 관점은 두 관점을 '적당히 섞은 것'이 아니다
상관 관점은 데이터와 프로세스를 모두 다루지만, 초점은 "업무를 처리하는 **방법**에 따라 데이터가 어떻게 **영향을 받는지**" 하나다. 도서관 예에서 반납이라는 처리가 대출 상태와 회원 등급을 바꾸는 것, 또는 CRUD 매트릭스처럼 표로 나타나는 것이 상관 관점이다.
:::

::: trap '객체 관점'은 세 관점 분류에 없는 말이다
교재의 모델링 관점은 데이터 관점, 프로세스 관점, 데이터와 프로세스의 상관 관점 세 가지뿐이다. **객체 관점**은 객체지향 설계(UML 클래스 등)에서 쓰는 말과 헷갈리게 만든 보기다. "세 관점"이 나오는 문제에서 네 번째 이름이 보이면 그 보기는 일단 의심한다.
:::

::: note 데이터 모델링이라는 말과 데이터 관점
데이터 모델링의 정의를 "정보 시스템 구축을 위한 **데이터 관점**의 업무 분석 기법"이라고 내리는 교재가 많다. 그래서 SQLD 1과목의 모델링 관련 문제는 대부분 데이터 관점을 묻는다. 그러나 정의를 묻는 문제에서 프로세스·상관 관점 보기가 함께 나오면, 문장의 키워드를 위 표와 대조해야 한다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 프로세스 관점 | **X** | 업무가 실제로 처리되는 일의 흐름(How)에 초점 |
| ② **데이터 관점** | **O** → **정답** | 업무와 관련된 데이터, 데이터와 데이터 사이의 관계(What)에 초점 |
| ③ 상관 관점 | **X** | 처리 방법에 따라 데이터가 받는 영향(Interaction)에 초점 |
| ④ 객체 관점 | **X** | 세 관점 분류에 없는 보기 |

문제의 문장 "업무가 어떤 데이터와 관련이 있는지, 데이터와 데이터 사이의 관계"는 데이터 관점의 정의를 그대로 묻는 것이다. 따라서 정답은 ②다.

::: note 한 줄 판별
**"데이터는 무엇(What) · 프로세스는 어떻게(How) · 상관은 그래서 데이터가 어떻게 변하나(Interaction)."**
:::
:::

::: practice 같은 함정, 다른 옷
온라인 쇼핑몰에서 "주문이 취소되면 재고 수량과 회원의 적립금이 어떻게 바뀌는가"를 중심으로 업무를 모델링하려 한다. 이에 해당하는 모델링 관점은?

::: choices
데이터 관점 — 저장할 데이터와 데이터 사이의 관계만 본다
프로세스 관점 — 주문·결제·배송의 처리 절차만 본다
상관 관점 — 처리 방식이 데이터에 주는 영향을 함께 본다
객체 관점 — 클래스 사이의 상속 관계를 정의한다
:::

::: answer 정답 3번 · 풀이
**상관 관점 — 처리 방식이 데이터에 주는 영향을 함께 본다.**

"주문 취소"라는 **프로세스**가 재고와 적립금이라는 **데이터**를 바꾸는 것이 질문의 핵심이다. 즉 프로세스가 데이터에 주는 영향, 상관 관점이다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 데이터 관점 | X | 데이터 자체와 데이터 사이의 관계만 보면 "취소하면 재고가 줄어든다"는 영향이 빠진다 |
| ② 프로세스 관점 | X | 처리 절차의 흐름만 보고, 그 결과 데이터가 어떻게 변하는지는 다루지 않는다 |
| ③ **상관 관점** | **O** | 주문 취소라는 처리가 재고·적립금에 주는 영향을 모델링 |
| ④ 객체 관점 | X | 세 관점 분류에 없는 보기 |

두 대상이 함께 나온다고 해서 상관 관점으로 바로 정하지 말고, **"프로세스가 데이터에 영향을 준다"**는 말이 있는지 확인한다. 만약 "주문 취소 절차를 순서대로 나열하라"거나 "재고 테이블의 속성과 관계를 정의하라"고 했다면 각각 프로세스 관점, 데이터 관점이 된다.

| 관점 | 질문 | 쇼핑몰 예 |
| --- | --- | --- |
| 데이터 관점 | 무엇을 저장하나 | 회원·상품·주문 테이블과 관계 |
| 프로세스 관점 | 어떻게 처리하나 | 주문 접수 → 결제 → 배송 |
| 상관 관점 | 처리가 데이터를 어떻게 바꾸나 | 취소 → 재고 +1, 적립금 −1 |
:::

::: note 출처
63회 SQLD 복원 기출에서 다룬 데이터 모델링의 관점(데이터·프로세스·상관) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
