---
title: "네 개의 방, 하나의 허브 — ERP와 CRM·SCM·KMS 구분하기"
date: 2026-12-19
category: adsp
tags: [ERP, CRM, SCM, KMS, 경영 정보 시스템]
summary: "생산·재고·인사·회계가 저마다 다른 장부를 들고 있으면 같은 재고도 부서마다 숫자가 달라진다. 이 네 방을 하나의 데이터베이스로 묶는 허브가 ERP다. 방 안을 묶는 ERP, 고객을 향하는 CRM, 기업 사이 공급망을 잇는 SCM, 지식을 모으는 KMS를 '무엇을 하나로 묶는가'로 갈라 놓으면 보기 네 개가 한 번에 정리된다."
difficulty: 하
answer: 3
practice_answer: 2
---

::: problem 기출 변형 · 1과목 데이터 이해
기업의 **생산, 재고, 인사, 회계** 등 경영 자원을 통합적으로 관리해 업무 효율을 높이는 정보 시스템은?

::: choices
CRM
SCM
ERP
KMS
:::
:::

::: diagram 네 방의 배관을 하나의 허브로 모은다
방마다 장부가 따로 있으면 같은 재고도 생산팀과 회계팀이 다른 숫자를 들고 있게 된다. **ERP**는 이 방들을 헐고 하나의 중앙 데이터베이스로 배관을 모은다. 반면 CRM·SCM·KMS는 허브 **밖**에서 각자 다른 대상을 향한다 — 고객, 기업 사이의 공급망, 조직의 지식이다.

<figure class="fig">
<svg viewBox="0 0 760 462" role="img" aria-labelledby="erp-t">
  <title id="erp-t">생산·재고·인사·회계 네 방의 데이터가 하나의 ERP 허브로 모이고, 통합된 관점으로 나가는 도해. 아래에는 CRM(고객 관계), SCM(공급망), KMS(지식 관리)를 비교해 놓았다.</title>
  <defs>
    <marker id="erp-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <radialGradient id="erp-glow" cx="55%" cy="8%" r="75%">
      <stop offset="0%" stop-color="#f4d03f" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#f4d03f" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="462" fill="url(#erp-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#f7e39a;font-size:11px">방마다 따로 놀던 숫자를 하나의 허브로 — ERP</text>
  <rect x="30" y="48" width="200" height="54" rx="8" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="46" y="70" style="fill:#8fd8ea;font-size:12.5px;font-weight:700">생산</text>
  <text x="46" y="88" style="fill:#c3ccdf;font-size:10px">작업지시 · 실적 · 원가</text>
  <rect x="30" y="112" width="200" height="54" rx="8" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="46" y="134" style="fill:#8fd8ea;font-size:12.5px;font-weight:700">재고</text>
  <text x="46" y="152" style="fill:#c3ccdf;font-size:10px">입출고 · 재고량 · 로트</text>
  <rect x="30" y="176" width="200" height="54" rx="8" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="46" y="198" style="fill:#8fd8ea;font-size:12.5px;font-weight:700">인사</text>
  <text x="46" y="216" style="fill:#c3ccdf;font-size:10px">급여 · 근태 · 인사발령</text>
  <rect x="30" y="240" width="200" height="54" rx="8" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="46" y="262" style="fill:#8fd8ea;font-size:12.5px;font-weight:700">회계</text>
  <text x="46" y="280" style="fill:#c3ccdf;font-size:10px">전표 · 예산 · 결산</text>
  <path d="M230 75 C 290 75, 268 165, 322 165" fill="none" stroke="#58c4dd" stroke-opacity="0.65" stroke-width="1.6" marker-end="url(#erp-ar)"/>
  <path d="M230 139 C 290 139, 268 190, 322 190" fill="none" stroke="#58c4dd" stroke-opacity="0.65" stroke-width="1.6" marker-end="url(#erp-ar)"/>
  <path d="M230 203 C 290 203, 268 212, 322 212" fill="none" stroke="#58c4dd" stroke-opacity="0.65" stroke-width="1.6" marker-end="url(#erp-ar)"/>
  <path d="M230 267 C 290 267, 268 238, 322 238" fill="none" stroke="#58c4dd" stroke-opacity="0.65" stroke-width="1.6" marker-end="url(#erp-ar)"/>
  <rect x="322" y="140" width="180" height="120" rx="14" fill="#f4d03f" fill-opacity="0.11" stroke="#f4d03f" stroke-opacity="0.85" stroke-width="1.6"/>
  <text x="412" y="178" text-anchor="middle" style="fill:#f7e39a;font-size:22px;font-weight:700">ERP</text>
  <text x="412" y="200" text-anchor="middle" style="fill:#f6ead0;font-size:11px">전사적 자원관리</text>
  <text x="412" y="224" text-anchor="middle" style="fill:#9fb0c8;font-size:10px">하나의 데이터베이스</text>
  <text x="412" y="240" text-anchor="middle" style="fill:#9fb0c8;font-size:10px">하나의 기준 · 실시간 통합</text>
  <line x1="502" y1="200" x2="564" y2="200" stroke="#7c8aa8" stroke-width="1.5" marker-end="url(#erp-ar)"/>
  <rect x="570" y="152" width="160" height="96" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="650" y="176" text-anchor="middle" style="fill:#b9dcab;font-size:12.5px;font-weight:700">통합된 관점</text>
  <text x="650" y="198" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px">부서 간 데이터 표준화</text>
  <text x="650" y="216" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px">중복 입력 제거</text>
  <text x="650" y="234" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px">실시간 의사결정</text>
  <text x="30" y="326" style="fill:#8fd8ea;font-size:11px">허브 밖의 친구들 — '무엇을 하나로 묶나'로 구분한다</text>
  <rect x="30" y="338" width="222" height="74" rx="8" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="46" y="360" style="fill:#8fd8ea;font-size:12.5px;font-weight:700">CRM · 고객 관계</text>
  <text x="46" y="380" style="fill:#c3ccdf;font-size:9.5px">영업·마케팅·고객 서비스의</text>
  <text x="46" y="396" style="fill:#c3ccdf;font-size:9.5px">접점 데이터를 한 고객으로 묶는다</text>
  <rect x="269" y="338" width="222" height="74" rx="8" fill="#83c167" fill-opacity="0.07" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="285" y="360" style="fill:#b9dcab;font-size:12.5px;font-weight:700">SCM · 공급망</text>
  <text x="285" y="380" style="fill:#c3ccdf;font-size:9.5px">원자재 → 생산 → 유통 → 고객까지</text>
  <text x="285" y="396" style="fill:#c3ccdf;font-size:9.5px">기업 간 공급망 전체를 최적화</text>
  <rect x="508" y="338" width="222" height="74" rx="8" fill="#c58af9" fill-opacity="0.07" stroke="#c58af9" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="524" y="360" style="fill:#dcc4f7;font-size:12.5px;font-weight:700">KMS · 지식 관리</text>
  <text x="524" y="380" style="fill:#c3ccdf;font-size:9.5px">문서·매뉴얼·노하우를 모아</text>
  <text x="524" y="396" style="fill:#c3ccdf;font-size:9.5px">조직이 공유하는 지식 저장소</text>
  <text x="380" y="444" text-anchor="middle" style="fill:#7c8aa8;font-size:10.5px">문제의 키워드 '생산 · 재고 · 인사 · 회계'는 왼쪽 네 방 — 이들을 묶는 허브가 ERP다</text>
</svg>
<figcaption>그림 1 — ERP는 안쪽 네 방을 하나로 묶고, CRM·SCM·KMS는 각각 고객·공급망·지식을 향한다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>생산·재고·인사·회계</b> 원래 따로 관리되던 기업 내부의 업무 방들.</li>
<li><i style="--c:#f4d03f"></i><b>ERP</b> 이 방들의 데이터를 하나의 데이터베이스로 모으는 허브.</li>
<li><i style="--c:#83c167"></i><b>통합 효과</b> 데이터 표준화, 중복 입력 제거, 실시간 의사결정.</li>
</ul>

그림 1 아래쪽 세 상자가 문제의 오답들이다. 모두 "정보를 하나로 모은다"는 점은 같지만, **모으는 대상**이 내부 자원(ERP)인지, 고객(CRM)인지, 공급망(SCM)인지, 지식(KMS)인지가 다르다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 경영 정보 시스템의 지도

기업이 데이터를 다루는 시스템은 **무엇을 하나로 묶는가**로 이름이 갈린다. ADsP 1과목에서 함께 묶어 외우는 표다.

| 시스템 | 하나로 묶는 대상 | 시선의 범위 | 기억할 한 마디 |
| --- | --- | --- | --- |
| **ERP** (Enterprise Resource Planning) | 인사·재무·생산·재고 등 **경영 자원** | 기업 **내부** | 전사적 통합 |
| **CRM** (Customer Relationship Management) | 고객 관련 내외부 자료, 접점 데이터 | **고객** | 고객 중심 자원 극대화 |
| **SCM** (Supply Chain Management) | 원재료 조달 → 생산 → 유통 → 고객 | **기업 간** 공급망 | 공급망 단계 최적화 |
| **KMS** (Knowledge Management System) | 조직이 가진 지식·문서·노하우 | **조직의 지식** | 지식을 경영의 관점에서 |
| BI (Business Intelligence) | 기업 보유 데이터의 정리·분석 | 의사결정 | 분석해 결정에 쓴다 |
| EAI (Enterprise Application Integration) | 기업 내 애플리케이션 간 연동 | 시스템 연결 | e-비즈니스 기본 인프라 |

문제가 나열한 **생산, 재고, 인사, 회계**는 모두 기업 **안쪽**의 업무고, 표의 첫 줄과 글자 그대로 맞아떨어진다. 그래서 답은 **ERP**다.

## 2단계 — ERP는 '허브'다: 한 건의 주문이 네 방을 한 번에 지나간다

ERP 도입 전에는 부서마다 장부가 따로 있다.

| 부서 | 쓰던 장부 | 같은 재고에 대한 숫자 |
| --- | --- | --- |
| 생산팀 | 작업일보 스프레드시트 | 120개 |
| 재고팀 | 창고 관리 대장 | 118개 |
| 회계팀 | 재무 장부 | 98개 |

ERP는 이 장부들을 **하나의 중앙 데이터베이스**와 모듈(생산관리, 재고관리, 인사관리, 재무회계 등)로 다시 묶는다. 그러면 주문 한 건이 들어올 때 이렇게 흐른다.

```text
주문 접수 → [재고 확인] → 부족하면 [생산 계획] → [출고] → [회계 전표] 자동 생성
               │               │                   │           │
               └───────────────┴───────────────────┴───────────┘
                        모두 같은 데이터베이스를 본다
```

- **데이터 표준화** — 부서마다 다르게 부르던 품목 코드를 하나로 맞춘다.
- **중복 입력 제거** — 창고에서 출고를 적으면 회계 전표가 따라 만들어진다.
- **실시간 통합** — 보고용으로 밤새 엑셀을 맞추지 않아도 된다.

::: formula
$$\text{ERP} \;:\; \text{생산} + \text{재고} + \text{인사} + \text{회계} \;\Longrightarrow\; \text{하나의 데이터베이스}$$
네 방이 하나의 기준을 보게 하는 것 — 이것이 '전사적 통합'이다.
:::

::: note ERP는 소프트웨어만 사는 일이 아니다
ERP 도입은 업무 프로세스를 다시 설계하는 **BPR(Business Process Reengineering)** 과 함께 가는 경영 혁신 작업이다. 데이터 표준화와 프로세스 정리가 없는 채 시스템만 들이면, 기존 엑셀 장부를 비싼 시스템 안에 그대로 옮겨 놓는 꼴이 된다.
:::

## 3단계 — 헷갈리는 경계 세 곳

::: trap ERP와 SCM은 '기업 안'과 '기업 사이'로 가른다
둘 다 생산·재고·물류와 관련되지만 시선의 범위가 다르다. ERP는 **한 기업의 내부** 자원(인사·재무·생산·회계)을 통합한다. SCM은 **공급업체에서 고객까지** 여러 기업을 잇는 공급망 전체(조달·생산·유통)를 최적화한다. 문제에 "공급망", "공급업체", "유통 단계"가 보이면 SCM, "인사·회계·전사적"이 보이면 ERP다.
:::

::: trap CRM은 '고객'이라는 단어가 나올 때만
CRM은 고객과 관련된 내외부 자료를 분석·통합해 **고객 중심 자원을 극대화**하는 시스템이다. 고객 특성에 맞는 마케팅을 계획·지원·평가하고, 신규 고객 획득과 우수 고객 유지에 쓴다. 문제에 "고객 관계", "고객 세분화", "마케팅·영업·고객 서비스"가 있으면 CRM이다.
:::

::: trap KMS는 문서 보관함이 아니라 지식 경영이다
KMS는 조직의 지식(문서·매뉴얼·노하우)을 모아 공유하는 시스템이다. 파일 서버와 다른 점은 **개인의 암묵지를 형식지로 바꿔 조직의 자산으로** 만드는 데 목적이 있다는 것이다. 문제에 "지식", "노하우", "학습"이 보이면 KMS다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 무엇을 묶는가 | 판정 |
| --- | --- | --- |
| ① CRM | 고객 관계 데이터 | **X** — 대상이 고객이다 |
| ② SCM | 공급업체에서 고객까지의 공급망 | **X** — 대상이 기업 간 흐름이다 |
| ③ **ERP** | 생산·재고·인사·회계 등 **경영 자원** | **O** → **정답** |
| ④ KMS | 조직의 지식·문서·노하우 | **X** — 대상이 지식이다 |

네 보기의 설명을 한 줄씩 바꿔 적어 보면 ③만 "기업 내부의 경영 자원"을 가리킨다. 네 글자의 약어보다 **뒤에 붙은 "무엇을 묶는가"** 를 기억하면 보기 순서가 바뀌어도 흔들리지 않는다.

::: note 한 줄 판별
**"생산·재고·인사·회계 → ERP / 고객 → CRM / 공급망 → SCM / 지식 → KMS."**
:::
:::

::: practice 같은 함정, 다른 옷
고객과 관련된 내외부 자료를 분석·통합해 고객 특성에 맞는 마케팅 활동을 계획·지원·평가하고, 신규 고객 획득과 우수 고객 유지를 돕는 정보 시스템은?

::: choices
ERP — 생산·재고·인사·회계를 하나로 통합한다
CRM — 고객 관계 데이터를 통합하고 분석한다
SCM — 공급업체에서 고객까지의 공급망을 최적화한다
KMS — 조직의 문서와 노하우를 모아 공유한다
:::

::: answer 정답 2번 · 풀이
**CRM(Customer Relationship Management)**

문제의 문장은 **고객과 관련된 자료의 분석·통합**, **고객 특성에 맞는 마케팅**, **신규 고객 획득·우수 고객 유지**를 말한다. 모두 고객을 중심에 둔 CRM의 정의다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① ERP | X | 고객이 아니라 기업 **내부** 자원(생산·재고·인사·회계)을 묶는다 |
| ② **CRM** | **O** | 고객 데이터를 통합·분석해 마케팅과 고객 관계에 쓴다 |
| ③ SCM | X | **기업 간** 공급망(조달·생산·유통)을 최적화한다 |
| ④ KMS | X | 대상이 지식(문서·노하우)이다 |

"영업·마케팅"이라는 단어가 ERP에도 있는 판매 모듈을 떠올리게 할 수 있지만, ERP의 판매 모듈은 주문·출고·청구 같은 내부 거래 처리를 다룬다. **고객 자료를 분석해 고객 관계를 키우는 것**이 목적이면 CRM이다.

| 약어 | 한글 | 한 줄 정체 |
| --- | --- | --- |
| ERP | 전사적 자원관리 | 기업 내부 자원의 통합 |
| CRM | 고객 관계 관리 | 고객 중심 데이터 통합·분석 |
| SCM | 공급망 관리 | 기업 간 공급망 최적화 |
| KMS | 지식 관리 시스템 | 조직 지식의 공유·자산화 |
:::

::: note 출처
51회 ADsP 복원 기출에서 다룬 경영 정보 시스템(ERP) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표는 새로 만들었습니다. 시스템 정의는 ADsP 1과목 '데이터베이스 활용 — 경영 정보 시스템' 정리를 따랐습니다.
:::
:::
