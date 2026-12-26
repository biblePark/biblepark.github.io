---
title: "흩어진 기준을 하나로 모은다 — 데이터 거버넌스의 원칙·조직·프로세스"
date: 2026-12-27
category: adsp
tags: [데이터 거버넌스, 데이터 표준, 데이터 품질, 데이터 보안, 분석 기획, 원칙, 조직, 프로세스]
summary: "부서마다 날짜 형식이 제각각이면 같은 날이 세 가지 값으로 쌓인다. 데이터 거버넌스는 원칙·조직·프로세스 세 부품으로 전사 데이터의 표준·품질·보안을 하나의 기준으로 묶는 체계다. 통제를 없애는 일이 아니라 기준을 통일하고 책임을 명확히 하는 일이라는 점, 관리 대상 세 가지를 도해와 함께 정리한다."
difficulty: 중
answer: 3
practice_answer: 2
---

::: problem 기출 변형 · 2과목 데이터 분석 기획
데이터 거버넌스에 대한 설명으로 **옳지 않은** 것은?

::: choices
데이터 거버넌스는 원칙, 조직, 프로세스의 세 요소로 구성된다.
데이터 표준과 품질 기준을 전사 차원에서 정한다.
부서별로 서로 다른 기준을 자율적으로 쓰도록 통제를 없애는 활동이다.
데이터의 소유자와 관리 책임을 명확히 한다.
:::
:::

::: diagram 흩어진 세 가지 날짜, 하나의 기준
데이터 거버넌스는 전사 차원에서 데이터의 **표준·품질·보안**을 관리하는 체계다. 그림 1 위쪽 왼쪽처럼 영업은 `2026/12/27`, 마케팅은 `20261227`, 운영은 `12-27-2026` 으로 같은 날을 세 가지로 적어 두면, 사람 눈에는 같은 날짜지만 시스템에는 다른 값이다. 오른쪽처럼 **하나의 기준**으로 묶는 일이 거버넌스다. 그 기준을 만드는 부품이 **원칙·조직·프로세스** 셋이고, 거버넌스는 부서의 자율을 없애는 일이 아니라 **모두에게 같은 규칙이 적용되게** 하는 일이다. 정답은 옳지 않은 설명인 ③이다.

<figure class="fig">
<svg viewBox="0 0 760 540" role="img" aria-labelledby="dg-t">
  <title id="dg-t">데이터 거버넌스 도해. 위쪽 왼쪽에는 부서마다 등록일 형식이 제각각인 데이터 세 줄이 있고, 화살표를 거쳐 오른쪽의 전사 표준 상자로 통일된다. 가운데에는 데이터 거버넌스의 세 구성 요소인 원칙·조직·프로세스 카드가 나란히 있다. 아래 네 보기 카드에서 3번 '부서별로 서로 다른 기준을 자율적으로 쓰도록 통제를 없애는 활동'이 초록색 정답으로 표시되어 있다.</title>
  <defs>
    <marker id="dg-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#f7e39a"/>
    </marker>
    <radialGradient id="dg-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#f4d03f" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#f4d03f" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="540" fill="url(#dg-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#f7e39a;font-size:11px">데이터 거버넌스 — 흩어진 기준을 하나로 모으는 전사 관리 체계</text>

  <rect x="20" y="36" width="300" height="114" rx="12" fill="#fc6255" fill-opacity="0.04" stroke="#fc6255" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="32" y="56" style="fill:#ff9b91;font-size:10.5px;font-weight:700">부서마다 제각각인 데이터</text>
  <rect x="30" y="66" width="280" height="22" rx="5" fill="#fc6255" fill-opacity="0.08" stroke="#fc6255" stroke-opacity="0.4" stroke-width="1"/>
  <text x="40" y="81" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">영업    · 등록일 2026/12/27</text>
  <rect x="30" y="92" width="280" height="22" rx="5" fill="#fc6255" fill-opacity="0.08" stroke="#fc6255" stroke-opacity="0.4" stroke-width="1"/>
  <text x="40" y="107" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">마케팅  · 등록일 20261227</text>
  <rect x="30" y="118" width="280" height="22" rx="5" fill="#fc6255" fill-opacity="0.08" stroke="#fc6255" stroke-opacity="0.4" stroke-width="1"/>
  <text x="40" y="133" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">운영    · 등록일 12-27-2026</text>

  <line x1="324" y1="93" x2="376" y2="93" stroke="#f7e39a" stroke-width="1.6" marker-end="url(#dg-ar)"/>
  <text x="350" y="84" text-anchor="middle" style="fill:#f7e39a;font-size:8px">표준화</text>

  <rect x="382" y="36" width="358" height="114" rx="12" fill="#83c167" fill-opacity="0.05" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="394" y="56" style="fill:#b9dcab;font-size:10.5px;font-weight:700">데이터 거버넌스가 세우는 전사 기준</text>
  <rect x="392" y="66" width="338" height="22" rx="5" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.45" stroke-width="1"/>
  <text x="402" y="81" style="fill:#d3e9f2;font-size:8.5px">등록일 — DATE, YYYY-MM-DD 형식으로 통일</text>
  <rect x="392" y="92" width="338" height="22" rx="5" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.45" stroke-width="1"/>
  <text x="402" y="107" style="fill:#d3e9f2;font-size:8.5px">고객명 — 필수 입력, 최대 20자</text>
  <rect x="392" y="118" width="338" height="22" rx="5" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.45" stroke-width="1"/>
  <text x="402" y="133" style="fill:#d3e9f2;font-size:8.5px">품질 점검 — 월 1회, 오류율 1% 이하 · 접근 권한 등급</text>

  <rect x="20" y="164" width="232" height="158" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="34" y="188" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">원칙  Principle</text>
  <text x="34" y="206" style="fill:#9fb0c8;font-size:8.5px">무엇이 옳은 데이터인가</text>
  <text x="34" y="232" style="fill:#c3ccdf;font-size:9px">· 데이터 표준 용어·형식</text>
  <text x="34" y="251" style="fill:#c3ccdf;font-size:9px">· 데이터 품질 기준</text>
  <text x="34" y="270" style="fill:#c3ccdf;font-size:9px">· 데이터 보안 등급</text>
  <text x="34" y="300" style="fill:#f7e39a;font-size:8.5px">예: 등록일은 YYYY-MM-DD</text>

  <rect x="264" y="164" width="232" height="158" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="278" y="188" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">조직  Organization</text>
  <text x="278" y="206" style="fill:#9fb0c8;font-size:8.5px">누가 책임지는가</text>
  <text x="278" y="232" style="fill:#c3ccdf;font-size:9px">· 데이터 소유자(Owner)</text>
  <text x="278" y="251" style="fill:#c3ccdf;font-size:9px">· 관리자 · 스튜어드</text>
  <text x="278" y="270" style="fill:#c3ccdf;font-size:9px">· 데이터 거버넌스 위원회</text>
  <text x="278" y="300" style="fill:#f7e39a;font-size:8.5px">예: 표준 개정의 결정 책임자</text>

  <rect x="508" y="164" width="232" height="158" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="522" y="188" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">프로세스  Process</text>
  <text x="522" y="206" style="fill:#9fb0c8;font-size:8.5px">어떻게 지키는가</text>
  <text x="522" y="232" style="fill:#c3ccdf;font-size:9px">· 표준 등록·변경 절차</text>
  <text x="522" y="251" style="fill:#c3ccdf;font-size:9px">· 품질·보안 점검 절차</text>
  <text x="522" y="270" style="fill:#c3ccdf;font-size:9px">· 문제 발견 → 개선 요청</text>
  <text x="522" y="300" style="fill:#f7e39a;font-size:8.5px">예: 분기별 표준 개정 절차</text>

  <text x="380" y="342" text-anchor="middle" style="fill:#9fb0c8;font-size:8px">관리 대상 — 데이터 표준 · 데이터 품질 · 데이터 보안 (+ 메타데이터)</text>

  <rect x="20" y="354" width="171" height="70" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="375" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">① 원칙·조직·프로세스</text>
  <text x="34" y="393" style="fill:#c3ccdf;font-size:8.5px">세 요소로 구성된다</text>
  <text x="34" y="408" style="fill:#c3ccdf;font-size:8.5px">구성 요소 설명 — 옳다</text>

  <rect x="203" y="354" width="171" height="70" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="217" y="375" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">② 표준·품질 기준</text>
  <text x="217" y="393" style="fill:#c3ccdf;font-size:8.5px">전사 차원에서 정한다</text>
  <text x="217" y="408" style="fill:#c3ccdf;font-size:8.5px">옳은 설명</text>

  <rect x="386" y="354" width="171" height="70" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="400" y="375" style="fill:#b9dcab;font-size:10.5px;font-weight:700">③ 서로 다른 기준 용인</text>
  <text x="400" y="393" style="fill:#c3ccdf;font-size:8.5px">자율적으로 쓰게 한다</text>
  <text x="400" y="408" style="fill:#b9dcab;font-size:8.5px;font-weight:700">→ 정답 (정반대 설명)</text>

  <rect x="569" y="354" width="171" height="70" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="375" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">④ 소유자·관리 책임</text>
  <text x="583" y="393" style="fill:#c3ccdf;font-size:8.5px">명확히 한다</text>
  <text x="583" y="408" style="fill:#c3ccdf;font-size:8.5px">옳은 설명</text>

  <rect x="20" y="440" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="467" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ③ 통제를 없애는 활동이 아니다 — 기준을 통일하고 책임을 명확히 하는 체계다</text>
  <text x="380" y="512" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① ○ · ② ○ · ③ ✕ (정답) · ④ ○ — '옳지 않은 것' 하나만 고른다</text>
</svg>
<figcaption>그림 1 — 위쪽의 세 가지 날짜가 오른쪽의 <b>하나의 전사 기준</b>으로 모인다. 그 기준을 만드는 부품이 <b>원칙 · 조직 · 프로세스</b> 세 카드다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#fc6255"></i><b>부서마다 제각각</b> 같은 날이 세 가지 형식으로 쌓이면 시스템은 다른 값으로 읽는다.</li>
<li><i style="--c:#83c167"></i><b>정답 ③ — 통제 해제가 아니다</b> 데이터 거버넌스는 기준을 <b>통일</b>하고 책임을 <b>명확히</b> 하는 일이다.</li>
<li><i style="--c:#58c4dd"></i><b>원칙 · 조직 · 프로세스</b> 데이터 거버넌스를 이루는 세 구성 요소.</li>
</ul>
:::

::: explain 네 단계로 따라가기
## 1단계 — 데이터 거버넌스는 '전사 데이터의 규칙 체계'다

**데이터 거버넌스(Data Governance)** 는 전사 차원에서 데이터의 **표준·품질·보안**을 관리하기 위한 체계다. 부서가 각자 자기 데이터를 자기 방식으로 다루면 같은 고객의 가입일이 `2026/12/27`, `20261227`, `12-27-2026` 처럼 세 가지로 쌓인다. 사람 눈에는 같은 날짜지만 시스템은 다른 값으로 읽는다. 거버넌스는 이런 흩어짐을 **하나의 기준**으로 묶는 일이다.

::: formula
$$\text{데이터 거버넌스} = \text{원칙(Principle)} + \text{조직(Organization)} + \text{프로세스(Process)}$$
:::

| 목적 | 내용 |
| --- | --- |
| 기준 통일 | 부서가 달라도 같은 데이터는 같은 형태·의미로 |
| 책임 명확화 | 데이터마다 **소유자**와 관리 책임자를 정한다 |
| 품질·보안 확보 | 정확·완전·일관된 데이터, 권한 있는 사람만 접근 |

## 2단계 — 세 부품: 원칙 · 조직 · 프로세스

| 구성 요소 | 하는 일 | 예 |
| --- | --- | --- |
| **원칙(Principle)** | 데이터를 관리하는 정책·표준·지침 | "등록일은 `YYYY-MM-DD`, 필수 입력" |
| **조직(Organization)** | 데이터를 관리하는 주체와 역할·책임 | 데이터 소유자, 관리자(스튜어드), 거버넌스 위원회 |
| **프로세스(Process)** | 원칙을 지키게 하는 절차와 흐름 | 표준 등록·변경, 품질·보안 점검, 개선 요청 |

세 부품이 모두 있어야 굴러간다. **원칙**만 있고 **조직**이 없으면 아무도 고치지 않고, **조직**만 있고 **프로세스**가 없으면 점검할 길이 없다.

::: formula
$$\text{원칙} \xrightarrow{\;\text{조직이 맡아}\;} \text{프로세스로 점검} \;\Longrightarrow\; \text{표준 · 품질 · 보안이 유지된다}$$
:::

## 3단계 — 관리 대상은 표준 · 품질 · 보안

| 관리 대상 | 뜻 | 점검 예 |
| --- | --- | --- |
| 데이터 표준 | 용어·형식·코드·도메인을 전사에서 하나로 | 날짜 형식 `YYYY-MM-DD` 통일 |
| 데이터 품질 | 정확성·완전성·일관성·유효성·적시성 | 필수 값 누락률, 중복 고객 수 |
| 데이터 보안 | 민감·개인정보 등급과 접근 권한 | 개인정보 마스킹, 접근 이력 |
| 메타데이터 | 데이터에 대한 데이터(사전·계보) | 컬럼 정의, 데이터가 흘러온 경로 |

정리하면 관리 대상은 $\{\text{데이터 표준},\ \text{데이터 품질},\ \text{데이터 보안}\}$ 세 가지(+ 메타데이터)이고, 이 셋을 원칙·조직·프로세스가 함께 지킨다.

::: note 데이터 거버넌스와 데이터 품질 관리는 다르다
**품질 관리**는 "데이터가 얼마나 좋은가"를 재고 고치는 활동이고, **거버넌스**는 품질·표준·보안을 아우르는 **상위 관리 체계**다. 거버넌스가 원칙·조직·프로세스를 세우면, 품질 관리는 그 안에서 돌아간다 — 즉 $\text{거버넌스} \supset \text{품질 관리}$ 다.
:::

::: trap "데이터 거버넌스는 부서별 자율성을 위해 통제를 없애는 일이다"
정반대다. 거버넌스는 부서마다 다른 기준을 **전사 기준으로 통일**하고, 데이터의 소유자·관리 책임을 **명확히** 한다. 통제를 없애는 것이 아니라 **어디서나 같은 규칙이 적용되게** 만드는 일이다. 자율에만 맡겨 두면 중복 투자와 기준 충돌이 되돌아온다.
:::

::: trap "데이터 거버넌스는 IT 부서만의 일이다"
데이터는 영업·마케팅·운영·고객센터가 만들고 쓰므로 거버넌스는 **전사 차원**의 일이다. IT는 도구와 시스템을 받치지만, 표준의 내용과 데이터의 책임은 현업이 정한다.
:::

::: trap "데이터 거버넌스 = 빅데이터의 3요소(데이터·기술·인력)"
빅데이터의 3요소는 데이터를 다루는 **자원·기술·사람**을 말한다. 데이터 거버넌스의 세 구성 요소는 **원칙·조직·프로세스**다. 이름이 비슷한 "세 가지"끼리 바꿔 놓는 보기가 자주 나온다.
:::

## 4단계 — 보기를 하나씩 검산 (옳지 않은 것 하나)

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 원칙, 조직, 프로세스의 세 요소로 구성 | **O** | 데이터 거버넌스의 3대 구성 요소가 맞다 |
| ② 데이터 표준과 품질 기준을 전사 차원에서 정한다 | **O** | 데이터 거버넌스의 목적과 관리 대상이 맞다 |
| ③ **부서별로 서로 다른 기준을 자율적으로 쓰도록 통제를 없애는 활동** | **✕ → 정답** | 기준을 **통일**하고 책임을 **명확히** 하는 활동이다. 통제 해제는 정반대 설명 |
| ④ 데이터의 소유자와 관리 책임을 명확히 한다 | **O** | 조직(Organization) 요소가 하는 일이다 |

③만 정의와 정반대다. 정답은 ③이다.

::: note 한 줄 판별
**"데이터 거버넌스 = 원칙 · 조직 · 프로세스로 전사 데이터 표준·품질·보안을 통일해 관리하는 체계."**
:::

::: note 함께 보기
- [「분석 담당자를 어디에 두는가 — 집중형·분산형·혼합형 분석 조직」](/posts/2026-12-26-analysis-org-structure/) — 거버넌스와 다른 축, 분석 조직 구조
- [「여섯 칸의 준비도 — 분석 준비도 진단에서 '분석 데이터'가 묻는 것」](/posts/2026-12-25-analysis-readiness-data-area/) — 분석을 시작하기 전 데이터가 갖춰졌는지 보는 법
- [「빅데이터를 굴리는 세 바퀴 — 데이터·기술·인력, 예산은 왜 빠졌나」](/posts/2026-12-21-bigdata-three-elements/) — '데이터·기술·인력'과 헷갈리지 않기
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 데이터 거버넌스에 대한 설명으로 **옳은** 것은?

::: choices
데이터 거버넌스의 구성 요소는 데이터·기술·인력의 세 가지다.
데이터 거버넌스는 원칙·조직·프로세스를 축으로 전사 데이터 표준·품질·보안을 관리하는 체계다.
데이터 거버넌스는 부서별로 서로 다른 기준을 쓰도록 기준을 없애는 활동이다.
데이터 거버넌스는 데이터 품질보다 분석 모델의 정확도만 관리한다.
:::

::: answer 정답 2번 · 풀이
**데이터 거버넌스는 원칙·조직·프로세스를 축으로 전사 데이터 표준·품질·보안을 관리하는 체계다.**

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 데이터·기술·인력 | X | 빅데이터의 3요소다. 데이터 거버넌스의 구성 요소는 **원칙·조직·프로세스** |
| ② **원칙·조직·프로세스로 표준·품질·보안 관리** | **O → 정답** | 데이터 거버넌스의 구성과 목적을 모두 담았다 |
| ③ 기준을 없애는 활동 | X | 기준을 **통일**하고 책임을 명확히 하는 활동이다 |
| ④ 모델 정확도만 관리 | X | 관리 대상은 데이터 표준·품질·보안(과 메타데이터)이지 모델 성능 하나가 아니다 |

| 구성 요소 | 한 줄 역할 |
| --- | --- |
| 원칙(Principle) | 어떤 데이터가 옳은지 정책·표준으로 정한다 |
| 조직(Organization) | 누가 책임지는지 소유자·관리자를 정한다 |
| 프로세스(Process) | 어떻게 지킬지 절차를 정한다 |

::: note 출처
48회 ADsP 복원 기출에서 다룬 데이터 거버넌스 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
