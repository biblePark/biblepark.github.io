---
title: "파일의 지문을 금고에 넣어 둔다 — tripwire와 무결성 점검"
date: 2026-12-18
category: security
tags: [무결성, tripwire, AIDE, 해시, 리눅스 보안]
summary: "tripwire는 감시할 파일의 해시·권한·크기를 '기준 데이터베이스'로 떠 두고, 주기적으로 다시 계산해 달라진 파일만 보고한다. 지문을 채집해 금고에 넣어 두는 이 구조를 그림으로 세우고, top·lsof·netstat처럼 이름만 비슷한 도구들과 무엇을 보는지로 구분한다."
difficulty: 하
answer: 1
practice_answer: 2
---

::: problem 기출 변형 · 1과목 시스템 보안
리눅스에서 주요 파일의 해시 값을 데이터베이스로 만들어 두고 **주기적으로 비교해 무결성을 검사**하는 도구는?

::: choices
tripwire
top
lsof
netstat
:::
:::

::: diagram 지문을 떠서 금고에 넣고, 다음 날 다시 대조한다
파일은 내용이 한 글자만 달라져도 해시 값이 완전히 바뀐다. 그래서 **정상 상태의 해시를 미리 저장해 두면**, 나중에 다시 계산해 비교하는 것만으로 변조 여부를 알 수 있다. tripwire는 이 "기준선(baseline)"을 데이터베이스로 만들고, 점검 때마다 현재 값과 대조해 다른 파일만 골라 보고한다.

<figure class="fig">
<svg viewBox="0 0 760 380" role="img" aria-labelledby="tw-t">
  <title id="tw-t">tripwire의 동작 구조. 감시 대상 파일의 해시·권한·크기를 계산해 기준 데이터베이스에 저장하고, 이후 같은 계산을 반복해 기준 값과 다르면 변경 보고서에 경고를 남긴다.</title>
  <defs>
    <marker id="tw-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <radialGradient id="tw-glow" cx="50%" cy="10%" r="75%">
      <stop offset="0%" stop-color="#fc6255" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#fc6255" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="380" fill="url(#tw-glow)"/>
  <text x="380" y="26" text-anchor="middle" style="fill:#ff9b91;font-size:11px">① 기준선을 만든다 (tripwire --init)</text>
  <rect x="30" y="50" width="170" height="86" rx="10" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="48" y="72" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">감시 대상 파일</text>
  <text x="48" y="94" style="fill:#c3ccdf;font-size:9.5px">/etc/passwd</text>
  <text x="48" y="110" style="fill:#c3ccdf;font-size:9.5px">/bin/ls</text>
  <text x="48" y="126" style="fill:#c3ccdf;font-size:9.5px">/etc/ssh/sshd_config</text>
  <line x1="202" y1="93" x2="230" y2="93" stroke="#7c8aa8" stroke-width="1.5" marker-end="url(#tw-ar)"/>
  <rect x="236" y="50" width="120" height="86" rx="10" fill="#7c8aa8" fill-opacity="0.1" stroke="#7c8aa8" stroke-opacity="0.5" stroke-width="1.3"/>
  <text x="296" y="84" text-anchor="middle" style="fill:#c3ccdf;font-size:11px;font-weight:700">SHA-256</text>
  <text x="296" y="104" text-anchor="middle" style="fill:#9fb0c8;font-size:9.5px">해시 계산</text>
  <text x="296" y="120" text-anchor="middle" style="fill:#9fb0c8;font-size:9.5px">권한·크기·mtime</text>
  <line x1="358" y1="93" x2="386" y2="93" stroke="#7c8aa8" stroke-width="1.5" marker-end="url(#tw-ar)"/>
  <rect x="392" y="50" width="150" height="86" rx="10" fill="#83c167" fill-opacity="0.1" stroke="#83c167" stroke-opacity="0.7" stroke-width="1.5"/>
  <text x="467" y="74" text-anchor="middle" style="fill:#b9dcab;font-size:12px;font-weight:700">기준 DB</text>
  <text x="467" y="94" text-anchor="middle" style="fill:#9fb0c8;font-size:9.5px">tripwire --init</text>
  <text x="467" y="112" text-anchor="middle" style="fill:#9fb0c8;font-size:9.5px">정상 상태의 지문 보관</text>
  <text x="467" y="128" text-anchor="middle" style="fill:#7c8aa8;font-size:9px">(읽기 전용 매체 권장)</text>
  <text x="380" y="180" text-anchor="middle" style="fill:#ff9b91;font-size:11px">② 주기적으로 다시 계산해 대조한다 (tripwire --check)</text>
  <line x1="467" y1="138" x2="467" y2="205" stroke="#83c167" stroke-width="1.5" stroke-dasharray="5 3" marker-end="url(#tw-ar)"/>
  <rect x="30" y="204" width="170" height="86" rx="10" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.3"/>
  <text x="48" y="226" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">현재 파일</text>
  <text x="48" y="248" style="fill:#c3ccdf;font-size:9.5px">/etc/passwd</text>
  <text x="48" y="264" style="fill:#fc6255;font-size:9.5px">/bin/ls — 변조됨</text>
  <text x="48" y="280" style="fill:#c3ccdf;font-size:9.5px">/etc/ssh/sshd_config</text>
  <line x1="202" y1="247" x2="230" y2="247" stroke="#7c8aa8" stroke-width="1.5" marker-end="url(#tw-ar)"/>
  <rect x="236" y="204" width="120" height="86" rx="10" fill="#7c8aa8" fill-opacity="0.1" stroke="#7c8aa8" stroke-opacity="0.5" stroke-width="1.3"/>
  <text x="296" y="238" text-anchor="middle" style="fill:#c3ccdf;font-size:11px;font-weight:700">같은 함수</text>
  <text x="296" y="258" text-anchor="middle" style="fill:#9fb0c8;font-size:9.5px">현재 지문 재계산</text>
  <line x1="358" y1="247" x2="428" y2="247" stroke="#7c8aa8" stroke-width="1.5" marker-end="url(#tw-ar)"/>
  <circle cx="470" cy="247" r="38" fill="#f4d03f" fill-opacity="0.1" stroke="#f4d03f" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="470" y="236" text-anchor="middle" style="fill:#f7e39a;font-size:10px">대조</text>
  <text x="470" y="274" text-anchor="middle" style="fill:#ff9b91;font-size:19px;font-weight:700">≠</text>
  <line x1="510" y1="247" x2="556" y2="247" stroke="#fc6255" stroke-width="1.6" marker-end="url(#tw-ar)"/>
  <rect x="560" y="204" width="170" height="86" rx="10" fill="#fc6255" fill-opacity="0.09" stroke="#fc6255" stroke-opacity="0.75" stroke-width="1.5"/>
  <text x="578" y="228" style="fill:#ff9b91;font-size:11.5px;font-weight:700">변경 보고서</text>
  <text x="578" y="250" style="fill:#9fb0c8;font-size:9.5px">tripwire --check</text>
  <text x="578" y="268" style="fill:#c98d86;font-size:9.5px">달라진 파일만 경고</text>
  <text x="380" y="330" text-anchor="middle" style="fill:#7c8aa8;font-size:10.5px">바뀌지 않은 두 파일은 조용히 지나가고, 변조된 /bin/ls 하나만 보고서에 오른다</text>
  <text x="380" y="352" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">이 그림에서 무결성을 판단하는 근거는 '해시 값의 불일치' 하나다</text>
</svg>
<figcaption>그림 1 — tripwire는 차단 장치가 아니라 <b>대조 장치</b>다. 기준선과 현재 값이 다른 파일을 찾아 알려 준다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>대상 파일</b> 감시 목록에 올린 주요 시스템 파일.</li>
<li><i style="--c:#83c167"></i><b>기준 DB</b> 정상 상태의 해시·권한·크기를 저장한 데이터베이스.</li>
<li><i style="--c:#fc6255"></i><b>보고서</b> 기준선과 달라진 파일 목록. 변조 탐지의 결과물.</li>
</ul>

그림 1에서 top·lsof·netstat이 들어갈 자리는 없다. 이 도구들은 **지금 이 순간의 프로세스·파일 핸들·네트워크 연결**을 보여 줄 뿐, 과거의 정상 상태를 저장해 두지 않는다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 무결성이란 "변하지 않았음"이다

정보 보안의 세 축은 기밀성(Confidentiality) · 무결성(Integrity) · 가용성(Availability)이다. 이 중 **무결성**은 데이터가 인가되지 않은 방식으로 **변경·삭제되지 않은 상태**를 말한다.

무결성을 확인하는 가장 값싼 방법이 **해시(hash)** 다. 파일 전체를 저장하지 않고도 고정 길이의 지문만 남겨 두면 된다.

```bash
$ sha256sum /etc/passwd
9f2c0a4b1d7e...5c8a  /etc/passwd
```

해시의 성질은 세 가지다.

| 성질 | 의미 |
| --- | --- |
| 단방향 | 해시에서 원문을 되돌릴 수 없다 |
| 결정적 | 같은 입력은 언제나 같은 해시를 낸다 |
| 눈사태 효과 | 1비트만 달라져도 결과가 완전히 달라진다 |

::: note MD5 대신 SHA-256을 쓰는 이유
MD5·SHA-1은 **충돌(collision)** 이 발견되어, 서로 다른 파일에 같은 해시를 만들어 낼 수 있다. 지문이 위조되면 무결성 검사 자체가 무의미해지므로 최근에는 SHA-256 이상을 쓴다. 시험에서 "MD5를 쓰면 안 된다"까지 묻지는 않지만, 원리를 이해할 때는 충돌 가능성이 기준이 된다.
:::

## 2단계 — tripwire의 네 가지 부품

tripwire는 다음 순서로 움직인다.

| 단계 | 명령 | 하는 일 |
| --- | --- | --- |
| 정책 설정 | `tw.pol` 편집 | 무엇을 감시하고 무엇을 무시할지 정한다 |
| 기준선 생성 | `tripwire --init` | 감시 대상의 해시·권한·소유자·크기·mtime을 **기준 DB**에 저장 |
| 점검 | `tripwire --check` | 현재 값을 다시 계산해 기준 DB와 비교, 보고서 생성 |
| 보고서 확인 | `twprint --print-report` | 달라진 파일과 변경 항목을 사람이 읽는다 |

```bash
$ sudo tripwire --init
$ sudo tripwire --check
$ sudo twprint --print-report -r /var/lib/tripwire/report/$(hostname)-latest.twr
```

같은 일을 하는 대표적인 오픈소스 도구가 **AIDE**(Advanced Intrusion Detection Environment)다.

```bash
$ sudo aide --init
$ sudo cp /var/lib/aide/aide.db.new.gz /var/lib/aide/aide.db.gz
$ sudo aide --check
```

AIDE는 초기화 결과를 `aide.db.new`로 만들고, 사람이 복사해 `aide.db`로 확정해야 점검 기준이 된다. 이 두 파일의 이름 차이가 실무에서 자주 나오는 실수 지점이다.

## 3단계 — 이름이 비슷한 도구들과 무엇을 보는지로 구분

| 도구 | 보는 대상 | 성격 |
| --- | --- | --- |
| **tripwire · AIDE** | 파일의 **해시·권한·크기**, 기준선 대비 변화 | **무결성 점검** |
| `top` | 프로세스별 CPU·메모리 사용량 (실시간) | 자원 모니터링 |
| `lsof` | 프로세스가 열고 있는 **파일·소켓** 목록 | 열린 파일 조회 |
| `netstat` · `ss` | **네트워크 연결**·라우팅·포트 상태 | 네트워크 상태 |
| `vmstat` · `iostat` | CPU·메모리·디스크 I/O 통계 | 성능 측정 |
| `rpm -Va` | RPM 패키지에 속한 파일의 변조 여부 | 패키지 무결성 검증 |
| `md5sum` · `sha256sum` | 파일 하나의 해시 값 계산 | 수동 대조 |
| `chkrootkit` · `rkhunter` | 루트킷 흔적 | 침해 흔적 탐지 |

문제의 네 보기는 이 표에서 정확히 갈린다. top은 프로세스, lsof는 열린 파일, netstat은 네트워크다. **"과거의 정상 상태를 저장해 두고 비교한다"** 는 조건을 만족하는 것은 tripwire뿐이다.

::: trap rpm -Va도 무결성 검증이지만 기준이 다르다
`rpm -Va`는 설치된 패키지 파일을 **RPM 데이터베이스**와 비교하므로 넓게 보면 무결성 검증이다. 그러나 기준이 "패키지를 설치했을 때의 기록"이라, 패키지에 속하지 않는 파일이나 관리자가 새로 만든 설정 파일은 감시하지 못한다. **감시 대상을 관리자가 직접 정하는** 도구가 tripwire·AIDE다.
:::

::: trap 기준 DB를 같은 디스크에 두면 감시가 무력해진다
침입자가 root를 얻으면 파일뿐 아니라 **기준 DB까지 바꿀 수 있다**. 지문을 위조하면 "변경 없음"이라는 보고서가 나온다. 그래서 기준 DB는 읽기 전용 매체나 원격 서버에 보관하고, 보고서도 외부로 내보내는 구성이 권장된다. tripwire가 기준 DB에 서명을 붙이는 것도 이 때문이다.
:::

::: trap tripwire는 막지 않는다, 알린다
tripwire는 `--check`를 돌린 시점에 달라진 파일을 보고한다. **실시간으로 접근을 차단하는 도구가 아니다.** 실시간 감시가 필요하면 `auditd`(감사 규칙)나 `inotify`를 함께 쓴다. "변조를 사전에 차단한다"는 표현이 나오면 틀린 설명으로 보면 된다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 무엇을 보는가 | 판정 |
| --- | --- | --- |
| ① **tripwire** | 파일 해시의 **기준선 대비 변화** | **정답** |
| ② top | 프로세스의 CPU·메모리 사용 | X |
| ③ lsof | 프로세스가 연 파일·소켓 | X |
| ④ netstat | 네트워크 연결·포트 | X |

세 오답은 모두 "지금 이 순간"을 보여 주는 도구다. 무결성 점검은 **과거와 현재를 비교**해야 성립하므로, 기준선을 저장하는 ①만 조건에 맞는다.

::: note 한 줄 정리
**해시 = 지문, 기준 DB = 금고, 주기 점검 = 대조, 보고서 = 경고등.** 네 단어만 기억하면 tripwire 문제는 보기 이름을 외우지 않아도 풀린다.
:::
:::

::: practice 같은 함정, 다른 옷
서버 관리자가 `/etc`, `/bin`, `/usr/sbin`의 파일이 몰래 바뀌는지 확인하려 한다. **기준선을 만들어 두고 매일 밤 자동으로 대조해 변경된 파일 목록을 받고 싶을 때** 가장 적절한 조치는?

::: choices
`netstat -antp` 결과를 cron으로 매일 저장한다
tripwire(또는 AIDE)로 기준 DB를 만들고 `--check`를 cron에 등록한다
`lsof`로 열린 파일 목록을 주기적으로 덤프한다
`top` 출력을 로그 파일로 남긴다
:::

::: answer 정답 2번 · 풀이
**tripwire(또는 AIDE)로 기준 DB를 만들고 `--check`를 cron에 등록한다**

요구 사항을 세 조각으로 나누면 도구가 저절로 정해진다.

| 요구 | 필요한 기능 | 맞는 도구 |
| --- | --- | --- |
| 몰래 바뀌었는지 확인 | 해시 기반 **무결성** 비교 | tripwire, AIDE |
| 기준선을 만들어 둠 | `--init`으로 **기준 DB** 생성 | tripwire, AIDE |
| 매일 밤 자동 대조 | `--check`를 **cron**에 등록 | tripwire, AIDE |

1번 `netstat`은 네트워크 연결을 보여 줄 뿐 파일 내용과 무관하다. 3번 `lsof`는 지금 열려 있는 파일 목록이라, 아무도 열지 않은 파일의 변조는 보이지 않는다. 4번 `top`은 프로세스 자원 사용량이므로 파일 변경과 연결되지 않는다.

`--init` → 기준 DB → `--check` → 보고서, 이 순서가 곧 무결성 점검의 전부다. cron 등록은 그 순서를 자동화하는 수단일 뿐이다.

| 도구 | 한 줄 정체 |
| --- | --- |
| tripwire / AIDE | 파일 지문의 **기준선 대비 변화** 감시 |
| lsof | 지금 열린 파일·소켓 |
| netstat / ss | 네트워크 연결 |
| top | 프로세스 자원 사용량 |
:::

::: note 출처
2026년 4회 정보보안기사 복원 기출에서 다룬 파일 무결성 점검 도구 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·명령 예시는 새로 만들었습니다. `tripwire`·`aide` 명령 표기는 각 도구의 표준 사용법을 바탕으로 정리했습니다.
:::
:::
