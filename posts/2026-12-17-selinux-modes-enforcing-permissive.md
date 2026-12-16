---
title: "막느냐, 기록만 하느냐 — SELinux의 세 가지 동작 모드"
date: 2026-12-17
category: security
tags: [SELinux, 접근 통제, Permissive, Enforcing, 리눅스]
summary: "SELinux는 rwx 권한 위에 정책이라는 두 번째 검문소를 세운다. 그 검문소가 정책 위반을 차단하는지(Enforcing), 로그만 남기고 허용하는지(Permissive), 아예 꺼져 있는지(Disabled)를 세 갈래 통로로 비교한다. 모드가 아닌 정책 유형(Targeted)과, getenforce·setenforce·sestatus·/etc/selinux/config로 확인하고 바꾸는 법까지 정리한다."
difficulty: 중
answer: 2
practice_answer: 2
---

::: problem 기출 변형 · 1과목 시스템 보안
리눅스 보안 모듈 SELinux의 동작 모드 중, 정책을 위반하는 행위를 **로그로 기록만 하고 차단하지는 않는** 모드는?

::: choices
Enforcing
Permissive
Disabled
Targeted
:::
:::

::: diagram 같은 '정책 위반', 세 가지 다른 결과
SELinux의 동작 모드는 정책 위반 요청을 받았을 때 **무엇을 하느냐**로 갈린다. 막고 기록하면 Enforcing, 막지 않고 기록만 하면 Permissive, 애초에 검사하지 않으면 Disabled다. 네 번째 이름 Targeted은 모드가 아니라 **정책의 유형**이다.

<figure class="fig">
<svg viewBox="0 0 760 360" role="img" aria-labelledby="se-t">
  <title id="se-t">SELinux의 세 동작 모드 비교. Enforcing은 정책 위반을 차단하고 감사 로그를 남기며, Permissive는 허용하고 감사 로그만 남기며, Disabled는 검사하지 않고 기록도 남기지 않는다.</title>
  <defs>
    <marker id="se-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7c8aa8"/>
    </marker>
    <radialGradient id="se-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#f4d03f" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#f4d03f" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect x="0" y="0" width="760" height="360" fill="url(#se-glow)" opacity="0.6"/>

  <text x="380" y="24" text-anchor="middle" style="fill:#8fd8ea;font-size:11px">정책을 위반하는 접근 하나가 모드에 따라 이렇게 갈린다</text>

  <!-- Enforcing -->
  <rect x="20" y="40" width="720" height="84" rx="12" fill="#fc6255" fill-opacity="0.07" stroke="#fc6255" stroke-opacity="0.55" stroke-width="1.4"/>
  <text x="40" y="72" style="fill:#ff9b91;font-size:16px;font-weight:700">Enforcing</text>
  <text x="40" y="96" style="fill:#c98d86;font-size:10px">setenforce 1 · 기본 운영 모드</text>
  <rect x="210" y="60" width="120" height="44" rx="8" fill="#7c8aa8" fill-opacity="0.12" stroke="#7c8aa8" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="270" y="87" text-anchor="middle" style="fill:#c3ccdf;font-size:11.5px">정책 위반</text>
  <line x1="332" y1="82" x2="368" y2="82" stroke="#7c8aa8" stroke-width="1.5" marker-end="url(#se-ar)"/>
  <circle cx="398" cy="82" r="16" fill="#fc6255" fill-opacity="0.18" stroke="#fc6255" stroke-opacity="0.9" stroke-width="1.5"/>
  <path d="M392,76 L404,88 M404,76 L392,88" fill="none" stroke="#fc6255" stroke-width="2"/>
  <text x="426" y="78" style="fill:#ff9b91;font-size:13px;font-weight:700">차단</text>
  <text x="426" y="98" style="fill:#c98d86;font-size:10px">감사 로그(AVC)에 기록</text>

  <!-- Permissive -->
  <rect x="20" y="136" width="720" height="88" rx="12" fill="#f4d03f" fill-opacity="0.13" stroke="#f4d03f" stroke-opacity="0.9" stroke-width="1.8"/>
  <text x="40" y="170" style="fill:#f7e39a;font-size:16px;font-weight:700">Permissive</text>
  <text x="40" y="194" style="fill:#c9bd86;font-size:10px">setenforce 0 · 정책 테스트</text>
  <rect x="210" y="158" width="120" height="44" rx="8" fill="#7c8aa8" fill-opacity="0.12" stroke="#7c8aa8" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="270" y="185" text-anchor="middle" style="fill:#c3ccdf;font-size:11.5px">정책 위반</text>
  <line x1="332" y1="180" x2="368" y2="180" stroke="#7c8aa8" stroke-width="1.5" marker-end="url(#se-ar)"/>
  <circle cx="398" cy="180" r="16" fill="#83c167" fill-opacity="0.18" stroke="#83c167" stroke-opacity="0.9" stroke-width="1.5"/>
  <path d="M390,180 L396,186 L407,173" fill="none" stroke="#83c167" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="426" y="176" style="fill:#b9dcab;font-size:13px;font-weight:700">허용 (통과)</text>
  <text x="426" y="196" style="fill:#c9bd86;font-size:10px">감사 로그(AVC)에 기록만</text>

  <!-- Disabled -->
  <rect x="20" y="236" width="720" height="86" rx="12" fill="#7c8aa8" fill-opacity="0.06" stroke="#7c8aa8" stroke-opacity="0.4" stroke-width="1.3"/>
  <text x="40" y="268" style="fill:#c3ccdf;font-size:16px;font-weight:700">Disabled</text>
  <text x="40" y="292" style="fill:#7c8aa8;font-size:10px">SELINUX=disabled · 재부팅 필요</text>
  <rect x="210" y="257" width="120" height="44" rx="8" fill="#7c8aa8" fill-opacity="0.12" stroke="#7c8aa8" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="270" y="284" text-anchor="middle" style="fill:#c3ccdf;font-size:11.5px">정책 위반</text>
  <line x1="332" y1="279" x2="368" y2="279" stroke="#7c8aa8" stroke-width="1.5" marker-end="url(#se-ar)"/>
  <circle cx="398" cy="279" r="16" fill="#7c8aa8" fill-opacity="0.15" stroke="#7c8aa8" stroke-opacity="0.8" stroke-width="1.5"/>
  <path d="M391,279 L405,279" fill="none" stroke="#7c8aa8" stroke-width="2" stroke-linecap="round"/>
  <text x="426" y="275" style="fill:#c3ccdf;font-size:13px;font-weight:700">검사하지 않음</text>
  <text x="426" y="295" style="fill:#7c8aa8;font-size:10px">기록도 남지 않는다</text>

  <text x="380" y="344" text-anchor="middle" style="fill:#7c8aa8;font-size:10.5px">현재 모드는 getenforce · sestatus 로 확인한다</text>
</svg>
<figcaption>그림 1 — 가운데 노란 줄(Permissive)만 "막지 않고, 기록은 남긴다". 문제가 묻는 모드가 바로 이것이다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#fc6255"></i><b>Enforcing</b> 정책을 위반하면 차단하고 감사 로그에 남긴다.</li>
<li><i style="--c:#f4d03f"></i><b>Permissive</b> 정책을 위반해도 허용하되, 감사 로그에 기록만 한다.</li>
<li><i style="--c:#7c8aa8"></i><b>Disabled</b> SELinux 기능 자체를 끈다. 정책 검사도 기록도 없다.</li>
</ul>

그림 1의 가운데 줄에서 체크 표시(허용)와 로그 기록이 **동시에** 일어난다는 점이 핵심이다. "차단은 하지 않는데 기록은 남는다"는 조건을 만족하는 모드는 Permissive 하나다.
:::

::: explain 네 단계로 따라가기
## 1단계 — rwx 위에 두 번째 검문소를 세운다

리눅스의 기본 권한(`rwx`, 소유자·그룹·기타)은 **임의 접근 통제(DAC)** 다. 파일 소유자가 권한을 정하고, 커널은 그 권한표대로 허용한다. SELinux는 그 위에 **강제 접근 통제(MAC)** 라는 두 번째 검문소를 얹는다.

| 구분 | DAC (rwx) | MAC (SELinux) |
| --- | --- | --- |
| 판단 기준 | 소유자·그룹·기타와 `rwx` 비트 | 정책에 적힌 **도메인 → 타입** 허용 규칙 |
| 누가 정하나 | 파일 소유자 | 관리자가 정한 보안 정책 |
| 검사 결과 | 권한이 있으면 허용 | **DAC가 허용해도 정책이 거부하면 막힌다** |

SELinux는 모든 프로세스와 파일에 **컨텍스트(context)** 를 붙인다. 형식은 `사용자:역할:타입:레벨` 이다.

```bash
$ ls -Z /var/www/html/index.html
-rw-r--r--. root root system_u:object_r:httpd_sys_content_t:s0 /var/www/html/index.html
$ ps -eZ | grep httpd
system_u:system_r:httpd_t:s0     1123 ?        00:00:00 httpd
```

정책은 `httpd_t`(웹 서버 도메인)가 `httpd_sys_content_t`(웹 문서 타입)를 읽도록 허용한다. 반대로 `httpd_t` 가 사용자 홈의 `user_home_t` 파일을 읽으려 하면, rwx 권한이 있어도 정책에 없으므로 거부된다.

## 2단계 — 세 가지 모드: 막기 / 기록만 / 끄기

| 모드 | 정책 위반 시 | 감사 로그 | 주 용도 | 바꾸는 방법 |
| --- | --- | --- | --- | --- |
| **Enforcing** | **차단** | 남김 (AVC) | 기본 운영 | `setenforce 1` |
| **Permissive** | **허용** | **남김 (AVC)** | 정책 테스트·디버깅 | `setenforce 0` |
| **Disabled** | 검사 자체를 안 함 | 없음 | 기능 끔 | `/etc/selinux/config` 수정 + 재부팅 |

Permissive는 "정책을 읽지 않는다"는 뜻이 아니다. 정책을 그대로 불러들여 모든 접근을 검사하고, 위반을 발견하면 **차단 대신 기록만** 한다. 그래서 Enforcing으로 전환하기 전에 Permissive로 돌려 어떤 거부가 예정되는지 로그를 모으는 데 쓴다.

```bash
$ sudo ausearch -m AVC -ts recent     # 최근 AVC(접근 거부) 기록 보기
$ sudo audit2allow -a                 # 기록을 바탕으로 필요한 allow 규칙 제안
```

::: trap Permissive와 Disabled는 둘 다 '막지 않는다'로 뭉뚱그리지 않는다
두 모드 모두 접근을 차단하지는 않지만 결정적인 차이가 있다. **Permissive는 정책을 검사하고 위반을 AVC 로그로 남긴다.** Disabled는 SELinux 자체가 꺼져 정책을 검사하지도, 기록을 남기지도 않는다. 문제에서 "기록만 하고 차단하지 않는다"고 하면 Permissive다.
:::

## 3단계 — 확인하고 바꾸는 명령

현재 모드는 `getenforce` 와 `sestatus` 로 본다.

```bash
$ getenforce
Permissive

$ sudo setenforce 1
$ getenforce
Enforcing

$ sestatus
SELinux status:                 enabled
Current mode:                   permissive
Mode from config file:          enforcing
Loaded policy name:             targeted
```

`sestatus` 출력에는 두 가지 "모드"가 나란히 있다.

| 줄 | 뜻 |
| --- | --- |
| `Current mode` | 지금 이 순간의 모드 (`setenforce` 로 바뀌는 값) |
| `Mode from config file` | 부팅 때 적용될 설정 파일 값 |
| `Loaded policy name` | 불러온 정책의 이름 — 모드가 아니라 **정책 유형** |

`setenforce 0` 은 Permissive, `setenforce 1` 은 Enforcing으로 바꾼다. 이 명령은 **지금 실행 중인 상태만** 바꾸므로 재부팅하면 `/etc/selinux/config` 의 값으로 되돌아간다.

```bash
# /etc/selinux/config
SELINUX=enforcing        # enforcing | permissive | disabled
SELINUXTYPE=targeted     # 정책 유형 (targeted | mls | minimum)
```

::: trap setenforce로는 Disabled로 갈 수 없다
`setenforce` 가 오가는 곳은 Enforcing(`1`)과 Permissive(`0`) 두 모드 사이뿐이다. SELinux를 완전히 끄려면 `/etc/selinux/config` 의 `SELINUX=disabled` 로 고치고 **재부팅**해야 한다. 이미 Disabled인 상태에서는 `setenforce` 명령 자체가 실패한다. "setenforce 0으로 끈다"는 말은 틀리다.
:::

## 4단계 — Targeted은 모드가 아니라 정책 유형이다

보기 4번 `Targeted` 은 동작 모드 목록에 끼어든 이물질이다. 이것은 **SELINUXTYPE** 에 지정하는 정책의 종류다.

| 이름 | 분류 | 설명 |
| --- | --- | --- |
| Enforcing · Permissive · Disabled | **동작 모드** (`SELINUX`) | 위반을 차단·기록만·검사 안 함 |
| Targeted | **정책 유형** (`SELINUXTYPE`) | 기본값. 지정된 데몬(httpd, sshd 등)만 제한하고 나머지는 제한하지 않는다(unconfined) |
| MLS / MCS | 정책 유형 | 다단계 보안(군·정부 등)처럼 모든 주체를 분류해 제한한다 |
| Minimum | 정책 유형 | 최소한의 규칙만 담은 정책 |

`sestatus` 의 `Loaded policy name: targeted` 이 바로 이 값이다. **모드는 "얼마나 강하게 막을지"를 정하고, 정책 유형은 "무엇을 제한할지"를 정한다**고 구분하면 둘을 섞지 않게 된다.

::: note Permissive로 로그를 모으는 실무 흐름
1. 새 서비스를 올릴 때는 Permissive로 두고 정상 동작을 시키며 AVC 기록을 모은다.
2. `ausearch`·`audit2allow` 로 기록을 읽어, 정말 허용해야 할 접근인지 사람이 검토한다.
3. 필요한 규칙만 남기고 `setenforce 1` 로 Enforcing 전환, `/etc/selinux/config` 도 `enforcing` 으로 맞춘다.

"Permissive는 아무것도 안 하는 안전 모드"가 아니라, **Enforcing에 들어가기 전의 리허설 모드**다.
:::

::: trap Enforcing은 차단만 하고 기록은 안 한다? 아니다
Enforcing은 정책 위반을 **차단하고 동시에 기록**한다. Permissive와의 차이는 "차단하느냐"에만 있다. 기록 유무와 차단 유무를 두 축으로 나란히 놓고 보면 세 모드가 정확히 구분된다.

| 모드 | 차단 | 기록 |
| --- | --- | --- |
| Enforcing | O | O |
| Permissive | X | O |
| Disabled | X | X |
:::
:::

::: practice 같은 함정, 다른 옷
어느 리눅스 시스템에서 `sestatus` 의 일부가 아래와 같이 출력되었다.

```text
SELinux status:                 enabled
Current mode:                   permissive
Mode from config file:          enforcing
Loaded policy name:             targeted
```

**이 출력에 대한 설명으로 옳은 것은?**

::: choices
지금은 정책 위반을 차단하고 있으며, 다음 부팅 뒤에는 기록만 하게 된다
지금은 정책 위반을 기록만 하고 허용하며, 다음 부팅 뒤에는 차단하게 된다
지금도 다음 부팅 뒤에도 정책 위반을 기록만 하고 차단하지 않는다
SELinux가 꺼져 있어 정책을 검사하지 않는다
:::

::: answer 정답 2번 · 풀이
**지금은 정책 위반을 기록만 하고 허용하며, 다음 부팅 뒤에는 차단하게 된다**

두 줄을 따로 읽어야 한다.

| 줄 | 값 | 뜻 |
| --- | --- | --- |
| `Current mode` | permissive | 지금은 허용하고 기록만 한다 |
| `Mode from config file` | enforcing | 설정 파일은 enforcing — 부팅 때 적용된다 |
| `Loaded policy name` | targeted | 불러온 정책은 Targeted 유형 (모드가 아님) |

`setenforce 0` 으로 실행 중인 상태만 Permissive로 바꾼 뒤 설정 파일은 그대로 둔 전형적인 모습이다. 재부팅하면 `Mode from config file` 의 `enforcing` 이 적용되어 차단하게 된다.

1번은 지금 상태와 부팅 뒤 상태를 뒤집었다. 3번은 설정 파일 줄을 무시한 답으로, 부팅 뒤에도 permissive로 남는다고 본 것이다. 4번은 `SELinux status: enabled` 라는 첫 줄부터 틀렸다 — Disabled라면 검사를 아예 하지 않는다.

| 출력 줄 | 읽는 법 |
| --- | --- |
| `SELinux status: enabled` | 기능이 켜져 있다 (Disabled가 아니다) |
| `Current mode: permissive` | 지금은 기록만 (setenforce 0 상태) |
| `Mode from config file: enforcing` | 부팅 뒤에는 차단 |
| `Loaded policy name: targeted` | 정책 유형은 Targeted |
:::

::: note 출처
2026년 4회 정보보안기사 복원 기출에서 다룬 SELinux 동작 모드 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·출력 예시는 새로 만들었습니다. `getenforce`·`setenforce`·`sestatus`·`/etc/selinux/config` 표기는 RHEL 계열 배포판의 표준 동작을 바탕으로 정리했습니다.
:::
:::
