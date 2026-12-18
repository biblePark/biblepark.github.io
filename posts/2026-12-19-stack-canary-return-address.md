---
title: "복귀 주소 앞의 파수꾼 — 스택 카나리, 넘쳐 오는 버퍼를 어떻게 잡는가"
date: 2026-12-19
category: security
tags: [스택 버퍼 오버플로, 스택 카나리, ASLR, NX, DEP]
summary: "스택 버퍼 오버플로는 버퍼에서 시작해 높은 주소 쪽으로 채워 올라가며 결국 복귀 주소를 덮어쓴다. 스택 카나리는 그 길목, 복귀 주소 바로 앞에 무작위 값을 심어 두고 함수가 끝날 때 값이 바뀌었는지 대조해 실행을 멈추는 기법이다. ASLR·NX/DEP와 무엇을 막는지가 어떻게 다른지, '복귀 주소 이전'이라는 표현의 진짜 뜻까지 짚는다."
difficulty: 상
answer: 1
practice_answer: 3
---

::: problem 기출 변형 · 1과목 시스템 보안
스택 오버플로 공격을 방어하기 위해 함수의 **복귀 주소 이전에 무작위 값**을 배치하고, 함수 복귀 시 **그 값이 바뀌었는지 검사**하는 기법은?

::: choices
스택 카나리(Stack Canary)
ASLR
NX bit
DEP
:::
:::

::: diagram 함수 한 번 호출된 순간의 스택 — 아래에서 위로 넘쳐 올라간다
스택은 **높은 주소에서 낮은 주소로** 자란다. 지역 변수 버퍼는 가장 낮은 곳에 있고, 그 위에 카나리, 저장된 RBP, 복귀 주소(RET)가 차례로 놓인다. `strcpy` 같은 함수가 버퍼를 넘치게 채우면 **낮은 주소에서 높은 주소 방향으로** 쓰기가 이어지는데, RET에 닿는 길목에 카나리가 서 있다.

<figure class="fig">
<svg viewBox="0 0 760 482" role="img" aria-labelledby="sc-t">
  <title id="sc-t">스택 프레임 단면도와 카나리의 동작. 지역 변수 버퍼 위에 카나리, 저장된 RBP, 복귀 주소 순으로 쌓이고, 함수 진입 때 TLS의 카나리를 복사해 두었다가 복귀 직전에 스택 값과 원본을 대조해 다르면 __stack_chk_fail로 중단한다.</title>
  <defs>
    <marker id="sc-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <marker id="sc-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#fc6255"/>
    </marker>
    <radialGradient id="sc-glow" cx="30%" cy="12%" r="80%">
      <stop offset="0%" stop-color="#f4d03f" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#f4d03f" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="482" fill="url(#sc-glow)"/>
  <text x="380" y="24" text-anchor="middle" style="fill:#f7e39a;font-size:11px">함수 호출 한 순간의 스택 프레임 — 위로 갈수록 먼저 쌓인 것</text>
  <text x="186" y="48" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">높은 주소 ↑</text>
  <rect x="56" y="56" width="260" height="30" rx="4" fill="#7c8aa8" fill-opacity="0.08" stroke="#7c8aa8" stroke-opacity="0.45" stroke-width="1.1"/>
  <text x="186" y="75" text-anchor="middle" style="fill:#c3ccdf;font-size:10px">호출한 함수의 스택</text>
  <rect x="56" y="90" width="260" height="40" rx="4" fill="#58c4dd" fill-opacity="0.10" stroke="#58c4dd" stroke-opacity="0.7" stroke-width="1.3"/>
  <text x="72" y="108" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">복귀 주소 (RET)</text>
  <text x="72" y="122" style="fill:#9fb0c8;font-size:9.5px">공격자가 노리는 목표</text>
  <rect x="56" y="134" width="260" height="30" rx="4" fill="#7c8aa8" fill-opacity="0.08" stroke="#7c8aa8" stroke-opacity="0.45" stroke-width="1.1"/>
  <text x="72" y="153" style="fill:#c3ccdf;font-size:10.5px">저장된 RBP (SFP)</text>
  <rect x="56" y="168" width="260" height="50" rx="4" fill="#f4d03f" fill-opacity="0.14" stroke="#f4d03f" stroke-opacity="0.85" stroke-width="1.6"/>
  <text x="72" y="188" style="fill:#f7e39a;font-size:12px;font-weight:700">카나리 (Stack Canary)</text>
  <text x="72" y="206" style="fill:#f6ead0;font-size:9.5px">무작위 값 — 복귀 주소 바로 앞</text>
  <rect x="56" y="222" width="260" height="112" rx="4" fill="#fc6255" fill-opacity="0.06" stroke="#fc6255" stroke-opacity="0.5" stroke-width="1.3"/>
  <text x="72" y="244" style="fill:#ff9b91;font-size:11.5px;font-weight:700">지역 변수 버퍼</text>
  <text x="72" y="262" style="fill:#c3ccdf;font-size:10px">char buf[64]</text>
  <rect x="68" y="272" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="88" y="272" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="108" y="272" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="128" y="272" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="148" y="272" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="168" y="272" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="188" y="272" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="208" y="272" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="228" y="272" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="248" y="272" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="268" y="272" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="288" y="272" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="68" y="292" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="88" y="292" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="108" y="292" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="128" y="292" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="148" y="292" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="168" y="292" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="188" y="292" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="208" y="292" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="228" y="292" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="248" y="292" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="268" y="292" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <rect x="288" y="292" width="18" height="16" rx="2" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1"/>
  <text x="72" y="326" style="fill:#c98d86;font-size:9.5px">여기서 넘치면 위쪽(카나리)으로 밀고 올라간다</text>
  <text x="186" y="352" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">낮은 주소 ↓</text>
  <line x1="40" y1="328" x2="40" y2="176" stroke="#fc6255" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#sc-red)"/>
  <text x="29" y="252" transform="rotate(-90 29 252)" text-anchor="middle" style="fill:#fc6255;font-size:9.5px">overflow</text>
  <text x="186" y="372" text-anchor="middle" style="fill:#7c8aa8;font-size:10px">버퍼 → 카나리 → RBP → RET 순서로 덮인다</text>
  <text x="360" y="52" style="fill:#f7e39a;font-size:11px">보호는 단 한 줄기 — 복귀 직전의 대조</text>
  <rect x="360" y="64" width="370" height="64" rx="10" fill="#7c8aa8" fill-opacity="0.08" stroke="#7c8aa8" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="376" y="86" style="fill:#c3ccdf;font-size:11.5px;font-weight:700">① 함수 진입 (prologue)</text>
  <text x="376" y="104" style="fill:#9fb0c8;font-size:9.5px">카나리를 스택에 복사한다 — 원본은 TLS(FS:0x28)에</text>
  <text x="376" y="119" style="fill:#7c8aa8;font-size:9px">mov rax, fs:0x28 → mov [rbp-8], rax</text>
  <line x1="545" y1="128" x2="545" y2="144" stroke="#7c8aa8" stroke-width="1.4" marker-end="url(#sc-ar)"/>
  <rect x="360" y="146" width="370" height="80" rx="10" fill="#fc6255" fill-opacity="0.08" stroke="#fc6255" stroke-opacity="0.6" stroke-width="1.2"/>
  <text x="376" y="168" style="fill:#ff9b91;font-size:11.5px;font-weight:700">② 버퍼 오버플로가 지나간다</text>
  <text x="376" y="186" style="fill:#c3ccdf;font-size:9.5px">RET까지 가려면 카나리를 먼저 덮어쓸 수밖에 없다</text>
  <text x="376" y="204" style="fill:#c98d86;font-size:9.5px">→ 스택의 카나리가 무작위 값으로 바뀐다</text>
  <line x1="545" y1="226" x2="545" y2="242" stroke="#7c8aa8" stroke-width="1.4" marker-end="url(#sc-ar)"/>
  <rect x="360" y="244" width="370" height="100" rx="10" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="376" y="266" style="fill:#f7e39a;font-size:11.5px;font-weight:700">③ 함수 복귀 직전 (epilogue)</text>
  <text x="376" y="286" style="fill:#f6ead0;font-size:11px">스택의 카나리  ≠  TLS의 원본?</text>
  <text x="376" y="304" style="fill:#c3ccdf;font-size:9.5px">다르면 → __stack_chk_fail() → 프로세스 중단(abort)</text>
  <text x="376" y="322" style="fill:#9fb0c8;font-size:9.5px">같으면 → ret — 호출했던 곳으로 정상 복귀</text>
  <text x="545" y="364" text-anchor="middle" style="fill:#7c8aa8;font-size:10px">복귀 주소를 쓰기 전에 카나리에서 먼저 걸린다</text>
  <rect x="30" y="382" width="224" height="62" rx="8" fill="#f4d03f" fill-opacity="0.10" stroke="#f4d03f" stroke-opacity="0.8" stroke-width="1.3"/>
  <text x="44" y="402" style="fill:#f7e39a;font-size:11px;font-weight:700">스택 카나리 · 탐지</text>
  <text x="44" y="420" style="fill:#c3ccdf;font-size:9.5px">복귀 주소 앞의 값이 바뀌었나</text>
  <text x="44" y="435" style="fill:#c3ccdf;font-size:9.5px">복귀 직전에 대조 → 다르면 중단</text>
  <rect x="268" y="382" width="224" height="62" rx="8" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="282" y="402" style="fill:#8fd8ea;font-size:11px;font-weight:700">ASLR · 숨김</text>
  <text x="282" y="420" style="fill:#c3ccdf;font-size:9.5px">스택·힙·라이브러리 주소를</text>
  <text x="282" y="435" style="fill:#c3ccdf;font-size:9.5px">실행마다 무작위로 배치</text>
  <rect x="506" y="382" width="224" height="62" rx="8" fill="#83c167" fill-opacity="0.06" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="520" y="402" style="fill:#b9dcab;font-size:11px;font-weight:700">NX bit / DEP · 차단</text>
  <text x="520" y="420" style="fill:#c3ccdf;font-size:9.5px">스택·힙 페이지에 실행 권한을</text>
  <text x="520" y="435" style="fill:#c3ccdf;font-size:9.5px">주지 않아 코드 실행을 막는다</text>
  <text x="380" y="466" text-anchor="middle" style="fill:#7c8aa8;font-size:10.5px">세 기법은 막는 지점이 달라 함께 쓴다 — 이 문제가 말한 '복귀 주소 이전의 무작위 값'은 카나리다</text>
</svg>
<figcaption>그림 1 — 카나리는 넘쳐 오는 버퍼를 막지 못한다. 대신 RET에 닿기 전에 <b>그 값을 지켜보다가 바뀌면 실행을 멈춘다</b>.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#f4d03f"></i><b>카나리</b> 복귀 주소 바로 앞에 심은 무작위 값. 복귀 직전에 원본과 대조한다.</li>
<li><i style="--c:#fc6255"></i><b>오버플로</b> 버퍼에서 높은 주소 쪽으로 넘쳐 올라가 RET를 노린다.</li>
<li><i style="--c:#58c4dd"></i><b>복귀 주소</b> 함수가 끝나면 돌아갈 코드 주소 — 공격의 최종 목표.</li>
</ul>

그림 1 왼쪽의 위아래 순서가 중요하다. **버퍼 다음이 카나리, 그다음이 RBP, 맨 위가 RET**다. `strcpy`처럼 낮은 주소에서 높은 주소로 이어서 쓰는 오버플로는 RET에 닿기 전에 반드시 카나리를 지나갈 수밖에 없다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 스택 프레임을 아래에서 위로 읽는다

함수가 호출되면 스택에는 아래 순서로 칸이 쌓인다. 스택은 **높은 주소에서 낮은 주소로 자라므로**, 먼저 쌓인 것이 위(높은 주소)에 있다.

| 위치 | 칸 | 역할 |
| --- | --- | --- |
| 높은 주소 | 호출한 함수의 스택 | 호출자 프레임 |
| ↑ | **복귀 주소 (RET)** | 함수가 끝나면 돌아갈 코드 주소 |
| ↑ | 저장된 RBP (SFP) | 호출자의 프레임 포인터 |
| ↑ | **카나리** | 복귀 주소 바로 앞의 무작위 값 — 파수꾼 |
| 낮은 주소 | **지역 변수 버퍼** | `char buf[64]` — 오버플로의 출발점 |

```c
void copy_name(const char *src) {
    char buf[64];            // 지역 변수 버퍼 — 가장 낮은 주소
    strcpy(buf, src);        // 64바이트를 넘기면 오버플로 시작
    puts(buf);
}
```

`buf`에 64바이트를 넘겨 쓰면 쓰기는 **낮은 주소에서 높은 주소 방향**으로 이어진다. 고전적인 공격은 RET 자리에 공격자가 고른 주소를 넣어, 함수가 끝나는 순간 그 주소로 점프하게 만든다.

::: formula
$$\text{RET까지의 거리} = \underbrace{64}_{\text{buf}} + \underbrace{8}_{\text{카나리}} + \underbrace{8}_{\text{저장된 RBP}} = 80\ \text{바이트}$$
패딩이 없는 x86-64 프레임 기준 — 80바이트를 넘겨 쓰려면 카나리를 지나쳐야 한다.
:::

## 2단계 — 카나리의 일생: 프롤로그에서 복사, 에필로그에서 대조

스택 카나리(Stack Canary, Stack Cookie, SSP)는 컴파일러가 함수에 넣어 주는 보호 코드다.

| 시점 | 하는 일 |
| --- | --- |
| 프로세스 시작 | glibc가 커널의 난수(`AT_RANDOM`)로 카나리 값을 만든다. 스레드별 저장소(TLS)에 보관 — x86-64 Linux에서는 `fs:0x28` |
| 함수 진입 (prologue) | TLS의 원본을 스택의 **복귀 주소 바로 앞**에 복사한다 |
| 함수 본문 | 평소처럼 실행. 오버플로가 나면 이 복사본이 먼저 덮인다 |
| 함수 복귀 (epilogue) | 스택의 복사본과 TLS의 원본을 비교한다. 다르면 `__stack_chk_fail()`을 불러 프로세스를 중단(`abort`, `SIGABRT`)한다 |

개념을 옮긴 x86-64 어셈블리(의사 코드)는 이렇다.

```asm
; 프롤로그 — 함수에 들어오자마자
mov    rax, qword ptr fs:[0x28]   ; TLS의 원본 카나리
mov    qword ptr [rbp-8], rax     ; 복귀 주소 바로 앞에 복사
; ... 함수 본문 (strcpy 등) ...
; 에필로그 — ret 직전
mov    rax, qword ptr [rbp-8]
sub    rax, qword ptr fs:[0x28]   ; 원본과 비교
jne    __stack_chk_fail           ; 다르면 중단
leave
ret
```

조건이 맞지 않으면 glibc는 `*** stack smashing detected ***`를 출력하고 프로그램을 종료한다. 컴파일러 옵션에 따라 보호 범위가 달라진다.

| 옵션 | 보호하는 함수 |
| --- | --- |
| `-fstack-protector` | 8바이트를 넘는 `char` 배열 등 버퍼가 있는 함수 |
| `-fstack-protector-strong` | 지역 배열·`alloca`·주소를 취한 지역 변수가 있는 함수 (최근 배포판 기본) |
| `-fstack-protector-all` | 모든 함수 |

::: note 카나리의 첫 바이트가 0x00인 이유
glibc의 카나리(8바이트)는 **가장 낮은 바이트가 항상 `0x00`** 이다. `strcpy`나 `printf("%s")` 같은 문자열 함수는 `\0`을 만나면 멈추므로, 문자열 기반 오버플로가 카나리를 그대로 통과해 지나가기 어려워진다. 나머지 7바이트가 무작위 값이다.
:::

## 3단계 — 카나리·ASLR·NX/DEP는 막는 지점이 다르다

| 기법 | 막는 지점 | 한 줄 설명 | 우회 쪽 단서 |
| --- | --- | --- | --- |
| **스택 카나리** | 복귀 주소 **앞**의 쓰기 탐지 | RET 앞의 값이 바뀌면 복귀 전에 중단 | 카나리 값을 유출하면 무력화 |
| **ASLR** | 주소 예측 | 스택·힙·라이브러리 주소를 실행마다 무작위로 배치 | 주소를 유출하면 우회 |
| **NX bit** | **코드 실행** 차단 | 스택·힙 페이지를 '비실행'으로 표시해 올려 둔 코드가 실행되지 않는다 | ROP 같은 코드 재사용으로 우회 |
| **DEP** | **코드 실행** 차단 (OS) | NX 비트를 활용하는 Windows의 데이터 실행 방지 | NX와 같은 계열 |

- **카나리**는 "덮어쓰기 자체"가 아니라 **덮어쓰였다는 사실**을 잡는다. 검사를 통과하지 못하면 `ret`까지 가지 못한다.
- **ASLR**(Address Space Layout Randomization)은 주소를 숨긴다. 공격자가 점프할 주소를 알기 어렵게 만든다.
- **NX bit**(No-eXecute)는 실행을 막는다. DEP(Data Execution Prevention)는 같은 목적의 Windows 구현으로 함께 묶어 기억한다.
- 셋은 대체 관계가 아니라 **서로 다른 지점을 막는 보완 관계**라서 함께 켠다.

::: trap '차단'이 아니라 '탐지 후 중단'이다
카나리는 스택 오버플로를 막아 주는 방화벽이 아니다. 버퍼를 넘치게 쓰는 것 자체는 그대로 일어난다. 다만 그 쓰기가 **RET에 닿으려면 카나리를 지나야 하고**, 지나간 흔적이 남으면 함수가 끝날 때 프로세스가 스스로 멈춘다. "스택 오버플로를 사전에 차단한다"는 설명이 보이면 카나리에 대한 설명으로는 틀리다.
:::

::: trap '복귀 주소 이전'은 시간이 아니라 주소 순서다
"이전"이라는 말을 시간 순서로 읽으면 엉뚱한 답을 고르기 쉽다. 스택에서 복귀 주소 **바로 아래(낮은 주소 쪽, 버퍼와 RET 사이)** 에 놓인 값이 카나리다. 함수가 끝날 때 그 값이 바뀌었는지 검사한다는 조건까지 붙으면 스택 카나리 하나뿐이다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 무엇을 하는가 | 판정 |
| --- | --- | --- |
| ① **스택 카나리** | 복귀 주소 앞에 무작위 값을 두고, 복귀 시 바뀌었는지 검사 | **O** → **정답** |
| ② ASLR | 실행마다 메모리 주소를 무작위로 배치 | **X** |
| ③ NX bit | 스택·힙 페이지에 실행 권한을 주지 않는다 | **X** |
| ④ DEP | NX 비트를 활용하는 Windows의 데이터 실행 방지 | **X** |

②~④는 모두 **주소를 숨기거나(ASLR) 실행을 막는(NX/DEP)** 기법으로, "복귀 주소 이전의 무작위 값을 복귀 시 검사한다"는 문장에 나오는 **값의 대조**가 없다.

::: note 한 줄 판별
**"RET 앞의 값을 대조 → 카나리 / 주소를 무작위로 → ASLR / 데이터 영역 실행 차단 → NX·DEP."**
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 스택 버퍼 오버플로 방어 기법과 그 목적을 **바르게 연결**한 것은?

::: choices
스택 카나리 — 매 실행마다 메모리 주소를 무작위로 배치한다
ASLR — 스택과 힙 페이지에 실행 권한을 주지 않는다
NX bit — 스택·힙에서 공격 코드가 실행되지 않게 막는다
DEP — 복귀 직전에 카나리 값을 대조해 변조 여부를 확인한다
:::

::: answer 정답 3번 · 풀이
**NX bit — 스택·힙에서 공격 코드가 실행되지 않게 막는다**

보기마다 기법 이름과 설명이 **한 칸씩 어긋나게** 붙어 있다. 맞는 짝을 찾아야 한다.

| 보기 | 판정 | 바른 짝 |
| --- | --- | --- |
| ① 스택 카나리 | X | 주소를 무작위로 배치하는 것은 **ASLR** |
| ② ASLR | X | 실행 권한을 빼는 것은 **NX bit / DEP** |
| ③ **NX bit** | **O** | 데이터 페이지를 비실행으로 표시해 공격 코드 실행을 막는다 |
| ④ DEP | X | 카나리 값을 대조하는 것은 **스택 카나리** |

어긋난 짝을 바로잡으면 ① 카나리 — 값 대조, ② ASLR — 주소 무작위화, ③ NX bit — 실행 차단, ④ DEP — 실행 차단(OS)이 된다. 어느 기법이 **탐지**인지, **숨김**인지, **차단**인지 나누어 두면 연결 문제에서도 흔들리지 않는다.

| 기법 | 하는 일 | 한 단어 |
| --- | --- | --- |
| 스택 카나리 | 복귀 직전 값 대조 | 탐지 |
| ASLR | 주소 공간 무작위 배치 | 숨김 |
| NX bit / DEP | 데이터 페이지 실행 금지 | 차단 |
:::

::: note 출처
2026년 4회 정보보안기사 복원 기출에서 다룬 스택 버퍼 오버플로 방어(스택 카나리) 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·어셈블리 예시는 새로 만들었습니다. 어셈블리는 x86-64 Linux의 GCC·glibc 기준 개념을 옮긴 것으로, 컴파일러 버전에 따라 `sub` 대신 `xor`를 쓰는 등 세부 명령은 달라질 수 있습니다.
:::
:::
