---
title: "4755의 맨 앞 4는 어디에 붙나 — 네 글자 권한을 표기 문자열로 해부"
date: 2026-12-21
category: security
tags: [리눅스, 파일 권한, setuid, chmod, 특수 권한, setgid, sticky]
summary: "리눅스에서 파일 권한 4755는 네 글자다. 맨 앞 4는 rwx가 아니라 특수 권한으로, 4가 setuid, 2가 setgid, 1이 sticky bit다. 뒤의 7·5·5는 소유자 rwx, 그룹 r-x, 기타 r-x. 합치면 -rwsr-xr-x가 되고 소유자 실행 자리의 s가 setuid가 켜졌음을 알린다. 4755·2755·1755·0755를 직접 chmod해 확인한 표기와 함께 보기를 검산한다."
difficulty: 중
answer: 1
practice_answer: 2
---

::: problem 기출 변형 · 1과목 시스템 보안
리눅스에서 어떤 파일의 권한이 `4755`로 설정되어 있다. 이 파일에 대한 설명으로 옳은 것은?

::: choices
setuid가 설정되어 소유자 권한으로 실행되며, 소유자 rwx·그룹 r-x·기타 r-x다
setgid가 설정되어 그룹 권한으로 실행되며, 소유자 rwx·그룹 r-s·기타 r-x다
sticky bit가 설정되어 소유자만 삭제할 수 있으며, 소유자 rwx·그룹 r-x·기타 r-t다
setuid가 설정되어 있으나 그룹과 기타에 쓰기 권한이 있다
:::
:::

::: diagram 네 자리 숫자를 두 개의 층으로 — 특수 비트 4와 일반 권한 755
권한 `4755`는 네 자리 octal이다. 맨 앞 **4**는 소유자·그룹·기타의 rwx와 같은 자리가 아니라 **특수 권한**으로, 4가 setuid, 2가 setgid, 1이 sticky bit다. 뒤의 **7·5·5**가 각각 소유자·그룹·기타의 일반 권한이고, 7은 `rwx`, 5는 `r-x`다. 이 넷을 이어 붙인 표기 문자열이 `-rwsr-xr-x`이고, 소유자 실행 자리에 들어간 **s**가 "맨 앞 4 = setuid"를 보여 준다.

<figure class="fig">
<svg viewBox="0 0 760 466" role="img" aria-labelledby="p4755-t">
  <title id="p4755-t">권한 4755를 네 글자로 나눈 도해. 맨 앞 4는 setuid, 두 번째 7은 소유자 rwx, 세 번째 5는 그룹 r-x, 네 번째 5는 기타 r-x다. 합친 표기는 -rwsr-xr-x이며 소유자 실행 자리의 s가 setuid를 나타낸다. 아래에는 chmod로 직접 확인한 4755, 2755, 1755, 0755, 4655의 표기와 보기 4번이 틀린 지점을 적었다.</title>
  <defs>
    <marker id="p4755-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <radialGradient id="p4755-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#fc6255" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#fc6255" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="466" fill="url(#p4755-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#ff9b91;font-size:11px">권한 4755 네 글자 — 특수 비트 4 + 소유자 7 + 그룹 5 + 기타 5</text>
  <rect x="20" y="48" width="180" height="94" rx="10" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.65" stroke-width="1.3"/>
  <text x="44" y="108" style="fill:#ff9b91;font-size:36px;font-weight:700">4</text>
  <text x="84" y="78" style="fill:#ff9b91;font-size:13px;font-weight:700">setuid</text>
  <text x="84" y="96" style="fill:#c3ccdf;font-size:9px">실행하는 동안</text>
  <text x="84" y="111" style="fill:#c3ccdf;font-size:9px">파일 소유자의</text>
  <text x="84" y="126" style="fill:#c3ccdf;font-size:9px">euid로 실행</text>
  <rect x="210" y="48" width="170" height="94" rx="10" fill="#58c4dd" fill-opacity="0.08" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="234" y="108" style="fill:#8fd8ea;font-size:36px;font-weight:700">7</text>
  <text x="272" y="78" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">소유자 (user)</text>
  <text x="272" y="100" style="fill:#d3e9f2;font-size:16px;font-weight:700;font-family:ui-monospace,monospace">rwx</text>
  <text x="272" y="119" style="fill:#9fb0c8;font-size:9.5px">4 + 2 + 1 = 7</text>
  <text x="272" y="134" style="fill:#7c8aa8;font-size:9px">읽기·쓰기·실행</text>
  <rect x="390" y="48" width="170" height="94" rx="10" fill="#f4d03f" fill-opacity="0.08" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="414" y="108" style="fill:#f7e39a;font-size:36px;font-weight:700">5</text>
  <text x="452" y="78" style="fill:#f7e39a;font-size:11.5px;font-weight:700">그룹 (group)</text>
  <text x="452" y="100" style="fill:#f6ead0;font-size:16px;font-weight:700;font-family:ui-monospace,monospace">r-x</text>
  <text x="452" y="119" style="fill:#9fb0c8;font-size:9.5px">4 + 1 = 5</text>
  <text x="452" y="134" style="fill:#7c8aa8;font-size:9px">읽기·실행 · 쓰기 없음</text>
  <rect x="570" y="48" width="170" height="94" rx="10" fill="#c58af9" fill-opacity="0.08" stroke="#c58af9" stroke-opacity="0.55" stroke-width="1.3"/>
  <text x="594" y="108" style="fill:#dcc4f7;font-size:36px;font-weight:700">5</text>
  <text x="632" y="78" style="fill:#dcc4f7;font-size:11.5px;font-weight:700">기타 (other)</text>
  <text x="632" y="100" style="fill:#e6d6f8;font-size:16px;font-weight:700;font-family:ui-monospace,monospace">r-x</text>
  <text x="632" y="119" style="fill:#9fb0c8;font-size:9.5px">4 + 1 = 5</text>
  <text x="632" y="134" style="fill:#7c8aa8;font-size:9px">읽기·실행 · 쓰기 없음</text>
  <rect x="20" y="156" width="720" height="70" rx="10" fill="#83c167" fill-opacity="0.07" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="32" y="176" style="fill:#7c8aa8;font-size:9.5px">ls -l 권한 문자열</text>
  <text x="380" y="208" text-anchor="middle" style="font-size:25px;font-weight:700;font-family:ui-monospace,monospace"><tspan fill="#9fb0c8">-</tspan><tspan fill="#8fd8ea">rw</tspan><tspan fill="#ff9b91">s</tspan><tspan fill="#f7e39a">r-x</tspan><tspan fill="#c58af9">r-x</tspan></text>
  <text x="744" y="186" text-anchor="end" style="fill:#ff9b91;font-size:10px;font-weight:700">소유자 실행 자리의 s = setuid</text>
  <text x="744" y="204" text-anchor="end" style="fill:#b9dcab;font-size:9.5px">맨 앞 4가 만든 문자</text>
  <rect x="20" y="240" width="430" height="176" rx="10" fill="#7c8aa8" fill-opacity="0.06" stroke="#7c8aa8" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="36" y="262" style="fill:#d3e9f2;font-size:11px;font-weight:700">chmod 뒤 stat으로 직접 확인한 표기</text>
  <text x="36" y="286" style="fill:#ff9b91;font-size:12px;font-weight:700;font-family:ui-monospace,monospace">4755</text>
  <text x="96" y="286" style="fill:#7c8aa8;font-size:11px">→</text>
  <text x="116" y="286" style="fill:#d3e9f2;font-size:13px;font-family:ui-monospace,monospace">-rwsr-xr-x</text>
  <text x="280" y="286" style="fill:#ff9b91;font-size:9.5px">setuid</text>
  <text x="36" y="310" style="fill:#f7e39a;font-size:12px;font-weight:700;font-family:ui-monospace,monospace">2755</text>
  <text x="96" y="310" style="fill:#7c8aa8;font-size:11px">→</text>
  <text x="116" y="310" style="fill:#d3e9f2;font-size:13px;font-family:ui-monospace,monospace">-rwxr-sr-x</text>
  <text x="280" y="310" style="fill:#f7e39a;font-size:9.5px">setgid</text>
  <text x="36" y="334" style="fill:#dcc4f7;font-size:12px;font-weight:700;font-family:ui-monospace,monospace">1755</text>
  <text x="96" y="334" style="fill:#7c8aa8;font-size:11px">→</text>
  <text x="116" y="334" style="fill:#d3e9f2;font-size:13px;font-family:ui-monospace,monospace">-rwxr-xr-t</text>
  <text x="280" y="334" style="fill:#dcc4f7;font-size:9.5px">sticky</text>
  <text x="36" y="358" style="fill:#9fb0c8;font-size:12px;font-weight:700;font-family:ui-monospace,monospace">0755</text>
  <text x="96" y="358" style="fill:#7c8aa8;font-size:11px">→</text>
  <text x="116" y="358" style="fill:#d3e9f2;font-size:13px;font-family:ui-monospace,monospace">-rwxr-xr-x</text>
  <text x="280" y="358" style="fill:#9fb0c8;font-size:9.5px">특수 비트 없음</text>
  <text x="36" y="382" style="fill:#ff9b91;font-size:12px;font-weight:700;font-family:ui-monospace,monospace">4655</text>
  <text x="96" y="382" style="fill:#7c8aa8;font-size:11px">→</text>
  <text x="116" y="382" style="fill:#d3e9f2;font-size:13px;font-family:ui-monospace,monospace">-rwSr-xr-x</text>
  <text x="280" y="382" style="fill:#9fb0c8;font-size:9.5px">대문자 S — x 없음</text>
  <rect x="460" y="240" width="280" height="176" rx="10" fill="#fc6255" fill-opacity="0.06" stroke="#fc6255" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="476" y="262" style="fill:#ff9b91;font-size:11.5px;font-weight:700">보기 ④가 틀린 지점</text>
  <text x="476" y="288" style="fill:#c3ccdf;font-size:10.5px">4755의 뒤 세 자리: 7 · 5 · 5</text>
  <text x="476" y="310" style="fill:#c3ccdf;font-size:10px">5 = 4(읽기)+1(실행) → w 없음</text>
  <text x="476" y="332" style="fill:#c3ccdf;font-size:10px">그룹·기타에 쓰기까지 주려면</text>
  <text x="476" y="356" style="fill:#ff9b91;font-size:12px;font-weight:700;font-family:ui-monospace,monospace">4777 → -rwsrwxrwx</text>
  <text x="476" y="382" style="fill:#9fb0c8;font-size:9.5px">②는 앞자리 2(setgid)로,</text>
  <text x="476" y="400" style="fill:#9fb0c8;font-size:9.5px">③은 1(sticky)로 바꿔 놓은 보기</text>
  <text x="380" y="446" text-anchor="middle" style="fill:#7c8aa8;font-size:10.5px">정답 ① — 맨 앞 4 = setuid, 뒤의 755 = rwx · r-x · r-x → -rwsr-xr-x</text>
</svg>
<figcaption>그림 1 — <b>4755</b>는 [특수 4][소유자 7][그룹 5][기타 5] 네 칸이다. 맨 앞 4가 setuid를 켜므로 소유자 실행 자리의 <b>x가 s로</b> 바뀐 <code>-rwsr-xr-x</code>가 된다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#fc6255"></i><b>맨 앞 자리 (4)</b> 특수 권한. 4=setuid, 2=setgid, 1=sticky의 합이다.</li>
<li><i style="--c:#58c4dd"></i><b>두 번째 자리 (7)</b> 소유자 권한. 4(읽기)+2(쓰기)+1(실행) = rwx.</li>
<li><i style="--c:#f4d03f"></i><b>그룹·기타 (5·5)</b> 4(읽기)+1(실행) = r-x. 쓰기(2)가 빠져 있다.</li>
</ul>

그림 1의 위쪽 네 칸을 그대로 읽으면 `4` → setuid, `7` → `rwx`, `5` → `r-x`, `5` → `r-x`다. 합친 문자열 `-rwsr-xr-x`에서 붉게 표시한 **s**가 "소유자 권한이 아니라 setuid가 켜졌다"는 신호다. 아래 왼쪽 표는 리눅스에서 `chmod`를 직접 실행해 `stat`으로 확인한 값이다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 4755를 네 자리로 쪼갠다

리눅스 파일 권한을 8진수(octal)로 적을 때는 보통 네 자리로 읽는다.

| 자리 | 예 (4755) | 뜻 |
| --- | --- | --- |
| 1번째 | **4** | 특수 권한 (setuid·setgid·sticky의 조합) |
| 2번째 | 7 | 소유자(user, u) 권한 |
| 3번째 | 5 | 그룹(group, g) 권한 |
| 4번째 | 5 | 기타(other, o) 권한 |

일반 권한 한 자리는 비트 셋의 합이다 — **읽기(4) · 쓰기(2) · 실행(1)**.

| 숫자 | 비트 | 기호 | 뜻 |
| --- | --- | --- | --- |
| 7 | 111 | `rwx` | 읽기 + 쓰기 + 실행 |
| 5 | 101 | `r-x` | 읽기 + 실행 (쓰기 없음) |
| 4 | 100 | `r--` | 읽기만 |
| 6 | 110 | `rw-` | 읽기 + 쓰기 |
| 3 | 011 | `-wx` | 쓰기 + 실행 |
| 2 | 010 | `-w-` | 쓰기만 |
| 1 | 001 | `--x` | 실행만 |
| 0 | 000 | `---` | 권한 없음 |

그래서 `4755`의 뒤 세 자리는 **소유자 `rwx` · 그룹 `r-x` · 기타 `r-x`** 이다. `0755`를 흔히 `755`로 줄여 쓰듯, 맨 앞자리가 0이면 생략하기도 한다.

## 2단계 — 맨 앞자리 4는 특수 비트, 세 숫자를 구분한다

| 값 | 이름 | `ls -l` 표기 위치 | 뜻 | 대표 예 |
| --- | --- | --- | --- | --- |
| **4** | **setuid** | 소유자 실행 자리 → `s` | 실행하는 동안 파일 **소유자**의 유효 사용자 ID(euid)로 실행 | `passwd` → `-rwsr-xr-x` |
| **2** | **setgid** | 그룹 실행 자리 → `s` | 실행하는 동안 파일 소유 **그룹**의 egid로 실행. 디렉터리에 설정하면 새 파일이 그룹을 물려받음 | `-rwxr-sr-x` |
| **1** | **sticky** | 기타 실행 자리 → `t` | 공유 디렉터리에서 파일 소유자·디렉터리 소유자·root만 삭제·이름 변경 가능 | `/tmp` → `drwxrwxrwt` |

특수 비트는 두 개 이상을 함께 켤 수 있어 합으로 적는다.

| 앞자리 | 조합 | 표기 예 |
| --- | --- | --- |
| 0 | 없음 | `-rwxr-xr-x` |
| 1 | sticky | `-rwxr-xr-t` |
| 2 | setgid | `-rwxr-sr-x` |
| 4 | setuid | `-rwsr-xr-x` |
| 6 | setuid + setgid | `-rwsr-sr-x` |
| 7 | setuid + setgid + sticky | `-rwsr-sr-t` |

::: formula
$$4755_8 = \underbrace{4}_{\text{setuid}}\;\underbrace{7}_{\text{소유자 }rwx}\;\underbrace{5}_{\text{그룹 }r-x}\;\underbrace{5}_{\text{기타 }r-x}\;\Longrightarrow\; -rwsr-xr-x$$
특수 비트는 **소유자·그룹·기타와 같은 자리(칸)가 아니라 그 앞의 별도 자리**다. 그래서 "4755의 소유자 권한은 4"가 아니라 "소유자 권한은 두 번째 자리 7"이다.
:::

리눅스에서 직접 실행해 확인한 결과다.

```bash
$ chmod 4755 app.sh && stat -c '%a %A' app.sh
4755 -rwsr-xr-x
$ chmod 2755 app.sh && stat -c '%a %A' app.sh
2755 -rwxr-sr-x
$ chmod 1755 app.sh && stat -c '%a %A' app.sh
1755 -rwxr-xr-t
$ chmod 4655 app.sh && stat -c '%a %A' app.sh
4655 -rwSr-xr-x
$ chmod 0755 app.sh && stat -c '%a %A' app.sh
755 -rwxr-xr-x
```

`stat -c '%a'`는 맨 앞자리 0을 생략해 `0755`를 `755`로 보여 준다. 마지막 `4655`처럼 소유자에게 실행 권한(x)이 없으면 소문자 `s` 대신 **대문자 `S`** 가 붙는 것도 확인된다.

## 3단계 — 함정이 숨는 세 곳

::: trap 맨 앞자리 4를 소유자 권한으로 읽는다
`4755`에서 **4는 소유자 권한이 아니라 특수 권한 자리**다. 소유자 권한은 두 번째 자리 7(`rwx`)이다. 또 특수 비트의 숫자는 자리 순서가 아니라 비트값이다 — **4=setuid, 2=setgid, 1=sticky**. "4가 소유자, 2가 그룹, 1이 기타"라는 일반 권한 비트와 헷갈리면 맨 앞자리의 의미를 통째로 바꿔 놓게 된다.
:::

::: trap 4755의 그룹·기타는 r-x지 rwx가 아니다
뒤 세 자리 `7 · 5 · 5`에서 그룹과 기타는 **5 = 4(읽기)+1(실행) = `r-x`** 다. 쓰기(2)가 빠져 있으므로 보기 ④ "그룹과 기타에 쓰기 권한이 있다"는 틀리다. 그룹·기타에 쓰기까지 주려면 7(`rwx`)이 되어 `4777 → -rwsrwxrwx`가 된다.
:::

::: trap setuid(4)·setgid(2)·sticky(1)를 서로 바꿔 놓는다
보기 ②는 앞자리를 2로 바꿔 **setgid**라고 했고, 보기 ③은 1로 바꿔 **sticky**라고 했다. `4755`의 맨 앞이 4이므로 켜진 것은 **setuid**다. setuid는 파일 소유자의 신분(euid)을 빌려 실행하고, setgid는 그룹 권한, sticky는 삭제 제한이다 — 서로 다른 일을 한다.
:::

::: note 소문자 s/S, 소문자 t/T
특수 비트가 붙는 자리에 실행 권한 `x`가 있으면 **소문자** `s`·`t`, 실행 권한이 없으면 **대문자** `S`·`T`로 표시한다. `4755`는 소유자 `rwx`의 `x` 자리에 `s`가 들어가 `-rwsr-xr-x`, `4655`는 소유자 `rw-`에 `x`가 없어 `-rwSr-xr-x`다. sticky도 기타에 `x`가 없으면 `T`가 된다.
:::

::: note setuid의 동작 원리는 따로
setuid가 실행 중에 euid를 어떻게 바꾸는지는 [「-rwsr-xr-x의 s는 신분을 바꾼다 — setuid와 유효 사용자 ID」](/posts/2026-12-16-setuid-effective-uid/)에서 다뤘다. 일반 권한을 지우는 `umask`는 [「umask 027이 남기는 640 — 빼기가 아니라 지우기」](/posts/2026-12-15-umask-bits/)에서 정리했다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① **setuid + 소유자 rwx · 그룹 r-x · 기타 r-x** | **O** → **정답** | 맨 앞 4=setuid, 755=`rwx`·`r-x`·`r-x` → `-rwsr-xr-x` |
| ② setgid가 설정되어 그룹 권한으로 실행 | **X** | setgid는 앞자리 **2** (`2755`, `-rwxr-sr-x`) |
| ③ sticky bit가 설정되어 소유자만 삭제 | **X** | sticky는 앞자리 **1** (`1755`, `-rwxr-xr-t`) |
| ④ setuid지만 그룹과 기타에 쓰기 권한 | **X** | 5 = `r-x` — 그룹·기타에 w 없음 |

네 보기 중 `4755`를 정확히 풀어낸 것은 ①뿐이다. 정답은 ①.

::: note 한 줄 판별
**"앞자리 4 setuid / 2 setgid / 1 sticky — 뒤 세 자리 755는 rwx · r-x · r-x → -rwsr-xr-x."**
:::
:::

::: practice 같은 함정, 다른 옷
관리자가 `chmod 2755 deploy.sh`로 파일 권한을 바꾸었다. 이 파일의 `ls -l` 권한 표기와 의미로 옳은 것은?

::: choices
-rwsr-xr-x — setuid가 켜져 소유자 권한으로 실행된다
-rwxr-sr-x — setgid가 켜져 그룹 권한으로 실행된다
-rwxr-xr-t — sticky bit가 켜져 소유자만 삭제할 수 있다
-rwxr-xr-x — 특수 권한이 없고 소유자만 쓸 수 있다
:::

::: answer 정답 2번 · 풀이
**`-rwxr-sr-x` — setgid가 켜져 그룹 권한으로 실행된다.**

`2755`는 맨 앞자리 **2 = setgid**, 뒤의 `755`는 소유자 `rwx`, 그룹 `r-x`, 기타 `r-x`다. setgid는 소유자 자리가 아니라 **그룹 실행 자리**에 `s`로 표시하므로 `-rwxr-sr-x`가 된다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① `-rwsr-xr-x` | X | setuid 표기다. 앞자리 **4** (`4755`)일 때 |
| ② **`-rwxr-sr-x`** | **O** | 앞자리 **2** = setgid, 그룹 실행 자리에 `s` |
| ③ `-rwxr-xr-t` | X | sticky 표기다. 앞자리 **1** (`1755`)일 때 |
| ④ `-rwxr-xr-x` | X | 특수 비트가 없는 `0755`의 표기다 |

| 앞자리 | 이름 | `s`·`t`가 붙는 자리 | 2755 계열 표기 |
| --- | --- | --- | --- |
| 4 | setuid | 소유자 실행 자리 | `4755` → `-rwsr-xr-x` |
| **2** | **setgid** | **그룹 실행 자리** | **`2755` → `-rwxr-sr-x`** |
| 1 | sticky | 기타 실행 자리 | `1755` → `-rwxr-xr-t` |

`s`·`t`가 **어느 자리**에 붙었는지를 보면 앞자리가 4인지 2인지 1인지 바로 구분된다. 소유자 자리의 `s`면 setuid, 그룹 자리의 `s`면 setgid, 기타 자리의 `t`면 sticky다.
:::

::: note 출처
2026년 2회 정보보안기사 복원 기출에서 다룬 리눅스 파일 권한 표기(`4755`) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다. `chmod`·`stat` 표기 예는 Linux 6.12 환경에서 직접 실행해 확인한 값입니다.
:::
:::
