---
title: "봉투에 찍는 전자 도장 — DNSSEC은 무결성을 증명하고 내용은 숨기지 않는다"
date: 2026-12-27
category: security
tags: [DNSSEC, DNS 보안, RRSIG, DNSKEY, DS, 신뢰 사슬, DoH, 무결성]
summary: "DNSSEC은 DNS 응답에 전자서명을 붙여 '이 응답이 진짜 그 존에서 왔고 변조되지 않았다'는 것을 증명한다. RRSIG·DNSKEY·DS 레코드가 루트부터 이어지는 신뢰 사슬을 만들지만, 질의와 응답의 내용을 암호화하지는 않는다 — 기밀성은 DoH·DoT가 맡는다. 두 기술이 각각 무엇을 주고 무엇을 주지 않는지 구분한다."
difficulty: 상
answer: 2
practice_answer: 3
---

::: problem 기출 변형 · 2과목 네트워크 보안
DNSSEC에 대한 설명으로 **옳지 않은** 것은?

::: choices
DNS 응답의 무결성과 송신자 인증을 전자서명으로 보장한다.
DNS 질의와 응답을 암호화해 기밀성을 제공한다.
존 데이터에 대한 전자서명(RRSIG)과 키 체계를 사용한다.
응답 위·변조를 탐지할 수 있다.
:::
:::

::: diagram 전자 도장이 찍힌 봉투, 그러나 봉투는 투명하다
DNSSEC은 DNS 응답이 **진짜 그 존(zone)에서 왔고 변조되지 않았음**을 전자서명으로 증명한다. 그림 1 왼쪽처럼 응답 봉투에는 `RRSIG` 라는 전자 도장이 찍혀 리졸버가 `DNSKEY` 공개키로 검증할 수 있지만, **봉투 안의 내용(`www.example.kr → 203.0.113.7`)은 그대로 보인다**. 기밀성은 DNSSEC이 주는 것이 아니라 오른쪽의 DoH·DoT가 주는 별개의 것이다. 정답은 옳지 않은 설명인 ② **DNS 질의와 응답을 암호화해 기밀성을 제공한다**이다.

<figure class="fig">
<svg viewBox="0 0 760 560" role="img" aria-labelledby="dn-t">
  <title id="dn-t">DNSSEC 도해. 맨 위에 루트 존의 KSK에서 .kr의 DS, .kr DNSKEY, example.kr의 DS를 거쳐 A 레코드의 RRSIG를 검증하는 신뢰 사슬이 상자와 화살표로 있다. 가운데 왼쪽에는 내용이 그대로 보이는 응답 봉투에 RRSIG 전자서명이 찍혀 있고, 아래 상태 칩에 무결성 확인, 출처 인증 확인, 기밀성 없음이 표시된다. 가운데 오른쪽에는 DoH와 DoT의 암호문 봉투가 있어 기밀성은 주지만 존 데이터 출처 인증과 서명 검증은 없다고 표시된다. 아래 네 보기 카드에서 2번 '질의와 응답을 암호화해 기밀성을 제공한다'가 초록색 정답이다.</title>
  <defs>
    <marker id="dn-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#8fd8ea"/>
    </marker>
    <marker id="dn-gy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#f7e39a"/>
    </marker>
    <radialGradient id="dn-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#fc6255" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#fc6255" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="560" fill="url(#dn-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#ff9b91;font-size:11px">DNSSEC — 응답 봉투에 전자 도장을 찍는다. 봉투 안의 내용은 여전히 보인다</text>

  <rect x="20" y="40" width="140" height="56" rx="8" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="90" y="62" text-anchor="middle" style="fill:#d3e9f2;font-size:10.5px;font-weight:700">루트 존 (.)</text>
  <text x="90" y="80" text-anchor="middle" style="fill:#9fb0c8;font-size:8.5px">KSK = 신뢰 앵커</text>

  <line x1="164" y1="68" x2="228" y2="68" stroke="#f7e39a" stroke-width="1.6" marker-end="url(#dn-gy)"/>
  <text x="196" y="60" text-anchor="middle" style="fill:#f7e39a;font-size:8.5px;font-weight:700">DS</text>

  <rect x="234" y="40" width="150" height="56" rx="8" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="309" y="62" text-anchor="middle" style="fill:#d3e9f2;font-size:10.5px;font-weight:700">.kr TLD 존</text>
  <text x="309" y="80" text-anchor="middle" style="fill:#9fb0c8;font-size:8.5px">DNSKEY 게시</text>

  <line x1="388" y1="68" x2="452" y2="68" stroke="#f7e39a" stroke-width="1.6" marker-end="url(#dn-gy)"/>
  <text x="420" y="60" text-anchor="middle" style="fill:#f7e39a;font-size:8.5px;font-weight:700">DS</text>

  <rect x="458" y="40" width="282" height="56" rx="8" fill="#58c4dd" fill-opacity="0.07" stroke="#58c4dd" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="599" y="62" text-anchor="middle" style="fill:#d3e9f2;font-size:10.5px;font-weight:700">example.kr 존</text>
  <text x="599" y="80" text-anchor="middle" style="fill:#9fb0c8;font-size:8.5px">DNSKEY · RRSIG(A 레코드)</text>

  <text x="20" y="112" style="fill:#f7e39a;font-size:8.5px">상위 존의 DS 레코드가 하위 존 DNSKEY의 해시를 보증 → 루트의 신뢰 앵커까지 거슬러 확인 = 신뢰 사슬</text>

  <rect x="20" y="120" width="360" height="212" rx="12" fill="#58c4dd" fill-opacity="0.04" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="32" y="142" style="fill:#8fd8ea;font-size:11.5px;font-weight:700">DNSSEC — 서명을 붙인 응답</text>

  <rect x="32" y="152" width="336" height="118" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.5" stroke-width="1.1"/>
  <text x="44" y="172" style="fill:#9fb0c8;font-size:8px">질의: www.example.kr  A ?</text>
  <text x="44" y="192" style="fill:#d3e9f2;font-size:9px;font-family:ui-monospace,monospace">www.example.kr  A  203.0.113.7  TTL 300</text>
  <text x="360" y="192" text-anchor="end" style="fill:#ff9b91;font-size:8px">← 내용 그대로 보임</text>

  <rect x="44" y="202" width="312" height="60" rx="7" fill="#f4d03f" fill-opacity="0.07" stroke="#f4d03f" stroke-opacity="0.7" stroke-width="1.2" stroke-dasharray="5 4"/>
  <text x="56" y="220" style="fill:#f7e39a;font-size:9.5px;font-weight:700">RRSIG — 응답 RRset 에 찍힌 전자서명</text>
  <text x="56" y="237" style="fill:#c3ccdf;font-size:8.5px">존의 개인키로 서명 → DNSKEY 공개키로 검증</text>
  <text x="56" y="253" style="fill:#c3ccdf;font-size:8.5px">서명이 맞지 않으면 응답을 버린다 (위·변조 탐지)</text>

  <rect x="32" y="282" width="104" height="28" rx="7" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.65" stroke-width="1.1"/>
  <text x="84" y="300" text-anchor="middle" style="fill:#b9dcab;font-size:8.5px;font-weight:700">무결성 ✓</text>
  <rect x="142" y="282" width="120" height="28" rx="7" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.65" stroke-width="1.1"/>
  <text x="202" y="300" text-anchor="middle" style="fill:#b9dcab;font-size:8.5px;font-weight:700">출처 인증 ✓</text>
  <rect x="268" y="282" width="100" height="28" rx="7" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.7" stroke-width="1.2"/>
  <text x="318" y="300" text-anchor="middle" style="fill:#ff9b91;font-size:8.5px;font-weight:700">기밀성 ✕</text>

  <rect x="400" y="120" width="340" height="212" rx="12" fill="#83c167" fill-opacity="0.03" stroke="#83c167" stroke-opacity="0.45" stroke-width="1.3"/>
  <text x="412" y="142" style="fill:#b9dcab;font-size:11.5px;font-weight:700">DoH · DoT — 내용을 암호화하는 별도 기술</text>

  <rect x="412" y="152" width="316" height="118" rx="9" fill="#83c167" fill-opacity="0.05" stroke="#83c167" stroke-opacity="0.5" stroke-width="1.1"/>
  <rect x="424" y="164" width="168" height="24" rx="4" fill="#83c167" fill-opacity="0.16"/>
  <text x="434" y="180" style="fill:#b9dcab;font-size:8.5px;font-family:ui-monospace,monospace">▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓</text>
  <text x="606" y="180" style="fill:#b9dcab;font-size:8px">HTTPS / TLS 암호문</text>
  <text x="424" y="210" style="fill:#c3ccdf;font-size:8.5px">클라이언트 ↔ 리졸버 사이의 DNS 질의·응답을</text>
  <text x="424" y="227" style="fill:#c3ccdf;font-size:8.5px">HTTPS(DoH) · TLS(DoT)로 감싸 내용을 숨긴다</text>
  <text x="424" y="250" style="fill:#9fb0c8;font-size:8px">전송 구간은 보호하지만, 존 데이터의 출처를 증명하지는 않는다</text>

  <rect x="412" y="282" width="96" height="28" rx="7" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.65" stroke-width="1.1"/>
  <text x="460" y="300" text-anchor="middle" style="fill:#b9dcab;font-size:8.5px;font-weight:700">기밀성 ✓</text>
  <rect x="514" y="282" width="116" height="28" rx="7" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.7" stroke-width="1.2"/>
  <text x="572" y="300" text-anchor="middle" style="fill:#ff9b91;font-size:8.5px;font-weight:700">존 출처 인증 ✕</text>
  <rect x="636" y="282" width="92" height="28" rx="7" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.7" stroke-width="1.2"/>
  <text x="682" y="300" text-anchor="middle" style="fill:#ff9b91;font-size:8.5px;font-weight:700">서명 검증 ✕</text>

  <rect x="20" y="346" width="171" height="70" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="367" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">① 무결성·출처 인증</text>
  <text x="34" y="385" style="fill:#c3ccdf;font-size:8.5px">전자서명으로 보장</text>
  <text x="34" y="400" style="fill:#c3ccdf;font-size:8.5px">옳은 설명</text>

  <rect x="203" y="346" width="171" height="70" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="217" y="367" style="fill:#b9dcab;font-size:10.5px;font-weight:700">② 암호화해 기밀성</text>
  <text x="360" y="367" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">정답</text>
  <text x="217" y="385" style="fill:#c3ccdf;font-size:8.5px">질의·응답 내용을 숨긴다</text>
  <text x="217" y="400" style="fill:#c3ccdf;font-size:8.5px">→ DNSSEC 아님 (DoH)</text>

  <rect x="386" y="346" width="171" height="70" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="367" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">③ RRSIG·키 체계</text>
  <text x="400" y="385" style="fill:#c3ccdf;font-size:8.5px">존 데이터에 서명</text>
  <text x="400" y="400" style="fill:#c3ccdf;font-size:8.5px">옳은 설명</text>

  <rect x="569" y="346" width="171" height="70" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="367" style="fill:#8fd8ea;font-size:10.5px;font-weight:700">④ 위·변조 탐지</text>
  <text x="583" y="385" style="fill:#c3ccdf;font-size:8.5px">서명 검증 실패를 잡아냄</text>
  <text x="583" y="400" style="fill:#c3ccdf;font-size:8.5px">옳은 설명</text>

  <rect x="20" y="436" width="720" height="44" rx="10" fill="#83c167" fill-opacity="0.08" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="36" y="463" style="fill:#b9dcab;font-size:10.5px;font-weight:700">정답 ② DNSSEC은 암호화하지 않는다 — 서명으로 무결성·출처를 증명할 뿐, 기밀성은 DoH·DoT의 몫</text>

  <rect x="20" y="490" width="720" height="36" rx="9" fill="#58c4dd" fill-opacity="0.06" stroke="#58c4dd" stroke-opacity="0.4" stroke-width="1.1"/>
  <text x="36" y="513" style="fill:#8fd8ea;font-size:9px">레코드 — DNSKEY(존 공개키) · RRSIG(RRset 서명) · DS(상위 존이 하위 DNSKEY를 보증) · NSEC/NSEC3(없는 이름 증명)</text>

  <text x="380" y="548" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">보기 ① ○ · ② ✕ (정답) · ③ ○ · ④ ○ — '옳지 않은 것' 하나만 고른다</text>
</svg>
<figcaption>그림 1 — DNSSEC은 응답 봉투에 <b>전자 도장(RRSIG)</b> 을 찍을 뿐, 봉투 안의 내용은 그대로 둔다. <b>내용을 숨기는 것(기밀성)</b> 은 오른쪽 <b>DoH · DoT</b> 의 몫이다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#f4d03f"></i><b>전자서명 RRSIG</b> 응답이 진짜 그 존에서 왔고 변조되지 않았음을 증명한다.</li>
<li><i style="--c:#fc6255"></i><b>기밀성 없음</b> 질의·응답 내용은 평문으로 오간다 — 읽을 수는 있다.</li>
<li><i style="--c:#83c167"></i><b>DoH · DoT</b> 내용을 암호화하는 별개 기술. 존 데이터의 출처를 증명하지는 않는다.</li>
</ul>
:::

::: explain 네 단계로 따라가기
## 1단계 — DNS에는 응답이 진짜인지 확인할 장치가 없다

DNS는 "이 이름의 IP가 뭐지?"를 묻고 답하는 시스템인데, 원래 설계에는 **답을 누가 보냈는지 검증하는 장치가 없다**. 그래서 공격자가 가짜 응답을 끼워 넣으면(캐시 포이즈닝·DNS 스푸핑) 클라이언트와 리졸버는 그대로 믿는다.

**DNSSEC(DNS Security Extensions)** 은 여기에 **전자서명**을 붙인다. 존(zone)의 운영자가 자기 레코드 묶음(RRset)을 개인키 $SK_{\text{존}}$ 으로 서명해 두면($\sigma = \text{Sign}(SK_{\text{존}}, \text{RRset})$), 리졸버는 공개키 $PK_{\text{존}}$ 으로 그 서명을 검증한다.

| DNSSEC이 주는 것 | DNSSEC이 주지 않는 것 |
| --- | --- |
| 응답 **무결성** — 값이 변조되지 않았음 | **기밀성** — 질의·응답 내용은 그대로 평문으로 보인다 |
| **송신자(출처) 인증** — 진짜 그 존이 서명했음 | 익명성·접근 통제 |
| 응답 **위·변조 탐지** — 서명이 맞지 않으면 버린다 | 서버 자체의 침해 방지 |

::: formula
$$\text{검증}: \quad \text{Verify}\bigl(\text{DNSKEY}_{\text{존}},\; \text{RRSIG},\; \text{RRset}\bigr) = \text{valid} \;\Longrightarrow\; \text{응답을 믿는다}$$
:::

## 2단계 — 네 가지 레코드가 서명 체계를 이룬다

| 레코드 | 하는 일 | 비유 |
| --- | --- | --- |
| **DNSKEY** | 존의 공개키(서명 검증용·키 서명용)를 게시한다 | 도장의 **대조 견본** |
| **RRSIG** | RRset(같은 이름·타입의 레코드 묶음)의 전자서명 | 봉투에 찍힌 **전자 도장** |
| **DS** | 상위 존이 하위 존 DNSKEY의 해시를 서명해 게시한다 | 부모가 찍어 준 **신분 보증** |
| **NSEC / NSEC3** | "그런 이름은 없다"는 것을 서명으로 증명(부인 증명) | 없는 이름의 **확인 도장** |

::: note RRSIG이 서명하는 대상
RRSIG은 개별 레코드 하나가 아니라 같은 이름·같은 타입의 레코드 묶음 **RRset** 전체에 붙는다. 그래서 `A` 레코드가 여러 개여도 서명은 한 벌이다.
:::

## 3단계 — 신뢰 사슬: 루트에서 도메인까지 도장을 이어 붙인다

리졸버가 `example.kr` 의 `A` 레코드 서명을 검증하려면, "그 서명을 만든 `DNSKEY` 가 정말 `example.kr` 의 키인가"도 확인해야 한다.

<div class="pipeline">
<div class="flow" role="img" aria-label="DNSSEC 신뢰 사슬: 루트 KSK에서 .kr의 DS, .kr DNSKEY에서 example.kr의 DS, example.kr DNSKEY로 RRSIG를 검증한다.">
<span class="flow-step">루트 KSK</span><span class="flow-arrow" aria-hidden="true">→</span><span class="flow-step">DS(.kr)</span><span class="flow-arrow" aria-hidden="true">→</span><span class="flow-step">DNSKEY(.kr)</span><span class="flow-arrow" aria-hidden="true">→</span><span class="flow-step">DS(example.kr)</span><span class="flow-arrow" aria-hidden="true">→</span><span class="flow-step is-hot">RRSIG 검증</span>
</div>
<p class="pipeline-cap">그림 2 — 신뢰 사슬(chain of trust). 위쪽 도장이 아래쪽 키를 보증한다.</p>
</div>

::: formula
$$\text{루트 KSK(신뢰 앵커)} \;\to\; \text{DS}_{.kr} \;\to\; \text{DNSKEY}_{.kr} \;\to\; \text{DS}_{example.kr} \;\to\; \text{DNSKEY}_{example.kr} \;\to\; \text{RRSIG}(\text{RRset})$$
:::

중간에 한 고리라도 서명이 맞지 않으면 리졸버는 응답을 받아들이지 않는다(보통 `SERVFAIL`). 공격자가 가짜 `A` 레코드를 끼워 넣어도 존의 개인키 없이는 RRSIG을 만들 수 없으므로 **위·변조가 탐지된다** — 문제의 ①·③·④가 맞는 설명인 이유다.

::: trap "DNSSEC을 쓰면 도청도 막힌다"
DNSSEC은 **서명** 기술이지 **암호화** 기술이 아니다. 질의와 응답의 내용은 여전히 평문으로 오가서 중간에서 **읽을 수 있다**. 내용을 숨기려면 **DoH(DNS over HTTPS)** · **DoT(DNS over TLS)** 같은 별도 기술을 함께 써야 한다 — 문제의 ②가 옳지 않은 설명인 이유다.
:::

::: trap "서명 검증과 암호화는 같은 말이다"
전자서명은 **개인키로 서명·공개키로 검증**해서 "변조되지 않았음·누가 보냈음"을 확인한다. 암호화는 **키를 가진 사람만 읽게** 값을 뒤섞는다. 목적이 다르다: 서명 → 무결성·인증, 암호화 → 기밀성.
:::

::: trap "DNSSEC이면 서버가 침해당해도 안전하다"
DNSSEC은 **응답이 진짜 그 존의 서명과 일치하는지**만 본다. 존의 개인키가 유출되거나 서버가 통째로 장악되면 공격자도 유효한 서명을 만들 수 있다. 키 보관·교체(키 롤오버)가 함께 필요한 이유다.
:::

## 4단계 — 보기를 하나씩 검산 (옳지 않은 것 하나)

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① DNS 응답의 무결성과 송신자 인증을 전자서명으로 보장 | **O** | DNSSEC의 정의 그 자체다 |
| ② **DNS 질의와 응답을 암호화해 기밀성을 제공** | **✕ → 정답** | DNSSEC은 암호화하지 않는다. 기밀성은 DoH·DoT의 몫 |
| ③ 존 데이터에 대한 전자서명(RRSIG)과 키 체계를 사용 | **O** | RRSIG·DNSKEY·DS로 서명과 키를 관리한다 |
| ④ 응답 위·변조를 탐지할 수 있다 | **O** | 서명 검증에 실패한 응답은 버리므로 변조를 잡아낸다 |

"옳지 않은 것"을 묻는다. ①·③·④는 모두 DNSSEC의 실제 기능이고, ②만 암호화(기밀성) 이야기다. 정답은 ②다.

::: note 한 줄 판별
**"DNSSEC = 전자서명으로 무결성·출처 인증 · 기밀성은 없음(DoH·DoT가 담당)."**
:::

::: note 함께 보기
- [「IP는 그대로, MAC만 바꾼다 — ARP 스푸핑과 중간자 공격」](/posts/2026-12-26-arp-spoofing-mitm/) — 인증 없는 프로토콜을 속이는 또 다른 사례
- [「방화벽이 기억하는 것 — 상태 기반(Stateful) 검사와 연결 상태 테이블」](/posts/2026-12-25-stateful-inspection-firewall/) — 전송 구간과 세션을 지키는 다른 층의 장치
- [「한 통의 요청이 수백 통의 응답으로 — 스머프(Smurf) 공격」](/posts/2026-12-24-smurf-broadcast-amplification/) — 응답을 위조·증폭하는 공격과 그 대응
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 DNSSEC과 DNS over HTTPS(DoH)에 대한 설명으로 **옳은** 것은?

::: choices
DNSSEC은 DNS 메시지를 암호화하고, DoH는 전자서명으로 응답을 검증한다.
DNSSEC은 존 전송(zone transfer)을 암호화해 내용을 숨긴다.
DoH는 클라이언트와 리졸버 사이의 DNS 질의·응답을 HTTPS로 암호화해 기밀성을 제공한다.
DoH를 쓰면 DNS 응답이 해당 도메인 존에서 서명된 데이터임을 증명할 수 있다.
:::

::: answer 정답 3번 · 풀이
**DoH는 클라이언트와 리졸버 사이의 DNS 질의·응답을 HTTPS로 암호화해 기밀성을 제공한다.**

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① DNSSEC은 암호화, DoH는 서명 | X | **거꾸로다**. DNSSEC = 전자서명(무결성·인증), DoH = HTTPS 암호화(기밀성) |
| ② DNSSEC이 존 전송을 암호화 | X | DNSSEC은 존 데이터에 서명할 뿐 암호화하지 않는다 |
| ③ **DoH가 HTTPS로 질의·응답을 암호화** | **O → 정답** | 클라이언트와 리졸버 사이 구간의 기밀성을 제공한다 |
| ④ DoH만 있으면 존에서 서명된 데이터임을 증명 | X | HTTPS는 전송 구간을 보호한다. 응답이 **존에서 서명된 데이터인지**는 DNSSEC이 검증한다 |

| 기술 | 주는 것 | 주지 않는 것 |
| --- | --- | --- |
| DNSSEC | 무결성 · 출처 인증 · 변조 탐지 | 기밀성(내용은 평문) |
| DoH / DoT | 전송 구간의 기밀성 | 존 데이터의 출처 인증·서명 검증 |

두 기술은 **경쟁 관계가 아니라 서로 다른 층**을 채운다. 함께 쓰면 "내용은 못 읽게, 값은 못 바꾸게"가 된다.

::: note 출처
2026년 2회 정보보안기사 복원 기출에서 다룬 DNSSEC 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다.
:::
:::
:::
