---
title: "정규화를 되돌려 조회를 빠르게 — 반정규화와 그 대가"
date: 2026-12-24
category: sqld
tags: [반정규화, 정규화, 중복 컬럼, 파생 컬럼, 테이블 병합, 데이터 모델링]
summary: "반정규화는 정규화를 한 단계 더 진행하는 것이 아니라, 조회 성능과 개발 편의를 위해 정규화된 모델에 중복을 의도적으로 허용하는 반대 방향의 기법이다. 테이블 병합·분할·추가, 중복·파생 컬럼 추가, 중복 관계 추가라는 세 갈래를 한 장의 도해로 놓고, '정규화를 더 진행한다'는 설명이 왜 틀렸는지와 그 대가(정합성·관리 비용)를 함께 검산한다."
difficulty: 중
answer: 3
practice_answer: 2
---

::: problem 기출 변형 · 1과목 데이터 모델링의 이해
반정규화(Denormalization)에 대한 설명으로 옳지 않은 것은?

::: choices
조회 성능을 높이기 위해 정규화된 모델에 의도적으로 중복을 허용한다.
테이블 병합·분할, 중복 컬럼 추가, 중복 관계 추가 같은 기법을 쓴다.
정규화를 한 단계 더 진행해 조회 성능을 끌어올리는 기법이다.
데이터 중복으로 입력·수정 이상이 생길 수 있어 관리 비용이 늘어난다.
:::
:::

::: diagram 정규화된 두 상자, 그리고 하나로 합친 상자
정규화는 **같은 사실을 한 곳에만 두는 일**이다. 그림 1 왼쪽처럼 `고객` 과 `주문` 을 서로 다른 테이블로 나눠 두면 고객의 이름·등급은 `고객` 테이블에만 존재한다. 값을 바꿀 때 한 곳만 고치면 되고, 조회할 때는 두 테이블을 `고객ID` 로 이어 붙인다.

오른쪽처럼 `주문` 테이블에 고객명·등급 컬럼을 **복제해 넣으면** 조인이 사라져 조회는 빨라진다. 대신 같은 고객 `C01` 의 등급이 주문 행마다 따라붙는다. 한 행만 고치면 표가 서로 다른 사실을 말하게 되고(붉은 행 `O-4`), 그 불일치가 **입력·수정 이상**과 관리 비용으로 돌아온다. 이렇게 정규화를 되돌려 중복을 두는 것이 **반정규화**다. 정규화를 더 진행하는 것이 아니므로 보기 ③이 틀렸다. 정답은 ③.

<figure class="fig">
<svg viewBox="0 0 760 500" role="img" aria-labelledby="dn-t">
  <title id="dn-t">반정규화 도해. 왼쪽은 고객 테이블과 주문 테이블이 고객ID로 나뉜 정규화 상태이고, 오른쪽은 주문 테이블에 고객명과 등급 컬럼을 복제해 합친 반정규화 상태다. 같은 고객 C01의 등급이 A, A, B로 어긋난 O-4 행이 빨간색으로 표시된다. 아래 네 카드에서 보기 3번이 '정규화를 한 단계 더 진행해 조회 성능을 끌어올리는 기법이다'라는 틀린 설명으로 정답이다.</title>
  <defs>
    <marker id="dn-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <radialGradient id="dn-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="500" fill="url(#dn-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">정규화 = 사실을 한 곳에 · 반정규화 = 조인을 줄이려고 같은 값을 복제</text>

  <rect x="20" y="44" width="340" height="276" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="36" y="68" style="fill:#8fd8ea;font-size:13px;font-weight:700">정규화된 상태</text>
  <text x="36" y="86" style="fill:#9fb0c8;font-size:9.5px">고객의 이름·등급은 고객 테이블에만 있다</text>

  <rect x="44" y="96" width="230" height="88" rx="7" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="56" y="114" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">고객</text>
  <line x1="52" y1="122" x2="266" y2="122" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1"/>
  <text x="56" y="138" style="fill:#7c8aa8;font-size:8.5px">고객ID</text>
  <text x="140" y="138" style="fill:#7c8aa8;font-size:8.5px">이름</text>
  <text x="210" y="138" style="fill:#7c8aa8;font-size:8.5px">등급</text>
  <text x="56" y="156" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">C01</text>
  <text x="140" y="156" style="fill:#d3e9f2;font-size:9.5px">김</text>
  <text x="210" y="156" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">A</text>
  <text x="56" y="174" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">C02</text>
  <text x="140" y="174" style="fill:#d3e9f2;font-size:9.5px">이</text>
  <text x="210" y="174" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">B</text>

  <line x1="159" y1="184" x2="159" y2="204" stroke="#7c8aa8" stroke-width="1.6" marker-end="url(#dn-ar)"/>
  <text x="170" y="199" style="fill:#9fb0c8;font-size:8.5px">고객ID로 조인</text>

  <rect x="44" y="206" width="230" height="88" rx="7" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="56" y="224" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">주문</text>
  <line x1="52" y1="232" x2="266" y2="232" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1"/>
  <text x="56" y="248" style="fill:#7c8aa8;font-size:8.5px">주문ID</text>
  <text x="120" y="248" style="fill:#7c8aa8;font-size:8.5px">고객ID</text>
  <text x="196" y="248" style="fill:#7c8aa8;font-size:8.5px">금액</text>
  <text x="56" y="266" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">O-1</text>
  <text x="120" y="266" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">C01</text>
  <text x="196" y="266" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">12000</text>
  <text x="56" y="284" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">O-2</text>
  <text x="120" y="284" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">C02</text>
  <text x="196" y="284" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">8000</text>
  <text x="56" y="310" style="fill:#7c8aa8;font-size:8.5px">같은 값은 한 곳 · 조인으로 이어 붙인다</text>

  <rect x="400" y="44" width="340" height="276" rx="12" fill="#f4d03f" fill-opacity="0.04" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.4"/>
  <text x="416" y="68" style="fill:#f7e39a;font-size:13px;font-weight:700">반정규화된 상태</text>
  <rect x="622" y="52" width="104" height="22" rx="6" fill="#83c167" fill-opacity="0.12" stroke="#83c167" stroke-opacity="0.5" stroke-width="1"/>
  <text x="674" y="67" text-anchor="middle" style="fill:#b9dcab;font-size:9.5px;font-weight:700">조인 ↓ · 조회 ↑</text>
  <text x="416" y="86" style="fill:#9fb0c8;font-size:9.5px">고객명·등급을 주문 행마다 복제 — 조인 없이 조회</text>

  <rect x="416" y="98" width="308" height="160" rx="7" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="426" y="116" style="fill:#f7e39a;font-size:10.5px;font-weight:700">주문 (+ 고객 컬럼)</text>
  <line x1="424" y1="124" x2="716" y2="124" stroke="#f4d03f" stroke-opacity="0.35" stroke-width="1"/>
  <text x="426" y="140" style="fill:#7c8aa8;font-size:8.5px">주문ID</text>
  <text x="478" y="140" style="fill:#7c8aa8;font-size:8.5px">고객ID</text>
  <text x="528" y="140" style="fill:#7c8aa8;font-size:8.5px">고객명</text>
  <text x="586" y="140" style="fill:#7c8aa8;font-size:8.5px">등급</text>
  <text x="644" y="140" style="fill:#7c8aa8;font-size:8.5px">금액</text>

  <rect x="520" y="144" width="112" height="90" rx="6" fill="#f4d03f" fill-opacity="0.07" stroke="#f4d03f" stroke-opacity="0.4" stroke-width="1" stroke-dasharray="4 4"/>
  <rect x="420" y="214" width="300" height="22" rx="4" fill="#fc6255" fill-opacity="0.09" stroke="#fc6255" stroke-opacity="0.45" stroke-width="1"/>

  <text x="426" y="160" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">O-1</text>
  <text x="478" y="160" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">C01</text>
  <text x="528" y="160" style="fill:#d3e9f2;font-size:9.5px">김</text>
  <text x="586" y="160" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">A</text>
  <text x="644" y="160" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">12000</text>

  <text x="426" y="182" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">O-2</text>
  <text x="478" y="182" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">C02</text>
  <text x="528" y="182" style="fill:#d3e9f2;font-size:9.5px">이</text>
  <text x="586" y="182" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">B</text>
  <text x="644" y="182" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">8000</text>

  <text x="426" y="204" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">O-3</text>
  <text x="478" y="204" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">C01</text>
  <text x="528" y="204" style="fill:#d3e9f2;font-size:9.5px">김</text>
  <text x="586" y="204" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">A</text>
  <text x="644" y="204" style="fill:#d3e9f2;font-size:9.5px;font-family:ui-monospace,monospace">5000</text>

  <text x="426" y="230" style="fill:#ff9b91;font-size:9.5px;font-family:ui-monospace,monospace">O-4</text>
  <text x="478" y="230" style="fill:#ff9b91;font-size:9.5px;font-family:ui-monospace,monospace">C01</text>
  <text x="528" y="230" style="fill:#ff9b91;font-size:9.5px">김</text>
  <text x="586" y="230" style="fill:#ff9b91;font-size:9.5px;font-family:ui-monospace,monospace">B</text>
  <text x="644" y="230" style="fill:#ff9b91;font-size:9.5px;font-family:ui-monospace,monospace">7000</text>

  <text x="426" y="280" style="fill:#ff9b91;font-size:9px">⚠ C01의 등급이 A · A · B — 한 행만 고치면 값이 어긋난다</text>
  <text x="426" y="298" style="fill:#9fb0c8;font-size:8.5px">중복으로 입력·수정 이상 위험 ↑ · 저장 공간·관리 비용 ↑</text>

  <rect x="20" y="336" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="358" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">① 중복을 의도적으로 허용</text>
  <text x="34" y="378" style="fill:#c3ccdf;font-size:9px">조회 성능을 위해 정규화 모델에</text>
  <text x="34" y="394" style="fill:#c3ccdf;font-size:9px">중복 허용 — 맞는 설명</text>

  <rect x="203" y="336" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="217" y="358" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">② 병합·분할·중복 추가</text>
  <text x="217" y="378" style="fill:#c3ccdf;font-size:9px">테이블 병합·분할, 중복 컬럼,</text>
  <text x="217" y="394" style="fill:#c3ccdf;font-size:9px">중복 관계 추가 — 맞는 설명</text>

  <rect x="386" y="336" width="171" height="76" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="400" y="358" style="fill:#b9dcab;font-size:10.5px;font-weight:700">③ 정규화를 더 진행</text>
  <text x="543" y="358" text-anchor="end" style="fill:#b9dcab;font-size:9px;font-weight:700">정답</text>
  <text x="400" y="378" style="fill:#c3ccdf;font-size:9px">반정규화의 반대 방향을</text>
  <text x="400" y="394" style="fill:#c3ccdf;font-size:9px">정방향으로 쓴 설명 — 틀림</text>

  <rect x="569" y="336" width="171" height="76" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="358" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">④ 이상 현상·비용 증가</text>
  <text x="583" y="378" style="fill:#c3ccdf;font-size:9px">중복으로 입력·수정 이상,</text>
  <text x="583" y="394" style="fill:#c3ccdf;font-size:9px">관리 비용 증가 — 맞는 설명</text>

  <rect x="20" y="422" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="449" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ③ — 반정규화는 정규화를 되돌려 중복을 허용하는 기법이다 (더 진행하는 것이 아니다)</text>
  <text x="380" y="484" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① 설명 O · ② 설명 O · ③ 옳지 않은 설명 = 정답 · ④ 설명 O</text>
</svg>
<figcaption>그림 1 — 왼쪽 정규화는 <code>고객</code> 과 <code>주문</code> 을 <code>고객ID</code> 로 이어 붙인다. 오른쪽 반정규화는 고객명·등급 컬럼을 <code>주문</code> 에 복제해 조인을 없애는 대신, <b>같은 고객의 등급이 행마다 어긋날 위험</b>을 만든다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>정규화된 상태</b> 고객의 사실은 <code>고객</code> 테이블 한 곳에만 — 조인으로 이어 붙인다.</li>
<li><i style="--c:#f4d03f"></i><b>복제된 컬럼</b> 고객명·등급을 주문 행마다 복사 — 조인을 줄이려는 의도다.</li>
<li><i style="--c:#fc6255"></i><b>어긋난 행</b> 한 행만 고치면 같은 고객이 두 등급으로 남는다 — 입력·수정 이상.</li>
</ul>
:::

::: explain 네 단계로 따라가기
## 1단계 — 정규화와 반정규화는 같은 축의 반대쪽

정규화는 **중복을 제거해 이상 현상을 막는** 과정이고, 반정규화는 **성능과 개발 편의를 위해 중복을 다시 들여오는** 과정이다. 같은 축의 반대 방향이므로 "정규화를 한 단계 더 진행하는 것"(보기 ③)은 정의부터 어긋난다.

| 구분 | 정규화 | 반정규화 |
| --- | --- | --- |
| 목적 | 이상 현상 제거, 데이터 정합성 | 조회 성능·개발 편의 |
| 중복 | 없앤다 | 의도적으로 허용한다 |
| 조인 | 많아진다 | 줄어든다 |
| 대가 | 조회 시 조인·집계 비용 | 저장 공간 ↑, 정합성 관리 비용 ↑ |

::: formula
$$\text{반정규화의 손익} \;=\; \underbrace{\text{조인·집계 비용 감소}}_{\text{얻는 것}} \;-\; \Bigl(\underbrace{\text{저장 공간 증가} + \text{정합성 관리 비용}}_{\text{치르는 것}}\Bigr)$$
:::

## 2단계 — 반정규화 기법은 세 갈래다

| 갈래 | 기법 | 예 |
| --- | --- | --- |
| 테이블 반정규화 | 테이블 병합 | 1:1, 1:M 관계, 슈퍼/서브타입을 한 테이블로 합침 |
|  | 테이블 분할 | 수평 분할(행 기준) · 수직 분할(열 기준) |
|  | 테이블 추가 | 집계·진행·부분 테이블 같은 중복 테이블 추가 |
| 컬럼 반정규화 | 중복 컬럼 추가 | 조인 대상 컬럼을 한 번 더 둠 |
|  | 파생 컬럼 추가 | 합계·평균처럼 계산해 나오는 값을 미리 저장 |
| 관계 반정규화 | 중복 관계 추가 | 조인 경로를 줄이려 관계를 하나 더 둠 |

보기 ②의 "테이블 병합·분할, 중복 컬럼 추가, 중복 관계 추가"는 이 표의 세 갈래를 그대로 가리킨다 — 맞는 설명이다.

## 3단계 — 언제, 무엇을 근거로 하는가

반정규화는 "느리면 일단 중복"이 아니다. 적용 전에 근거를 따진다.

- **조인 수**: 한 조회에 몇 개 테이블을 이어 붙이는가 (조인이 많을수록 검토 대상)
- **조회 빈도와 범위**: 자주, 넓게 읽히는 경로인가 (읽기가 드물면 손해가 더 크다)
- **데이터 양과 트랜잭션 양**: 행이 많고 쓰기보다 읽기가 압도적인가
- **응답 시간**: 목표 시간을 조인만으로 맞출 수 없는가

반대로 쓰기(입력·수정·삭제)가 잦은 테이블에 반정규화를 하면, 같은 값을 여러 행에서 함께 고쳐야 하므로 **변경 비용과 불일치 위험**이 커진다. 그림 1 오른쪽의 붉은 행 `O-4` 가 그 모습이다.

::: trap "반정규화하면 성능이 항상 좋아진다"
조회는 빨라질 수 있지만 **입력·수정·삭제**는 느려지고, 저장 공간이 늘고, 중복 값이 어긋날 위험이 생긴다. 읽기와 쓰기의 비율, 조인 비용, 변경 빈도를 근거로 판단해야 한다. 보기 ①의 "의도적으로" 중복을 허용한다는 표현은 성능을 위한 **선택**이라는 점을 담고 있다.
:::

::: trap 테이블 분할은 반정규화가 아니라고 생각한다
수평 분할(행을 나눔)과 수직 분할(열을 나눔)도 반정규화 기법 분류에 들어간다. 나눈 결과가 중복 제거를 향하는 것이 아니라 **조회·관리 편의**를 향하기 때문이다. 기법 목록을 세 갈래로 외워 두면 이 함정에 빠지지 않는다.
:::

::: note 파생 컬럼도 반정규화다
단가와 수량을 곱한 `주문금액`, 주문상세의 `합계` 처럼 다른 값에서 계산해 나오는 파생 컬럼을 테이블에 미리 저장하는 것도 컬럼 반정규화다. 계산을 없애 조회를 빠르게 하지만, 원본 값이 바뀌면 파생 값도 함께 고쳐야 한다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 조회 성능을 높이기 위해 정규화된 모델에 의도적으로 중복을 허용한다 | **O** | 반정규화의 정의 그대로 |
| ② 테이블 병합·분할, 중복 컬럼 추가, 중복 관계 추가 같은 기법을 쓴다 | **O** | 테이블·컬럼·관계 세 갈래의 대표 기법 |
| ③ 정규화를 한 단계 더 진행해 조회 성능을 끌어올리는 기법이다 | **X → 정답** | 정규화의 **반대 방향**이다 |
| ④ 데이터 중복으로 입력·수정 이상이 생길 수 있어 관리 비용이 늘어난다 | **O** | 반정규화가 치르는 대가 |

"옳지 않은 것"을 고르는 문제다. ③만 방향이 반대이므로 정답은 ③이다.

::: note 한 줄 판별
**"반정규화 = 조회 성능을 위해 중복을 다시 허용 — 정규화의 반대 방향, 대가는 정합성."**
:::
:::

::: practice 같은 함정, 다른 옷
`주문` 테이블과 `주문상세` 테이블이 1:M으로 정규화되어 있다. 주문 목록 화면을 열 때마다 `주문상세` 의 금액 합계를 조인·집계하느라 응답이 느리다. 가장 전형적인 반정규화 기법은?

::: choices
`주문` 테이블을 수직 분할해 컬럼을 둘로 나눈다
`주문` 테이블에 주문금액 합계를 파생 컬럼으로 추가한다
`주문상세` 테이블을 없애고 `주문` 에만 남긴다
`주문` 과 `주문상세` 를 M:N 관계로 바꾼다
:::

::: answer 정답 2번 · 풀이
**`주문` 테이블에 주문금액 합계를 파생 컬럼으로 추가한다.**

주문 목록 한 줄에 필요한 값(주문금액 합계)은 다른 테이블(`주문상세`)의 여러 행을 집계해야만 나온다. 이 집계 결과를 `주문` 테이블에 **파생 컬럼**으로 미리 저장하면 목록 조회에서 조인과 `SUM` 이 사라진다. 컬럼 반정규화(파생 컬럼 추가)의 교과서적인 예시다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 수직 분할 | X | 테이블 분할도 반정규화 기법의 하나지만, 목록 조회에 필요한 **합계**를 없애 주지 못한다 |
| ② **파생 컬럼 추가** | **O** | 집계 값을 `주문` 에 미리 저장해 조인·집계를 없앤다 |
| ③ `주문상세` 삭제 | X | 주문의 여러 상품 행을 담을 곳이 사라진다 — 정규화된 사실 자체를 없애면 안 된다 |
| ④ M:N 관계 | X | 관계 차수를 바꾸는 것은 반정규화 기법 목록에 없고, 원래의 1:M 사실을 왜곡한다 |

::: note 무엇을 치르나
합계 컬럼은 `주문상세` 가 추가·수정·삭제될 때마다 함께 갱신해야 한다. 갱신을 빠뜨리면 화면의 합계와 상세의 합이 어긋난다. 그래서 반정규화를 한다면 **갱신 규칙(트리거·애플리케이션 로직)** 을 함께 정하는 것이 세트다.
:::

::: note 출처
63회 SQLD 복원 기출에서 다룬 반정규화 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
