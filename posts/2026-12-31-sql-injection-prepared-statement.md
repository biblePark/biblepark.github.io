---
title: "입력칸의 따옴표 하나가 조건절을 바꾼다 — SQL 인젝션과 준비된 구문"
date: 2026-12-31
category: security
tags: [SQL 인젝션, SQLi, 준비된 구문, 바인드 변수, XSS, CSRF, LDAP 인젝션, 입력 검증, 웹 보안]
summary: "SQL 인젝션은 입력값이 데이터 자리가 아니라 SQL 문법으로 해석되어 질의의 구조를 바꾸는 공격이다. 로그인 아이디 칸에 ' OR 1=1 -- 을 넣으면 WHERE 절이 언제나 참이 되고 주석 기호가 비밀번호 비교를 지워 인증이 뚫린다. XSS·CSRF·LDAP 인젝션과 가르는 기준을 세우고, 준비된 구문(바인드 변수)이 구조와 값을 어떻게 갈라 두는지 네 보기를 검산한다."
difficulty: 하
answer: 1
practice_answer: 2
---

::: problem 기출 변형 · 3과목 애플리케이션 보안
로그인 입력 폼의 아이디 항목에 `' OR 1=1 --` 같은 문자열을 넣어 인증을 우회하는 공격은 무엇인가?

::: choices
SQL 인젝션
XSS(크로스 사이트 스크립팅)
CSRF(사이트 간 요청 위조)
LDAP 인젝션
:::
:::

::: diagram 입력값이 '값'이 아니라 'SQL 문법'으로 읽히는 순간
그림 1 가운데처럼 서버가 아이디·비밀번호를 **문자열로 이어 붙여** SQL을 만들면, 로그인 칸에 넣은 `' OR 1=1 --` 이 데이터 자리를 빠져나와 **문법**으로 읽힌다. 닫는 따옴표를 먼저 넣어 아이디 조건을 끝내고, `OR 1=1` 로 WHERE 절 전체를 참으로 만들고, `--` 로 그 뒤의 비밀번호 비교를 통째로 주석 처리한다. 비밀번호를 몰라도 첫 행이 돌아와 로그인이 된다 — 이것이 **SQL 인젝션**이다. 아래 초록 상자처럼 구조와 값을 갈라 두면 같은 문자열도 그냥 데이터로만 비교된다. 정답은 **①**.

<figure class="fig">
<svg viewBox="0 0 760 500" role="img" aria-labelledby="sq-t">
  <title id="sq-t">SQL 인젝션 도해. 첫째 상자는 정상 입력일 때 서버가 만드는 SQL 질의다. 둘째 상자에서는 공격자가 아이디 칸에 넣은 따옴표 OR 1=1 주석 문자열이 이어 붙인 SQL의 WHERE 절을 아이디 공백 OR 1=1 로 바꾸고, 주석 기호 뒤의 비밀번호 비교를 지워 인증을 우회한다. 셋째 상자에서는 준비된 구문의 물음표 자리에 값이 바인드 변수로 전달되어 입력값이 문법으로 해석되지 않는다는 것을 보여 준다. 아래 네 보기 카드 가운데 1번 SQL 인젝션이 초록색 정답이다.</title>
  <defs>
    <marker id="sq-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#ff9b91"/>
    </marker>
    <radialGradient id="sq-glow" cx="50%" cy="6%" r="80%">
      <stop offset="0%" stop-color="#fc6255" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#fc6255" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="760" height="500" fill="url(#sq-glow)"/>
  <text x="380" y="22" text-anchor="middle" style="fill:#ff9b91;font-size:11px">SQL 인젝션 — 데이터 자리에 넣은 입력이 SQL 문법으로 해석되는 순간</text>

  <rect x="20" y="36" width="720" height="60" rx="10" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="34" y="54" style="fill:#8fd8ea;font-size:8.8px;font-weight:700">① 서버가 이어 붙여 만드는 SQL — 정상 입력</text>
  <text x="34" y="74" style="fill:#d3e9f2;font-size:8.3px;font-family:ui-monospace,monospace">SELECT * FROM 회원 WHERE 아이디 = 'hong' AND 비밀번호 = 'pw1234'</text>
  <text x="34" y="89" style="fill:#9fb0c8;font-size:8.2px">→ 조건을 만족하는 hong 한 명만 돌아온다 (비밀번호까지 맞았을 때만)</text>

  <rect x="20" y="106" width="720" height="158" rx="10" fill="#fc6255" fill-opacity="0.05" stroke="#fc6255" stroke-opacity="0.5" stroke-width="1.2"/>
  <text x="34" y="124" style="fill:#ff9b91;font-size:8.8px;font-weight:700">② 공격자가 아이디 칸에 넣은 값 — 데이터가 문법이 된다</text>
  <rect x="34" y="132" width="232" height="24" rx="5" fill="#fc6255" fill-opacity="0.14" stroke="#fc6255" stroke-opacity="0.8" stroke-width="1.1"/>
  <text x="42" y="148" style="fill:#ffd2cb;font-size:8.8px;font-family:ui-monospace,monospace">' OR 1=1 --</text>
  <text x="276" y="148" style="fill:#ff9b91;font-size:8px">← 아이디 입력칸</text>
  <text x="384" y="148" style="fill:#ff9b91;font-size:8px">↓ 서버가 이어 붙인 SQL</text>

  <rect x="34" y="164" width="692" height="42" rx="6" fill="#fc6255" fill-opacity="0.10" stroke="#fc6255" stroke-opacity="0.55" stroke-width="1.1"/>
  <text x="44" y="181" style="fill:#ffd2cb;font-size:8.3px;font-family:ui-monospace,monospace">SELECT * FROM 회원 WHERE 아이디 = '' OR 1=1 --' AND 비밀번호 = 'x'</text>
  <text x="44" y="198" style="fill:#c3ccdf;font-size:8px">아이디 = '' (거짓) OR 1=1 (항상 참) → WHERE 전체가 참   ·   -- 뒤는 주석 → 비밀번호 비교 사라짐</text>

  <text x="34" y="226" style="fill:#ff9b91;font-size:8.3px;font-weight:700">결과 — 회원 테이블의 첫 행 반환 → 비밀번호를 몰라도 로그인 성공 (인증 우회)</text>
  <text x="34" y="246" style="fill:#9fb0c8;font-size:8px">같은 문자열을 준비된 구문에 넣으면 → 아이디가 이 문자열인 회원만 찾는다 → 0행 (인증 실패)</text>

  <rect x="20" y="272" width="720" height="90" rx="10" fill="#83c167" fill-opacity="0.06" stroke="#83c167" stroke-opacity="0.55" stroke-width="1.2"/>
  <text x="34" y="290" style="fill:#b9dcab;font-size:8.8px;font-weight:700">③ 준비된 구문(Parameterized Query) — SQL 구조와 값을 갈라 둔다</text>
  <text x="34" y="310" style="fill:#dff0d7;font-size:8.3px;font-family:ui-monospace,monospace">SELECT * FROM 회원 WHERE 아이디 = ? AND 비밀번호 = ?    ← 구조는 미리 고정</text>
  <text x="34" y="328" style="fill:#c3ccdf;font-size:8.2px">값은 ? 자리에 바인드 변수로 전달 — 입력값은 SQL 문법이 아니라 그냥 문자열 데이터로만 비교된다</text>
  <text x="34" y="346" style="fill:#9fb0c8;font-size:8.2px">→ 같은 ' OR 1=1 -- 를 넣어도 인증 우회가 일어나지 않는다</text>

  <rect x="20" y="376" width="171" height="78" rx="9" fill="#83c167" fill-opacity="0.10" stroke="#83c167" stroke-opacity="0.8" stroke-width="1.5"/>
  <text x="34" y="399" style="fill:#b9dcab;font-size:9.8px;font-weight:700">① SQL 인젝션</text>
  <text x="177" y="399" text-anchor="end" style="fill:#b9dcab;font-size:8.5px;font-weight:700">정답</text>
  <text x="34" y="418" style="fill:#c3ccdf;font-size:8.2px">입력값이 SQL 문법으로 해석</text>
  <text x="34" y="435" style="fill:#b9dcab;font-size:8.2px">→ 인증 우회 (정답)</text>

  <rect x="203" y="376" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="217" y="399" style="fill:#8fd8ea;font-size:9.8px;font-weight:700">② XSS</text>
  <text x="217" y="418" style="fill:#c3ccdf;font-size:8.2px">브라우저에서 스크립트 실행</text>
  <text x="217" y="435" style="fill:#9fb0c8;font-size:8.2px">→ 피해자는 사이트 이용자</text>

  <rect x="386" y="376" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="400" y="399" style="fill:#8fd8ea;font-size:9.8px;font-weight:700">③ CSRF</text>
  <text x="400" y="418" style="fill:#c3ccdf;font-size:8.2px">로그인된 사용자의 권한으로</text>
  <text x="400" y="435" style="fill:#9fb0c8;font-size:8.2px">→ 의도 않은 요청을 위조</text>

  <rect x="569" y="376" width="171" height="78" rx="9" fill="#58c4dd" fill-opacity="0.05" stroke="#58c4dd" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="583" y="399" style="fill:#8fd8ea;font-size:9.8px;font-weight:700">④ LDAP 인젝션</text>
  <text x="583" y="418" style="fill:#c3ccdf;font-size:8.2px">LDAP 검색 필터를 조작한다</text>
  <text x="583" y="435" style="fill:#9fb0c8;font-size:8.2px">→ SQL 문이 아니라 디렉터리 질의</text>

  <text x="380" y="484" text-anchor="middle" style="fill:#7c8aa8;font-size:9.5px">정답 ① — 입력값이 SQL 문의 구조를 바꿔 조건을 참으로 만들고 인증을 우회한다</text>
</svg>
<figcaption>그림 1 — 위에서 아래로: 정상 질의 → 입력값이 <b>WHERE 절을 바꿔</b> 인증을 통과 → 구조와 값을 갈라 둔 <b>준비된 구문</b>은 같은 문자열도 데이터로만 다룬다.</figcaption>
</figure>

<ul class="legend">
<li><i style="--c:#fc6255"></i><b>SQL 인젝션 — 정답 ①</b> 입력값이 SQL 문법으로 읽혀 질의 구조(WHERE 절)를 바꾼다.</li>
<li><i style="--c:#83c167"></i><b>준비된 구문</b> SQL 구조는 먼저 고정하고, 값은 <code>?</code> 자리에 바인드 변수로만 전달한다.</li>
<li><i style="--c:#58c4dd"></i><b>나머지 셋</b> XSS는 브라우저 스크립트, CSRF는 권한 있는 요청 위조, LDAP 인젝션은 디렉터리 질의 조작.</li>
</ul>
:::

::: explain 데이터 자리와 문법 자리 — SQL 인젝션의 원리와 대응
## 1단계 — 문자열로 이어 붙이는 순간 취약해진다

서버가 로그인 확인용 SQL을 이렇게 만든다고 하자.

```python
sql = "SELECT * FROM 회원 WHERE 아이디 = '" + user_id + "' AND 비밀번호 = '" + user_pw + "'"
cur.execute(sql)
```

사용자가 아이디 칸에 `' OR 1=1 --` 을 넣으면 완성되는 문장은 이렇게 바뀐다.

```sql
SELECT * FROM 회원 WHERE 아이디 = '' OR 1=1 --' AND 비밀번호 = 'x'
```

| 입력 조각 | SQL에서 하는 일 |
| --- | --- |
| `'` | 아이디의 문자열을 **일찍 닫는다** — `아이디 = ''` |
| `OR 1=1` | 앞 조건이 거짓이어도 **전체를 참**으로 만든다 |
| `--` | 그 뒤의 `' AND 비밀번호 = 'x'` 를 **주석**으로 시작한다 — 비밀번호 비교가 사라진다 |

::: formula
$$\text{아이디} = \text{''}\ (\text{거짓}) \;\lor\; 1 = 1\ (\text{참}) \;\equiv\; \text{참} \quad\Longrightarrow\quad \text{비밀번호 조건은 } \texttt{--} \text{ 로 주석 처리}$$
:::

WHERE 절이 항상 참이 되면 회원 테이블의 **첫 행**이 돌아오고, 서버는 "비밀번호가 맞는 회원이 있다"고 오인해 로그인을 성공시킨다. SQLite에서 같은 문장을 실행해 보면, 문자열 연결 방식에서는 틀린 비밀번호를 넣어도 `hong` 행이 반환되고, 바인드 변수를 쓰는 준비된 구문에서는 같은 문자열을 넣어도 **0행**이 돌아오는 것을 확인했다.

핵심은 **코드와 데이터의 경계가 무너진 것**이다. 데이터 자리에 들어가야 할 입력이 따옴표·OR·주석 같은 문법 기호로 해석되면, 공격자는 입력칸으로 SQL 문장의 구조를 마음대로 바꿀 수 있다.

## 2단계 — 같은 뿌리, 다른 얼굴 (SQL 인젝션의 변형)

| 유형 | 하는 일 | 단서 |
| --- | --- | --- |
| **인증 우회** | WHERE 절을 항상 참으로 만들어 첫 행을 돌려받는다 | `' OR 1=1 --` |
| **오류 기반** | 일부러 문법·형 변환 오류를 내 메시지로 DB 구조와 값을 추측한다 | 오류 메시지가 그대로 노출될 때 |
| **UNION 기반** | `UNION SELECT` 로 다른 테이블의 값을 결과에 붙여 노출한다 | 화면에 다른 데이터가 섞여 보일 때 |
| **블라인드** | 값이 화면에 안 보일 때 참/거짓 응답 차이나 시간 지연(SLEEP)으로 한 글자씩 추출한다 | 응답이 참일 때만 다르거나, 응답이 느려질 때 |
| **저장형(Stored)** | 게시글·댓글에 주입 문자열을 저장해 두고, 나중에 다른 화면이 그 값을 읽어 실행할 때 터진다 | 저장된 값이 조회되며 실행될 때 |

이름은 달라도 뿌리는 하나다 — **사용자 입력이 SQL 문의 구조에 섞여 들어간다.**

## 3단계 — 준비된 구문이 구조와 값을 갈라 둔다

```python
cur.execute(
    "SELECT * FROM 회원 WHERE 아이디 = %s AND 비밀번호 = %s",
    (user_id, user_pw),
)
```

- SQL 구조(`SELECT ... WHERE 아이디 = ? AND 비밀번호 = ?`)를 **먼저 파싱해 고정**한 뒤, 값을 그 자리에 **바인딩**한다.
- 입력값이 무엇이든 **값 한 덩어리**로만 취급되므로 `'` 도 `--` 도 데이터의 일부가 된다.
- 자리 표시자는 DB에 따라 `?`(SQLite, SQL Server), `%s`(MySQL·PostgreSQL), `:이름`(Oracle 바인드 변수)을 쓴다. ORM의 파라미터 바인딩도 내부적으로 이 방식을 쓴다.

| 대응 | 역할 |
| --- | --- |
| **준비된 구문 · 바인드 변수** | 가장 확실 — SQL 구조와 입력값을 아예 분리한다 |
| 입력 검증 (허용 목록·길이·형식) | 보조 — 숫자 ID는 정수만, 길이 제한 등. 그래도 직접 방어를 대신하지 못한다 |
| 최소 권한 DB 계정 | 사고 시 피해 범위를 줄인다 (조회 전용 등) |
| 오류 메시지 노출 최소화 | 오류 기반 주입에 필요한 단서를 숨긴다 |
| 웹 방화벽(WAF) | 알려진 패턴을 거를 뿐 — 우회 기법이 많아 근본 대책은 아니다 |

::: trap "숨겨진 필드나 자바스크립트 검증이면 막힌다"
클라이언트에서 하는 검증은 브라우저를 끄거나 요청을 직접 만들어 **그냥 우회**한다. 검증은 반드시 **서버**에서 다시 해야 한다.
:::

::: trap "준비된 구문은 입력을 이스케이프해서 문자열에 붙이는 것이다"
이스케이프(특수문자 앞에 역슬래시를 붙이는 등)는 문자열을 여전히 이어 붙이는 방식이다. 바인드 변수는 값이 SQL 텍스트에 **아예 섞이지 않고** 따로 전달된다는 점이 다르다.
:::

## 4단계 — 보기를 하나씩 검산

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① **SQL 인젝션** | **O → 정답** | 아이디 칸의 `OR 1=1` 이 SQL 조건절의 구조를 바꿔 인증을 우회한다 |
| ② XSS(크로스 사이트 스크립팅) | **✕** | 입력값을 HTML에 넣어 **브라우저에서 자바스크립트**를 실행시키는 공격이다 |
| ③ CSRF(사이트 간 요청 위조) | **✕** | 사용자가 이미 로그인된 권한을 이용해 **의도하지 않은 요청**을 위조한다 |
| ④ LDAP 인젝션 | **✕** | LDAP 디렉터리의 **검색 필터**에 특수문자를 넣어 조건을 조작한다. `' OR 1=1 --` 은 SQL 문법이다 |

문제는 "아이디 항목에 `OR 1=1` 같은 문자열을 넣어 인증을 우회"하는 공격을 묻는다. 입력값이 **SQL 문**에 섞여 조건을 바꾸는 상황이므로 정답은 **① SQL 인젝션**이다.

::: trap "XSS와 SQL 인젝션은 같은 것이다"
공격 대상이 다르다. XSS는 **사용자 브라우저**에서 스크립트를 실행하고(피해자는 사이트 이용자), SQL 인젝션은 **서버의 데이터베이스**에서 질의 구조를 바꾼다. 입력값이 "스크립트로 읽히면 XSS, SQL 문법으로 읽히면 SQL 인젝션"이다.
:::

::: trap "CSRF도 입력칸에 뭔가를 넣는 공격이다"
CSRF는 입력값을 조작하는 공격이 아니라, 사용자가 로그인된 상태를 이용해 **다른 사이트에서 요청을 보내게 만드는** 공격이다. 공격자의 입력이 서버에서 해석되는 자리가 아니다.
:::

::: trap "LDAP 인젝션도 로그인 우회에 쓰이니 답이 될 수 있다"
LDAP 인젝션은 LDAP 디렉터리에 대한 질의(필터)를 조작하는 공격으로, 대상이 디렉터리 서비스다. 문제의 문자열 `' OR 1=1 --` 은 SQL의 따옴표·OR 연산·주석 문법이라 SQL 인젝션을 가리킨다.
:::

::: trap "오류 메시지를 자세히 보여 주면 안전해진다"
반대다. 상세한 DB 오류 메시지는 오류 기반 SQL 인젝션에 **테이블·칼럼 이름 같은 단서**를 준다. 사용자에게는 일반 오류만, 자세한 내용은 서버 로그에 남긴다.
:::

::: trap "DB 관리자 권한으로 접속하면 오류가 없어 안전하다"
권한이 클수록 인젝션이 성공했을 때 피해가 커진다. **최소 권한** 계정이 원칙이다.
:::

::: note 한 줄 판별
**"입력값이 SQL 문법으로 읽히면 SQL 인젝션 · 스크립트로 읽히면 XSS · 남의 브라우저가 권한을 빌려 요청을 보내면 CSRF · 디렉터리 필터를 건드리면 LDAP 인젝션."**
:::

::: note 함께 보기
- [「복귀 주소 앞의 파수꾼 — 스택 카나리, 넘쳐 오는 버퍼를 어떻게 잡는가」](/posts/2026-12-19-stack-canary-return-address/) — 같은 애플리케이션 취약점, 다른 뿌리(버퍼 오버플로)
- [「방화벽이 기억하는 것 — 상태 기반(Stateful) 검사와 연결 상태 테이블」](/posts/2026-12-25-stateful-inspection-firewall/) — 망 경계에서 거르는 차단 장치
- [「악수는 절반만 — SYN 스캔(하프 오픈)과 포트 상태 판별」](/posts/2026-12-29-syn-half-open-scan/) — 웹 공격 전에 하는 포트 정찰
:::
:::

::: practice 같은 함정, 다른 옷
다음 중 **SQL 인젝션**을 막는 데 가장 직접적이고 확실한 방법은?

::: choices
자바스크립트로 아이디 칸에 특수문자가 들어오면 경고창만 띄우고 서버로는 그대로 보낸다.
입력값을 SQL 문에 문자열로 이어 붙이지 않고, 준비된 구문의 바인드 변수로 전달한다.
데이터베이스 계정에 관리자(DBA) 권한을 주어 오류 메시지가 나지 않게 한다.
오류가 났을 때 원인을 알 수 있도록 DB 오류 메시지를 사용자에게 그대로 보여 준다.
:::

::: answer 정답 2번 · 풀이
**입력값을 SQL 문에 문자열로 이어 붙이지 않고, 준비된 구문의 바인드 변수로 전달한다.** — SQL 구조와 값을 분리하는 것이 가장 직접적이고 확실한 대응이다.

| 보기 | 판정 | 근거 |
| --- | --- | --- |
| ① 자바스크립트로 경고만 띄우고 그대로 보낸다 | X | 클라이언트 검증은 끄거나 우회할 수 있다. 서버 방어가 아니다 |
| ② **준비된 구문의 바인드 변수로 전달** | **O → 정답** | 입력값이 문법이 아니라 값으로만 묶여 인젝션이 성립하지 않는다 |
| ③ 관리자(DBA) 권한을 준다 | X | 권한이 클수록 성공 시 피해가 커진다 — **최소 권한**이 원칙 |
| ④ DB 오류 메시지를 그대로 보여 준다 | X | 오류 기반 주입에 단서를 준다 — 상세 오류는 숨긴다 |

| 대응 | 무엇을 막나 |
| --- | --- |
| 준비된 구문 · 바인드 변수 | 입력값이 SQL 구조에 섞이는 것 자체를 막는다 |
| 입력 검증(허용 목록) | 보조 방어 — 그래도 바인딩을 대신하지 못한다 |
| 최소 권한 계정 | 피해 범위 축소 |
| 오류 메시지 최소화 | 오류 기반 주입 차단 |

::: note 출처
2026년 4회 정보보안기사 복원 기출에서 다룬 SQL 인젝션 개념을 재구성한 학습용 문제입니다. 시험 주관 기관의 공식 기출이 아니며, 문장·보기·표·도해는 새로 만들었습니다. 질의 예시는 SQLite에서 실행해 문자열 연결 방식과 바인드 변수의 결과 차이를 확인했습니다.
:::
:::
:::
