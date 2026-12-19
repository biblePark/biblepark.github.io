---
title: "패스워드의 수명을 한 줄로 그린다 — chage 옵션 다섯 글자와 /etc/shadow의 칸"
date: 2026-12-20
category: security
tags: [chage, 계정 정책, 패스워드 만료, /etc/shadow, 리눅스]
summary: "리눅스에서 패스워드의 최소·최대 사용 기간, 만료 전 경고, 만료 후 유예, 계정 만료일을 다루는 명령이 chage다. '최대 사용 기간'은 -M(MAX days). 비슷하게 생긴 -m·-W·-I·-E·-d가 수명 타임라인의 어느 지점을 가리키는지, 그 값이 /etc/shadow의 어느 칸에 들어가는지 한 줄 위에 올려 놓고 정리한다."
difficulty: 하
answer: 1
practice_answer: 2
---

::: problem 기출 변형 · 1과목 시스템 보안
리눅스에서 `chage` 명령으로 계정의 **패스워드 최대 사용 기간**을 지정할 때 사용하는 옵션은?

::: choices
-M
-m
-W
-E
:::
:::

::: diagram 패스워드 하나의 수명 — 다섯 지점을 옵션 하나씩이 맡는다
왼쪽 끝 **마지막 변경일**에서 출발해, `-m`이 **최소 사용 기간**(이 전에는 바꿀 수 없다), `-M`이 **최대 사용 기간**(여기서 패스워드가 만료된다), `-W`가 만료 **전** 경고 시작 지점, `-I`가 만료 **후** 계정이 비활성화되기까지의 유예 기간을 가리킨다. `-E`는 이 수명선 위가 아니라 아예 **날짜로 직접 지정하는 계정 만료일**이다.

<figure class="fig">
<svg viewBox="0 0 760 500" role="img" aria-labelledby="chg-t">
  <title id="chg-t">패스워드 수명 타임라인 도해. 마지막 변경일 2022년 1월 8일에서 출발해 최소 사용 기간 -m 7일, 만료 14일 전 경고 -W, 최대 사용 기간 -M 90일인 2022년 4월 8일에 패스워드가 만료되고, 만료 후 30일인 -I 지점인 5월 8일에 계정이 비활성화된다. 계정 만료일 -E는 날짜로 직접 지정하는 별개의 값이다.</title>
  <defs>
    <marker id="chg-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <radialGradient id="chg-glow" cx="50%" cy="8%" r="78%">
      <stop offset="0%" stop-color="#fc6255" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#fc6255" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="500" fill="url(#chg-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#ff9b91;font-size:11px">패스워드 하나의 수명 — 다섯 지점을 chage 옵션 하나씩이 맡는다</text>
  <rect x="90" y="210" width="80" height="26" rx="5" fill="#fc6255" fill-opacity="0.12" stroke="#fc6255" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="130" y="227" text-anchor="middle" style="fill:#ff9b91;font-size:9px">변경 금지</text>
  <rect x="170" y="210" width="280" height="26" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="310" y="227" text-anchor="middle" style="fill:#b9dcab;font-size:9.5px">정상 사용 기간</text>
  <rect x="450" y="210" width="130" height="26" fill="#f4d03f" fill-opacity="0.14" stroke="#f4d03f" stroke-opacity="0.7" stroke-width="1.2"/>
  <text x="515" y="227" text-anchor="middle" style="fill:#f7e39a;font-size:9.5px">경고</text>
  <rect x="580" y="210" width="100" height="26" rx="5" fill="#c58af9" fill-opacity="0.12" stroke="#c58af9" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="630" y="227" text-anchor="middle" style="fill:#dcc4f7;font-size:9px">만료 후 유예</text>
  <line x1="90" y1="196" x2="90" y2="250" stroke="#c3ccdf" stroke-width="1.4"/>
  <line x1="170" y1="182" x2="170" y2="250" stroke="#fc6255" stroke-width="1.4"/>
  <line x1="450" y1="182" x2="450" y2="250" stroke="#f4d03f" stroke-width="1.4" stroke-dasharray="4 3"/>
  <line x1="580" y1="146" x2="580" y2="250" stroke="#fc6255" stroke-width="1.6"/>
  <line x1="680" y1="196" x2="680" y2="250" stroke="#c58af9" stroke-width="1.4"/>
  <circle cx="90" cy="223" r="4" fill="#c3ccdf"/>
  <circle cx="170" cy="223" r="4" fill="#fc6255"/>
  <circle cx="450" cy="223" r="4" fill="#f4d03f"/>
  <circle cx="580" cy="223" r="5" fill="#fc6255"/>
  <circle cx="680" cy="223" r="4" fill="#c58af9"/>
  <text x="90" y="270" text-anchor="middle" style="fill:#c3ccdf;font-size:10.5px;font-weight:700">마지막 변경 (-d)</text>
  <text x="90" y="286" text-anchor="middle" style="fill:#7c8aa8;font-size:9px">2022-01-08 · shadow 3</text>
  <text x="170" y="158" text-anchor="middle" style="fill:#ff9b91;font-size:10.5px;font-weight:700">최소 사용 (-m = 7일)</text>
  <text x="170" y="174" text-anchor="middle" style="fill:#7c8aa8;font-size:9px">이 전에는 변경할 수 없다</text>
  <text x="450" y="118" text-anchor="middle" style="fill:#f7e39a;font-size:10.5px;font-weight:700">만료 전 경고 (-W = 14일)</text>
  <text x="450" y="134" text-anchor="middle" style="fill:#7c8aa8;font-size:9px">만료 14일 전부터 경고한다</text>
  <text x="592" y="118" text-anchor="middle" style="fill:#ff9b91;font-size:10.5px;font-weight:700">최대 사용 (-M = 90일)</text>
  <text x="592" y="134" text-anchor="middle" style="fill:#7c8aa8;font-size:9px">→ 2022-04-08 패스워드 만료</text>
  <text x="740" y="270" text-anchor="end" style="fill:#dcc4f7;font-size:10.5px;font-weight:700">만료 후 유예 (-I = 30일)</text>
  <text x="740" y="286" text-anchor="end" style="fill:#7c8aa8;font-size:9px">→ 2022-05-08 계정 비활성</text>
  <rect x="40" y="304" width="680" height="28" rx="6" fill="#7c8aa8" fill-opacity="0.07" stroke="#7c8aa8" stroke-opacity="0.4" stroke-width="1"/>
  <text x="380" y="322" text-anchor="middle" style="fill:#c3ccdf;font-size:9.5px">/etc/shadow 필드  3 = 마지막 변경 · 4 = 최소 · 5 = 최대 · 6 = 경고 · 7 = 비활성 · 8 = 계정 만료(-E)</text>
  <rect x="20" y="356" width="232" height="90" rx="10" fill="#fc6255" fill-opacity="0.07" stroke="#fc6255" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="34" y="378" style="fill:#ff9b91;font-size:11.5px;font-weight:700">① 소문자 m, 대문자 M</text>
  <text x="34" y="400" style="fill:#c3ccdf;font-size:9.5px">-m 은 최소(min) 사용 일수</text>
  <text x="34" y="416" style="fill:#c3ccdf;font-size:9.5px">-M 은 최대(max) 사용 일수</text>
  <text x="34" y="434" style="fill:#9fb0c8;font-size:9.5px">→ 최대 사용 기간 = -M</text>
  <rect x="264" y="356" width="232" height="90" rx="10" fill="#f4d03f" fill-opacity="0.07" stroke="#f4d03f" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="278" y="378" style="fill:#f7e39a;font-size:11.5px;font-weight:700">② -W 는 만료 '전' 경고</text>
  <text x="278" y="400" style="fill:#c3ccdf;font-size:9.5px">-W 는 만료 전 경고 일수</text>
  <text x="278" y="416" style="fill:#c3ccdf;font-size:9.5px">-I 는 만료 후 계정 비활성 유예</text>
  <text x="278" y="434" style="fill:#9fb0c8;font-size:9.5px">→ 만료를 늦추는 옵션이 아니다</text>
  <rect x="508" y="356" width="232" height="90" rx="10" fill="#c58af9" fill-opacity="0.07" stroke="#c58af9" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="522" y="378" style="fill:#dcc4f7;font-size:11.5px;font-weight:700">③ -E 는 계정 만료일</text>
  <text x="522" y="400" style="fill:#c3ccdf;font-size:9.5px">패스워드 만료(-M)와 별개</text>
  <text x="522" y="416" style="fill:#c3ccdf;font-size:9.5px">날짜(YYYY-MM-DD)를 직접 지정</text>
  <text x="522" y="434" style="fill:#9fb0c8;font-size:9.5px">→ 예: chage -E 2052-02-20</text>
  <text x="380" y="484" text-anchor="middle" style="fill:#7c8aa8;font-size:10.5px">정답 ① -M — chage -l 의 'Maximum number of days between password change' 줄이 그 값이다</text>
</svg>
<figcaption>그림 1 — 수명선 위에서 옵션 다섯 개는 각자 다른 지점을 가리킨다. 문제가 물은 <b>최대 사용 기간</b>은 만료 지점의 <b>-M</b>이다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#fc6255"></i><b>-m · -M</b> 최소 사용 기간(작은 m)과 최대 사용 기간(큰 M).</li>
<li><i style="--c:#f4d03f"></i><b>-W</b> 패스워드가 만료되기 전에 경고를 보여 주는 일수.</li>
<li><i style="--c:#c58af9"></i><b>-I</b> 만료된 뒤 계정이 비활성화되기까지의 유예 일수.</li>
</ul>

그림 1의 막대 위에 적힌 값을 그대로 옮기면 `/etc/shadow`의 한 줄이 된다. 마지막 변경일 `19000`(2022-01-08), 최소 `7`, 최대 `90`, 경고 `14`, 비활성 `30`. `chage -l testuser`로 확인한 출력에서 "Maximum number of days between password change : 90" 줄이 바로 `-M`이 정한 값이다.
:::

::: explain 네 단계로 따라가기
## 1단계 — chage 옵션을 한 표에 놓는다

`chage`는 **change age**의 줄임으로, 계정의 패스워드 수명 정보를 바꾸거나 조회하는 명령이다. 옵션 글자가 비슷해서 서로 섞이기 쉽다.

| 옵션 | 긴 이름 | 뜻 | `/etc/shadow` 필드 |
| --- | --- | --- | --- |
| `-d` | `--lastday` | 마지막 패스워드 변경일 | 3 |
| `-m` | `--mindays` | 패스워드 **최소** 사용 일수 — 이 기간 전에는 변경 불가 | 4 |
| **`-M`** | **`--maxdays`** | 패스워드 **최대** 사용 일수 — 이 기간이 지나면 만료 | 5 |
| `-W` | `--warndays` | 만료 **전** 경고 일수 | 6 |
| `-I` | `--inactive` | 만료 **후** 계정 비활성까지의 유예 일수 | 7 |
| `-E` | `--expiredate` | **계정** 만료일 (날짜 직접 지정) | 8 |
| `-l` | `--list` | 현재 설정 출력 | — |

`chage --help` 출력에서도 `-M, --maxdays MAX_DAYS` 는 "set maximum number of days before password change to MAX_DAYS"로, `-m, --mindays MIN_DAYS` 는 최소 일수로 나뉘어 나온다.

## 2단계 — /etc/shadow 한 줄과 chage -l 출력을 맞춰 본다

`/etc/shadow`의 한 줄은 콜론으로 구분된 칸이다. 세 번째 칸부터가 수명 정보다.

```text
testuser:$6$…:19000:7:90:14:30:30000:
               ↑3   ↑4 ↑5 ↑6 ↑7  ↑8
               |    |  |  |  |   └ 계정 만료일 (-E) = 30000일째 = 2052-02-20
               |    |  |  |  └──── 계정 비활성 유예 (-I) = 30일
               |    |  |  └─────── 만료 전 경고 (-W) = 14일
               |    |  └────────── 최대 사용 기간 (-M) = 90일
               |    └───────────── 최소 사용 기간 (-m) = 7일
               └────────────────── 마지막 변경일 (-d) = 19000일째 = 2022-01-08
```

이 값을 그대로 `chage -l` 로 읽으면 이렇게 나온다.

```text
Last password change                                    : Jan 08, 2022
Password expires                                        : Apr 08, 2022
Password inactive                                       : May 08, 2022
Account expires                                         : Feb 20, 2052
Minimum number of days between password change          : 7
Maximum number of days between password change          : 90
Number of days of warning before password expires       : 14
```

날짜를 계산해 보면 칸끼리 정확히 맞물린다.

::: formula
$$\text{만료일} = 19000 + 90 = 19090 \;\rightarrow\; \text{2022-04-08},\qquad \text{비활성일} = 19090 + 30 = 19120 \;\rightarrow\; \text{2022-05-08}$$

$$ \text{경고 시작일} = 19000 + (90 - 14) = 19076 \;\rightarrow\; \text{2022-03-25} $$
:::

- `-M 90` → 마지막 변경일에서 90일 뒤가 패스워드 만료일이다.
- `-W 14` → 만료일 **14일 전**(2022-03-25)부터 사용자에게 경고를 보여 준다. 만료일을 늦추는 값이 아니다.
- `-I 30` → 만료일에서 다시 30일이 지난 2022-05-08에 계정이 비활성화된다.
- `-E 2052-02-20` → 패스워드 수명과 상관없이 **그 날짜**에 계정 자체가 만료된다. 이 값은 마지막 변경일 기준으로 계산하지 않고 날짜로 직접 받는다.

::: note 실제로 쓰는 모습
```bash
sudo chage -m 7 -M 90 -W 14 -I 30 -E 2052-02-20 testuser
chage -l testuser          # 설정 확인
```
새 계정의 기본값은 `/etc/login.defs`의 `PASS_MAX_DAYS`·`PASS_MIN_DAYS`·`PASS_WARN_AGE`로 정해 두고, 특정 계정만 `chage`로 따로 바꾼다. `chage -d 0 user` 는 마지막 변경일을 0으로 만들어 **다음 로그인 때 패스워드를 바꾸게** 한다.
:::

## 3단계 — 함정이 숨는 세 곳

::: trap -m은 최소, -M은 최대다
소문자 `m`은 **minimum**(최소), 대문자 `M`은 **maximum**(최대)이다. "최대 사용 기간"을 묻는데 `-m`을 고르면, 실제로는 "이 기간이 지나야 바꿀 수 있다"는 최소 대기 기간을 설정하게 된다. 두 글자의 크기 순서대로 외우면 헷갈리지 않는다 — 작은 m이 최소, 큰 M이 최대.
:::

::: trap -E는 패스워드 만료일이 아니라 계정 만료일
`-M`이 정하는 `Password expires`(패스워드 만료일)와 `-E`가 정하는 `Account expires`(계정 만료일)는 서로 다른 값이다. `-E`는 날짜를 직접 넣는 절대 날짜이고, `-M`은 마지막 변경일에서 세는 상대 일수다. `chage -l` 출력에서도 두 줄이 따로 나온다.
:::

::: trap 만료 '전'은 -W, 만료 '후'는 -I
`-W`는 만료되기 전에 경고를 시작하는 일수, `-I`는 만료된 뒤 계정을 비활성화하기까지의 유예 일수다. 그림 1에서 `-W`는 노란 경고 구간(만료 지점의 왼쪽), `-I`는 보라색 유예 구간(만료 지점의 오른쪽)에 놓인다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 뜻 | 판정 |
| --- | --- | --- |
| ① **`-M`** | `--maxdays`, 패스워드 **최대** 사용 일수 | **O** → **정답** |
| ② `-m` | `--mindays`, 패스워드 최소 사용 일수 | **X** |
| ③ `-W` | `--warndays`, 만료 전 경고 일수 | **X** |
| ④ `-E` | `--expiredate`, 계정 만료일 | **X** |

문제의 "패스워드 최대 사용 기간"은 만료 지점을 정하는 `-M` 하나뿐이다. ③ `-W`는 만료 전 경고라서, "경고 일수"라는 말이 빠진 이 문제의 답이 될 수 없다.

::: note 한 줄 판별
**"작은 m 최소 / 큰 M 최대 / W 만료 전 경고 / I 만료 후 유예 / E 계정 만료일."**
:::
:::

::: practice 같은 함정, 다른 옷
리눅스에서 패스워드가 만료되기 **전에** 사용자에게 경고 메시지를 보여 주기 시작할 일수를 지정하는 `chage` 옵션은?

::: choices
`-m`
`-W`
`-I`
`-E`
:::

::: answer 정답 2번 · 풀이
**`-W` (`--warndays`)** — 패스워드 만료 **전** 경고 일수를 지정한다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① `-m` | X | 패스워드 **최소** 사용 일수 |
| ② **`-W`** | **O** | 만료 전 경고를 시작할 일수 (`Number of days of warning before password expires`) |
| ③ `-I` | X | 만료 **후** 계정 비활성까지의 유예 일수 |
| ④ `-E` | X | 계정 만료일 (날짜 직접 지정) |

시간 순서로 나열하면 `-m`(최소) → `-W`(경고 시작) → `-M`(만료) → `-I`(비활성) → `-E`(계정 만료일, 절대 날짜)다. `-W`는 만료 지점의 **왼쪽**, `-I`는 **오른쪽**에 있다는 위치를 기억하면 만료 전·후를 바꿔 놓은 보기에 넘어가지 않는다.

| 옵션 | 만료와의 관계 | 단위 |
| --- | --- | --- |
| `-m` | 변경 가능해지기까지의 최소 기간 | 일수 |
| `-W` | 만료 **전** 경고 | 일수 |
| `-M` | 만료 지점 | 일수 |
| `-I` | 만료 **후** 비활성 유예 | 일수 |
| `-E` | 계정 만료일 | 날짜 |
:::

::: note 출처
2026년 2회 정보보안기사 복원 기출에서 다룬 리눅스 계정 정책(`chage`) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표는 새로 만들었습니다. `chage --help` 출력과 임시 `/etc/shadow` 파일에 대한 `chage -l` 출력으로 옵션과 필드 대응, 날짜 계산을 확인했습니다.
:::
:::
