---
title: "TB 다음이 PB, 그다음은? — 데이터 크기 단위를 3자리 눈금으로"
date: 2026-12-16
category: adsp
tags: [빅데이터, 데이터 크기, 단위, 10의 거듭제곱]
summary: "KB부터 YB까지 여덟 단위는 이름을 외우는 문제가 아니라 지수를 세는 문제다. 한 칸이 1,000배인 눈금 위에 단위를 세우면 TB·PB·EB·ZB의 순서가 저절로 정해진다. 알파벳 순서에 속는 함정과, 1,000과 1,024가 갈라지는 자리까지 정리한다."
difficulty: 하
answer: 1
practice_answer: 2
---

::: problem 기출 변형 · 1과목 데이터 이해
빅데이터의 규모를 말할 때 쓰는 네 단위가 있다. **(가) PB, (나) TB, (다) ZB, (라) EB**

**이들을 작은 것부터 큰 것 순서로 바르게 나열한 것은?**

::: choices
(나) → (가) → (라) → (다)
(가) → (나) → (다) → (라)
(나) → (가) → (다) → (라)
(라) → (다) → (가) → (나)
:::
:::

::: diagram 한 칸이 1,000배인 눈금
단위 이름 여덟 개는 **지수 3, 6, 9, … 24** 를 붙인 이름일 뿐이다. 숫자 축에 세워 보면 순서를 외울 필요가 없다. 외워야 할 것은 "한 칸이 1,000배"라는 규칙 하나다.

<figure class="fig">
<svg viewBox="0 0 760 340" role="img" aria-labelledby="du-t">
  <title id="du-t">KB부터 YB까지 여덟 단위를 지수 3부터 24까지의 눈금 위에 세운 그림. TB, PB, EB, ZB가 연속한 네 칸임을 강조한다.</title>
  <defs>
    <marker id="du-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#fc6255"/>
    </marker>
    <radialGradient id="du-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#58c4dd" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#58c4dd" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect x="0" y="0" width="760" height="340" fill="url(#du-glow)" opacity="0.6"/>

  <text x="380" y="36" text-anchor="middle" style="fill:#8fd8ea;font-size:11.5px">인접한 두 단위는 1,000배 = 지수 3칸</text>

  <g class="region">
    <rect x="330" y="128" width="292" height="172" rx="12" fill="#fc6255" fill-opacity="0.05" stroke="#fc6255" stroke-opacity="0.3" stroke-width="1.2" stroke-dasharray="5 6"/>
  </g>

  <text x="115" y="150" text-anchor="middle" style="fill:#4a5872;font-size:9px">×1,000</text>
  <text x="205" y="150" text-anchor="middle" style="fill:#4a5872;font-size:9px">×1,000</text>
  <text x="295" y="150" text-anchor="middle" style="fill:#4a5872;font-size:9px">×1,000</text>
  <text x="385" y="150" text-anchor="middle" style="fill:#4a5872;font-size:9px">×1,000</text>
  <text x="475" y="150" text-anchor="middle" style="fill:#4a5872;font-size:9px">×1,000</text>
  <text x="565" y="150" text-anchor="middle" style="fill:#4a5872;font-size:9px">×1,000</text>
  <text x="655" y="150" text-anchor="middle" style="fill:#4a5872;font-size:9px">×1,000</text>

  <line x1="60" y1="200" x2="712" y2="200" stroke="#7c8aa8" stroke-width="1.6"/>

  <g stroke="#7c8aa8" stroke-width="1.2">
    <line x1="70" y1="194" x2="70" y2="206"/>
    <line x1="160" y1="194" x2="160" y2="206"/>
    <line x1="250" y1="194" x2="250" y2="206"/>
    <line x1="340" y1="194" x2="340" y2="206"/>
    <line x1="430" y1="194" x2="430" y2="206"/>
    <line x1="520" y1="194" x2="520" y2="206"/>
    <line x1="610" y1="194" x2="610" y2="206"/>
    <line x1="700" y1="194" x2="700" y2="206"/>
  </g>

  <text x="70" y="182" text-anchor="middle" style="fill:#7c8aa8;font-size:10px">10³</text>
  <text x="160" y="182" text-anchor="middle" style="fill:#7c8aa8;font-size:10px">10⁶</text>
  <text x="250" y="182" text-anchor="middle" style="fill:#7c8aa8;font-size:10px">10⁹</text>
  <text x="340" y="182" text-anchor="middle" style="fill:#ff9b91;font-size:10px">10¹²</text>
  <text x="430" y="182" text-anchor="middle" style="fill:#ff9b91;font-size:10px">10¹⁵</text>
  <text x="520" y="182" text-anchor="middle" style="fill:#ff9b91;font-size:10px">10¹⁸</text>
  <text x="610" y="182" text-anchor="middle" style="fill:#ff9b91;font-size:10px">10²¹</text>
  <text x="700" y="182" text-anchor="middle" style="fill:#7c8aa8;font-size:10px">10²⁴</text>

  <g class="rows" fill="#7c8aa8">
    <circle cx="70" cy="200" r="4.5"/>
    <circle cx="160" cy="200" r="4.5"/>
    <circle cx="250" cy="200" r="4.5"/>
  </g>
  <g class="rows" fill="#fc6255">
    <circle cx="340" cy="200" r="7"/>
    <circle cx="430" cy="200" r="7"/>
    <circle cx="520" cy="200" r="7"/>
    <circle cx="610" cy="200" r="7"/>
  </g>
  <circle cx="700" cy="200" r="4.5" fill="#7c8aa8"/>

  <text x="70" y="230" text-anchor="middle" style="fill:#c3ccdf;font-size:13px">KB</text>
  <text x="160" y="230" text-anchor="middle" style="fill:#c3ccdf;font-size:13px">MB</text>
  <text x="250" y="230" text-anchor="middle" style="fill:#c3ccdf;font-size:13px">GB</text>
  <text x="340" y="230" text-anchor="middle" style="fill:#ff9b91;font-size:14px;font-weight:700">TB</text>
  <text x="430" y="230" text-anchor="middle" style="fill:#ff9b91;font-size:14px;font-weight:700">PB</text>
  <text x="520" y="230" text-anchor="middle" style="fill:#ff9b91;font-size:14px;font-weight:700">EB</text>
  <text x="610" y="230" text-anchor="middle" style="fill:#ff9b91;font-size:14px;font-weight:700">ZB</text>
  <text x="700" y="230" text-anchor="middle" style="fill:#c3ccdf;font-size:13px">YB</text>

  <text x="340" y="256" text-anchor="middle" style="fill:#c98d86;font-size:11px">(나)</text>
  <text x="430" y="256" text-anchor="middle" style="fill:#c98d86;font-size:11px">(가)</text>
  <text x="520" y="256" text-anchor="middle" style="fill:#c98d86;font-size:11px">(라)</text>
  <text x="610" y="256" text-anchor="middle" style="fill:#c98d86;font-size:11px">(다)</text>

  <path d="M344,288 L606,288" fill="none" stroke="#fc6255" stroke-width="1.6" marker-end="url(#du-ar)"/>
  <text x="475" y="312" text-anchor="middle" style="fill:#ff9b91;font-size:11px">작은 것 → 큰 것</text>
</svg>
<figcaption>그림 1 — 눈금 위에서 오른쪽으로 갈수록 커진다. 물음에 나온 네 단위는 <b>연속한 네 칸</b>이다.</figcaption>
</figure>

문제의 네 단위가 눈금에서 **붙어 있는 네 칸**이라는 점이 핵심이다. 그래서 답은 왼쪽부터 읽은 `TB → PB → EB → ZB`, 곧 (나) → (가) → (라) → (다)다. 여덟 단위 전체를 외우지 않아도, 앞뒤 네 칸만 순서대로 세우면 답이 나온다.
:::

::: explain 네 단계로 따라가기
## 1단계 — 이름 여덟 개, 지수 여덟 개

| 단위 | 지수 | 바이트로 쓴 값 | 감각 |
| --- | --- | --- | --- |
| KB | $10^{3}$ | 1,000 | 짧은 메모 한 장 |
| MB | $10^{6}$ | 1,000,000 | 사진 한 장 |
| GB | $10^{9}$ | 1,000,000,000 | 영화 한 편 |
| TB | $10^{12}$ | 1조 | 노트북 SSD 한 대 |
| PB | $10^{15}$ | 1,000조 | DVD(4.7 GB) 약 21만 장 |
| EB | $10^{18}$ | 100경 | 1 EB = 1,000 PB |
| ZB | $10^{21}$ | 10해 | 1 ZB = 10억 TB |
| YB | $10^{24}$ | 1자 | 지금 나온 가장 큰 이름 |

지수가 **3씩** 늘어난다는 것이 전부다. KB → MB에서 3, MB → GB에서 3, 계속 3이다. 그래서 단위를 하나 옮길 때마다 값은 $10^{3} = 1{,}000$ 배가 된다.

## 2단계 — 순서는 알파벳이 아니라 지수다

단위 이름의 첫 글자는 K, M, G, T, P, E, Z, Y다. 알파벳 순서로는 E, G, K, M, P, T, Y, Z가 되지만 크기 순서와는 아무 관계가 없다. 특히 **Z가 알파벳의 끝**이라 ZB를 가장 큰 단위로 착각하기 쉽다. 실제로는 ZB 다음에 YB가 한 칸 더 있다.

::: formula
$$1\ \text{ZB} = 10^{21}\ \text{B} = 10^{9}\ \text{TB}, \qquad 1\ \text{EB} = 10^{18}\ \text{B} = 10^{3}\ \text{PB}$$
:::

식을 읽는 방법은 간단하다. 단위를 바꿀 때는 **두 지수의 차이만큼 10을 나누거나 곱한다.** ZB에서 TB로 가면 $21 - 12 = 9$, 곧 $10^{9}$ 배다.

## 3단계 — 환산은 지수 빼기다

| 바꾸는 것 | 지수 차 | 결과 |
| --- | --- | --- |
| 1 PB → TB | 15 − 12 = 3 | 1,000 TB |
| 1 EB → PB | 18 − 15 = 3 | 1,000 PB |
| 1 ZB → TB | 21 − 12 = 9 | 10억 TB |
| 1 ZB → GB | 21 − 9 = 12 | 1조 GB |
| 1 ZB → EB | 21 − 18 = 3 | 1,000 EB |

이 표를 보면 위 문제의 답도 검산된다. (라) EB는 (다) ZB의 $\frac{1}{1{,}000}$ 이므로 반드시 EB가 ZB보다 **작다**. 보기 3번처럼 `(다) ZB → (라) EB` 순서로 적은 답은 이 한 줄에서 틀린다.

::: trap 이름이 비슷한 두 쌍을 헷갈리게 만든다
출제자는 순서가 **거의 맞는** 보기를 섞는다. `(나) → (가) → (다) → (라)` 는 앞 두 개가 맞고 뒤 두 개가 뒤집힌 보기다. EB와 ZB만 자리를 바꾼 것이라 대충 읽으면 맞아 보인다. 순서 문제를 풀 때는 **답을 고른 뒤 마지막 두 개만 다시 확인**하는 습관이 이 함정을 막는다.
:::

## 4단계 — 1,000과 1,024가 갈라지는 자리

여기까지는 1,000배씩 깔끔하게 올라간다. 그런데 컴퓨터는 2진수로 세기 때문에, 같은 이름으로 1,024배씩 올라가는 단위도 함께 쓰인다. 국제 표준은 이 둘을 다른 이름으로 분리했다.

| 구분 | 한 칸 | 이름 | 예 |
| --- | --- | --- | --- |
| SI 접두어 | 1,000배 | KB, MB, GB, TB | 저장장치 제조사 표기 |
| IEC 접두어 | 1,024배 | KiB, MiB, GiB, TiB | 운영체제 내부 계산 |

그래서 500 GB짜리 SSD를 어떤 운영체제에서 보면 465 GB로 보인다. 실제 용량이 줄어든 것이 아니라, $500 \times 10^{9}$ 바이트를 $2^{30}$ 으로 나눠 표시한 것이다. $500 \times 10^{9} \div 1{,}073{,}741{,}824 \approx 465.7$ 이다.

<div class="fig-grid">
<figure class="mini">
<svg viewBox="0 0 200 120" role="img" aria-label="bit 8개를 묶으면 1 Byte">
  <text x="100" y="22" text-anchor="middle" style="font-size:10px;fill:#8b9ab3">1 Byte = 8 bit</text>
  <g fill="#fc6255" fill-opacity="0.25" stroke="#fc6255" stroke-opacity="0.6" stroke-width="1.1">
    <rect x="26" y="42" width="15" height="15" rx="3"/>
    <rect x="44" y="42" width="15" height="15" rx="3"/>
    <rect x="62" y="42" width="15" height="15" rx="3"/>
    <rect x="80" y="42" width="15" height="15" rx="3"/>
    <rect x="98" y="42" width="15" height="15" rx="3"/>
    <rect x="116" y="42" width="15" height="15" rx="3"/>
    <rect x="134" y="42" width="15" height="15" rx="3"/>
    <rect x="152" y="42" width="15" height="15" rx="3"/>
  </g>
  <path d="M26,64 L26,72 L167,72 L167,64" fill="none" stroke="#7c8aa8" stroke-width="1.1"/>
  <text x="100" y="90" text-anchor="middle" style="font-size:9.5px;fill:#8b9ab3">8 bit를 묶어 1 Byte</text>
  <text x="100" y="108" text-anchor="middle" style="font-size:9.5px;fill:#ff9b91">속도는 bit, 파일은 Byte</text>
</svg>
<figcaption>bit와 Byte</figcaption>
</figure>
<figure class="mini is-active">
<svg viewBox="0 0 200 120" role="img" aria-label="1,000배 막대와 1,024배 막대의 길이 비교">
  <text x="100" y="22" text-anchor="middle" style="font-size:10px;fill:#8b9ab3">1,000 vs 1,024</text>
  <rect x="24" y="40" width="150" height="17" rx="4" fill="#58c4dd" fill-opacity="0.2" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="99" y="52" text-anchor="middle" style="font-size:9.5px;fill:#9fe4f5">SI · 1,000</text>
  <rect x="24" y="70" width="153.6" height="17" rx="4" fill="#f4d03f" fill-opacity="0.2" stroke="#f4d03f" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="100" y="82" text-anchor="middle" style="font-size:9.5px;fill:#f7e39a">IEC · 1,024</text>
  <text x="100" y="106" text-anchor="middle" style="font-size:9.5px;fill:#8b9ab3">칸마다 2.4%, GB까지 세 칸이면 7%</text>
</svg>
<figcaption>1,000과 1,024</figcaption>
</figure>
</div>

::: trap bit와 Byte를 바꿔 놓는다
네트워크 속도는 **bit**, 파일 크기는 **Byte**로 말한다. 1 Byte는 8 bit다. 100 Mbps 회선은 $100 \div 8 = 12.5$ MB/s이고, 이때 대문자 B와 소문자 b의 차이가 8배다. "1 GB 파일을 받는 데 몇 초"를 묻는 문제에서 이 8을 빠뜨리는 것이 전형적인 오답이다.
:::

::: note 빅데이터의 규모 감각
교재에서 빅데이터를 말할 때 자주 등장하는 구간이 TB~PB다. 3V(Volume·Variety·Velocity) 중 Volume을 설명할 때도 "TB를 넘어 PB, EB 규모"라는 식으로 단위가 올라간다. 단위 자체를 묻는 문제는 이 감각의 출발점일 뿐이고, 실제 시험에서는 "빅데이터 규모로 가장 적절한 것"처럼 단위와 규모를 함께 묻는다.
:::
:::

::: practice 같은 함정, 다른 옷
**1 ZB를 TB로 환산한 값과, 1 EB를 PB로 환산한 값을 순서대로 짝지은 것은?**

::: choices
$10^{6}$ TB · $10^{2}$ PB
$10^{9}$ TB · $10^{3}$ PB
$10^{9}$ TB · $10^{6}$ PB
$10^{12}$ TB · $10^{3}$ PB
:::

::: answer 정답 2번 · 풀이
**$10^{9}$ TB · $10^{3}$ PB**

두 문제 모두 "지수 빼기" 하나로 끝난다.

| 환산 | 지수 | 계산 | 결과 |
| --- | --- | --- | --- |
| 1 ZB → TB | 21 − 12 | $10^{9}$ | 10억 TB |
| 1 EB → PB | 18 − 15 | $10^{3}$ | 1,000 PB |

$10^{9}$ 는 10억이다. ZB와 TB 사이가 9칸 떨어져 있다는 것을 눈금(그림 1)에서 세어도 같은 답이 나온다. TB(10¹²)에서 ZB(10²¹)까지 칸을 세면 PB, EB를 지나 세 칸, 곧 $10^{9}$ 배다.

1번은 EB→PB에서 한 칸을 두 칸으로 센 값이고, 3번은 EB→PB를 PB가 아니라 TB 기준으로 바꾼 값이다. 4번은 ZB→TB를 $10^{12}$ 로 잡은 것으로, ZB를 $10^{24}$(YB)로 착각했을 때 나오는 숫자다.
:::

::: note 출처
51회 ADsP 복원 기출에서 다룬 데이터 크기 단위 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·수치는 새로 만들었습니다. 환산 값과 500 GB ÷ $2^{30}$ 계산은 직접 계산해 확인했습니다.
:::
:::
