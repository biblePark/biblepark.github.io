---
title: "-rwsr-xr-x의 s는 신분을 바꾼다 — setuid와 유효 사용자 ID"
date: 2026-12-16
category: security
tags: [setuid, 특수 권한, euid, 리눅스]
summary: "passwd 명령은 누구나 실행하지만 /etc/shadow는 root만 고칠 수 있다. 그 모순을 메우는 것이 setuid다. 권한이 아니라 실행 중의 신분(euid)을 바꾸는 이 비트를, euid가 계단처럼 오르내리는 그림으로 보고 s·S·t의 표기와 setgid·sticky의 함정까지 정리한다."
difficulty: 중
answer: 2
practice_answer: 1
---

::: problem 기출 변형 · 1과목 시스템 보안
관리자가 계정을 만들고, 일반 사용자 `user1` 이 로그인한 셸에서 다음 파일을 확인했다.

```bash
$ ls -l /usr/bin/passwd
-rwsr-xr-x 1 root root 118168 Apr 19  2025 /usr/bin/passwd
```

**이 파일에 대한 설명으로 옳은 것은?**

::: choices
소유자만 실행할 수 있고, 실행 중에도 euid는 실행한 사용자의 것으로 유지된다
실행하는 모든 사용자가 실행하는 동안 euid 0(root)으로 동작하므로, root만 쓸 수 있는 /etc/shadow를 갱신할 수 있다
파일 소유 그룹에 속한 사용자만 소유 그룹의 권한으로 실행할 수 있다
이 파일이 들어 있는 디렉터리에서는 파일 소유자만 파일을 삭제할 수 있다
:::
:::

::: diagram euid가 계단처럼 오르는 순간
`-rwsr-xr-x` 의 소유자 자리 `rws` 에는 `x` 대신 `s` 가 들어 있다. 이것이 **setuid** 다. setuid가 붙은 파일을 실행하면, 커널은 프로세스의 **유효 사용자 ID(euid)** 를 파일 소유자의 것으로 바꿔 준다. 권한을 더 주는 것이 아니라, 실행하는 동안만 **다른 사람의 신분을 빌려주는** 것이다.

<figure class="fig">
<svg viewBox="0 0 760 360" role="img" aria-labelledby="su-t">
  <title id="su-t">user1이 passwd를 실행하면 euid가 1001에서 0으로 올라갔다가 종료 시 되돌아오는 흐름과, 그동안 root 권한 경계를 넘는 모습.</title>
  <defs>
    <marker id="su-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <radialGradient id="su-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fc6255" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#fc6255" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect x="0" y="0" width="760" height="360" fill="url(#su-glow)" opacity="0.6"/>

  <g class="region">
    <rect x="30" y="36" width="300" height="44" rx="9" fill="#58c4dd" fill-opacity="0.12" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.3"/>
    <rect x="30" y="118" width="300" height="44" rx="9" fill="#fc6255" fill-opacity="0.14" stroke="#fc6255" stroke-opacity="0.6" stroke-width="1.4"/>
    <rect x="30" y="190" width="300" height="44" rx="9" fill="#fc6255" fill-opacity="0.1" stroke="#fc6255" stroke-opacity="0.45" stroke-width="1.3"/>
    <rect x="30" y="262" width="300" height="44" rx="9" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.3" stroke-width="1.3"/>
  </g>

  <text x="180" y="63" text-anchor="middle" style="fill:#9fe4f5;font-size:12.5px">user1 이 passwd 실행 (uid 1001)</text>
  <text x="180" y="145" text-anchor="middle" style="fill:#ff9b91;font-size:12.5px">커널: euid ← 파일 소유자(0)</text>
  <text x="180" y="217" text-anchor="middle" style="fill:#ff9b91;font-size:12.5px">passwd · euid 0 으로 /etc/shadow 갱신</text>
  <text x="180" y="289" text-anchor="middle" style="fill:#9fe4f5;font-size:12.5px">종료 · euid 0 폐기, uid 1001로 복귀</text>

  <line x1="180" y1="80" x2="180" y2="116" stroke="#7c8aa8" stroke-width="1.4" marker-end="url(#su-ar)"/>
  <line x1="180" y1="162" x2="180" y2="188" stroke="#7c8aa8" stroke-width="1.4" marker-end="url(#su-ar)"/>
  <line x1="180" y1="234" x2="180" y2="260" stroke="#7c8aa8" stroke-width="1.4" marker-end="url(#su-ar)"/>

  <line x1="18" y1="99" x2="342" y2="99" stroke="#fc6255" stroke-opacity="0.45" stroke-width="1.2" stroke-dasharray="5 5"/>
  <text x="30" y="112" style="fill:#c98d86;font-size:9.5px">root 권한 경계</text>

  <text x="585" y="36" text-anchor="middle" style="fill:#8fd8ea;font-size:11.5px">euid는 실행 동안만 0</text>

  <line x1="440" y1="60" x2="440" y2="300" stroke="#7c8aa8" stroke-width="1.4"/>
  <line x1="440" y1="300" x2="730" y2="300" stroke="#7c8aa8" stroke-width="1.4"/>
  <line x1="440" y1="120" x2="730" y2="120" stroke="#4a5872" stroke-width="1" stroke-dasharray="4 6"/>
  <line x1="440" y1="300" x2="730" y2="300" stroke="#4a5872" stroke-width="1" stroke-dasharray="4 6"/>

  <text x="432" y="124" text-anchor="end" style="fill:#ff9b91;font-size:10px">0 (root)</text>
  <text x="432" y="304" text-anchor="end" style="fill:#9fe4f5;font-size:10px">1001</text>
  <text x="452" y="72" style="fill:#7c8aa8;font-size:10px">euid</text>

  <path d="M440,300 L500,300 L500,120 L660,120 L660,300 L730,300"
        fill="none" stroke="#fc6255" stroke-width="2.2" stroke-linejoin="round"/>
  <path d="M500,120 L660,120 L660,300 L500,300 Z" fill="#fc6255" fill-opacity="0.08" stroke="none"/>

  <text x="582" y="148" text-anchor="middle" style="fill:#c98d86;font-size:10px">/etc/shadow를 고치는 구간</text>
  <text x="470" y="322" text-anchor="middle" style="fill:#7c8aa8;font-size:10px">실행</text>
  <text x="695" y="322" text-anchor="middle" style="fill:#7c8aa8;font-size:10px">종료</text>
</svg>
<figcaption>그림 1 — setuid는 실행 순간에 euid를 올리고, 프로세스가 끝나면 함께 사라진다.</figcaption>
</figure>

왼쪽 흐름에서 두 번째 칸, **커널이 euid를 0으로 바꾸는 지점**이 이 문제의 정답이다. 실행하는 사람이 누구든 euid는 파일 소유자인 root가 되고, 그동안 `/etc/shadow` 에 쓸 수 있다. 1번처럼 "euid는 그대로"라고 하면 `s` 비트가 아무 일도 하지 않는 셈이고, 3번은 setuid가 아니라 **setgid** 의 설명이다.
:::

::: explain 네 단계로 따라가기
## 1단계 — `rwx` 세 자리 옆의 네 번째 자리

권한은 8진수 **네 자리**로 쓴다. 흔히 보는 `755` 는 사실 `0755` 이고, 맨 앞자리가 특수 권한 자리다. `chmod` 에 세 자리만 주면 이 자리는 0으로 남는다.

| 맨 앞자리 값 | 비트 | 이름 | 붙는 자리 |
| --- | --- | --- | --- |
| 4 | setuid | 실행 중 euid를 소유자로 | 소유자 `x` 자리 |
| 2 | setgid | 실행 중 egid를 소유 그룹으로 | 그룹 `x` 자리 |
| 1 | sticky | 삭제 권한 제한 | 기타 `x` 자리 |

값은 더해서 쓴다. `4755` 는 setuid, `2755` 는 setgid, `1777` 은 sticky, `6755` 는 setuid와 setgid를 함께 켠 것이다.

## 2단계 — setuid가 바꾸는 것은 권한이 아니라 신분

리눅스 프로세스에는 사용자 ID가 여러 개 있다.

| ID | 뜻 |
| --- | --- |
| ruid (real uid) | 실제 로그인한 사용자. 바뀌지 않는다 |
| euid (effective uid) | 권한 검사에 쓰이는 신분. setuid가 바꾸는 값 |
| suid (saved uid) | 되돌아올 euid를 기억하는 자리 |

파일을 열거나 쓸 때 커널이 보는 것은 **euid** 다. 그래서 euid만 root가 되면 root 권한 검사를 통과한다. `passwd` 가 필요한 이유가 여기에 있다. 비밀번호 해시는 보통 `/etc/shadow` 에 있고 이 파일은 root만 읽고 쓸 수 있다(배포판에 따라 `root:shadow`, `640`). 일반 사용자가 자기 비밀번호를 바꾸려면 root 권한이 잠깐 필요한데, 그 잠깐을 제공하는 장치가 setuid다.

::: note setuid는 "실행하는 사람"을 바꾸지 않는다
`user1` 이 실행한 프로세스의 ruid는 끝까지 1001이다. 바뀌는 것은 euid뿐이고, 프로그램이 끝나면 euid도 함께 사라진다. 그래서 setuid 프로그램은 **자기가 무엇을 해야 하는지 정확히 아는 프로그램**이어야 한다. `passwd` 는 자기 계정의 비밀번호만 바꾸도록, `su` 는 인증에 성공한 사람만 셸을 얻도록 스스로 검사한다.
:::

## 3단계 — `s` 와 `S` 는 실행 비트의 유무다

`ls -l` 은 특수 비트를 소문자로 보여 준다. 단, **실행 비트가 함께 켜져 있을 때만** 소문자다. 실행 권한이 없으면 대문자로 바뀐다.

| 8진수 | `ls -l` 표시 | 읽는 법 |
| --- | --- | --- |
| 4755 | `-rwsr-xr-x` | setuid + 소유자 실행 → 실행하면 euid 상승 |
| 4644 | `-rwSr--r--` | setuid만 있고 실행 권한 없음 → **아무 효과 없음** |
| 2755 | `-rwxr-sr-x` | setgid + 그룹 실행 |
| 1777 | `drwxrwxrwt` (디렉터리) | sticky |

`4644` 처럼 대문자 `S` 가 뜨면 "setuid가 걸려 있다"는 표시일 뿐 실제로는 실행할 수 없으니 의미가 없다. 시험에서 `S` 를 정답으로 고르게 만드는 보기가 나오면 이 지점을 노린 것이다.

## 4단계 — 세 비트는 붙는 자리가 다르다

<div class="fig-grid">
<figure class="mini is-active">
<svg viewBox="0 0 200 120" role="img" aria-label="setuid 4755, 표시는 -rwsr-xr-x, 소유자 권한으로 실행">
  <text x="100" y="24" text-anchor="middle" style="font-size:10px;fill:#8b9ab3">setuid · 4755</text>
  <text x="100" y="54" text-anchor="middle" style="font-size:12.5px;fill:#c3ccdf">-rw<tspan style="fill:#fc6255;font-weight:700">s</tspan>r-xr-x</text>
  <text x="100" y="80" text-anchor="middle" style="font-size:9.5px;fill:#8b9ab3">파일 소유자 권한으로</text>
  <text x="100" y="96" text-anchor="middle" style="font-size:9.5px;fill:#8b9ab3">실행된다</text>
</svg>
<figcaption>파일 · 4755</figcaption>
</figure>
<figure class="mini">
<svg viewBox="0 0 200 120" role="img" aria-label="setgid 2755, 표시는 -rwxr-sr-x, 소유 그룹 권한으로 실행">
  <text x="100" y="24" text-anchor="middle" style="font-size:10px;fill:#8b9ab3">setgid · 2755</text>
  <text x="100" y="54" text-anchor="middle" style="font-size:12.5px;fill:#c3ccdf">-rwxr-<tspan style="fill:#f4d03f;font-weight:700">s</tspan>r-x</text>
  <text x="100" y="80" text-anchor="middle" style="font-size:9.5px;fill:#8b9ab3">소유 그룹 권한으로</text>
  <text x="100" y="96" text-anchor="middle" style="font-size:9.5px;fill:#8b9ab3">실행된다</text>
</svg>
<figcaption>파일 · 2755</figcaption>
</figure>
<figure class="mini">
<svg viewBox="0 0 200 120" role="img" aria-label="setgid 디렉터리 2775, 표시는 drwxrwsr-x, 새 파일이 그룹을 물려받는다">
  <text x="100" y="24" text-anchor="middle" style="font-size:10px;fill:#8b9ab3">setgid 디렉터리 · 2775</text>
  <text x="100" y="54" text-anchor="middle" style="font-size:12.5px;fill:#c3ccdf">drwxrw<tspan style="fill:#f4d03f;font-weight:700">s</tspan>r-x</text>
  <text x="100" y="80" text-anchor="middle" style="font-size:9.5px;fill:#8b9ab3">새로 만든 파일이</text>
  <text x="100" y="96" text-anchor="middle" style="font-size:9.5px;fill:#8b9ab3">그룹을 물려받는다</text>
</svg>
<figcaption>디렉터리 · 2775</figcaption>
</figure>
<figure class="mini">
<svg viewBox="0 0 200 120" role="img" aria-label="sticky 1777, 표시는 drwxrwxrwt, 자기 파일만 삭제할 수 있다">
  <text x="100" y="24" text-anchor="middle" style="font-size:10px;fill:#8b9ab3">sticky · 1777</text>
  <text x="100" y="54" text-anchor="middle" style="font-size:12.5px;fill:#c3ccdf">drwxrwxrw<tspan style="fill:#83c167;font-weight:700">t</tspan></text>
  <text x="100" y="80" text-anchor="middle" style="font-size:9.5px;fill:#8b9ab3">자기 파일만</text>
  <text x="100" y="96" text-anchor="middle" style="font-size:9.5px;fill:#8b9ab3">삭제할 수 있다</text>
</svg>
<figcaption>디렉터리 · 1777</figcaption>
</figure>
</div>

`drwxrwxrwt` 의 `t` 가 `/tmp` 의 표시다. 누구나 쓸 수 있는 디렉터리에서 남의 파일을 지우지 못하게 하는 장치이고, 실행 비트가 없으면 대문자 `T` 로 표시된다. 문제의 4번 보기는 이 sticky의 설명이라 setuid와 무관하다.

::: trap setgid는 파일과 디렉터리에서 뜻이 다르다
파일에 붙으면 **실행할 때 egid를 소유 그룹으로** 바꾼다. 디렉터리에 붙으면 전혀 다른 일을 한다. 그 디렉터리 안에 새로 만들어지는 파일의 **그룹을 디렉터리 그룹으로 상속**시킨다. 공유 폴더에서 "만든 사람에 따라 그룹이 제각각"이 되는 문제를 막는 용도다. 하나의 비트에 두 가지 의미가 있어서 `2755` 와 `2775` 를 같은 것으로 외우면 틀린다.
:::

::: trap 디렉터리에 setuid를 걸어도 아무 일도 없다
setuid는 **실행 파일**의 euid를 바꾸는 장치다. 디렉터리에는 실행할 이미지가 없으므로 커널이 무시한다. `chmod 4777 some_dir` 은 결과적으로 `0777` 과 같다. 반면 디렉터리의 setgid는 위처럼 실제로 작동한다.
:::

::: trap 스크립트에 건 setuid는 먹지 않는다
`#!/bin/bash` 로 시작하는 셸 스크립트에 setuid를 걸어도 리눅스 커널은 무시한다. 실행되는 것은 스크립트가 아니라 `bash` 이고, 커널이 신분을 바꾸는 대상은 그 인터프리터이기 때문이다. 게다가 스크립트는 실행 중에 내용이 바뀔 수 있어 setuid를 허용하면 위험하다. setuid가 유효한 것은 컴파일된 실행 파일이다.
:::

::: note setuid는 편의가 아니라 공격 표면이다
setuid root 바이너리는 아무나 root 권한으로 코드를 실행하는 통로가 된다. 그래서 실무에서는 목록을 뽑아 최소한만 남긴다.

```bash
find / -perm -4000 -type f 2>/dev/null   # setuid 실행 파일 찾기
find / -perm -2000 -type f 2>/dev/null   # setgid 실행 파일 찾기
```

대표적인 사고 유형은 setuid 프로그램 안에서 셸을 띄울 수 있는 경로를 남기는 것이다. `vi`, `find`, `tar` 처럼 실행 중에 명령을 부를 수 있는 프로그램이 setuid로 걸려 있으면, 그 명령이 root 권한으로 돌아 권한 상승이 된다. "setuid가 있으니 안전하다"가 아니라 "setuid가 있으니 그 프로그램의 모든 입력을 의심한다"가 맞는 태도다.
:::
:::

::: practice 같은 함정, 다른 옷
관리자가 공용 도구에 setuid와 setgid를 함께 걸었다.

```bash
chmod 6755 shared_tool
ls -l shared_tool
```

**마지막 명령의 결과로 옳은 것은?**

::: choices
-rwsr-sr-x
-rwsr-xr-x
-rwSr-Sr-x
-rwsrwsrwt
:::

::: answer 정답 1번 · 풀이
**-rwsr-sr-x**

`6755` 를 네 자리로 나눠 읽는다.

| 자리 | 값 | 뜻 | 표시 |
| --- | --- | --- | --- |
| 특수 | 6 = 4 + 2 | setuid + setgid | 소유자 자리 `s`, 그룹 자리 `s` |
| 소유자 | 7 | rwx | `rws` |
| 그룹 | 5 | r-x | `r-s` |
| 기타 | 5 | r-x | `r-x` |

이어 붙이면 `-rwsr-sr-x` 다. 소유자 자리의 `x` 가 `s` 로, 그룹 자리의 `x` 가 `s` 로 바뀌고 기타 자리는 그대로다.

2번은 setuid만 켠 `4755` 의 표시다. setgid를 빠뜨린 답으로, 특수 자리 `6` 을 `4` 로 읽었을 때 나온다. 3번은 두 자리의 실행 비트까지 지운 `6655` 또는 `6650` 계열의 표시라, `755` 라는 값을 무시한 답이다. 4번은 setuid·setgid·sticky를 모두 켠 `7777` 의 표시로, 기타 자리에 `t` 가 붙은 것을 보고 고르는 함정이다.

| 8진수 | 표시 | 특수 비트 |
| --- | --- | --- |
| 4755 | `-rwsr-xr-x` | setuid |
| 2755 | `-rwxr-sr-x` | setgid |
| 6755 | `-rwsr-sr-x` | setuid + setgid |
| 1777 | `drwxrwxrwt` | sticky |
| 7777 | `-rwsrwsrwt` | 전부 |
:::

::: note 출처
2026년 4회 정보보안기사 복원 기출에서 다룬 특수 권한 비트 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·수치는 새로 만들었습니다. `s`·`S`·`t` 표기는 리눅스에서 `chmod 4755`·`4644`·`2755`·`1777`·`6755` 로 파일과 디렉터리를 직접 만들어 `ls -l` 로 확인했고, `/usr/bin/passwd`·`/usr/bin/su`·`/tmp` 의 표기도 실제 시스템에서 확인했습니다.
:::
:::
