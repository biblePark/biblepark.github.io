---
title: "여섯 단계의 바퀴 위에서 — CRISP-DM과 '데이터 준비' 단계의 태스크"
date: 2026-12-30
category: adsp
tags: [CRISP-DM, 데이터 준비, Data Preparation, 데이터 정제, 데이터 통합, 데이터 이해, 데이터 포맷팅, 분석 방법론, 데이터 분석 기획]
summary: "CRISP-DM은 업무 이해 → 데이터 이해 → 데이터 준비 → 모델링 → 평가 → 전개 여섯 단계를 오가는 반복적 프로세스 모델이다. 그중 데이터 준비(Data Preparation) 단계는 분석용 데이터셋 선택·정제·생성·통합·포맷팅처럼 모델에 넣기 전 데이터를 가공하는 일을 한다. 여섯 단계 바퀴를 돌려가며 어느 작업이 데이터 준비 밖(평가)에 있는지 가려낸다."
difficulty: 중
answer: 3
practice_answer: 1
---

::: problem 기출 변형 · 2과목 데이터 분석 기획
한 유통 기업이 고객 이탈 예측 프로젝트를 진행하면서 다음과 같은 작업을 했다. 다음 중 CRISP-DM의 **데이터 준비(Data Preparation)** 단계에 해당하지 **않는** 것은?

::: choices
세 시스템에 흩어진 고객 테이블을 고객 번호 기준으로 하나로 합쳤다.
결측치와 중복 행을 정리하고 이상치를 제거했다.
완성된 모델을 테스트 데이터로 검증하고 결과를 경영진에 보고했다.
분석 도구가 읽도록 날짜 형식을 바꾸고 변수를 축소·변환했다.
:::
:::

::: diagram 여섯 단계의 바퀴를 돌려 '데이터 준비'만 펼쳐 본다
CRISP-DM은 그림 1 맨 위처럼 **업무 이해 → 데이터 이해 → 데이터 준비 → 모델링 → 평가 → 전개** 여섯 단계를 돈다. 그중 ③ **데이터 준비**는 모델에 넣을 최종 데이터셋을 만들기 전에 데이터를 **고치고 만드는** 단계다 — 선택·정제·생성·통합·포맷팅 다섯 태스크가 안쪽에 들어 있다. 반면 ⑤ **평가**는 완성된 모델을 검증하고 결과를 보고하는 별도의 단계다. 네 보기 가운데 "모델을 테스트 데이터로 검증하고 결과를 보고했다"(③)만 데이터 준비 바깥의 일이므로 정답은 ③이다.

<figure class="fig">
<svg viewBox="0 0 760 590" role="img" aria-labelledby="cd-t">
  <title id="cd-t">CRISP-DM 도해. 맨 위에 업무 이해, 데이터 이해, 데이터 준비, 모델링, 평가, 전개 여섯 단계 카드가 화살표로 이어져 있고 단계 간 피드백 안내가 있다. 왼쪽 아래에는 초록색으로 강조한 데이터 준비 단계의 다섯 태스크(선택·정제·생성·통합·포맷팅)가 있고, 오른쪽에는 데이터 준비 밖의 작업으로 보기 3번 평가 단계의 모델 평가와 결과 보고가 초록색 정답으로 놓여 있다. 맨 아래 초록색 막대에 정답 3번이 적혀 있다.</title>
  <defs>
    <marker id="cd-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#f7e39a"/>
    </marker>
    <radialGradient id="cd-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#f4d03f" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#f4d03f" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="590" fill="url(#cd-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#f7e39a;font-size:11px">CRISP-DM — 여섯 단계의 바퀴 위에서 '데이터 준비'를 펼쳐 본다</text>

  <rect x="15" y="40" width="110" height="56" rx="9" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="70" y="64" text-anchor="middle" style="fill:#f7e39a;font-size:9.5px;font-weight:700">① 업무 이해</text>
  <text x="70" y="82" text-anchor="middle" style="fill:#9fb0c8;font-size:6.8px">Business Understanding</text>

  <line x1="126" y1="68" x2="137" y2="68" stroke="#f7e39a" stroke-width="1.2" marker-end="url(#cd-ar)"/>

  <rect x="139" y="40" width="110" height="56" rx="9" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="194" y="64" text-anchor="middle" style="fill:#f7e39a;font-size:9.5px;font-weight:700">② 데이터 이해</text>
  <text x="194" y="82" text-anchor="middle" style="fill:#9fb0c8;font-size:6.8px">Data Understanding</text>

  <line x1="250" y1="68" x2="261" y2="68" stroke="#f7e39a" stroke-width="1.2" marker-end="url(#cd-ar)"/>

  <rect x="263" y="40" width="110" height="56" rx="9" fill="#83c167" fill-opacity="0.12" stroke="#83c167" stroke-opacity="0.9" stroke-width="1.8"/>
  <text x="318" y="64" text-anchor="middle" style="fill:#b9dcab;font-size:9.5px;font-weight:700">③ 데이터 준비</text>
  <text x="318" y="82" text-anchor="middle" style="fill:#b9dcab;font-size:6.8px">Data Preparation</text>

  <line x1="374" y1="68" x2="385" y2="68" stroke="#f7e39a" stroke-width="1.2" marker-end="url(#cd-ar)"/>

  <rect x="387" y="40" width="110" height="56" rx="9" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="442" y="64" text-anchor="middle" style="fill:#f7e39a;font-size:9.5px;font-weight:700">④ 모델링</text>
  <text x="442" y="82" text-anchor="middle" style="fill:#9fb0c8;font-size:6.8px">Modeling</text>

  <line x1="498" y1="68" x2="509" y2="68" stroke="#f7e39a" stroke-width="1.2" marker-end="url(#cd-ar)"/>

  <rect x="511" y="40" width="110" height="56" rx="9" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="566" y="64" text-anchor="middle" style="fill:#f7e39a;font-size:9.5px;font-weight:700">⑤ 평가</text>
  <text x="566" y="82" text-anchor="middle" style="fill:#9fb0c8;font-size:6.8px">Evaluation</text>

  <line x1="622" y1="68" x2="633" y2="68" stroke="#f7e39a" stroke-width="1.2" marker-end="url(#cd-ar)"/>

  <rect x="635" y="40" width="110" height="56" rx="9" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="690" y="64" text-anchor="middle" style="fill:#f7e39a;font-size:9.5px;font-weight:700">⑥ 전개</text>
  <text x="690" y="82" text-anchor="middle" style="fill:#9fb0c8;font-size:6.8px">Deployment</text>

  <text x="380" y="116" text-anchor="middle" style="fill:#9fb0c8;font-size:8.5px">단계 간 피드백 — 다음 단계를 하다가 앞 단계로 되돌아가 다시 수행한다 (평가 → 업무 이해, 모델링 → 데이터 준비 등)</text>

  <rect x="20" y="132" width="430" height="372" rx="10" fill="#83c167" fill-opacity="0.04" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="36" y="154" style="fill:#b9dcab;font-size:10.5px;font-weight:700">③ 데이터 준비(Data Preparation) — 펼치면 다섯 태스크</text>
  <text x="438" y="154" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">보기 ①·②·④</text>
  <text x="36" y="170" style="fill:#9fb0c8;font-size:8.5px">모델링에 넣을 '최종 데이터셋'을 만들기 전에 데이터를 고치고 만드는 단계</text>

  <rect x="36" y="182" width="398" height="40" rx="7" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.4" stroke-width="1"/>
  <text x="48" y="199" style="fill:#f7e39a;font-size:9.5px;font-weight:700">1 · 데이터 선택 (Select Data)</text>
  <text x="48" y="215" style="fill:#c3ccdf;font-size:8.3px">분석에 쓸 데이터셋·속성·레코드를 고른다</text>

  <rect x="36" y="228" width="398" height="40" rx="7" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.4" stroke-width="1"/>
  <text x="48" y="245" style="fill:#f7e39a;font-size:9.5px;font-weight:700">2 · 데이터 정제 (Clean Data)</text>
  <text x="48" y="261" style="fill:#c3ccdf;font-size:8.3px">결측치·이상치·잡음·중복을 처리한다</text>

  <rect x="36" y="274" width="398" height="40" rx="7" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.4" stroke-width="1"/>
  <text x="48" y="291" style="fill:#f7e39a;font-size:9.5px;font-weight:700">3 · 데이터 생성 (Construct Data)</text>
  <text x="48" y="307" style="fill:#c3ccdf;font-size:8.3px">파생 변수를 만들고 분석용 데이터셋을 편성한다</text>

  <rect x="36" y="320" width="398" height="40" rx="7" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.4" stroke-width="1"/>
  <text x="48" y="337" style="fill:#f7e39a;font-size:9.5px;font-weight:700">4 · 데이터 통합 (Integrate Data)</text>
  <text x="48" y="353" style="fill:#c3ccdf;font-size:8.3px">여러 원천의 테이블을 키로 하나로 합친다</text>

  <rect x="36" y="366" width="398" height="40" rx="7" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.4" stroke-width="1"/>
  <text x="48" y="383" style="fill:#f7e39a;font-size:9.5px;font-weight:700">5 · 데이터 포맷팅 (Format Data)</text>
  <text x="48" y="399" style="fill:#c3ccdf;font-size:8.3px">분석 도구가 읽을 형식·단위로 바꾼다</text>

  <text x="36" y="429" style="fill:#d3e9f2;font-size:8.4px">교재에 따라 '데이터 축소(Reduction)·변환(Transformation)'을 함께 적기도 한다 — 보기 ④</text>
  <text x="36" y="447" style="fill:#9fb0c8;font-size:8.2px">선택·정제·생성·통합·포맷팅 — 다섯 모두 '모델링 전에 데이터를 가공하는' 일이다</text>
  <text x="36" y="465" style="fill:#9fb0c8;font-size:8.2px">→ 데이터 준비는 프로젝트에서 가장 많은 시간과 노력이 드는 단계로 꼽힌다</text>

  <rect x="462" y="132" width="278" height="372" rx="10" fill="#f4d03f" fill-opacity="0.03" stroke="#f4d03f" stroke-opacity="0.4" stroke-width="1.2"/>
  <text x="478" y="154" style="fill:#f7e39a;font-size:10.5px;font-weight:700">데이터 준비 '밖'의 작업</text>

  <rect x="478" y="166" width="246" height="124" rx="9" fill="#83c167" fill-opacity="0.12" stroke="#83c167" stroke-opacity="0.85" stroke-width="1.5"/>
  <text x="714" y="185" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">보기 ③ · 정답</text>
  <text x="490" y="207" style="fill:#b9dcab;font-size:11px;font-weight:700">⑤ 평가 (Evaluation)</text>
  <text x="490" y="227" style="fill:#d3e9f2;font-size:8.3px">완성된 모델을 테스트 데이터로 검증하고</text>
  <text x="490" y="243" style="fill:#d3e9f2;font-size:8.3px">결과를 경영진에 보고한다</text>
  <text x="490" y="267" style="fill:#b9dcab;font-size:8.3px">→ 모델 평가·결과 보고는 평가 단계의 일</text>
  <text x="490" y="282" style="fill:#b9dcab;font-size:8.3px">   데이터 준비 단계가 아니다</text>

  <rect x="478" y="300" width="246" height="108" rx="9" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.4" stroke-width="1"/>
  <text x="490" y="318" style="fill:#f7e39a;font-size:8.5px;font-weight:700">보기 ①·②·④ — 데이터 준비 안</text>
  <text x="490" y="338" style="fill:#c3ccdf;font-size:8.2px">① 통합 — 흩어진 고객 테이블을 하나로</text>
  <text x="490" y="354" style="fill:#c3ccdf;font-size:8.2px">② 정제 — 결측치·중복·이상치 정리</text>
  <text x="490" y="370" style="fill:#c3ccdf;font-size:8.2px">④ 축소·변환·포맷팅 — 날짜 형식, 변수 변환</text>
  <text x="490" y="392" style="fill:#9fb0c8;font-size:8.2px">→ 모두 모델링 전 데이터 가공, 데이터 준비 안</text>

  <text x="478" y="432" style="fill:#9fb0c8;font-size:8.3px">헷갈리면: 파악은 이해, 가공은 준비,</text>
  <text x="478" y="448" style="fill:#9fb0c8;font-size:8.3px">검증·보고는 평가, 적용은 전개</text>
  <text x="478" y="474" style="fill:#7c8aa8;font-size:7.8px">Cross Industry Standard Process for Data Mining</text>

  <rect x="20" y="514" width="720" height="42" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="540" style="fill:#b9dcab;font-size:10.3px;font-weight:700">정답 ③ — '모델 평가와 결과 보고'는 데이터 준비가 아니라 평가(Evaluation) 단계에서 한다</text>

  <text x="380" y="574" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">업무 이해 → 데이터 이해 → 데이터 준비 → 모델링 → 평가 → 전개 · 단계 사이를 오가는 피드백이 있다</text>
</svg>
<figcaption>그림 1 — 맨 위 여섯 카드가 CRISP-DM의 바퀴다. ③ <b>데이터 준비</b>를 펼치면 다섯 태스크가 나오고, 보기 ③의 <b>모델 평가·결과 보고</b>는 ⑤ 평가 단계의 일이다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#f4d03f"></i><b>데이터 준비 안 — 보기 ①·②·④</b> 데이터 통합(①), 데이터 정제(②), 축소·변환·포맷팅(④)은 모두 모델링 전에 데이터를 가공하는 일.</li>
<li><i style="--c:#83c167"></i><b>데이터 준비 밖 — 보기 ③ (정답)</b> 완성된 모델을 검증하고 결과를 보고하는 것은 ⑤ 평가(Evaluation) 단계.</li>
</ul>
:::

::: explain 파악은 이해, 가공은 준비, 검증은 평가
## 1단계 — CRISP-DM은 여섯 단계를 도는 바퀴다

CRISP-DM(Cross Industry Standard Process for Data Mining)은 데이터 마이닝 프로젝트를 위한 업계 표준 방법론이다. 단계를 한 방향으로만 지나가지 않고 **단계 간 피드백**으로 앞 단계로 돌아가 다시 수행한다.

| 순서 | 단계 | 그 단계가 하는 일 |
| --- | --- | --- |
| ① | **업무 이해** (Business Understanding) | 업무 목적·상황 파악, 데이터 마이닝 목표 설정, 프로젝트 계획 수립 |
| ② | **데이터 이해** (Data Understanding) | 초기 데이터 수집, 데이터 기술 분석, 데이터 탐색, 데이터 품질 확인 |
| ③ | **데이터 준비** (Data Preparation) | 분석용 데이터셋 선택 · 정제 · 생성(편성) · 통합 · 포맷팅 |
| ④ | **모델링** (Modeling) | 모델링 기법 선택, 테스트 계획 설계, 모델 작성, 모델 평가(과적합 확인) |
| ⑤ | **평가** (Evaluation) | 모델이 업무 목적에 부합하는지 평가, 다음 단계(전개) 진행 여부 결정 |
| ⑥ | **전개** (Deployment) | 전개·모니터링·유지보수 계획, 최종 보고서, 프로젝트 리뷰 |

::: formula
$$\text{업무 이해} \to \text{데이터 이해} \to \text{데이터 준비} \to \text{모델링} \to \text{평가} \to \text{전개} \quad (\text{단계 간 피드백으로 반복})$$
:::

## 2단계 — '데이터 준비'를 펼치면 다섯 태스크다

데이터 준비 단계는 **모델링에 넣을 최종 데이터셋**을 만들기 전에 데이터를 고치고 만드는 단계다. 그림 1 왼쪽 아래처럼 다섯 태스크로 이루어진다.

| 태스크 | 하는 일 | 이 문제의 보기 |
| --- | --- | --- |
| **데이터 선택** (Select) | 분석에 쓸 데이터셋·속성·레코드를 고른다 | — |
| **데이터 정제** (Clean) | 결측치·이상치·잡음·중복을 처리한다 | **②** |
| **데이터 생성·편성** (Construct) | 파생 변수를 만들고 분석용 데이터셋을 편성한다 | — |
| **데이터 통합** (Integrate) | 여러 원천의 테이블을 키로 하나로 합친다 | **①** |
| **데이터 포맷팅** (Format) | 분석 도구가 읽을 형식·단위로 바꾼다 | **④** |

교재에 따라 **데이터 축소(Reduction)·변환(Transformation)** 을 함께 적기도 한다. 변수를 줄이거나 형태를 바꾸는 것도 모두 모델링 전 데이터 가공이므로 데이터 준비 안이다.

::: note '데이터 이해'와 '데이터 준비'를 가르는 말
**데이터 이해**는 데이터를 *살펴보고 파악하는* 단계다 — 초기 데이터 수집, 데이터 기술 분석, 데이터 탐색, **데이터 품질 확인**. **데이터 준비**는 데이터를 *고치고 만드는* 단계다 — 선택, 정제, 생성, 통합, 포맷팅. "품질 확인"이라는 말에 이끌려 준비 단계로 고르지 않는다.
:::

## 3단계 — 보기를 하나씩 검산

| 보기 | 어떤 작업인가 | 판정 |
| --- | --- | --- |
| ① 세 시스템의 고객 테이블을 고객 번호로 합침 | **데이터 통합**(Integrate) | 데이터 준비 안 |
| ② 결측치·중복 정리, 이상치 제거 | **데이터 정제**(Clean) | 데이터 준비 안 |
| ③ **테스트 데이터로 모델 검증, 경영진 보고** | **모델 평가·결과 보고 → ⑤ 평가 단계** | **✕ 데이터 준비 아님 → 정답** |
| ④ 날짜 형식 변환, 변수 축소·변환 | 포맷팅·변환(Format/Transform) | 데이터 준비 안 |

데이터 준비 단계에 해당하지 **않는** 것을 묻는다. ①·②·④는 모두 모델을 만들기 전의 데이터 가공이고, ③은 이미 완성된 모델을 검증·보고하는 **평가(Evaluation)** 단계의 일이다. 정답은 ③.

::: trap "데이터 품질 확인은 데이터 준비다"
데이터 품질 확인은 데이터를 파악하는 **데이터 이해** 단계의 태스크다. "확인"이라는 말 때문에 준비로 넘겨짚기 쉽다.
:::

::: trap "모델 평가는 모델링 단계에도 있으니 평가 단계는 없다"
모델링 단계에서도 모델을 테스트하고 과적합을 확인한다. 그러나 프로젝트 목적에 부합하는지 판단하고 **전개 여부를 결정**하는 전체 단계의 **평가(Evaluation)** 는 따로 있다. "결과를 경영진에 보고" 같은 말이 나오면 평가 단계다.
:::

::: trap "초기 데이터 수집도 데이터 준비다"
초기 데이터 수집, 데이터 기술 분석, 데이터 탐색, 데이터 품질 확인은 모두 **데이터 이해** 단계다. 데이터 준비는 이미 이해한 데이터를 가공하는 데서 시작한다.
:::

::: trap "전개는 모델을 배포만 하는 단계다"
**전개**는 배포뿐 아니라 모니터링·유지보수 계획, 최종 보고서, 프로젝트 리뷰까지 포함한다.
:::

::: note 한 줄 판별
**"파악은 이해, 가공은 준비, 검증·보고는 평가, 적용은 전개."**
:::

::: note 함께 보기
- [「바닥의 문제에서 솟는 화살표 — 상향식 접근법(Bottom-Up)과 하향식」](/posts/2026-12-28-bottom-up-approach/) — 분석 과제를 찾는 두 방향
- [「여섯 칸의 준비도 — 분석 준비도 진단에서 '분석 데이터'가 묻는 것」](/posts/2026-12-25-analysis-readiness-data-area/) — 분석을 시작하기 전에 점검하는 것
- [「곧게 떨어지는 폭포, 돌며 커지는 나선 — 폭포수 모델과 나선형 모델」](/posts/2026-12-24-waterfall-vs-spiral/) — CRISP-DM처럼 반복·피드백을 허용하는 모델과 견주어 보기
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 CRISP-DM 방법론에 대한 설명으로 **옳은** 것은?

::: choices
데이터 준비 단계는 분석용 데이터셋을 선택하고 정제·통합·포맷팅해 모델링에 쓸 데이터를 만든다.
데이터 품질 확인은 데이터 준비 단계에서 수행하는 태스크다.
모델이 비즈니스 목적에 부합하는지 판단하는 평가는 모델링 단계에서 끝낸다.
CRISP-DM은 단계 간 피드백 없이 앞으로만 진행하는 순차 모델이다.
:::

::: answer 정답 1번 · 풀이
**데이터 준비 단계는 분석용 데이터셋을 선택하고 정제·통합·포맷팅해 모델링에 쓸 데이터를 만든다.**

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① **데이터 준비 = 선택·정제·통합·포맷팅** | **O → 정답** | 데이터 준비 단계의 다섯 태스크가 그대로 적혀 있다 |
| ② 데이터 품질 확인이 데이터 준비 | X | **데이터 이해** 단계의 태스크다 |
| ③ 평가는 모델링 단계에서 끝낸다 | X | 목적 부합 여부를 판단하는 **평가(Evaluation)** 단계가 따로 있다 |
| ④ 피드백 없는 순차 모델이다 | X | CRISP-DM은 **단계 간 피드백**이 있는 반복적 프로세스다 |

| 단계 | 대표 태스크 |
| --- | --- |
| 데이터 이해 | 초기 데이터 수집 · 데이터 기술 분석 · 데이터 탐색 · 데이터 품질 확인 |
| 데이터 준비 | 데이터 선택 · 정제 · 생성 · 통합 · 포맷팅 |
| 평가 | 분석 결과 평가 · 모델링 과정 평가 · 모델 적용성 평가 |

::: note 출처
48회 ADsP 복원 기출에서 다룬 CRISP-DM 데이터 준비 단계 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
