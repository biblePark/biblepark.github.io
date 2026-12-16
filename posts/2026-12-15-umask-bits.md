---
title: "umask 027이 남기는 640 — 빼기가 아니라 지우기"
date: 2026-12-15
category: security
tags: [umask, 리눅스, 파일 권한, 접근 제어]
summary: "새 파일의 권한은 666에서 umask를 '빼서' 정해지지 않는다. 비트를 지워서 정해진다. 666과 027로 640이 나오는 과정을 비트 아홉 칸으로 펼치고, 파일과 디렉터리가 왜 다른 출발점을 쓰는지까지 본다."
difficulty: 중
answer: 4
practice_answer: 2
---

::: problem 기출 변형 · 1과목 시스템 보안
관리자가 서버의 기본 umask를 바꾸고, 그 셸에서 일반 파일과 디렉터리를 새로 만들었다.

```bash
umask 0027
touch report.txt
mkdir backup
ls -ld report.txt backup
```

**마지막 명령의 결과로 옳은 것은?** (일반 파일의 기본 허용 권한은 666, 디렉터리는 777로 계산한다.)

::: choices
report.txt 660 · backup 770
report.txt 750 · backup 750
report.txt 640 · backup 640
report.txt 640 · backup 750
:::
:::

::: diagram 비트 아홉 칸에 마스크를 대 본다
권한은 "읽기·쓰기·실행"을 소유자·그룹·기타 세 사람 몫으로 나눈 **9비트**다. umask는 그 9비트 위에 대는 **구멍 뚫린 판**이다. 판에 구멍이 난 자리(1)의 권한은 새로 만들어지는 순간 지워진다.

<figure class="fig">
<svg viewBox="0 0 760 340" role="img" aria-labelledby="um-t">
  <title id="um-t">666 비트와 umask 027 비트를 자리별로 겹쳐 지운 결과가 640이 되는 과정.</title>
  <text x="202" y="48" text-anchor="middle" style="fill:#8b9ab3;font-size:11.5px">소유자</text>
  <text x="340" y="48" text-anchor="middle" style="fill:#8b9ab3;font-size:11.5px">그룹</text>
  <text x="478" y="48" text-anchor="middle" style="fill:#8b9ab3;font-size:11.5px">기타</text>

  <text x="14" y="78" style="fill:#7c8aa8;font-size:11px">기본 권한</text>
  <text x="14" y="96" style="fill:#8fd8ea;font-size:17px;font-weight:700">666</text>
  <g class="region">
    <rect x="136" y="62" width="40" height="40" rx="7" fill="#58c4dd" fill-opacity="0.16" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.3"/>
    <rect x="182" y="62" width="40" height="40" rx="7" fill="#58c4dd" fill-opacity="0.16" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.3"/>
    <rect x="228" y="62" width="40" height="40" rx="7" fill="none" stroke="#33405a" stroke-width="1.3"/>
    <rect x="274" y="62" width="40" height="40" rx="7" fill="#58c4dd" fill-opacity="0.16" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.3"/>
    <rect x="320" y="62" width="40" height="40" rx="7" fill="#58c4dd" fill-opacity="0.16" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.3"/>
    <rect x="366" y="62" width="40" height="40" rx="7" fill="none" stroke="#33405a" stroke-width="1.3"/>
    <rect x="412" y="62" width="40" height="40" rx="7" fill="#58c4dd" fill-opacity="0.16" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.3"/>
    <rect x="458" y="62" width="40" height="40" rx="7" fill="#58c4dd" fill-opacity="0.16" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.3"/>
    <rect x="504" y="62" width="40" height="40" rx="7" fill="none" stroke="#33405a" stroke-width="1.3"/>
  </g>
  <text x="156" y="87" text-anchor="middle" style="fill:#8fd8ea;font-size:12px">r</text>
  <text x="202" y="87" text-anchor="middle" style="fill:#8fd8ea;font-size:12px">w</text>
  <text x="248" y="87" text-anchor="middle" style="fill:#4a5872;font-size:12px">x</text>
  <text x="294" y="87" text-anchor="middle" style="fill:#8fd8ea;font-size:12px">r</text>
  <text x="340" y="87" text-anchor="middle" style="fill:#8fd8ea;font-size:12px">w</text>
  <text x="386" y="87" text-anchor="middle" style="fill:#4a5872;font-size:12px">x</text>
  <text x="432" y="87" text-anchor="middle" style="fill:#8fd8ea;font-size:12px">r</text>
  <text x="478" y="87" text-anchor="middle" style="fill:#8fd8ea;font-size:12px">w</text>
  <text x="524" y="87" text-anchor="middle" style="fill:#4a5872;font-size:12px">x</text>

  <text x="14" y="148" style="fill:#7c8aa8;font-size:11px">umask</text>
  <text x="14" y="166" style="fill:#ff9b91;font-size:17px;font-weight:700">027</text>
  <g class="region">
    <rect x="136" y="132" width="40" height="40" rx="7" fill="none" stroke="#33405a" stroke-width="1.3"/>
    <rect x="182" y="132" width="40" height="40" rx="7" fill="none" stroke="#33405a" stroke-width="1.3"/>
    <rect x="228" y="132" width="40" height="40" rx="7" fill="none" stroke="#33405a" stroke-width="1.3"/>
    <rect x="274" y="132" width="40" height="40" rx="7" fill="none" stroke="#33405a" stroke-width="1.3"/>
    <rect x="320" y="132" width="40" height="40" rx="7" fill="#fc6255" fill-opacity="0.2" stroke="#fc6255" stroke-opacity="0.65" stroke-width="1.3"/>
    <rect x="366" y="132" width="40" height="40" rx="7" fill="none" stroke="#33405a" stroke-width="1.3"/>
    <rect x="412" y="132" width="40" height="40" rx="7" fill="#fc6255" fill-opacity="0.2" stroke="#fc6255" stroke-opacity="0.65" stroke-width="1.3"/>
    <rect x="458" y="132" width="40" height="40" rx="7" fill="#fc6255" fill-opacity="0.2" stroke="#fc6255" stroke-opacity="0.65" stroke-width="1.3"/>
    <rect x="504" y="132" width="40" height="40" rx="7" fill="#fc6255" fill-opacity="0.2" stroke="#fc6255" stroke-opacity="0.65" stroke-width="1.3"/>
  </g>
  <text x="156" y="157" text-anchor="middle" style="fill:#4a5872;font-size:12px">r</text>
  <text x="202" y="157" text-anchor="middle" style="fill:#4a5872;font-size:12px">w</text>
  <text x="248" y="157" text-anchor="middle" style="fill:#4a5872;font-size:12px">x</text>
  <text x="294" y="157" text-anchor="middle" style="fill:#4a5872;font-size:12px">r</text>
  <text x="340" y="157" text-anchor="middle" style="fill:#ff9b91;font-size:12px">w</text>
  <text x="386" y="157" text-anchor="middle" style="fill:#4a5872;font-size:12px">x</text>
  <text x="432" y="157" text-anchor="middle" style="fill:#ff9b91;font-size:12px">r</text>
  <text x="478" y="157" text-anchor="middle" style="fill:#ff9b91;font-size:12px">w</text>
  <text x="524" y="157" text-anchor="middle" style="fill:#ff9b91;font-size:12px">x</text>

  <line x1="340" y1="176" x2="340" y2="198" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1.2" stroke-dasharray="3 4"/>
  <line x1="432" y1="176" x2="432" y2="198" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1.2" stroke-dasharray="3 4"/>
  <line x1="478" y1="176" x2="478" y2="198" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1.2" stroke-dasharray="3 4"/>
  <line x1="524" y1="176" x2="524" y2="198" stroke="#fc6255" stroke-opacity="0.35" stroke-width="1.2" stroke-dasharray="3 4"/>

  <text x="14" y="218" style="fill:#7c8aa8;font-size:11px">결과</text>
  <text x="14" y="236" style="fill:#a9d69a;font-size:17px;font-weight:700">640</text>
  <g class="region">
    <rect x="136" y="202" width="40" height="40" rx="7" fill="#83c167" fill-opacity="0.18" stroke="#83c167" stroke-opacity="0.7" stroke-width="1.3"/>
    <rect x="182" y="202" width="40" height="40" rx="7" fill="#83c167" fill-opacity="0.18" stroke="#83c167" stroke-opacity="0.7" stroke-width="1.3"/>
    <rect x="228" y="202" width="40" height="40" rx="7" fill="none" stroke="#33405a" stroke-width="1.3"/>
    <rect x="274" y="202" width="40" height="40" rx="7" fill="#83c167" fill-opacity="0.18" stroke="#83c167" stroke-opacity="0.7" stroke-width="1.3"/>
    <rect x="320" y="202" width="40" height="40" rx="7" fill="none" stroke="#fc6255" stroke-opacity="0.45" stroke-dasharray="4 4" stroke-width="1.3"/>
    <rect x="366" y="202" width="40" height="40" rx="7" fill="none" stroke="#33405a" stroke-width="1.3"/>
    <rect x="412" y="202" width="40" height="40" rx="7" fill="none" stroke="#fc6255" stroke-opacity="0.45" stroke-dasharray="4 4" stroke-width="1.3"/>
    <rect x="458" y="202" width="40" height="40" rx="7" fill="none" stroke="#fc6255" stroke-opacity="0.45" stroke-dasharray="4 4" stroke-width="1.3"/>
    <rect x="504" y="202" width="40" height="40" rx="7" fill="none" stroke="#fc6255" stroke-opacity="0.45" stroke-dasharray="4 4" stroke-width="1.3"/>
  </g>
  <text x="156" y="227" text-anchor="middle" style="fill:#a9d69a;font-size:12px">r</text>
  <text x="202" y="227" text-anchor="middle" style="fill:#a9d69a;font-size:12px">w</text>
  <text x="248" y="227" text-anchor="middle" style="fill:#4a5872;font-size:12px">x</text>
  <text x="294" y="227" text-anchor="middle" style="fill:#a9d69a;font-size:12px">r</text>
  <text x="340" y="227" text-anchor="middle" style="fill:#c98d86;font-size:12px">w</text>
  <text x="386" y="227" text-anchor="middle" style="fill:#4a5872;font-size:12px">x</text>
  <text x="432" y="227" text-anchor="middle" style="fill:#c98d86;font-size:12px">r</text>
  <text x="478" y="227" text-anchor="middle" style="fill:#c98d86;font-size:12px">w</text>
  <text x="524" y="227" text-anchor="middle" style="fill:#c98d86;font-size:12px">x</text>

  <text x="566" y="78" style="fill:#8b9ab3;font-size:11px">채운 칸 = 1</text>
  <text x="566" y="94" style="fill:#8b9ab3;font-size:11px">빈 칸 = 0</text>
  <text x="566" y="148" style="fill:#c98d86;font-size:11px">구멍 난 자리를</text>
  <text x="566" y="164" style="fill:#c98d86;font-size:11px">지운다</text>
  <text x="566" y="218" style="fill:#8b9ab3;font-size:11px">지운 비트는</text>
  <text x="566" y="234" style="fill:#8b9ab3;font-size:11px">점선으로</text>
  <text x="566" y="250" style="fill:#8b9ab3;font-size:11px">남긴다</text>

  <text x="340" y="296" text-anchor="middle" style="fill:#a9d69a;font-size:14px">-rw-r-----</text>
</svg>
<figcaption>그림 1 — 같은 자리의 비트끼리만 겹친다. 결과의 8진수 세 자리는 <b>6 · 4 · 0</b>.</figcaption>
</figure>

출발점은 하나가 아니다. 파일은 **666**에서, 디렉터리는 **777**에서 시작한다. 그래서 같은 umask라도 결과가 갈린다.

<div class="fig-grid">
<figure class="mini is-active">
<svg viewBox="0 0 200 130" role="img" aria-label="일반 파일: 666에서 umask 027을 지워 640">
  <text x="100" y="18" text-anchor="middle" style="font-size:10.5px;fill:#8b9ab3">파일 · 666</text>
  <rect x="26" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="43" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="60" y="30" width="14" height="14" rx="3" fill="none" stroke="#33405a" stroke-width="1.1"/>
  <rect x="77" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="94" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="111" y="30" width="14" height="14" rx="3" fill="none" stroke="#33405a" stroke-width="1.1"/>
  <rect x="128" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="145" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="162" y="30" width="14" height="14" rx="3" fill="none" stroke="#33405a" stroke-width="1.1"/>
  <rect x="26" y="62" width="14" height="14" rx="3" fill="#83c167" fill-opacity="0.25" stroke="#83c167" stroke-opacity="0.7" stroke-width="1.1"/>
  <rect x="43" y="62" width="14" height="14" rx="3" fill="#83c167" fill-opacity="0.25" stroke="#83c167" stroke-opacity="0.7" stroke-width="1.1"/>
  <rect x="60" y="62" width="14" height="14" rx="3" fill="none" stroke="#33405a" stroke-width="1.1"/>
  <rect x="77" y="62" width="14" height="14" rx="3" fill="#83c167" fill-opacity="0.25" stroke="#83c167" stroke-opacity="0.7" stroke-width="1.1"/>
  <rect x="94" y="62" width="14" height="14" rx="3" fill="none" stroke="#fc6255" stroke-opacity="0.5" stroke-dasharray="3 3" stroke-width="1.1"/>
  <rect x="111" y="62" width="14" height="14" rx="3" fill="none" stroke="#33405a" stroke-width="1.1"/>
  <rect x="128" y="62" width="14" height="14" rx="3" fill="none" stroke="#fc6255" stroke-opacity="0.5" stroke-dasharray="3 3" stroke-width="1.1"/>
  <rect x="145" y="62" width="14" height="14" rx="3" fill="none" stroke="#fc6255" stroke-opacity="0.5" stroke-dasharray="3 3" stroke-width="1.1"/>
  <rect x="162" y="62" width="14" height="14" rx="3" fill="none" stroke="#33405a" stroke-width="1.1"/>
  <text x="100" y="98" text-anchor="middle" style="font-size:17px;font-weight:700;fill:#a9d69a">640</text>
  <text x="100" y="116" text-anchor="middle" style="font-size:10.5px;fill:#8b9ab3">-rw-r-----</text>
</svg>
<figcaption>파일 · 640</figcaption>
</figure>
<figure class="mini">
<svg viewBox="0 0 200 130" role="img" aria-label="디렉터리: 777에서 umask 027을 지워 750">
  <text x="100" y="18" text-anchor="middle" style="font-size:10.5px;fill:#8b9ab3">디렉터리 · 777</text>
  <rect x="26" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="43" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="60" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="77" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="94" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="111" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="128" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="145" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="162" y="30" width="14" height="14" rx="3" fill="#f4d03f" fill-opacity="0.22" stroke="#f4d03f" stroke-opacity="0.6" stroke-width="1.1"/>
  <rect x="26" y="62" width="14" height="14" rx="3" fill="#83c167" fill-opacity="0.25" stroke="#83c167" stroke-opacity="0.7" stroke-width="1.1"/>
  <rect x="43" y="62" width="14" height="14" rx="3" fill="#83c167" fill-opacity="0.25" stroke="#83c167" stroke-opacity="0.7" stroke-width="1.1"/>
  <rect x="60" y="62" width="14" height="14" rx="3" fill="#83c167" fill-opacity="0.25" stroke="#83c167" stroke-opacity="0.7" stroke-width="1.1"/>
  <rect x="77" y="62" width="14" height="14" rx="3" fill="#83c167" fill-opacity="0.25" stroke="#83c167" stroke-opacity="0.7" stroke-width="1.1"/>
  <rect x="94" y="62" width="14" height="14" rx="3" fill="none" stroke="#fc6255" stroke-opacity="0.5" stroke-dasharray="3 3" stroke-width="1.1"/>
  <rect x="111" y="62" width="14" height="14" rx="3" fill="#83c167" fill-opacity="0.25" stroke="#83c167" stroke-opacity="0.7" stroke-width="1.1"/>
  <rect x="128" y="62" width="14" height="14" rx="3" fill="none" stroke="#fc6255" stroke-opacity="0.5" stroke-dasharray="3 3" stroke-width="1.1"/>
  <rect x="145" y="62" width="14" height="14" rx="3" fill="none" stroke="#fc6255" stroke-opacity="0.5" stroke-dasharray="3 3" stroke-width="1.1"/>
  <rect x="162" y="62" width="14" height="14" rx="3" fill="none" stroke="#fc6255" stroke-opacity="0.5" stroke-dasharray="3 3" stroke-width="1.1"/>
  <text x="100" y="98" text-anchor="middle" style="font-size:17px;font-weight:700;fill:#a9d69a">750</text>
  <text x="100" y="116" text-anchor="middle" style="font-size:10.5px;fill:#8b9ab3">drwxr-x---</text>
</svg>
<figcaption>디렉터리 · 750</figcaption>
</figure>
</div>
:::

::: explain 세 단계로 따라가기
## 1단계 — 권한은 9비트, 8진수 세 자리

권한 한 벌은 `r`, `w`, `x` 세 비트다. 이진수로 읽으면 각각 4, 2, 1의 자리이므로 세 비트를 더하면 0부터 7까지, 딱 한 자리의 8진수가 된다. 소유자·그룹·기타 세 벌을 이어 붙이면 `666`처럼 세 자리가 된다.

| 8진수 | 기호 | 읽는 법 |
| --- | --- | --- |
| 0 | `---` | 아무것도 못 한다 |
| 1 | `--x` | 실행만 |
| 2 | `-w-` | 쓰기만 |
| 3 | `-wx` | 쓰기·실행 |
| 4 | `r--` | 읽기만 |
| 5 | `r-x` | 읽기·실행 |
| 6 | `rw-` | 읽기·쓰기 |
| 7 | `rwx` | 전부 |

`666`은 소유자·그룹·기타 모두 `rw-`라는 뜻이고, `ls -l`에서는 `-rw-rw-rw-`로 보인다. 맨 앞의 `-`는 파일이라는 표시다.

## 2단계 — umask는 빼는 값이 아니라 지우는 마스크다

umask에서 1인 비트는 "이 권한은 주지 않는다"는 뜻이다. 그래서 새로 만들어지는 권한은 **기본 권한과 umask의 반대값을 비트 AND** 한 결과다.

::: formula
$$0666_{8}\ \&\ \sim 0027_{8}\ =\ 0640_{8}$$
:::

자리마다 따로 계산하면 이렇게 된다. 자리 사이에 올림이나 빌림이 오가지 않는 것이 핵심이다.

| 자리 | 기본 | umask | 지워지는 비트 | 결과 |
| --- | --- | --- | --- | --- |
| 소유자 | 6 = `rw-` | 0 = `---` | 없음 | 6 = `rw-` |
| 그룹 | 6 = `rw-` | 2 = `-w-` | w | 4 = `r--` |
| 기타 | 6 = `rw-` | 7 = `rwx` | r, w | 0 = `---` |

결과는 `640`, 곧 `-rw-r-----`이다. 소유자만 읽고 쓸 수 있고, 그룹은 읽기만, 기타는 아무것도 못 한다.

::: trap 666 − 027 = 637이 아니다
빼기로 계산하면 `637`이 나온다. 8진수 뺄셈은 끝자리 `6 − 7`에서 한 자리를 빌려 `14 − 7 = 7`, 가운데 자리는 빌려준 1을 빼서 `6 − 1 − 2 = 3`이 되기 때문이다. `637`은 `rw-` `-wx` `rwx`, 즉 **기타에게 실행 권한까지 주는** 권한이 된다. umask가 "권한을 깎는 산술"이 아니라 "비트를 지우는 마스크"인 이유가 여기에 있다. 계산 문제에서 637이나 647 같은 보기가 보이면 뺄셈으로 푼 흔적이다.
:::

## 3단계 — 파일은 666, 디렉터리는 777에서 시작한다

출발점이 다른 이유는 `x` 비트의 뜻이 다르기 때문이다. 새로 만든 일반 파일에 실행 권한을 기본으로 주면, 데이터 파일이 실행 가능한 것으로 취급되어 위험하다. 그래서 파일은 `666`(`rw-`)에서 시작해 `x` 자리가 비어 있다. 반면 디렉터리의 `x`는 "실행"이 아니라 **통과(traverse)** 권한이다. 안으로 들어가고 그 안의 파일에 접근하려면 이 비트가 있어야 한다.

| 대상 | 출발점 | umask 027 적용 | 결과 | `ls -ld` 표시 |
| --- | --- | --- | --- | --- |
| 일반 파일 | 666 | 666 & ~(027) | **640** | `-rw-r-----` |
| 디렉터리 | 777 | 777 & ~(027) | **750** | `drwxr-x---` |

그래서 정답은 **4번**이다. 2번처럼 파일에 `750`이 찍히는 보기는 즉시 지울 수 있다. 출발점 `666`에는 `x` 비트가 아예 없으니, 어떤 umask를 줘도 파일 권한에 `x`가 생기지 않는다.

::: trap 디렉터리의 x를 빼면 목록만 보이고 안은 못 연다
디렉터리 권한을 `644`로 주면 그룹은 `r`만 갖는다. 이때 그룹 사용자는 파일 **이름 목록**은 읽을 수 있지만, 그 안의 파일을 열거나 정보를 확인할 수는 없다. 통과 권한이 없기 때문이다. 디렉터리에 흔히 `755`나 `750`처럼 `x`를 함께 주는 이유이고, "읽기 권한이 있으니 파일도 열 수 있다"는 설명이 오답인 이유다.
:::

::: trap umask는 만드는 순간에만 작동한다
이미 있는 파일의 권한은 umask를 바꿔도 그대로다. 기존 파일은 `chmod`로 바꾼다. umask는 `open()`이 파일을 새로 만들 때, 즉 `touch`·`mkdir`·리다이렉션처럼 새 파일이 생기는 순간에만 개입한다.
:::

::: trap 맨 앞 0은 특수 권한 자리다
`umask`를 실행하면 `0027`처럼 네 자리로 나온다. 맨 앞 한 자리는 setuid·setgid·sticky 자리이고 관례적으로 0으로 둔다. 계산에 쓰이는 것은 뒤 세 자리, 곧 9비트다. 보기에 `027`로 적혀 있어도 `0027`과 같은 값이다.
:::

::: note 현장에서 흔한 값과 확인 명령
대부분의 배포판 기본값은 `022`이고, 그러면 파일 `644`, 디렉터리 `755`가 된다. 공유 디렉터리에서 그룹끼리 쓰게 하려고 `002`(파일 `664`, 디렉터리 `775`)를 쓰기도 한다. 설정은 `/etc/profile`, `~/.bashrc` 같은 셸 시작 파일에 들어 있고 자식 프로세스로 상속된다. 확인은 `umask`(8진수), `umask -S`(`u=rwx,g=rx,o=` 처럼 기호로) 둘 다 쓴다.
:::
:::

::: practice 같은 함정, 다른 옷
어느 서버에서 `umask 037`로 설정한 셸에 일반 파일과 디렉터리를 새로 만들었다. 두 권한으로 옳은 것은?

::: choices
파일 640 · 디렉터리 750
파일 640 · 디렉터리 740
파일 630 · 디렉터리 730
파일 640 · 디렉터리 700
:::

::: answer 정답 2번 · 풀이
**파일 640 · 디렉터리 740**

| 자리 | 기본(파일) | umask 037 | 파일 결과 | 기본(디렉터리) | 디렉터리 결과 |
| --- | --- | --- | --- | --- | --- |
| 소유자 | 6 | 0 | 6 `rw-` | 7 | 7 `rwx` |
| 그룹 | 6 | 3 `-wx` | 4 `r--` | 7 | 4 `r-x` |
| 기타 | 6 | 7 `rwx` | 0 `---` | 7 | 0 `---` |

핵심은 두 가지다. 첫째, umask `037`의 그룹 자리 `3`은 **쓰기와 실행을 함께 지운다**. 파일의 그룹은 원래 `x`가 없으니 `4`(`r--`)가 되고, 디렉터리는 `x`가 있으니 `4`(`r-x`)가 된다. 둘째, 기타 자리 `7`은 세 비트를 모두 지우므로 둘 다 `0`이다.

1번은 기타 자리를 지우지 않은 값이라 umask `027`과 헷갈린 결과이고, 3번은 그룹에 `x`를 남긴 파일 권한이라 파일 출발점 `666`에 없는 비트를 만들어 낸 값이다. 4번은 디렉터리에서 그룹의 읽기까지 지운 경우다.

| 대상 | 결과 | `ls -ld` 표시 |
| --- | --- | --- |
| 파일 | 640 | `-rw-r-----` |
| 디렉터리 | 740 | `drwxr-----` |

디렉터리가 `740`이면 그룹은 목록을 읽을 수 있지만 통과 권한이 없어 안의 파일을 열 수 없다. "설정은 맞게 했는데 그룹 사용자가 파일을 못 연다"는 상황의 전형적인 원인이다.
:::

::: note 출처
2026년 4회 복원 기출에서 다룬 umask·파일 권한 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·수치·보기는 새로 만들었습니다. 권한 계산은 리눅스에서 `umask 027`·`umask 002`·`umask 022`로 직접 파일과 디렉터리를 만들어 확인했습니다.
:::
:::
