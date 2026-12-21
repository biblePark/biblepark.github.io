---
title: "계정을 만들 때 읽는 규칙 상자 — /etc/login.defs와 계정 파일 네 형제"
date: 2026-12-22
category: security
tags: [login.defs, 계정 정책, useradd, /etc/passwd, /etc/shadow, /etc/group, 리눅스]
summary: "리눅스에서 UID 범위나 패스워드 사용 기간 같은 '계정 생성 기본 정책'이 모여 있는 파일은 /etc/login.defs다. /etc/passwd는 계정 정보, /etc/shadow는 패스워드 해시와 만료 정보, /etc/group은 그룹 정보를 담는 파일이라 역할이 다르다. useradd가 login.defs를 읽어 새 계정의 기본값을 채우는 흐름을 도해로 따라가고, 네 파일의 칸과 적용 시점을 비교한다."
difficulty: 중
answer: 4
practice_answer: 3
---

::: problem 기출 변형 · 1과목 시스템 보안
리눅스에서 일반 사용자 계정을 만들 때 적용되는 UID 범위, 패스워드의 최소·최대 사용 기간 같은 계정 생성 기본 정책을 설정하는 파일로 옳은 것은?

::: choices
/etc/passwd
/etc/shadow
/etc/group
/etc/login.defs
:::
:::

::: diagram 계정 생성 버튼을 누르면 규칙 상자가 먼저 열린다
`useradd kdim`처럼 계정을 만드는 순간, 시스템은 사람을 위한 자료를 먼저 쓰지 않는다. **규칙 상자 `/etc/login.defs`** 를 먼저 펼쳐 "UID는 어디서 시작하고(UID_MIN), 패스워드는 며칠 쓸 수 있으며(PASS_MAX_DAYS), 홈 디렉터리를 만들 것인가(CREATE_HOME)"를 정한다. 그 기본값을 들고 `/etc/passwd`·`/etc/shadow`·`/etc/group` 세 파일에 새 계정의 한 줄을 써 넣는다. 규칙(기본값)과 계정 데이터는 다른 파일에 산다.

<figure class="fig">
<svg viewBox="0 0 760 500" role="img" aria-labelledby="ld-t">
  <title id="ld-t">/etc/login.defs 동작 도해. useradd가 /etc/login.defs의 UID_MIN, UID_MAX, PASS_MAX_DAYS, PASS_MIN_DAYS, PASS_WARN_AGE, CREATE_HOME, UMASK 값을 읽어 /etc/passwd, /etc/shadow, /etc/group 세 파일에 새 계정 줄을 만든다. 이미 만든 계정에는 login.defs 변경이 영향을 주지 않고 chage로 바꾼다. 정답은 보기 4번 /etc/login.defs다.</title>
  <defs>
    <marker id="ld-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#58c4dd"/>
    </marker>
    <marker id="ld-arg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <radialGradient id="ld-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="500" fill="url(#ld-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">계정을 만들 때 먼저 읽는 규칙 상자 — /etc/login.defs</text>
  <rect x="20" y="44" width="162" height="76" rx="9" fill="#7c8aa8" fill-opacity="0.07" stroke="#7c8aa8" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="32" y="66" style="fill:#c3ccdf;font-size:10.5px;font-weight:700">계정 생성</text>
  <text x="32" y="90" style="fill:#b9dcab;font-size:12.5px;font-weight:700;font-family:ui-monospace,monospace">useradd kdim</text>
  <text x="32" y="108" style="fill:#9fb0c8;font-size:8.5px">→ 이제 '기본값'이 필요하다</text>
  <line x1="182" y1="82" x2="196" y2="82" stroke="#7c8aa8" stroke-width="1.5" marker-end="url(#ld-arg)"/>
  <rect x="200" y="44" width="318" height="204" rx="10" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.6" stroke-width="1.4"/>
  <text x="214" y="68" style="fill:#8fd8ea;font-size:14px;font-weight:700;font-family:ui-monospace,monospace">/etc/login.defs</text>
  <text x="214" y="84" style="fill:#9fb0c8;font-size:9px">계정 생성 기본 정책 — shadow suite 설정 파일</text>
  <text x="214" y="106" style="fill:#8fd8ea;font-size:10px;font-family:ui-monospace,monospace">UID_MIN</text>
  <text x="330" y="106" style="fill:#f7e39a;font-size:10px;font-family:ui-monospace,monospace">1000</text>
  <text x="400" y="106" style="fill:#9fb0c8;font-size:8.5px">일반 UID 시작</text>
  <text x="214" y="126" style="fill:#8fd8ea;font-size:10px;font-family:ui-monospace,monospace">UID_MAX</text>
  <text x="330" y="126" style="fill:#f7e39a;font-size:10px;font-family:ui-monospace,monospace">60000</text>
  <text x="400" y="126" style="fill:#9fb0c8;font-size:8.5px">일반 UID 끝</text>
  <text x="214" y="146" style="fill:#8fd8ea;font-size:10px;font-family:ui-monospace,monospace">PASS_MAX_DAYS</text>
  <text x="330" y="146" style="fill:#f7e39a;font-size:10px;font-family:ui-monospace,monospace">99999</text>
  <text x="400" y="146" style="fill:#9fb0c8;font-size:8.5px">최대 사용일</text>
  <text x="214" y="166" style="fill:#8fd8ea;font-size:10px;font-family:ui-monospace,monospace">PASS_MIN_DAYS</text>
  <text x="330" y="166" style="fill:#f7e39a;font-size:10px;font-family:ui-monospace,monospace">0</text>
  <text x="400" y="166" style="fill:#9fb0c8;font-size:8.5px">최소 사용일</text>
  <text x="214" y="186" style="fill:#8fd8ea;font-size:10px;font-family:ui-monospace,monospace">PASS_WARN_AGE</text>
  <text x="330" y="186" style="fill:#f7e39a;font-size:10px;font-family:ui-monospace,monospace">7</text>
  <text x="400" y="186" style="fill:#9fb0c8;font-size:8.5px">만료 전 경고일</text>
  <text x="214" y="206" style="fill:#8fd8ea;font-size:10px;font-family:ui-monospace,monospace">CREATE_HOME</text>
  <text x="330" y="206" style="fill:#f7e39a;font-size:10px;font-family:ui-monospace,monospace">yes</text>
  <text x="400" y="206" style="fill:#9fb0c8;font-size:8.5px">홈 디렉터리 생성</text>
  <text x="214" y="226" style="fill:#8fd8ea;font-size:10px;font-family:ui-monospace,monospace">UMASK</text>
  <text x="330" y="226" style="fill:#f7e39a;font-size:10px;font-family:ui-monospace,monospace">022</text>
  <text x="400" y="226" style="fill:#9fb0c8;font-size:8.5px">기본 마스크</text>
  <text x="214" y="242" style="fill:#7c8aa8;font-size:8px">기본값은 배포판에 따라 다를 수 있다</text>
  <rect x="532" y="44" width="208" height="204" rx="10" fill="#f4d03f" fill-opacity="0.05" stroke="#f4d03f" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="546" y="68" style="fill:#f7e39a;font-size:11px;font-weight:700">이 값은 언제 쓰이나</text>
  <text x="546" y="92" style="fill:#d3e9f2;font-size:10px;font-weight:700">계정을 새로 만들 때</text>
  <text x="546" y="108" style="fill:#c3ccdf;font-size:8.8px">useradd가 이 파일을 읽어</text>
  <text x="546" y="122" style="fill:#c3ccdf;font-size:8.8px">새 계정의 기본값으로 복사</text>
  <line x1="546" y1="134" x2="726" y2="134" stroke="#7c8aa8" stroke-opacity="0.35" stroke-width="1"/>
  <text x="546" y="154" style="fill:#ff9b91;font-size:10px;font-weight:700">이미 만든 계정은?</text>
  <text x="546" y="170" style="fill:#c3ccdf;font-size:8.8px">→ login.defs를 고쳐도</text>
  <text x="546" y="184" style="fill:#c3ccdf;font-size:8.8px">   기존 계정은 그대로</text>
  <text x="546" y="200" style="fill:#b9dcab;font-size:8.8px">→ chage로 따로 바꾼다</text>
  <text x="546" y="224" style="fill:#f7e39a;font-size:9.5px;font-weight:700">규칙(기본값) ≠ 계정 데이터</text>
  <text x="546" y="240" style="fill:#9fb0c8;font-size:8.5px">login.defs는 규칙, 나머지 셋은 값</text>
  <line x1="359" y1="248" x2="359" y2="268" stroke="#58c4dd" stroke-width="1.4"/>
  <line x1="136" y1="268" x2="632" y2="268" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <line x1="136" y1="268" x2="136" y2="296" stroke="#58c4dd" stroke-width="1.4" marker-end="url(#ld-ar)"/>
  <line x1="388" y1="268" x2="388" y2="296" stroke="#58c4dd" stroke-width="1.4" marker-end="url(#ld-ar)"/>
  <line x1="632" y1="268" x2="632" y2="296" stroke="#58c4dd" stroke-width="1.4" marker-end="url(#ld-ar)"/>
  <rect x="20" y="300" width="232" height="108" rx="9" fill="#83c167" fill-opacity="0.05" stroke="#83c167" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="32" y="322" style="fill:#b9dcab;font-size:11px;font-weight:700;font-family:ui-monospace,monospace">/etc/passwd</text>
  <text x="32" y="342" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">kdim:x:1001:1001::/home/kdim:/bin/bash</text>
  <text x="32" y="364" style="fill:#c3ccdf;font-size:8.8px">계정 정보 — 이름 · UID · GID · 홈 · 셸</text>
  <text x="32" y="382" style="fill:#9fb0c8;font-size:8.5px">패스워드 자리는 x (해시는 shadow로)</text>
  <text x="32" y="398" style="fill:#7c8aa8;font-size:8.5px">누구나 읽을 수 있음</text>
  <rect x="264" y="300" width="248" height="108" rx="9" fill="#fc6255" fill-opacity="0.05" stroke="#fc6255" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="276" y="322" style="fill:#ff9b91;font-size:11px;font-weight:700;font-family:ui-monospace,monospace">/etc/shadow</text>
  <text x="276" y="342" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">kdim:$6$...:20809:0:99999:7:::</text>
  <text x="276" y="364" style="fill:#c3ccdf;font-size:8.8px">패스워드 해시 · 만료 정보 — root만 읽음</text>
  <text x="276" y="382" style="fill:#9fb0c8;font-size:8.5px">PASS_* 기본값이 4·5·6번째 칸으로 복사</text>
  <text x="276" y="398" style="fill:#7c8aa8;font-size:8.5px">이후 변경은 chage로</text>
  <rect x="524" y="300" width="216" height="108" rx="9" fill="#c58af9" fill-opacity="0.05" stroke="#c58af9" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="536" y="322" style="fill:#dcc4f7;font-size:11px;font-weight:700;font-family:ui-monospace,monospace">/etc/group</text>
  <text x="536" y="342" style="fill:#d3e9f2;font-size:8.5px;font-family:ui-monospace,monospace">kdim:x:1001:</text>
  <text x="536" y="364" style="fill:#c3ccdf;font-size:8.8px">그룹 정보 — 그룹명 · GID · 구성원</text>
  <text x="536" y="382" style="fill:#9fb0c8;font-size:8.5px">그룹 이름과 번호, 소속 계정</text>
  <text x="536" y="398" style="fill:#7c8aa8;font-size:8.5px">계정 정책 기본값은 없다</text>
  <rect x="20" y="420" width="720" height="44" rx="8" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="447" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">정답 ④ /etc/login.defs — UID 범위·패스워드 사용 기간 같은 '계정 생성 기본 정책'이 모여 있는 파일</text>
  <text x="380" y="482" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① passwd ✕ · ② shadow ✕ · ③ group ✕ · ④ login.defs O — 사람별 값이 아니라 '만들 때 채울 기본값'</text>
</svg>
<figcaption>그림 1 — <code>useradd</code>는 <b>/etc/login.defs</b>의 규칙으로 기본값을 채운 뒤 <b>passwd·shadow·group</b> 세 파일에 한 줄씩 쓴다. 값은 계정을 만들 때만 쓰이고, 그 뒤에는 <code>chage</code>가 맡는다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#58c4dd"></i><b>/etc/login.defs</b> 계정 생성 기본 정책 — UID/GID 범위, PASS_* 기간, CREATE_HOME, UMASK.</li>
<li><i style="--c:#83c167"></i><b>/etc/passwd</b> 계정 정보 — 이름·UID·GID·홈·셸. 패스워드 자리는 <code>x</code>.</li>
<li><i style="--c:#fc6255"></i><b>/etc/shadow</b> 패스워드 해시와 만료 정보 — root만 읽는다.</li>
<li><i style="--c:#c58af9"></i><b>/etc/group</b> 그룹 정보 — 그룹명·GID·구성원.</li>
</ul>

그림 1 위쪽에서 `useradd kdim`이 `login.defs`를 먼저 거쳐 갔다. 아래 세 카드 중 **규칙**을 담은 파일은 `login.defs` 하나뿐이고, 나머지 셋은 계정을 만든 뒤 실제 값이 들어가는 파일이다. 문제의 키워드 "UID 범위", "패스워드 사용 기간", "계정 생성 기본 정책"은 모두 `login.defs`의 항목 이름과 맞물린다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 계정 파일 네 형제의 역할을 나눈다

리눅스 계정 관리는 shadow password suite가 맡고, 관련 파일은 네 개다.

| 파일 | 무엇을 담나 | 한 줄 예 | 읽기 권한 |
| --- | --- | --- | --- |
| **/etc/login.defs** | **계정 생성 기본 정책(규칙)** — UID/GID 범위, PASS_* 기간, CREATE_HOME, UMASK | `UID_MIN 1000` · `PASS_MAX_DAYS 99999` | 보통 644 (모두 읽기) |
| /etc/passwd | 사용자 계정 정보(7칸) — 이름, UID, GID, 홈, 셸 | `kdim:x:1001:1001::/home/kdim:/bin/bash` | 보통 644 |
| /etc/shadow | 패스워드 해시와 수명 정보(9칸) | `kdim:(해시):20809:0:99999:7:::` | root만 읽도록 제한 |
| /etc/group | 그룹 정보(4칸) — 그룹명, 패스워드, GID, 구성원 | `kdim:x:1001:` | 보통 644 |

`/etc/passwd`의 두 번째 칸이 `x`인 이유는 해시를 `/etc/shadow`로 옮겼기 때문이다. `/etc/shadow`의 두 번째 칸에는 알고리즘과 salt를 함께 적은 해시 문자열(SHA-512 해시 등)이 들어가고, 날짜 칸(`20809`)은 1970-01-01부터 센 일수다. `20809`이 2026-12-22에 해당한다.

## 2단계 — useradd는 login.defs에서 기본값을 받아 세 파일에 쓴다

`useradd`는 `/etc/login.defs`에서 다음 항목을 읽는다(login.defs(5) 매뉴얼의 useradd 관련 항목).

| 항목 | 기본값(매뉴얼 기준) | 새 계정에서 하는 일 |
| --- | --- | --- |
| `UID_MIN` / `UID_MAX` | 1000 / 60000 | 일반 사용자 UID의 시작과 끝을 정한다 |
| `SYS_UID_MIN` / `SYS_UID_MAX` | 101 / UID_MIN−1 | 시스템 계정 UID 범위 |
| `GID_MIN` / `GID_MAX` | 1000 / 60000 | 일반 그룹 GID 범위 |
| `PASS_MAX_DAYS` | 배포판 파일에 따라 다름(보통 99999) | `/etc/shadow` 5번째 칸(최대 사용 기간) |
| `PASS_MIN_DAYS` | 보통 0 | `/etc/shadow` 4번째 칸(최소 사용 기간) |
| `PASS_WARN_AGE` | 보통 7 | `/etc/shadow` 6번째 칸(만료 전 경고일) |
| `CREATE_HOME` | — | 홈 디렉터리를 만들지 여부 |
| `UMASK` | 022 | 홈 디렉터리의 기본 마스크 |

그래서 `useradd kdim` 뒤에 세 파일에는 예를 들어 이런 줄이 생긴다.

```text
/etc/passwd : kdim:x:1001:1001::/home/kdim:/bin/bash
/etc/shadow : kdim:$6$...:20809:0:99999:7:::
/etc/group  : kdim:x:1001:
```

새 계정의 UID는 `UID_MIN` 이상에서 아직 쓰지 않은 첫 번호(`1001`)로 잡히고, 대부분 배포판이 shipped하는 `login.defs`의 `PASS_MAX_DAYS 99999`·`PASS_MIN_DAYS 0`·`PASS_WARN_AGE 7`이 순서대로 5·4·6번째 칸에 들어간다. UID_MIN·UID_MAX의 매뉴얼 기본값은 1000·60000이다.

::: formula
$$\underbrace{\text{/etc/login.defs}}_{\text{규칙 (기본값)}} \;\xrightarrow{\;\text{useradd}\;\text{가 읽음}}\; \underbrace{\text{/etc/passwd · /etc/shadow · /etc/group}}_{\text{계정별 실제 값}}$$
규칙은 **계정을 만들 때 한 번** 복사된다. 그래서 같은 파일이 "설정 파일"로 보이지만, 담고 있는 것은 사람별 데이터가 아니라 **기본값**이다.
:::

## 3단계 — 함정이 숨는 네 곳

::: trap "계정 정보"라는 말만 보고 /etc/passwd를 고른다
문제가 묻는 것은 이름·UID 같은 **계정별 값**이 아니라 "UID **범위**", "패스워드 사용 기간의 **기본 정책**"이다. 범위와 기본값은 사람 한 명의 데이터가 아니라 **규칙**이므로 `/etc/login.defs`다. `/etc/passwd`는 이미 만들어진 계정의 한 줄을 담는 곳이다.
:::

::: trap /etc/shadow도 패스워드 만료 정보를 담지만
`/etc/shadow`의 4·5·6번째 칸이 최소·최대 사용 기간과 경고일이다. 하지만 그 값은 **계정별 실제 값**이고, 파일을 읽을 수 있는 것도 root뿐이다. "계정을 만들 때 적용할 기본 정책을 설정하는 파일"이면 `login.defs`가 먼저다. `chage`로 특정 계정의 값을 바꾸는 것과 역할이 다르다.
:::

::: trap /etc/group과 헷갈린다
`/etc/group`은 그룹 이름·GID·구성원 목록을 담는다. UID 범위나 패스워드 기간은 이 파일에 없다.
:::

::: trap "login.defs를 고치면 기존 계정도 바뀐다"는 오해
매뉴얼은 `PASS_MAX_DAYS`·`PASS_MIN_DAYS`·`PASS_WARN_AGE`가 **계정을 만드는 시점에만** 쓰이며, 이 설정을 바꿔도 이미 존재하는 계정에는 영향이 없다고 못 박는다. 이미 만든 계정은 `chage -M 60 kdim`처럼 계정별로 바꾼다.
:::

::: note UID 0과 시스템 계정
UID 0은 root다. 일반 사용자 계정에는 `UID_MIN`~`UID_MAX` 범위가 쓰이고, 대개 1000 미만 ~ 100은 예약되어 있으며 `SYS_UID_MIN`(기본 101)부터 `UID_MIN−1`까지가 시스템 계정 몫이다. 배포판이 shipped하는 파일은 이 값을 `UID_MIN 1000`처럼 직접 적어 둔다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 무엇을 담는 파일인가 | 판정 |
| --- | --- | --- |
| ① /etc/passwd | 계정 정보(이름·UID·GID·홈·셸)의 실제 값 | **X** |
| ② /etc/shadow | 계정별 패스워드 해시와 만료 정보 — root 전용 | **X** |
| ③ /etc/group | 그룹 이름·GID·구성원 | **X** |
| ④ **/etc/login.defs** | **계정 생성 기본 정책** — UID 범위, PASS_* 기간 등 | **O** → **정답** |

"UID 범위"와 "계정 생성 기본 정책"이라는 문구가 결정적이다. 정답은 ④ `/etc/login.defs`.

::: note 한 줄 판별
**"사람별 값은 passwd·shadow·group / 만들 때 채우는 기본값 규칙은 login.defs."**
:::
:::

::: practice 같은 함정, 다른 옷
관리자가 `/etc/login.defs`의 `PASS_MAX_DAYS` 값을 90에서 60으로 고쳤다. 이미 만들어 둔 계정 `kdim`에 나타나는 변화로 옳은 것은?

::: choices
kdim의 패스워드가 즉시 만료되어 다음 로그인 때 바꿔야 한다
kdim의 /etc/shadow 최대 사용 기간 칸이 60으로 자동 갱신된다
이미 만든 계정에는 영향이 없어 kdim의 값은 그대로이고, 바꾸려면 chage -M 60 kdim을 실행해야 한다
kdim 계정이 비활성화되고 다시 활성화하려면 usermod -U kdim이 필요하다
:::

::: answer 정답 3번 · 풀이
**이미 만든 계정에는 영향이 없어 kdim의 값은 그대로이고, 바꾸려면 `chage -M 60 kdim`을 실행해야 한다.**

`/etc/login.defs`의 `PASS_MAX_DAYS`·`PASS_MIN_DAYS`·`PASS_WARN_AGE`는 **계정을 만들 때만** 쓰인다. 만드는 시점에 `/etc/shadow`의 해당 칸으로 복사되고, 그 뒤에는 이 파일을 고쳐도 기존 계정의 칸은 바뀌지 않는다. 기존 계정의 최대 사용 기간은 `chage -M`으로 그 계정에 직접 지정한다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 즉시 만료되어 바꿔야 한다 | X | login.defs 변경은 기존 계정의 만료일을 건드리지 않는다 |
| ② /etc/shadow 칸이 자동 갱신된다 | X | 기존 계정에는 영향이 없다 |
| ③ **영향 없음 — chage -M 60 kdim으로 바꾼다** | **O** | 계정 생성 시점에만 쓰이는 기본값이고, 기존 계정은 chage로 다룬다 |
| ④ 계정 비활성화·usermod -U | X | PASS_MAX_DAYS 변경과 계정 잠금은 다른 일이다 |

| 바꾸고 싶은 대상 | 어디에 있나 | 무엇으로 바꾸나 |
| --- | --- | --- |
| 앞으로 만들 계정의 기본값 | `/etc/login.defs` | 파일 편집 |
| 이미 만든 계정의 패스워드 수명 | `/etc/shadow` | `chage` |

::: note 함께 보기
- [「패스워드의 수명을 한 줄로 그린다 — chage 옵션 다섯 글자와 /etc/shadow의 칸」](/posts/2026-12-20-chage-password-aging/) — 계정별 패스워드 기간을 바꾸는 명령
- [「-rwsr-xr-x의 s는 신분을 바꾼다 — setuid와 유효 사용자 ID」](/posts/2026-12-16-setuid-effective-uid/) — root만 읽는 /etc/shadow와 passwd 명령의 setuid
:::

::: note 출처
2026년 4회 정보보안기사 복원 기출에서 다룬 리눅스 계정 정보 파일(login.defs) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다. `/etc/login.defs` 항목 이름과 기본값·적용 시점은 shadow-utils의 login.defs(5) 매뉴얼로 확인했습니다.
:::
:::
:::
