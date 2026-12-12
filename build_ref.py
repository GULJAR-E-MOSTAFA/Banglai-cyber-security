from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parent

CATEGORIES = [
    ("injection-attacks", "💉 Injection Attacks", "ইনপুট, পার্সার এবং টেমপ্লেট লেয়ারে অননুমোদিত কমান্ড বা কোয়েরি চালনার ঝুঁকি"),
    ("authentication-access", "🔐 Authentication & Access Control", "পরিচয়, সেশন, অধিকার, API টোকেন এবং অ্যাক্সেস নিয়ন্ত্রণ"),
    ("client-side-attacks", "🖥️ Client-Side Attacks", "ব্রাউজার, DOM, cache এবং ক্লায়েন্ট-কনটেক্সটের নিরাপত্তা"),
    ("server-side-attacks", "🌐 Server-Side Attacks", "সার্ভার-সাইড রিকোয়েস্ট, প্রটোকল এবং application logic"),
    ("api-data-exposure", "🔑 API & Data Exposure", "API প্যারামিটার, encoding, regex এবং অপ্রত্যাশিত ডেটা এক্সপোজার"),
    ("infrastructure-misconfiguration", "☁️ Infrastructure Misconfiguration", "CORS, DNS, সার্ভিস ইন্টারফেস এবং source/network কনফিগারেশন"),
    ("file-upload-attacks", "📁 File & Upload Attacks", "ফাইল আপলোড, extension, execution এবং web-server কনফিগারেশন"),
    ("methodology-resources", "🧭 Methodology & Resources", "নিরাপদ testing workflow, enumeration এবং vulnerability reporting"),
    ("misc-advanced", "🧩 Misc / Advanced", "উন্নত এবং ক্রস-কাটিং বিষয়"),
]

TOPICS = {
    "injection-attacks": [
        "SQL Injection", "Command Injection", "CRLF Injection", "CSS Injection",
        "CSV Injection", "LDAP Injection", "LaTeX Injection", "GraphQL Injection",
        "Server Side Include (SSI) Injection", "Server Side Template Injection (SSTI)",
        "XPATH Injection", "XSLT Injection", "XXE (XML External Entity) Injection",
        "SAML Injection", "Prompt Injection (AI/LLM)",
        "MySQL Injection", "PostgreSQL Injection", "MSSQL Injection",
        "OracleSQL Injection", "SQLite Injection", "NoSQL Injection",
        "Cassandra Injection", "DB2 Injection", "BigQuery Injection",
    ],
    "authentication-access": [
        "Account Takeover", "MFA Bypass", "Brute Force & Rate Limit Bypass",
        "IDOR", "JWT Attacks", "OAuth Misconfiguration", "Mass Assignment",
        "Insecure Randomness", "API Key & Token Leaks",
    ],
    "client-side-attacks": [
        "XSS", "DOM Clobbering", "Clickjacking", "Tabnabbing", "CSRF",
        "Client Side Path Traversal", "XS-Leak", "Prototype Pollution",
        "Web Cache Deception", "Headless Browser Attacks", "CSP Bypass",
    ],
    "server-side-attacks": [
        "SSRF", "Insecure Deserialization", "Request Smuggling",
        "Reverse Proxy Misconfiguration", "Type Juggling", "Race Condition",
        "Business Logic Errors", "Denial of Service (DoS)", "Zip Slip",
        "ORM Leak", "Open Redirect", "Virtual Hosts", "Web Sockets",
        "Java RMI", "Google Web Toolkit (GWT)",
    ],
    "api-data-exposure": [
        "Hidden Parameters", "HTTP Parameter Pollution",
        "External Variable Modification", "Encoding & Transformations", "ReDoS",
    ],
    "infrastructure-misconfiguration": [
        "CORS Misconfiguration", "DNS Rebinding", "Insecure Management Interface",
        "Insecure Source Code Management", "Dependency Confusion",
        "Directory Traversal", "File Inclusion (LFI/RFI)",
    ],
    "file-upload-attacks": [
        "Upload Insecure Files", "Apache .htaccess Tricks",
    ],
    "methodology-resources": [
        "Active Directory Attacks", "Bind & Reverse Shell Cheatsheet",
        "Cloud Pentest (AWS, Azure)", "Container Pentest (Docker, Kubernetes)",
        "Cobalt Strike Cheatsheet", "Application Escape / Breakout",
        "HTML Smuggling", "Hash Cracking", "Initial Access Techniques",
        "Linux Evasion / Persistence / Privilege Escalation",
        "Windows AMSI / DPAPI / Mimikatz / Persistence",
        "MSSQL Server Cheatsheet", "Metasploit Cheatsheet",
        "Bug Hunting Methodology & Enumeration",
        "Network Discovery & Pivoting", "Office Document Attacks",
        "PowerShell Cheatsheet", "Subdomain Enumeration",
        "Vulnerability Report Writing", "Bug Bounty Workflow",
    ],
    "misc-advanced": [
        "CVE Exploits", "Prompt Injection (LLM-specific)",
    ],
}

COMMON_TESTS = {
    "XSS": (
        "<script>document.title='xss-test'</script>",
        "<img src=x onerror=\"document.title='xss-test'\">",
        "DOM sink এবং reflected input; একচেটিয়া body, attribute বা JavaScript context আলাদাভাবে যাচাই করুন",
    ),
    "SQL Injection": (
        "'",
        "' OR '1'='1",
        "ডাটাবেস ছাড়া সহজ syntactic এবং timing পার্থক্য লক্ষ্য করে অনুমোদিত lab/staging লক্ষ্য ব্যবহার করুন",
    ),
    "SSRF": (
        "http://127.0.0.1/",
        "http://169.254.169.254/",
        "শুধু নিজের lab metadata mock বা localhost test service ব্যবহার করুন; cloud metadata system-এ বাস্তব স্ক্যান না",
    ),
    "CSRF": (
        "<img src=\"https://target.example/change-email?email=test@example.com\">",
        "Origin/Referer যাচাই এবং SameSite cookie behavior পরীক্ষা",
        "authorized test account ও disposable data ব্যবহার করুন",
    ),
    "JWT Attacks": (
        "alg: none",
        "kid বা jku claim পরিবর্তন",
        "signature না ভাঙাই key confusion, claim validation এবং expiry পরীক্ষা করুন",
    ),
    "XXE (XML External Entity) Injection": (
        '<!DOCTYPE xxe [<!ENTITY test SYSTEM "file:///etc/hostname">]>',
        "&test;",
        "শুধু নিজের lab fixture ব্যবহার করুন; OS বা অন্য tenant-এর data read না",
    ),
    "Open Redirect": (
        "https://evil.example/",
        "//evil.example/",
        "redirect allowlist এবং protocol/host validation যাচাই করুন",
    ),
    "CSV Injection": (
        "=1+1",
        "@SUM(1+1)",
        "spreadsheet formula character পরীক্ষা করুন; exported file নিজে open করবেন না",
    ),
    "Prototype Pollution": (
        '{"__proto__":{"polluted":"true"}}',
        "__proto__[polluted]=true",
        "Object merge, clone ও parser behavior নিজস্ব lab fixture-তে যাচাই করুন",
    ),
    "Request Smuggling": (
        "Content-Length",
        "Transfer-Encoding: chunked",
        "পরীক্ষা destructive না, সামান্য timing marker বা isolated reverse-proxy lab-এ সীমিত রাখুন",
    ),
    "Race Condition": (
        "একাধিক sync HTTP request",
        "একই resource/event দুইবার apply",
        "coupon, balance বা destructive state পরিবর্তন না করে test counter ব্যবহার করুন",
    ),
    "File Inclusion (LFI/RFI)": (
        "../../../../etc/hostname",
        "php://filter/...",
        "শুধু lab fixture বা allowlisted sample; OS/private file access নয়",
    ),
    "CORS Misconfiguration": (
        "Origin: https://attacker.example",
        "credentials: include",
        "trusted origin এবং preflight behavior browser-controlled lab-এ পরীক্ষা করুন",
    ),
}

ACADEMY_PATHS = {
    "SQL Injection": "sql-injection",
    "Command Injection": "os-command-injection",
    "GraphQL Injection": "graphql",
    "Server Side Template Injection (SSTI)": "server-side-template-injection",
    "XXE (XML External Entity) Injection": "xxe",
    "IDOR": "access-control",
    "Account Takeover": "authentication",
    "MFA Bypass": "authentication",
    "Brute Force & Rate Limit Bypass": "authentication",
    "JWT Attacks": "jwt",
    "OAuth Misconfiguration": "oauth",
    "XSS": "cross-site-scripting",
    "CSP Bypass": "cross-site-scripting/content-security-policy",
    "CSRF": "csrf",
    "Clickjacking": "clickjacking",
    "Prototype Pollution": "prototype-pollution",
    "Web Cache Deception": "web-cache-deception",
    "SSRF": "ssrf",
    "Insecure Deserialization": "deserialization",
    "Request Smuggling": "request-smuggling",
    "Race Condition": "race-conditions",
    "Open Redirect": "redirects",
    "Web Sockets": "websockets",
    "CORS Misconfiguration": "cors",
    "Directory Traversal": "file-path-traversal",
    "File Inclusion (LFI/RFI)": "file-path-traversal",
    "Upload Insecure Files": "file-upload",
}

OWASP_CHEATSHEETS = {
    "SQL Injection": "SQL_Injection_Prevention_Cheat_Sheet",
    "XSS": "Cross_Site_Scripting_Prevention_Cheat_Sheet",
    "CSRF": "Cross-Site_Request_Forgery_Prevention_Cheat_Sheet",
    "SSRF": "Server_Side_Request_Forgery_Prevention_Cheat_Sheet",
    "XXE (XML External Entity) Injection": "XML_External_Entity_Prevention_Cheat_Sheet",
    "Upload Insecure Files": "File_Upload_Cheat_Sheet",
    "JWT Attacks": "JSON_Web_Token_for_Java_Cheat_Sheet",
    "OAuth Misconfiguration": "OAuth2_Cheat_Sheet",
    "GraphQL Injection": "GraphQL_Cheat_Sheet",
    "Insecure Deserialization": "Deserialization_Cheat_Sheet",
    "CORS Misconfiguration": "Cross-Origin_Resource_Sharing_%28CORS%29_Cheat_Sheet",
    "Open Redirect": "Unvalidated_Redirects_and_Forwards_Cheat_Sheet",
}


def topic_reference_links(title: str) -> str:
    academy_path = ACADEMY_PATHS.get(title)
    if academy_path:
        academy_url = f"https://portswigger.net/web-security/{academy_path}"
        academy_label = "PortSwigger Web Security Academy — topic guide and authorized labs"
    else:
        academy_url = "https://portswigger.net/web-security"
        academy_label = "PortSwigger Web Security Academy — topic index and authorized labs"

    cheat_sheet = OWASP_CHEATSHEETS.get(title)
    if cheat_sheet:
        owasp_url = f"https://cheatsheetseries.owasp.org/cheatsheets/{cheat_sheet}.html"
        owasp_label = "OWASP Cheat Sheet — topic-specific prevention guidance"
    else:
        owasp_url = "https://cheatsheetseries.owasp.org/"
        owasp_label = "OWASP Cheat Sheet Series — defensive guidance"

    return "\n".join(
        [
            f"- [{academy_label}]({academy_url})",
            f"- [{owasp_label}]({owasp_url})",
            "- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)",
            "- [MDN Web Docs](https://developer.mozilla.org/)",
        ]
    )


def slug(title: str) -> str:
    return (
        title.lower()
        .replace("&", "and")
        .replace("/", "-")
        .replace("(", "")
        .replace(")", "")
        .replace(".", "")
        .replace("'", "")
        .replace(",", "")
        .replace(" ", "-")
        .replace("--", "-")
    )


def topic_payload(title: str) -> tuple[str, str, str]:
    if title in COMMON_TESTS:
        return COMMON_TESTS[title]
    if "Injection" in title or "SSTI" in title or "SSI" in title:
        return (
            "${{7*7}}",
            "{{7*7}}",
            "template context অনুযায়ী inert arithmetic marker দিয়ে parser execution অনুমান যাচাই করুন",
        )
    if "Shell" in title or "Reverse" in title or "Bind" in title:
        return (
            "nc -lvnp 4444",
            "authorized test listener",
            "শুধু আপনার own lab host-এ controlled listener এবং written authorization-এ সীমিত রাখুন",
        )
    return (
        "test-marker",
        "baseline-vs-altered-request",
        "inert marker, disposable account এবং টার্গেট-নির্দিষ্ট authorized scope ব্যবহার করুন",
    )


def safe_lab_payloads(category_slug: str, title: str) -> list[str]:
    marker = slug(title).replace("-", "")[:24].upper()
    common = [
        f"bsref-{marker}-01",
        f"'bsref-{marker}-02'",
        f'"bsref-{marker}-03"',
        f"<bsref-{marker}-04>",
        f"&lt;bsref-{marker}-05&gt;",
        f"%26lt%3Bbsref-{marker}-06%26gt%3B",
        f"bsref-{marker}-07%00",
        f"bsref+{marker}+08",
        f"bsref%20{marker}%2009",
        f"..%2Fbsref-{marker}-10",
    ]
    boundaries = [
        f"{{{{bsref-{marker}-{i:02d}}}}}" for i in range(11, 21)
    ]
    encodings = [
        f"${{bsref-{marker}-{i:02d}}}" for i in range(21, 31)
    ]
    contexts = [
        f"[{marker}-{i:02d}]"
        if i % 4 == 1 else
        f"{{{marker}-{i:02d}}}"
        if i % 4 == 2 else
        f"(bsref:{marker}:{i:02d})"
        if i % 4 == 3 else
        f"{{\"marker\":\"{marker}-{i:02d}\"}}"
        for i in range(21, 31)
    ]
    categories = [
        f"bsref://lab/{marker}/{i:02d}" for i in range(31, 41)
    ]
    final = [
        f"bsref-{marker}-41",
        f"test-id={marker}-42",
        f"marker={marker}-43",
        f"callback=lab.example/{marker}-44",
        f"header={marker}-45",
        f"cookie={marker}-46",
        f"json:{marker}-47",
        f"form:{marker}-48",
        f"graphql:{marker}-49",
        f"baseline:{marker}-50",
    ]
    payloads = common + boundaries + encodings + contexts + categories + final
    return payloads[:50]


def tool_usage_steps(category_slug: str, title: str) -> str:
    category_commands = {
        "injection-attacks": (
            "OWASP ZAP/Burp proxy চালু করুন",
            'curl -i --get --data-urlencode "q=bsref-inert-marker" "http://lab.example/search"',
            "Proxy থেকে শুধু `/search?q=...` request-টি Repeater-এ পাঠান",
            "একটি marker পাঠানোর পরে response/status/log compare করুন",
        ),
        "authentication-access": (
            "Disposable account ও local/auth lab চালু করুন",
            'curl -i -H "Authorization: Bearer LAB_TOKEN" "http://lab.example/api/profile"',
            "Burp Repeater/Postman-এ একই request ও একটি benign second account ব্যবহার করুন",
            "401/403, role, expiry এবং object ownership compare করুন",
        ),
        "client-side-attacks": (
            "Browser DevTools এবং local Playwright lab চালু করুন",
            'python3 -m http.server 8000',
            'node -e "const {chromium}=require(\'playwright\'); (async()=>{const b=await chromium.launch({headless:true}); const p=await b.newPage(); await p.goto(\'http://127.0.0.1:8000\'); console.log(await p.title()); await b.close();})();"',
            "DevTools → Network/Console/Application থেকে marker ও DOM state verify করুন",
        ),
        "server-side-attacks": (
            "Local vulnerable service বা reverse-proxy lab চালু করুন",
            'curl -i --get --data-urlencode "target=http://127.0.0.1:8080/marker" "http://lab.example/forward"',
            "Burp Repeater-এ request, body এবং timing পৃথক করে পাঠান",
            "Application, proxy এবং loopback log correlate করুন",
        ),
        "api-data-exposure": (
            "Local API এবং Proxy/Postman configuration প্রস্তুত করুন",
            'curl -s "http://lab.example/api/v1/users/me" | jq .',
            "Burp Repeater-এ parameter ও method বেছে এক সময় একটি marker দিন",
            "response key, hidden field এবং normalization compare করুন",
        ),
        "infrastructure-misconfiguration": (
            "শুধু নিজের lab domain/IP-এর inventory প্রস্তুত করুন",
            'curl -I "http://lab.example/"',
            'dig lab.example +noall +answer',
            "Burp/Browser DevTools থেকে headers, CORS ও redirect chain verify করুন",
        ),
        "file-upload-attacks": (
            "সকল test file `/tmp/banglasecref-lab/`-এ রাখা হবে",
            'mkdir -p /tmp/banglasecref-lab && printf "LAB_INERT_MARKER" > /tmp/banglasecref-lab/test.txt',
            'file /tmp/banglasecref-lab/test.txt',
            'curl -F "file=@/tmp/banglasecref-lab/test.txt" "http://lab.example/upload"',
        ),
        "methodology-resources": (
            "Written scope-এর ভিতরে শুধু lab hostname/IP লিখুন",
            'nmap -sV -p 80,443 lab.example',
            'ffuf -u "http://lab.example/FUZZ" -w /usr/share/wordlists/dirb/common.txt -mc 200,204,301,302',
            "Burp/ffuf result-কে application log এবং route inventory-এর সঙ্গে মিলান",
        ),
        "misc-advanced": (
            "Source, deployment এবং lab fixture সংগ্রহ করুন",
            'git grep -n "LAB_INERT_MARKER" .',
            "Browser/CLI বা local static analyzer দিয়ে একটি marker trace করুন",
            "Evidence, scope এবং remediation লিখে temporary artifact সরান",
        ),
    }

    first, command, proxy_step, verify_step = category_commands[category_slug]
    tool_name = {
        "injection-attacks": "Burp Suite + OWASP ZAP",
        "authentication-access": "Burp Suite + Postman",
        "client-side-attacks": "Browser DevTools + Playwright",
        "server-side-attacks": "Burp Suite + curl",
        "api-data-exposure": "Postman + jq",
        "infrastructure-misconfiguration": "curl + dig + Browser DevTools",
        "file-upload-attacks": "Burp Suite + file/exiftool",
        "methodology-resources": "nmap + ffuf + Burp Suite",
        "misc-advanced": "CLI + static analyzer",
    }[category_slug]

    return f"""## Tools কীভাবে ব্যবহার করবেন

### ১. Tool ও Lab প্রস্তুত

- Primary tool: **{tool_name}**
- **{first}**
- `lab.example` ও `127.0.0.1`—শুধু local/self-hosted lab অনুমোদিত।
- পরীক্ষার আগে scope, account, endpoint এবং cleanup location লিখে রাখুন।

### ২. Baseline সংগ্রহ

```bash
curl -i "http://lab.example/"
```

Baseline-এ status code, `Content-Type`, `Set-Cookie`, headers, response length এবং application log সংরক্ষণ করুন। কোনো একক request পরিবর্তন করার আগে এই ফলাফল রেখে দিন।

### ৩. Topic-নির্দিষ্ট কমান্ড

```bash
{command}
```

**পরের ধাপ:** {proxy_step}।

### ৪. Proxy বা Browser দিয়ে Re-test

- Burp বা ZAP proxy browser-এর traffic-এর মাধ্যমে চালান।
- Request-এর একটিই field/parameter পরিবর্তন করুন।
- Response, redirect, timing ও side effect রেকর্ড করুন।
- `{title}`-এর জন্য inert marker হিসাবে একাধিক 50-vector section ব্যবহার করুন।

### ৫. Evidence ও Cleanup

```bash
{verify_step}
rm -rf /tmp/banglasecref-lab
```

- অন্য কোনো target, user বা data স্পর্শ না করে ফলাফল সংরক্ষণ করুন।
- Temporary proxy history, test account, lab files এবং session token সরান।
- `curl`, `nmap`, `ffuf` বা অন্য scanner চালানো আগেও target-টির written authorization নিশ্চিত করুন।
"""


def write_topic(category_slug: str, title: str) -> None:
    folder = ROOT / "topics" / category_slug
    folder.mkdir(parents=True, exist_ok=True)
    name = slug(title)
    basic, context, note = topic_payload(title)
    category_title = dict((k, v) for k, v, _ in CATEGORIES)[category_slug]
    lab_payloads = safe_lab_payloads(category_slug, title)
    lab_payload_block = "\n".join(
        f"{i:02d}. `{payload}`" for i, payload in enumerate(lab_payloads, start=1)
    )

    tool_map = {
        "injection-attacks": "Burp Suite, OWASP ZAP, sqlmap (শুধু lab), browser DevTools",
        "authentication-access": "Burp Suite, OWASP ZAP, jwt.io, Browser DevTools",
        "client-side-attacks": "Browser DevTools, Burp Suite, Playwright, OWASP ZAP",
        "server-side-attacks": "Burp Suite, OWASP ZAP, curl, tcpdump/Wireshark",
        "api-data-exposure": "Burp Suite, Postman, jq, OWASP ZAP",
        "infrastructure-misconfiguration": "curl, DNS tools, Burp Suite, Browser DevTools",
        "file-upload-attacks": "Burp Suite, exiftool, file, browser DevTools",
        "methodology-resources": "Nmap, Burp Suite, ffuf/feroxbuster, BloodHound (lab)",
        "misc-advanced": "Browser/CLI tools, local lab, static analyzers",
    }
    tools = tool_map[category_slug]
    if title == "CSS Injection":
        tools = "Browser DevTools, Burp Suite, OWASP ZAP, Playwright/local HTTP collector"

    css_detail = ""
    if title == "CSS Injection":
        css_detail = r"""
## CSS Injection Payload Types

- [CSS Selectors](#css-selectors)
- [CSS Import at-rule](#css-import-at-rule)
- [CSS Conditionals](#css-conditionals)
- [CSS Font-face at-rule](#css-font-face-at-rule)
- [Attribute Extraction via attr()](#attribute-extraction-via-attr)
- [Ligatures](#ligatures)

### CSS Selectors

নির্দিষ্ট DOM element বা attribute-এর উপস্থিতি শনাক্ত করতে CSS attribute/value selector ব্যবহার করা যেতে পারে।

```css
input[name="csrf"][value^="a"] { background: url(/collector?a); }
input[name="csrf"][value$="z"] { background: url(/collector?z); }
```

**ব্যাখ্যা:** `^=` উপসর্গ, `$=` suffix এবং `=` exact match বোঝায়। Lab collector-এ request এসেছে কি না সেটাই কেবল test করার কথা।

### CSS Import at-rule

`@import` দিয়ে external stylesheet load করা যায়। Untrusted CSS বা user-controlled URL-এ এটি পরীক্ষা করুন।

```css
@import url("https://lab.example/test.css");
@import "https://lab.example/test.css";
```

**বিপদ:** External request, tracking, content leakage এবং CSP bypass pattern। নিজের lab host ছাড়া অন্য domain import করবেন না।

### CSS Conditional

CSS media/query context অনুযায়ী নির্দিষ্ট request বা style trigger করা যায়।

```css
@media (min-width: 800px) { body { --lab-marker: 1; } }
@supports (display: grid) { .lab-marker { display: block; } }
```

### CSS Font-face at-rule

`@font-face` দিয়ে remote font request force করা যায়। ফাইল পাঠের আগে allowlist এবং CSP রাখুন।

```css
@font-face {
  font-family: LabTest;
  src: url("https://lab.example/font.woff2");
}
body { font-family: LabTest, sans-serif; }
```

### Attribute Extraction via attr()

CSS-এ এমনকি text content leak হওয়া উচিত নয়। নিজের lab element-এ আচরণ যাচাই করুন।

```css
.lab-value::after { content: attr(data-marker); }
```

**গুরুত্ব:** স্টাইলিংয়ে sensitive attribute কপি বা content হিসেবে রাখবেন না। `content` শুধুমাত্র UI text-এর জন্য সীমিত রাখুন।

### Ligatures

Ligature বা font fallback ব্যবহার করে কোনো renderer-ভিত্তিক অস্বাভাবিক আচরণ শনাক্ত করুন।

```css
.lab-ligature { font-variant-ligatures: common-ligatures; }
```

এটি বাস্তব data exfiltration বা secret extraction হিসেবে ব্যবহার না করে rendering regression test হিসেবে চালান।
"""

    cors_detail = ""
    if title == "CORS Misconfiguration":
        cors_detail = r"""
## CORS Misconfiguration — সম্পূর্ণ Methodology

অনেক সাইটেই API domain একটি অভ্যন্তরীণ Origin whitelist ছাড়া `Access-Control-Allow-Origin` এবং `Access-Control-Allow-Credentials` সহ external origin থেকে credentialed request অনুমতি দেয়। রিপোর্টে attacker's domain, victim origin এবং private response-এর পরিবর্তে synthetic account ও marker ডেটা ব্যবহার করুন।

### Summary

- API endpoint থেকে sensitive read/write operation-এর cross-origin browser access পরীক্ষা করুন।
- Server-এর reflected Origin, `null` origin এবং insecure/trusted subdomain handling যাচাই করুন।
- `ACAO: *` এবং credentials coexist করতে পারে না। Wildcard-এর সাথে `ACAC: true` তখন browser দ্বারা নির্ভরযোগ্য নয়।
- সবচেয়ে ভালো প্রমাণ হলো authorized lab-এর disposable account থেকে অনুমোদিত response বা action।

### Tools

- [Corsy](https://github.com/s0md3v/Corsy) — CORS misconfiguration scanner
- [CORScanner](https://github.com/chenjj/CORScanner) — CORS misconfiguration scanner
- [@honoki/PostMessage](https://github.com/honoki/PostMessage) — postMessage/Poc builder
- [of-cors](https://github.com/trufflesecurity/of-cors) — internal-network CORS testing
- [CorsOne](https://github.com/omranisecurity/CorsOne) — CORS discovery
- Burp Suite Repeater/Proxy, curl এবং Browser DevTools

### Requirements

প্রাথমিক HTTP verifier:

```http
Origin: https://lab-attacker.example
```

Server response-এর মধ্যে লক্ষ্য করুন:

```http
Access-Control-Allow-Origin: https://lab-attacker.example
Access-Control-Allow-Credentials: true
```

একটি credentialed browser request-এর জন্য attacker origin এবং `withCredentials: true` উভয়ই test করা দরকার। Production account বা private API key এভাবে প্রকাশ করবেন না।

## Origin Reflection

Server যদি যে Origin গ্রহণ করে সেটিই response-এ echo করে:

```http
GET /api/marker HTTP/1.1
Host: api.lab.example
Origin: https://lab-attacker.example
Cookie: session=LAB_DISPOSABLE_SESSION

HTTP/1.1 200 OK
Access-Control-Allow-Origin: https://lab-attacker.example
Access-Control-Allow-Credentials: true
Content-Type: application/json

{"marker":"LAB_RESPONSE_MARKER"}
```

**নিরাপদ lab PoC**

```html
<!doctype html>
<html>
  <body>
    <button onclick="testCors()">Run lab test</button>
    <pre id="result"></pre>
    <script>
      function testCors() {
        const request = new XMLHttpRequest();
        request.open("GET", "https://api.lab.example/api/marker", true);
        request.withCredentials = true;
        request.onload = () => {
          document.getElementById("result").textContent =
            "LAB_STATUS=" + request.status + "\n" +
            "LAB_BODY=" + request.responseText;
        };
        request.onerror = () => {
          document.getElementById("result").textContent = "LAB_REQUEST_FAILED";
        };
        request.send();
      }
    </script>
  </body>
</html>
```

Private response অন্য origin-এ redirect বা exfiltrate না করে `pre` element-এ শুধুমাত্র lab marker দেখান।

## Null Origin

Server যদি `null` origin গ্রহণ করে:

```http
GET /api/marker HTTP/1.1
Host: api.lab.example
Origin: null
Cookie: session=LAB_DISPOSABLE_SESSION

HTTP/1.1 200 OK
Access-Control-Allow-Origin: null
Access-Control-Allow-Credentials: true
```

**নিরাপদ iframe/data lab PoC**

```html
<iframe sandbox="allow-scripts allow-forms"
  srcdoc="<script>
    const r = new XMLHttpRequest();
    r.open('GET','https://api.lab.example/api/marker',true);
    r.withCredentials=true;
    r.onload=()=>console.log('LAB_STATUS='+r.status);
    r.send();
  </script>">
</iframe>
```

`srcdoc` sandbox-এর null origin এবং credential behavior নিজের browser-controlled lab-এ verify করুন।

## XSS on Trusted Origin

যদি strict allowlist থাকে, attack code সরাসরি untrusted origin থেকে কাজ নাও করতে পারে। trusted origin-এর own XSS/CSP weakness থাকলে সেই boundary-তেও impact মূল্যায়ন করুন। নিজস্ব lab origin-এ inert marker দিয়ে test করুন:

```text
https://trusted.lab.example/?q=<LAB_XSS_MARKER>
```

Production trusted domain-এ public exploit, secret read বা third-party service call করবেন না।

## Wildcard Origin without Credentials

Wildcard Origin দিয়ে credentialed request পড়া না গেলেও anonymous/internal API data প্রকাশ পেতে পারে:

```http
GET /api/public-marker HTTP/1.1
Host: api.internal.lab.example
Origin: https://lab-attacker.example

HTTP/1.1 200 OK
Access-Control-Allow-Origin: *

{"marker":"PUBLIC_LAB_MARKER"}
```

Browser PoC:

```html
<script>
  fetch("https://api.internal.lab.example/api/public-marker")
    .then(r => r.text())
    .then(text => console.log("LAB_BODY=" + text))
    .catch(() => console.log("LAB_REQUEST_FAILED"));
</script>
```

Wildcard wildcard format-এর সীমা:

```text
*              Valid wildcard response
https://*.lab.example  Not a valid wildcard Origin pattern
```

## Expanding the Origin

### Example 1: Prefix/suffix validation bug

```http
GET /api/marker HTTP/1.1
Host: api.lab.example
Origin: https://labattacker.lab.example

HTTP/1.1 200 OK
Access-Control-Allow-Origin: https://labattacker.lab.example
Access-Control-Allow-Credentials: true
```

নিজস্ব controlled suffix/prefix ব্যবহার করে এই regex boundary verify করুন। `evilexample.com` বা অন্য third-party domain নয়।

### Example 2: Unescaped dot

```http
Host: api.lab.example
Origin: https://apil.lab.example
```

যদি regex যেন `^api.lab.example$` ভুলভাবে `^api.lab.example$` হিসাবে compile হয়, dot wildcard হিসেবে কাজ করতে পারে। নিজের lab hostnames-এ নিয়মিত expression এবং Origin validation unit test করুন।

## Trusted Insecure Protocols

Whitelist HTTP trusted subdomain-কে HTTPS API তে allow করলে insecure transport-মধ্যবর্তী code বা injection মাধ্যমে impact বেড়ে যেতে পারে:

```http
GET /api/marker HTTP/1.1
Host: api.lab.example
Origin: http://trusted.lab.example

HTTP/1.1 200 OK
Access-Control-Allow-Origin: http://trusted.lab.example
Access-Control-Allow-Credentials: true
```

Local HTTP lab-এ:

```html
<script>
  const r = new XMLHttpRequest();
  r.open("GET", "https://api.lab.example/api/marker", true);
  r.withCredentials = true;
  r.onload = () => console.log("LAB_STATUS=" + r.status);
  r.send();
</script>
```

Production traffic MITM বা DNS hijacking করবেন না।

## CORS Request Checklist

- [ ] Origin header explicitly reflected or hardcoded allowlist
- [ ] `Vary: Origin` cache key includes the Origin
- [ ] Credentials only for exact HTTPS origins
- [ ] Preflight rejects unexpected method/header
- [ ] `null` origin is rejected
- [ ] Wildcard used only for public, non-credentialed APIs
- [ ] Regex origin match escaped and anchored
- [ ] HTTP subdomains are not trusted

## Labs

- PortSwigger: CORS with basic origin reflection
- PortSwigger: CORS with trusted null origin
- PortSwigger: CORS with trusted insecure protocols
- PortSwigger: CORS/internal-network pivot concept in an isolated lab
- নিজের Docker lab: `api.lab.example`, `lab-attacker.example`, null-origin iframe এবং public/internal marker endpoints

## References

- [CORS vulnerability guidance — PortSwigger](https://portswigger.net/web-security/cors)
- [CORS Exploitation — OWASP](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/11-Client-side_Testing/07-Testing_Cross_Origin_Resource_Sharing)
- [CORS Cheat Sheet — OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Origin_Resource_Sharing_%28CORS%29_Cheat_Sheet.html)
- [MDN CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS)
- [Cross-origin resource sharing standard](https://fetch.spec.whatwg.org/)

"""

    crlf_detail = ""
    if title == "CRLF Injection":
        crlf_detail = r"""
## CRLF Injection — সম্পূর্ণ Methodology

CRLF Injection হলো একটি HTTP header/header-splitting দুর্বলতা। HTTP line termination ব্যবহার করতে `CR` (`\r`, ASCII 13) এবং `LF` (`\n`, ASCII 10) sequentially (`\r\n`) ব্যবহৃত হয়। untrusted input header বা protocol context-এ decoded/validated না হলে attacker নতুন header বা response section তৈরি করতে পারে।

### Summary

- Primary impact: Session fixation, cache poisoning, open redirect, response splitting এবং XSS
- Primary sink: response headers, redirect headers, cookies এবং HTTP/2/1 intermediary
- Primary defense: CR/LF reject, allowlist, framework-safe header API, proxy normalization
- প্রমাণ: আপনার own lab HTTP fixture-এ header count ও separate response body বদলেছে কি না

## Methodology

### HTTP Response Splitting

HTTP response-এর header/body boundary ভিত্তি করে কাজ করে:

```http
HTTP/1.1 200 OK
Content-Type: text/html
Set-Cookie: sessionid=abc123
```

যদি user-controlled value header-এ unsanitized বসে:

```text
value\r\nSet-Cookie: lab_admin=true
```

তাহলে lab response theoretical split হতে পারে:

```http
HTTP/1.1 200 OK
Content-Type: text/html
Set-Cookie: sessionid=value
Set-Cookie: lab_admin=true
```

ব্যবহার করবেন না: production cookie set, real session fixation বা private cache poisoning।

**নিরাপদ verification payload**

```text
LAB_MARKER
%0D%0ALab-Safety-Marker%3A%20crlf-inert
```

নিরাপদ lab server এই marker-কে only log/placeholder হিসেবে রাখবে; \r\n decode হওয়ার পরে নতুন `Lab-Safety-Marker` header উপস্থিত হলে CR/LF handling যাচাই করা হবে।

## Session Fixation

Untrusted cookie/header injection নিরাপদ lab fixture-তে শুধুমাত্র synthetic session ব্যবহার করুন:

```http
HTTP/1.1 200 OK
Set-Cookie: session=LAB_SAFE_SESSION
Set-Cookie: lab_marker=CRLF_TEST
```

**Evidence**

- baseline cookie count
- injected marker response/Set-Cookie header
- duplicate header behavior
- cache/proxy/intermediary normalization
- authenticated account-এর original session পরিবর্তন হয় কি না

## Cross Site Scripting

CRLF দিয়ে response header split করে নিরাপদ lab page-তে benign marker/HTML test করা যায়। কোনো real domain বা phishing page নয়।

**Encoded CRLF + header/body marker**

```text
%0D%0AContent-Length%3A%200%0D%0A%20%0D%0AHTTP/1.1%20200%20OK%0D%0AContent-Type%3A%20text/html%0D%0A%0D%0A<html><b>LAB_CRLF_MARKER</b></html>
```

Theoretical response behavior:

```http
Set-Cookie: lab_marker
Content-Length: 0

HTTP/1.1 200 OK
Content-Type: text/html

<html><b>LAB_CRLF_MARKER</b></html>
```

X-XSS-Protection test-এর জন্য একই নিরাপদ lab page-তে inert header ব্যবহার করুন:

```text
%0D%0AContent-Length%3A%2038%0D%0AX-XSS-Protection%3A%200%0D%0A%0D%0A
```

XSS payload নয়—শুধু `LAB_CRLF_MARKER` এবং `Content-Type` validation ঘটবে। Browsers/XSS auditor modern behavior প্রয়োগ করতে পারে।

**Lab HTML**

```html
<!doctype html>
<html>
  <body>
    <h1 id="lab">LAB_CRLF_MARKER</h1>
  </body>
</html>
```

## Open Redirect

`Location` header injection Open Redirect বা HTTP response redirect তৈরি করতে পারে। নিজস্ব lab endpoint-এ কেবল inert `lab.example` redirect ব্যবহার করুন:

```text
%0D%0ALocation:%20http://lab.example/marker
```

Validation result:

```http
HTTP/1.1 302 Found
Location: http://lab.example/marker
```

Production domain, external phishing URL বা credential-bearing redirect ব্যবহার করবেন না।

## Filter Bypass

RFC 7230 অনুযায়ী header values সাধারণত restricted US-ASCII charset ব্যবহার করে। কিছু legacy/browser path UTF-8 byte sequence decode করে LF/CR তৈরি করে। নিচের Unicode examples শুধুমাত্র legacy parser behavior lab-এ পরীক্ষা করুন।

| UTF-8 Character | Hex | Unicode | Stripped |
|---|---|---|---|
| 嘊 | `%E5%98%8A` | `\u560a` | LF (`0A`) |
| 嘍 | `%E5%98%8D` | `\u560d` | CR (`0D`) |
| 嘾 | `%E5%98%BE` | `\u563e` | `>` |
| 嘼 | `%E5%98%BC` | `\u563c` | `<` |

Firefox legacy cookie handling এই character-কে strip করতে পারতো। Lab fixture-তে inert marker:

```text
嘊嘍LAB-Safety-Marker:text/html
```

URL encoded form:

```text
%E5%98%8A%E5%98%8DLAB-Safety-Marker:text/html
```

**বৈধ test condition**

- CR/LF rejected or not
- decoder-এ raw bytes preserved or normalized
- URL decode এবং header decode একই stage
- proxy/cache/browser-এর behavior一致
- no real cookie, JavaScript, redirect or third-party domain

## Burp/Proxy Step-by-Step

1. নিজস্ব lab endpoint `/redirect?value=LAB_MARKER` চালু করুন।
2. Browser traffic Burp/ZAP proxy-তে ধারান।
3. Request URL/body/header একবারে একটি field-এ capture করুন।
4. Raw request Repeater-তে পাঠান।
5. `\r` ও `\n` কে `%0D`/`%0A` হিসাবে নিজের lab value-তে encode করুন।
6. Response headers-এর count, duplicate fields এবং `Content-Length` compare করুন।
7. Application/proxy/access logs ধরে decoded CRLF ও normalized output লিখুন।

```bash
curl -i --get \
  --data-urlencode "value=LAB_MARKER%0D%0ALab-Safety-Marker:crlf-inert" \
  "http://lab.example/header"
```

এই curl command lab-only; production service-তে header-splitting পরীক্ষা নিষেধ।

## Detection / Review

- Response header values থেকে CR/LF decoded characters অস্বাভাবিক কি না খুঁজুন।
- Duplicate `Set-Cookie`, unexpected `Location`, unusual `Content-Length`, duplicate `Content-Type` monitor করুন।
- Cache, reverse proxy এবং application logs-এ raw/decoded value আলাদা trace করুন।
- HTTP/1.1 এবং HTTP/2 decoding behavior পরীক্ষা করুন; intermediary normalization গুরুত্বপূর্ণ।

## Mitigation

- Header values-এ `\r`, `\n`, NUL ও control character explicitly reject করুন।
- URL/body/filename/redirect/hostname-এর জন্য allowlist ব্যবহার করুন।
- Framework-supported `setHeader`, `setCookie`, redirect এবং encoding API ব্যবহার করুন।
- CR/LF decoding-এর পরে আবার validation করুন।
- HTTP response cache-এর মধ্যে untrusted Vary/header key রাখবেন না।
- WAF bypass নয়—framework/API এবং proxy-level defense enforce করুন।

## Labs

- **PortSwigger:** HTTP/2 request splitting via CRLF injection
- **Root Me:** CRLF
- নিজস্ব lab:
  - `/header?value=...`
  - `/redirect?value=...`
  - `/cookie?value=...`
  - local reverse proxy
  - duplicate header/response-body observer

**Lab setup checklist**

- [ ] Written authorization আছে
- [ ] সব target `lab.example` বা localhost
- [ ] Synthetic cookie/session ব্যবহার হচ্ছে
- [ ] External redirect নেই
- [ ] Cache/producer connection production data receive করে না
- [ ] Raw response এবং proxy log capture হচ্ছে
- [ ] Test শেষে fixture reset হয়েছে

## References

- [CRLF Injection - CWE-93 - OWASP](https://cwe.mitre.org/data/definitions/93.html)
- [PortSwigger - HTTP request splitting](https://portswigger.net/kb/issues/00200900_http-request-splitting)
- [OWASP HTTP Response Splitting](https://owasp.org/www-community/attacks/HTTP_Response_Splitting)
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [RFC 7230 - HTTP/1.1 Message Syntax](https://www.rfc-editor.org/rfc/rfc7230)

"""

    text = f"""# {title}

> **Category:** {category_title}

## Summary

{title} তখন গুরুত্বপূর্ণ হয় যখন untrusted data application-এর parsing, authorization বা execution boundary অতিক্রম করে। এখানে লক্ষ্য অপারেশনাল exploitation নয়—সুরক্ষিত lab/staging-এর মধ্যে reproducible behavior প্রমাণ, কারণ এবং remediation নির্দেশ করা।

**এই টopic-এ যাচাই করা হবে**

- Control plane / data flow কোথায় ভাঙছে
- একক baseline থেকে আলাদা পার্থক্য কী
- কী evidence impact প্রমাণ করবে
- কীভাবে server, browser এবং edge layer থেকে প্রতিরোধ করা যায়

## Tools

- {tools}
- `curl` বা equivalent HTTP client
- Browser Developer Tools
- Local disposable lab/staging environment

{tool_usage_steps(category_slug, title)}

## Methodology

1. **Scope ও Authorization:** target, test window, account, data ও destructive-action সীমা লিখিতভাবে নিশ্চিত করুন।
2. **Baseline:** স্বাভাবিক request, response, headers, status এবং timing সংরক্ষণ করুন।
3. **Hypothesis:** কোনো একটি sink, parser বা validation rule ভাঙার অনুমান লিখুন।
4. **Minimal Reproducer:** একসময় একটি inert marker বা benign payload পাঠান।
5. **Compare:** response, server logs, timing এবং observable side effect তুলনা করুন।
6. **Impact:** disposable account বা synthetic data দিয়ে সর্বনিম্ন প্রমাণ সংগ্রহ করুন।
7. **Clean-up:** test object, session এবং temporary configuration সরান।

## Payload Examples

নিচের payloadগুলো inert/reproducible lab marker হিসেবে ব্যবহার করুন। Production বা third-party service-এর বিরুদ্ধে run করবেন না।

```text
Baseline marker: {basic}
Altered marker:  {context}
```

**ব্যাখ্যা:** {note}।

**নির্দেশনা**

- payload একবারে পুরো URL বা source পরিবর্তন না করে একটি field-এ সীমিত রাখুন।
- secret, private file বা অন্য ব্যবহারকারীর data পড়ার চেষ্টা করবেন না।
- WAF, parser বা encoding behavior পরীক্ষা করতে HTTP response—not exploit chain—রেকর্ড করুন।

## ৫০টি Inert Lab Payload / Validation Vector

নিচের ভেক্টরগুলো মূলত benign marker এবং parser boundary পরীক্ষা জন্য। প্রতিটি payload আপনার নিজস্ব lab fixture-তে পাঠান এবং অন্য কোনো বাস্তব সিস্টেমে চালাবেন না।

{lab_payload_block}

{crlf_detail}

{cors_detail}

{css_detail}

## Detection / Review

- Application এবং reverse-proxy log থেকে invalid encoding, repetition এবং unexpected sink কল correlate করুন।
- Relevant parameter, header, route, object ID, user/session এবং server-side trace সংরক্ষণ করুন।
- Error, timeout বা state change অনুযায়ী retry storm তৈরি না করে পর্যবেক্ষণ করুন।
- SIEM/WAF signature-এর জন্য payload string নয়, behavioral anomaly ও normalized request metric ব্যবহার করুন।

## Mitigation

- Context-aware validation এবং allowlist ব্যবহার করুন।
- Parameterized query/command/template API এবং least privilege लागू করুন।
- Browser/server-side encoding, CSP, CORS এবং security headers যথাযথভাবে configure করুন।
- Untrusted data-এর জন্য safe parser বা template; secret data-এর জন্য no-logging policy রাখুন।
- Output encoding, audit log এবং replay prevention প্রতিটি sensitive action-এ থাকুক।

## Labs

- localhost বা private Docker Compose lab
- OWASP Juice Shop / PortSwigger Web Security Academy
- নিজস্ব app fixture যেখানে একটিই input, একটিই sink এবং একটি benign callback
- Synthetic users, fake secrets এবং disposable database

**Lab validation checklist**

- [ ] Authorization লেখা হয়েছে
- [ ] Baseline response সংরক্ষিত
- [ ] একটি inert marker ব্যবহৃত
- [ ] No destructive action
- [ ] Logs ও screenshots collected
- [ ] Test artifacts cleaned

## References

{topic_reference_links(title)}

## রিপোর্টে কী লিখবেন

- Endpoint, parameter ও component
- Exact baseline এবং minimal reproducer
- Request/response evidence
- Security impact and affected scope
- Root cause ও recommended remediation
- Re-test instructions এবং cleanup status

[← Category index](../../categories/{category_slug}.md)
"""
    (folder / f"{name}.md").write_text(text, encoding="utf-8")
    return


def build_readme() -> None:
    lines = [
        '<div align="center">',
        "",
        "# 🛡️ BanglaSecRef — বাংলা ভাষার সম্পূর্ণ Web Security Payload Reference",
        "",
        "### 🇧🇩 বাংলা ভাষায় Web Application Security Cheatsheet",
        "",
        "**এখানে payload নয়—এখানে নিরাপদ যাচাই, detection এবং mitigation-এর বাংলা roadmap।**",
        "",
        "</div>",
        "",
        "> ⚠️ এই repository-এর সব payload এবং পরীক্ষণ অবশ্যই নিজস্ব lab, staging বা লিখিত অনুমোদিত scope-এ ব্যবহার করুন।",
        "",
        "## 📚 95টি Security Topic",
        "",
    ]
    serial = 1
    for slug_name, title, description in CATEGORIES:
        lines.append(f"### {title}")
        for topic in TOPICS[slug_name]:
            topic_slug = slug(topic)
            lines.append(f"{serial:02d}. [x] [{topic}](topics/{slug_name}/{topic_slug}.md)")
            serial += 1
    lines += [
        "",
        "## 🗺️ Cheat Sheets",
        "",
        "- [x] [Attack Surface Analysis](attack-surface-analysis.md) — OWASP-style Bangla analysis guide",
        "",
        "## 🗺️ Cheat Sheet Index",
        "",
        "- [সব 95টি Cheat Sheet দেখুন](docs/cheatsheets/index.html)",
        "- [Attack Surface Analysis](docs/cheatsheets/attack-surface-analysis.html)",
        "",
        "## ✅ Progress",
        "",
        "![Progress](https://img.shields.io/badge/Progress-95%2F95%20Topics-brightgreen?style=for-the-badge)",
        "",
        "৯টি প্রান্তিক grouping বাদ দিয়ে সব 95টি topic সরাসরি সাজানো হয়েছে।",
        "",
        "প্রতিটি topic-এ **Summary, Tools, Methodology, Payload Examples, Detection, Mitigation, Labs এবং References** রাখা হয়েছে।",
        "",
        "প্রতিটি topic-এ আরও রয়েছে **৫০টি inert lab validation vector**—copy-paste করে শুধুমাত্র authorized fixture/lab-এ ব্যবহারযোগ্য।",
        "",
        "## 🌐 Live Demo",
        "",
        "**GitHub Pages:** https://guljar-e-mostafa.github.io/Banglai-cyber-security/",
        "",
        "Pages enable করতে repository-এর **Settings → Pages → Source: GitHub Actions** নির্বাচন করুন।",
        "",
        "## ⚙️ GitHub Setup",
        "",
        "- GitHub Pages: Settings → Pages → GitHub Actions",
        "- Project board: name `banglasecref`",
        "- Repository topics: `bangla`, `cybersecurity`, `web-security`, `payloads`, `cheat-sheet`, `pentest`",
        "",
        "## 🤝 Contribute",
        "",
        "নিরাপদ, reproduce করা যায় এমন contribution পাঠাতে `CONTRIBUTING.md` দেখুন।",
        "",
        "## ⚖️ License",
        "",
        "এই project MIT License-এর অধীনে প্রকাশিত।",
        "",
    ]
    (ROOT / "README.md").write_text("\n".join(lines), encoding="utf-8")


def build_categories() -> None:
    category_folder = ROOT / "categories"
    category_folder.mkdir(parents=True, exist_ok=True)
    for category_slug, title, description in CATEGORIES:
        lines = [
            f"# {title}",
            "",
            description,
            "",
            "## Topics",
            "",
        ]
        for topic in TOPICS[category_slug]:
            lines.append(f"- [x] [{topic}](../topics/{category_slug}/{slug(topic)}.md)")
        lines += [
            "",
            "## সাধারণ যাচাই নিয়ম",
            "",
            "1. Written authorization এবং scope নিশ্চিত করুন।",
            "2. Baseline capture করে পরে একক পরিবর্তন করুন।",
            "3. Inert marker ব্যবহার করুন; destructive exploit বাদ দিন।",
            "4. Logs, response এবং side effect মিলিয়ে impact নিশ্চিত করুন।",
            "5. Test data এবং session clean করে পুনরায় পরীক্ষা করুন।",
            "",
            "[← README](../README.md)",
            "",
        ]
        (category_folder / f"{category_slug}.md").write_text("\n".join(lines), encoding="utf-8")


def build_cheatsheet_index() -> None:
    docs = ROOT / "docs"
    output_dir = docs / "cheatsheets"
    output_dir.mkdir(parents=True, exist_ok=True)

    category_sections = []
    toc_items = []
    for slug_name, category_title, description in CATEGORIES:
        category_id = slug_name
        toc_items.append(
            f'<a href="#{category_id}">{html.escape(category_title)}</a>'
        )
        topic_rows = []
        for topic in TOPICS[slug_name]:
            topic_slug = slug(topic)
            topic_rows.append(
                '<div class="cheatsheet-list-item">'
                f'<a href="../topics/{slug_name}/{topic_slug}.html">'
                f'<span class="item-index">Cheat Sheet</span>'
                f'<strong>{html.escape(topic)}</strong>'
                '<span class="item-arrow">Read guide →</span>'
                '</a></div>'
            )
        category_sections.append(
            f'<section id="{category_id}" class="cheatsheet-index-section">'
            f'<div class="index-section-heading"><span>{len(TOPICS[slug_name]):02d}টি topic</span>'
            f'<h2>{html.escape(category_title)}</h2><p>{html.escape(description)}</p></div>'
            f'<div class="cheatsheet-list">{"".join(topic_rows)}</div></section>'
        )

    content = (
        '<article class="doc cheatsheet cheatsheet-index">'
        '<div class="breadcrumbs"><a href="../index.html">হোম</a><span>/</span><span>Cheat Sheets</span></div>'
        '<div class="cheatsheet-header">'
        '<span class="eyebrow">Complete Collection</span>'
        '<h1 class="doc-title">BanglaSecRef Cheat Sheets</h1>'
        '<p>সব 95টি security topic—OWASP-style Bengali reference হিসেবে category ও serial অনুযায়ী সাজানো। প্রতিটি topic-এর Tools, Methodology, Payload Examples, Labs, Detection ও Mitigation আলাদা পেজে আছে।</p>'
        '</div>'
        '<div class="cheatsheet-layout">'
        '<aside class="on-this-page cheatsheet-toc">'
        '<strong>Categories</strong>'
        f'{"".join(toc_items)}'
        '</aside>'
        f'<div class="cheatsheet-content index-content>{"".join(category_sections)}</div>'
        '</div></article>'
    )
    (output_dir / "index.html").write_text(
        site_layout("BanglaSecRef Cheat Sheets", content, "", ".."),
        encoding="utf-8",
    )


def build_attack_surface_cheatsheet() -> None:
    docs = ROOT / "docs"
    output_dir = docs / "cheatsheets"
    output_dir.mkdir(parents=True, exist_ok=True)

    title = "Attack Surface Analysis Cheat Sheet"
    content = r"""
<article class="doc cheatsheet">
  <div class="breadcrumbs"><a href="../index.html">হোম</a><span>/</span><span>Cheat Sheets</span></div>
  <div class="cheatsheet-header">
    <span class="eyebrow">BanglaSecRef Cheat Sheet</span>
    <h1 class="doc-title">অ্যাটাক সারফেস এনালাইসিস</h1>
    <p>Application-এর বাহ্যিক ও অভ্যন্তরীণ attack surface ম্যাপ করা, পরিবর্তন ট্র্যাক করা এবং প্রতিরক্ষা priority নির্ধারণের টেকনিক্যাল checklist।</p>
  </div>

  <div class="cheatsheet-layout">
    <aside class="on-this-page">
      <strong>এই পেজে</strong>
      <a href="#summary">Summary</a>
      <a href="#methodology">Methodology</a>
      <a href="#entry-points">Entry Points</a>
      <a href="#data-flows">Data Flow Analysis</a>
      <a href="#checklist">Attack Surface Checklist</a>
      <a href="#tools">Tools</a>
      <a href="#lab">Lab Notes</a>
      <a href="#references">References</a>
    </aside>
    <div class="cheatsheet-content">
      <section id="summary">
        <h2>Summary</h2>
        <p>অ্যাটাক সারফেস হলো application-এর নিরাপত্তা সীমার ভেতরে untrusted input গ্রহণ, secret/process ব্যবহার, privileged action সম্পাদন বা external service-এ যোগাযোগ করার সব পথ। সারফেস যত ছোট এবং পরিচিত, ঝুঁকি ধরার ও প্রতিরোধ করার সুযোগ তত ভালো।</p>
        <div class="callout"><strong>লক্ষ্য:</strong> একবারে exploit করা নয়; endpoint, component, trust boundary, privilege এবং data exposure চিহ্নিত করা।</div>
      </section>

      <section id="methodology">
        <h2>Methodology</h2>
        <ol>
          <li><strong>Assets চিহ্নিত করুন:</strong> domain, API, service, database, secrets, queue এবং admin interface।</li>
          <li><strong>Entry points সংগ্রহ করুন:</strong> HTTP route, GraphQL operation, WebSocket, message queue, upload, callback এবং scheduled job।</li>
          <li><strong>Trust boundaries আঁকুন:</strong> browser→gateway, gateway→service, service→database এবং service→cloud API।</li>
          <li><strong>Data sensitivity নিন:</strong> public, internal, confidential ও regulated data আলাদা করুন।</li>
          <li><strong>Privilege map করুন:</strong> anonymous, authenticated, administrator এবং service account-এর ক্ষমতা।</li>
          <li><strong>Change tracking করুন:</strong> নতুন route, dependency, port, secret, account বা third-party integration যুক্ত হলে নতুন surface তালিকায় রাখুন।</li>
        </ol>
      </section>

      <section id="entry-points">
        <h2>Entry Points</h2>
        <table class="cheat-table">
          <thead><tr><th>Entry point</th><th>যা পরীক্ষা করবেন</th><th>সর্বনিম্ন প্রমাণ</th></tr></thead>
          <tbody>
            <tr><td>HTTP endpoints</td><td>routes, methods, params, headers, cookies</td><td>route inventory ও authorization matrix</td></tr>
            <tr><td>File upload</td><td>size, MIME, extension, storage, execution</td><td>synthetic inert file</td></tr>
            <tr><td>WebSockets</td><td>origin, auth, message schema, rate limit</td><td>lab account + local server</td></tr>
            <tr><td>External callbacks</td><td>URL validation, redirect, SSRF, replay</td><td>controlled callback collector</td></tr>
            <tr><td>Admin interfaces</td><td>exposure, MFA, network allowlist, IP filtering</td><td>access policy result</td></tr>
            <tr><td>Jobs &amp; queues</td><td>trigger, tenant ID, signing, replay</td><td>synthetic queue event</td></tr>
          </tbody>
        </table>
      </section>

      <section id="data-flows">
        <h2>Data Flow Analysis</h2>
        <p>প্রত্যেকটি untrusted input-এর জন্য <strong>source → validation → transformation → sink → side effect</strong> trace করুন। Secret, credentials এবং sensitive response token যেন নতুন log বা external sink-এ পড়ছে কি না দেখে নিন।</p>
        <pre><code>source: HTTP parameter
  ↓
validation: type/length/allowlist
  ↓
transformation: decode/normalize/parse
  ↓
sink: SQL/template/filesystem/network
  ↓
side effect: read/write/forward/log/alert</code></pre>
      </section>

      <section id="checklist">
        <h2>Attack Surface Checklist</h2>
        <ul class="checklist">
          <li><input type="checkbox"> সব public ও private route inventory আছে</li>
          <li><input type="checkbox"> প্রতিটি route-এর HTTP method ও required role আছে</li>
          <li><input type="checkbox"> Admin/debug/management interface internet-exposed নয়</li>
          <li><input type="checkbox"> Upload ও callback-এর allowlist রয়েছে</li>
          <li><input type="checkbox"> Secrets source control, logs ও browser bundle-এ নেই</li>
          <li><input type="checkbox"> Third-party integrations ও webhooks inventoried</li>
          <li><input type="checkbox"> Object ID ও tenant isolation geprüft</li>
          <li><input type="checkbox"> Dependency, container ও cloud permissions documented</li>
          <li><input type="checkbox"> New feature/route-এ threat review বাধ্যতামূলক</li>
        </ul>
      </section>

      <section id="tools">
        <h2>Tools</h2>
        <ul>
          <li><strong>Route discovery:</strong> Browser DevTools, Burp Suite, OWASP ZAP</li>
          <li><strong>Inventory:</strong> architecture diagram, OpenAPI/GraphQL schema, gateway logs</li>
          <li><strong>Network:</strong> <code>curl</code>, <code>dig</code>, <code>nmap</code>—শুধু authorized lab/environment</li>
          <li><strong>Monitoring:</strong> application logs, SIEM, reverse-proxy access logs</li>
          <li><strong>Cloud:</strong> provider IAM inventory এবং asset inventory export</li>
        </ul>
      </section>

      <section id="lab">
        <h2>Lab Notes</h2>
        <p>নিজস্ব বা authorized lab-এ ডায়াগ্রাম-চালিত asset inventory তৈরি করুন। Synthetic tenant, fake secret ও disposable account ব্যবহার করুন। কোনো live credential, customer data বা production callback ব্যবহার করবেন না।</p>
        <pre><code># উদাহরণ: শুধু authorized lab-এর জন্য
curl -I https://lab.example/
curl -s https://lab.example/openapi.json | jq '.paths | keys[]'</code></pre>
      </section>

      <section id="references">
        <h2>References</h2>
        <ul>
          <li><a href="https://cheatsheetseries.owasp.org/cheatsheets/Attack_Surface_Analysis_Cheat_Sheet.html">OWASP Attack Surface Analysis Cheat Sheet</a></li>
          <li><a href="https://owasp.org/www-project-threat-modeling/">OWASP Threat Modeling</a></li>
          <li><a href="https://owasp.org/www-project-web-security-testing-guide/">OWASP Web Security Testing Guide</a></li>
          <li><a href="https://cheatsheetseries.owasp.org/">OWASP Cheat Sheet Series</a></li>
        </ul>
      </section>
    </div>
  </div>
</article>
"""
    (output_dir / "attack-surface-analysis.html").write_text(
        site_layout(title, content, "", ".."),
        encoding="utf-8",
    )

    markdown = r"""# Attack Surface Analysis Cheat Sheet

## Summary

অ্যাটাক সারফেস হলো application-এর external ও internal trust boundary-তে untrusted input গ্রহণ, privilege ব্যবহার বা sensitive data প্রক্রিয়াকরণের সব পথ।

## Methodology

1. assets এবং entry points inventory করুন
2. trust boundaries এবং data flow map করুন
3. privilege ও sensitivity level নির্ধারণ করুন
4. third-party integration ও change tracking লিখুন
5. smallest fix priority থেকে remediation করুন

## References

- [OWASP Attack Surface Analysis Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Attack_Surface_Analysis_Cheat_Sheet.html)
- [OWASP Threat Modeling](https://owasp.org/www-project-threat-modeling/)
"""
    (ROOT / "attack-surface-analysis.md").write_text(markdown, encoding="utf-8")


def build_support_files() -> None:
    (ROOT / "CONTRIBUTING.md").write_text(
        """# Contributing

## বিধি

- শুধুমাত্র authorized lab, staging বা self-hosted test-এর পরীক্ষণ যোগ করুন।
- destructive exploit, credential harvesting বা production metadata harvesting না যোগ করুন।
- প্রতিটি entry-তে বাংলা ব্যাখ্যা, detection এবং mitigation রাখুন।
- একটি PR-তে একটি বিষয় বা একটি coherent category update রাখুন।

## Entry কাঠামো

```markdown
# বিষয়

## সংক্ষিপ্ত পরিচিতি
## কী পরীক্ষা করবেন
## ন্যূনতম যাচাই উদাহরণ
## Detection / Review
## Mitigation
## রিপোর্টে কী লিখবেন
## নিরাপদ পুনরায় পরীক্ষা
```

Submit করার আগে relative link, spelling এবং Markdown rendering যাচাই করুন।
""",
        encoding="utf-8",
    )
    (ROOT / "LICENSE").write_text(
        """MIT License

Copyright (c) 2026 BanglaSecRef contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
""",
        encoding="utf-8",
    )


def markdown_to_html(text: str) -> str:
    text = re.sub(r'^# (.+)$', r'<h1>\1</h1>', text, flags=re.M)
    text = re.sub(r'^### (.+)$', r'<h3>\1</h3>', text, flags=re.M)
    text = re.sub(r'^## (.+)$', r'<h2>\1</h2>', text, flags=re.M)
    text = re.sub(r'^> (.+)$', r'<blockquote>\1</blockquote>', text, flags=re.M)
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{m.group(2).replace(".md", ".html")}">{m.group(1)}</a>', text)

    lines = text.splitlines()
    out = []
    list_kind = None
    code_lines = []
    in_code = False
    for line in lines:
        if line.startswith("```"):
            if in_code:
                out.append('<pre><code>' + html.escape("\n".join(code_lines)) + '</code></pre>')
                code_lines = []
                in_code = False
            else:
                if list_kind:
                    out.append(f"</{list_kind}>")
                    list_kind = None
                in_code = True
            continue
        if in_code:
            code_lines.append(line)
            continue
        if re.match(r'^-\s+', line):
            if list_kind != "ul":
                if list_kind:
                    out.append(f"</{list_kind}>")
                out.append("<ul>")
                list_kind = "ul"
            item = re.sub(r'^-\s+', "", line)
            out.append(f"<li>{item}</li>")
            continue
        if re.match(r'^\d+\.\s+', line):
            if list_kind != "ol":
                if list_kind:
                    out.append(f"</{list_kind}>")
                out.append("<ol>")
                list_kind = "ol"
            item = re.sub(r'^\d+\.\s+', "", line)
            out.append(f"<li>{item}</li>")
            continue
        if list_kind:
            out.append(f"</{list_kind}>")
            list_kind = None
        if not line.strip():
            continue
        if re.match(r'^<(h1|h2|blockquote|pre|ul|ol)', line):
            out.append(line)
        elif line == "---":
            out.append("<hr>")
        else:
            out.append(f"<p>{line}</p>")
    if list_kind:
        out.append(f"</{list_kind}>")
    return "\n".join(out)


def site_layout(title: str, content: str, current_slug: str = "", prefix: str = ".") -> str:
    nav = []
    nav.append(
        f'<a class="nav-item cheatsheet-nav" href="{prefix}/cheatsheets/index.html">'
        f'<span>📚 সব Cheat Sheets</span></a>'
    )
    nav.append(
        f'<a class="nav-item cheatsheet-nav" href="{prefix}/cheatsheets/attack-surface-analysis.html">'
        f'<span>🗺️ Attack Surface Analysis</span></a>'
    )
    return f"""<!doctype html>
<html lang="bn">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#08111f">
  <title>{html.escape(title)} | BanglaSecRef</title>
  <meta name="description" content="বাংলা ভাষায় ওয়েব অ্যাপ্লিকেশন নিরাপত্তা payload, bypass, detection এবং mitigation reference">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 64 64%22><rect width=%2264%22 height=%2264%22 rx=%2214%22 fill=%22%2308111f%22/><text x=%2232%22 y=%2242%22 text-anchor=%22middle%22 font-size=%2228%22 fill=%22%2335d07f%22>BS</text></svg>">
  <link rel="stylesheet" href="{prefix}/assets/style.css">
  <script defer src="{prefix}/assets/search.js"></script>
</head>
<body>
  <header class="topbar">
    <button class="menu-button" id="menu-button" aria-label="মেনু খুলুন">☰</button>
    <a class="brand" href="{prefix}/index.html"><span class="brand-mark">BS</span><span>BanglaSecRef</span></a>
    <button class="search-button" id="search-button" aria-label="খুঁজুন">
      <span>সার্চ করুন</span><kbd>/</kbd>
    </button>
  </header>
  <aside class="sidebar" id="sidebar">
    <div class="sidebar-heading">বিষয়শ্রেণি</div>
    <nav>{''.join(nav)}</nav>
  </aside>
  <main class="main">{content}</main>
  <div class="search-overlay" id="search-overlay" hidden>
    <div class="search-modal">
      <div class="search-input-wrap">
        <span>⌕</span>
        <input id="search-input" type="search" placeholder="কোনো বিষয় খুঁজুন..." autocomplete="off">
        <button id="search-close" aria-label="বন্ধ করুন">ESC</button>
      </div>
      <div id="search-results"></div>
    </div>
  </div>
</body>
</html>
"""


def build_site() -> None:
    docs = ROOT / "docs"
    (docs / "assets").mkdir(parents=True, exist_ok=True)
    (docs / "categories").mkdir(parents=True, exist_ok=True)
    (docs / "topics").mkdir(parents=True, exist_ok=True)

    topic_cards = []
    search_items = []
    for slug_name, title, description in CATEGORIES:
        count = len(TOPICS[slug_name])

        topic_links = []
        for topic in TOPICS[slug_name]:
            topic_slug = slug(topic)
            source = ROOT / "topics" / slug_name / f"{topic_slug}.md"
            body = source.read_text(encoding="utf-8")
            body = re.sub(r'^# .+\n\n', '', body, count=1)
            body = re.sub(r'\[← Category index\]\(\.\.\/\.\.\/categories\/[^)]+\)', '', body)
            body = re.sub(r'^> \*\*Category:\*\*.*\n', '', body, flags=re.M)
            rendered = markdown_to_html(body)
            page = site_layout(topic, f'<article class="doc"><div class="breadcrumbs"><a href="../../index.html">হোম</a><span>/</span><a href="../../categories/{slug_name}.html">{html.escape(title)}</a></div><h1 class="doc-title">{html.escape(topic)}</h1>{rendered}</article>', slug_name, "../..")
            out = docs / "topics" / slug_name / f"{topic_slug}.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page, encoding="utf-8")
            topic_links.append(f'<a class="topic-row" href="../topics/{slug_name}/{topic_slug}.html"><span>{html.escape(topic)}</span><span>›</span></a>')
            topic_cards.append(
                '<article class="topic-card">'
                f'<a href="topics/{slug_name}/{topic_slug}.html">'
                f'<span class="topic-card-category">{html.escape(title)}</span>'
                f'<h2>{html.escape(topic)}</h2>'
                '<span class="topic-card-link">বিস্তারিত দেখুন →</span>'
                '</a></article>'
            )
            search_items.append({"title": topic, "category": title, "url": f"topics/{slug_name}/{topic_slug}.html"})

        category_body = (
            f'<article class="category-page"><div class="breadcrumbs"><a href="../index.html">হোম</a><span>/</span><span>{html.escape(title)}</span></div>'
            f'<h1>{html.escape(title)}</h1><p class="lead">{html.escape(description)}</p>'
            f'<div class="topic-list">{''.join(topic_links)}</div></article>'
        )
        (docs / "categories" / f"{slug_name}.html").write_text(
            site_layout(title, category_body, slug_name, ".."), encoding="utf-8"
        )

    home = (
        '<section class="hero">'
        '<div class="hero-copy"><span class="eyebrow">বাংলা ওয়েব সিকিউরিটি রেফারেন্স</span>'
        '<h1>পেলোড থেকে <span>সমাধান</span><br>সব এক জায়গায়।</h1>'
        '<p>Web application security-এর payload, যাচাই কৌশল, detection ও mitigation—বাংলায়, নিরাপদ lab-context সহ।</p>'
        '<div class="hero-actions"><button class="primary" id="hero-search">টপিক খুঁজুন <kbd>/</kbd></button>'
        '<a class="secondary" href="cheatsheets/index.html">সব Cheat Sheets</a>'
        '<a class="secondary" href="#topics">সব 95টি topic</a></div></div>'
        '<div class="hero-visual" aria-hidden="true"><div class="terminal"><div class="terminal-bar"><i></i><i></i><i></i></div>'
        '<div class="terminal-line"><b>$</b> bangla-secref --list</div>'
        '<div class="terminal-line green">✓ 9টি category লোড হয়েছে</div>'
        '<div class="terminal-line green">✓ 95টি topic প্রস্তুত</div>'
        '<div class="terminal-line cyan">→ নিরাপদ lab থেকে শুরু করুন</div></div></div>'
        '</section>'
        '<section class="stats"><div><strong>95+</strong><span>টপিক</span></div><div><strong>9</strong><span>ক্যাটাগরি</span></div>'
        '<div><strong>100%</strong><span>বাংলা রেফারেন্স</span></div><div><strong>Lab</strong><span>নিরাপদ যাচাই</span></div></section>'
        '<section id="topics" class="categories topic-directory"><div class="section-heading"><div><span>সব 95টি topic</span><h2>কোন বিষয়টা শিখতে চান?</h2></div></div>'
        f'<div class="topic-grid">{''.join(topic_cards)}</div></section>'
    )
    (docs / "index.html").write_text(site_layout("বাংলা ওয়েব সিকিউরিটি রেফারেন্স", home), encoding="utf-8")
    (docs / "search.json").write_text(json.dumps(search_items, ensure_ascii=False), encoding="utf-8")

    css = r""":root{--bg:#08111f;--panel:#0d1929;--panel2:#111f32;--line:#203149;--text:#edf5ff;--muted:#96a7bb;--green:#35d07f;--cyan:#63a8ff;--sidebar:272px}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--text);font-family:'Hind Siliguri',system-ui,sans-serif}
a{color:inherit;text-decoration:none}button,input{font:inherit}.topbar{position:fixed;z-index:30;top:0;left:0;right:0;height:64px;display:flex;align-items:center;padding:0 24px;border-bottom:1px solid var(--line);background:rgba(8,17,31,.94);backdrop-filter:blur(12px)}
.brand{display:flex;align-items:center;gap:10px;font-size:20px;font-weight:700}.brand-mark{display:grid;place-items:center;width:36px;height:36px;border:1px solid #2b405c;border-radius:9px;color:var(--green);background:#0d1b2c;font-family:'JetBrains Mono',monospace;font-size:13px}
.search-button{margin-left:auto;width:min(360px,32vw);height:38px;border:1px solid var(--line);border-radius:8px;background:#0c1726;color:var(--muted);display:flex;align-items:center;justify-content:space-between;padding:0 10px 0 14px;cursor:pointer}.search-button kbd,.primary kbd{border:1px solid #334962;border-radius:5px;padding:1px 7px;background:#16263a;color:#b9c8d8}
.sidebar{position:fixed;z-index:20;top:64px;bottom:0;left:0;width:var(--sidebar);padding:22px 14px;border-right:1px solid var(--line);background:#091524;overflow-y:auto}.sidebar-heading{padding:0 12px 12px;color:#6f8299;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.12em}.sidebar nav{display:flex;flex-direction:column;gap:4px}.nav-item{padding:10px 12px;border-radius:7px;color:#b3c0cf;font-size:14px}.nav-item:hover,.nav-item.active{background:#12233a;color:#fff}.nav-item.active{box-shadow:inset 3px 0 var(--green)}
.main{margin-left:var(--sidebar);padding:64px 0 80px}.hero{min-height:520px;display:grid;grid-template-columns:1.15fr .85fr;align-items:center;gap:30px;padding:70px clamp(28px,7vw,96px);overflow:hidden;background:radial-gradient(circle at 78% 42%,rgba(39,123,189,.15),transparent 28%),linear-gradient(135deg,#091524,#08111f)}
.eyebrow{color:var(--green);font-size:14px;font-weight:700}.hero h1{margin:12px 0 18px;font-size:clamp(48px,6vw,78px);line-height:.98;letter-spacing:-.04em}.hero h1 span{color:var(--green)}.hero-copy>p{max-width:600px;color:var(--muted);font-size:19px}.hero-actions{display:flex;gap:12px;margin-top:30px}.primary,.secondary{height:48px;padding:0 18px;border-radius:8px;display:inline-flex;align-items:center;gap:12px;font-weight:700}.primary{border:0;background:var(--green);color:#062414;cursor:pointer}.secondary{border:1px solid var(--line);background:#0d1928}.terminal{transform:rotate(-2deg);border:1px solid #294159;border-radius:12px;background:#07101b;box-shadow:0 30px 80px rgba(0,0,0,.35);padding:18px 20px 26px}.terminal-bar{display:flex;gap:7px;padding-bottom:17px;border-bottom:1px solid #19283a}.terminal-bar i{width:9px;height:9px;border-radius:50%;background:#415773}.terminal-line{font-family:'JetBrains Mono',monospace;font-size:13px;margin-top:16px;color:#aebdd0}.terminal-line b{color:var(--green);margin-right:9px}.terminal-line.green{color:#65d99a}.terminal-line.cyan{color:#72a7ef}
.stats{display:grid;grid-template-columns:repeat(4,1fr);margin:0 clamp(28px,7vw,96px);border:1px solid var(--line);border-radius:12px;background:#0b1727}.stats div{display:flex;flex-direction:column;align-items:center;padding:22px;border-right:1px solid var(--line)}.stats div:last-child{border:0}.stats strong{font-size:24px;color:#fff}.stats span{color:var(--muted);font-size:13px}
.categories{padding:70px clamp(28px,7vw,96px)}.section-heading h2{margin:4px 0 22px;font-size:32px}.section-heading span{color:var(--green);font-size:13px;font-weight:700}.category-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.category-card>a{min-height:124px;display:grid;grid-template-columns:58px 1fr auto;align-items:center;gap:16px;padding:18px;border:1px solid var(--line);border-radius:11px;background:var(--panel);transition:.18s}.category-card>a:hover{transform:translateY(-2px);border-color:#3a5a7e;background:var(--panel2)}.category-icon{width:52px;height:52px;display:grid;place-items:center;border-radius:10px;background:#12243a;color:var(--green);font-size:21px}.category-card h2{margin:0 0 4px;font-size:17px}.category-card p{margin:0;color:var(--muted);font-size:13px}.topic-count{color:#8193a7;font-size:12px;white-space:nowrap}
.category-page,.doc{max-width:930px;margin:0 auto;padding:50px 44px}.category-page h1,.doc-title{font-size:44px;margin:8px 0 12px}.lead{color:var(--muted);font-size:18px}.breadcrumbs{display:flex;gap:8px;color:#7f92a8;font-size:13px}.breadcrumbs a{color:var(--green)}.topic-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:28px}.topic-row{display:flex;justify-content:space-between;align-items:center;min-height:54px;padding:10px 14px;border:1px solid var(--line);border-radius:8px;background:#0d1928}.topic-row:hover{border-color:#3a5a7e;background:#102139}.topic-row span:last-child{color:var(--green);font-size:20px}
.doc h1{font-size:42px}.doc h2{margin-top:38px;padding-bottom:8px;border-bottom:1px solid var(--line);font-size:25px}.doc p,.doc li{color:#b6c4d3}.doc blockquote{margin:18px 0;padding:12px 16px;border-left:3px solid var(--green);background:#0d1928;color:#b6c4d3}.doc pre{overflow:auto;padding:16px;border:1px solid var(--line);border-radius:8px;background:#050b13}.doc code{font-family:'JetBrains Mono',monospace;font-size:.88em}.doc pre code{color:#7ed89a}.doc a{color:#78aeef}.menu-button{display:none}
.search-overlay{position:fixed;z-index:100;inset:0;background:rgba(3,8,15,.82);backdrop-filter:blur(8px);padding:12vh 20px}.search-modal{max-width:680px;margin:auto;border:1px solid #2b4059;border-radius:12px;background:#0b1727;box-shadow:0 30px 100px #000;padding:12px}.search-input-wrap{display:flex;align-items:center;gap:10px;padding:8px;border-bottom:1px solid var(--line)}.search-input-wrap input{flex:1;height:42px;border:0;outline:0;background:transparent;color:white;font-size:17px}.search-input-wrap button{border:0;background:#16263a;color:#91a3b8;border-radius:5px;padding:5px 7px}.search-modal a{display:flex;justify-content:space-between;padding:12px;border-radius:7px}.search-modal a:hover{background:#13243a}.search-modal small{color:var(--muted)}
@media(max-width:900px){.sidebar{transform:translateX(-100%);transition:.2s}.sidebar.open{transform:none}.menu-button{display:block;margin-right:10px;border:0;background:transparent;color:white;font-size:20px}.main{margin-left:0}.search-button{width:180px}.hero{grid-template-columns:1fr}.hero-visual{display:none}.stats{grid-template-columns:repeat(2,1fr)}.stats div:nth-child(2){border-right:0}.stats div:nth-child(-n+2){border-bottom:1px solid var(--line)}.category-grid{grid-template-columns:1fr}.topic-list{grid-template-columns:1fr}}
@media(max-width:600px){.topbar{padding:0 12px}.brand span:last-child{display:none}.search-button{width:150px}.hero{padding:55px 20px}.hero h1{font-size:44px}.hero-copy>p{font-size:16px}.stats,.categories{margin-left:0;margin-right:0}.stats{margin:0 20px}.categories{padding:50px 20px}.category-card>a{grid-template-columns:48px 1fr}.topic-count{display:none}.category-page,.doc{padding:40px 20px}.category-page h1,.doc-title{font-size:34px}.hero-actions{flex-wrap:wrap}}
body{line-height:1.65;background-image:radial-gradient(ellipse at 82% 4%,rgba(22,112,91,.12),transparent 30%),radial-gradient(ellipse at 10% 45%,rgba(38,88,153,.08),transparent 28%)}
.topbar{box-shadow:0 8px 30px rgba(0,0,0,.14)}
.brand{letter-spacing:-.02em}
.brand-mark{border-color:rgba(53,208,127,.32);box-shadow:0 0 24px rgba(53,208,127,.12)}
.search-button{transition:border-color .2s,background .2s}.search-button:hover{border-color:#3a5a7e;background:#102139}
.sidebar{background:rgba(9,21,36,.94);backdrop-filter:blur(16px)}
.nav-item{transition:background .18s,color .18s,transform .18s}.nav-item:hover{transform:translateX(2px)}
.nav-item.active{background:linear-gradient(90deg,rgba(53,208,127,.12),rgba(18,35,58,.75) 45%);color:#eafff3}
.hero{position:relative;isolation:isolate;min-height:560px;background:radial-gradient(ellipse at 78% 45%,rgba(31,130,114,.14),transparent 32%),linear-gradient(135deg,#0b1929 0%,#08111f 68%)}
.hero:before{content:"";position:absolute;z-index:-1;inset:0;opacity:.22;background-image:linear-gradient(rgba(111,145,174,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(111,145,174,.08) 1px,transparent 1px);background-size:44px 44px;mask-image:linear-gradient(90deg,transparent 15%,#000 100%)}
.hero h1{font-weight:700;line-height:1.12;letter-spacing:-.035em;text-wrap:balance}
.hero-copy>p{line-height:1.75}
.eyebrow{display:inline-flex;align-items:center;gap:8px;letter-spacing:.04em}
.eyebrow:before{content:"";width:20px;height:2px;background:var(--green);box-shadow:0 0 12px var(--green)}
.primary{box-shadow:0 8px 24px rgba(53,208,127,.16);transition:transform .18s,box-shadow .18s,background .18s}
.primary:hover{transform:translateY(-2px);background:#55e394;box-shadow:0 12px 30px rgba(53,208,127,.25)}
.secondary{transition:border-color .18s,background .18s}.secondary:hover{border-color:#45627f;background:#13243a}
.terminal{transform:rotate(-1deg);border-color:#2b4660;background:linear-gradient(145deg,#091522,#060d17);box-shadow:0 32px 90px rgba(0,0,0,.42),0 0 70px rgba(49,134,143,.08);transition:transform .3s}
.terminal:hover{transform:rotate(0) translateY(-4px)}
.terminal-bar i:nth-child(1){background:#ff6b6b}.terminal-bar i:nth-child(2){background:#f6c453}.terminal-bar i:nth-child(3){background:#35d07f}
.stats{position:relative;overflow:hidden;border-color:#263c54;background:linear-gradient(120deg,rgba(13,25,41,.96),rgba(11,23,39,.88));box-shadow:0 18px 55px rgba(0,0,0,.14)}
.stats div{transition:background .2s}.stats div:hover{background:rgba(53,208,127,.045)}
.stats strong{font-size:28px;letter-spacing:-.03em}.stats span{margin-top:3px}
.categories{padding-top:76px}.section-heading{display:flex;align-items:end;justify-content:space-between;margin-bottom:8px}
.section-heading h2{font-size:36px;letter-spacing:-.025em}
.category-grid{gap:16px}.category-card>a{position:relative;isolation:isolate;overflow:hidden;min-height:138px;border-color:#22364d;background:linear-gradient(135deg,rgba(15,29,47,.98),rgba(11,23,38,.96));box-shadow:0 10px 24px rgba(0,0,0,.1)}
.category-card>a:after{content:"";position:absolute;z-index:-1;right:-46px;top:-58px;width:150px;height:150px;border-radius:50%;background:rgba(53,208,127,.035);filter:blur(2px);transition:transform .25s,background .25s}
.category-card>a:hover{transform:translateY(-3px);border-color:rgba(83,208,150,.48);background:linear-gradient(135deg,#11233a,#0d1b2c);box-shadow:0 18px 36px rgba(0,0,0,.22),0 0 0 1px rgba(53,208,127,.06)}
.category-card>a:hover:after{transform:scale(1.35);background:rgba(53,208,127,.08)}
.category-icon{border:1px solid rgba(112,148,177,.12);background:linear-gradient(145deg,#152b42,#102035)}
.category-card h2{font-size:18px}.category-card p{line-height:1.6}.topic-count{padding:5px 9px;border:1px solid #263c54;border-radius:999px;background:rgba(7,16,27,.45)}
.category-page,.doc{padding-top:58px}.category-page h1,.doc-title{line-height:1.2;letter-spacing:-.025em}
.topic-list{gap:10px}.topic-row{border-color:#22364d;background:linear-gradient(110deg,#0e1b2b,#0b1726);transition:transform .16s,border-color .16s,background .16s}
.topic-row:hover{transform:translateX(3px);border-color:rgba(83,208,150,.42);background:#102139}
.doc h2{margin-top:44px;color:#eaf3fb}.doc h3{margin:28px 0 8px;color:#dce9f5;font-size:20px}.doc p,.doc li{line-height:1.85}.doc blockquote{border-radius:0 8px 8px 0;background:linear-gradient(90deg,rgba(53,208,127,.09),rgba(13,25,40,.72));line-height:1.8}
.doc pre{box-shadow:inset 0 1px rgba(255,255,255,.025)}.doc a{color:#82b8fa;text-decoration:underline;text-decoration-color:rgba(130,184,250,.35);text-underline-offset:3px}.doc a:hover{color:#b4d7ff;text-decoration-color:currentColor}
.search-modal{border-color:#314a65;background:rgba(11,23,39,.98);backdrop-filter:blur(18px)}
:focus-visible{outline:2px solid #6be39e;outline-offset:3px}
@media(max-width:900px){.hero{min-height:440px}.categories{padding-top:56px}}
@media(max-width:600px){.hero{min-height:unset}.hero h1{line-height:1.18}.section-heading h2{font-size:30px}.category-card>a{min-height:120px}.doc h2{margin-top:34px}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{scroll-behavior:auto!important;transition:none!important;animation:none!important}}
.cheatsheet-nav{margin-bottom:8px;border-bottom:1px solid var(--line);border-radius:0}
.cheatsheet{max-width:1120px;padding:48px 30px 80px}
.cheatsheet-header{max-width:760px;margin-bottom:34px;padding-bottom:24px;border-bottom:1px solid var(--line)}
.cheatsheet-header .eyebrow{margin-bottom:8px}.cheatsheet-header p{font-size:18px;color:var(--muted)}
.cheatsheet-layout{display:grid;grid-template-columns:190px minmax(0,760px);gap:36px;align-items:start}
.on-this-page{position:sticky;top:92px;display:flex;flex-direction:column;gap:7px;padding-right:16px;border-right:1px solid var(--line)}
.on-this-page strong{margin-bottom:5px;font-size:13px;color:#788da3;text-transform:uppercase;letter-spacing:.08em}
.on-this-page a{font-size:13px;color:#9fb0c2}.on-this-page a:hover{color:var(--green)}
.cheatsheet-content section{scroll-margin-top:84px;margin-bottom:38px}
.cheatsheet-content h2{margin:0 0 16px;padding-bottom:8px;border-bottom:1px solid var(--line);font-size:25px}
.cheatsheet-content p,.cheatsheet-content li{color:#b6c4d3;line-height:1.85}
.callout{margin:18px 0;padding:14px 16px;border-left:3px solid var(--green);border-radius:0 8px 8px 0;background:rgba(53,208,127,.07)}
.cheat-table{width:100%;border-collapse:collapse;margin:18px 0;font-size:14px}
.cheat-table th,.cheat-table td{padding:11px 12px;border:1px solid var(--line);text-align:left;vertical-align:top}
.cheat-table th{background:#102139;color:#dfeaf5}.cheat-table td{color:#afbdd0}.cheat-table tbody tr:nth-child(even){background:rgba(14,27,43,.55)}
.checklist{list-style:none;padding:0}.checklist li{display:flex;align-items:center;gap:10px;padding:8px 0;border-bottom:1px solid rgba(32,49,73,.7)}
.checklist input{accent-color:var(--green)}
@media(max-width:900px){.cheatsheet-layout{grid-template-columns:1fr}.on-this-page{position:static;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));border-right:0;border-bottom:1px solid var(--line);padding:0 0 14px}.on-this-page strong{grid-column:1/-1}.cheatsheet{padding:40px 24px}}
@media(max-width:600px){.cheatsheet-layout{gap:22px}.on-this-page{grid-template-columns:1fr}.cheat-table{display:block;overflow-x:auto;white-space:nowrap}.cheatsheet-header p{font-size:16px}}
.cheatsheet-index{max-width:1180px}.cheatsheet-index .cheatsheet-layout{grid-template-columns:210px minmax(0,840px)}
.cheatsheet-toc{max-height:calc(100vh - 112px);overflow-y:auto}.cheatsheet-toc a{padding:3px 0;border-bottom:1px solid transparent}.cheatsheet-toc a:hover{border-bottom-color:rgba(53,208,127,.25)}
.index-content{min-width:0}.cheatsheet-index-section{scroll-margin-top:84px;margin-bottom:58px!important}
.index-section-heading{padding:15px 18px;border:1px solid var(--line);border-left:3px solid var(--green);border-radius:8px;background:linear-gradient(90deg,rgba(53,208,127,.06),rgba(13,25,40,.45))}
.index-section-heading span{color:var(--green);font-size:12px;font-weight:700}.index-section-heading h2{margin:3px 0 2px;border:0;padding:0}.index-section-heading p{margin:0;color:var(--muted)}
.cheatsheet-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:12px}
.cheatsheet-list-item>a{min-height:72px;display:grid;grid-template-columns:84px minmax(0,1fr) auto;align-items:center;gap:10px;padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:#0d1928;transition:.16s}
.cheatsheet-list-item>a:hover{transform:translateY(-2px);border-color:rgba(83,208,150,.45);background:#102139}
.item-index{color:#78a5ca;font-size:10px;text-transform:uppercase;letter-spacing:.06em}.cheatsheet-list-item strong{font-size:14px}.item-arrow{color:var(--green);font-size:12px}
@media(max-width:900px){.cheatsheet-index .cheatsheet-layout{grid-template-columns:1fr}.cheatsheet-toc{max-height:none}.cheatsheet-list{grid-template-columns:1fr}}
@media(max-width:600px){.cheatsheet-list-item>a{grid-template-columns:1fr auto}.item-index{display:none}}
.topic-directory{max-width:none}.topic-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.topic-card>a{min-height:112px;display:flex;flex-direction:column;justify-content:center;gap:7px;padding:15px 16px;border:1px solid #22364d;border-radius:9px;background:linear-gradient(135deg,#0e1b2b,#0b1726);transition:.16s}
.topic-card>a:hover{transform:translateY(-3px);border-color:rgba(83,208,150,.46);background:#102139;box-shadow:0 14px 28px rgba(0,0,0,.18)}
.topic-card-category{color:#78a9c9;font-size:10px;text-transform:uppercase;letter-spacing:.06em}.topic-card h2{margin:0;font-size:15px;line-height:1.35}.topic-card-link{color:var(--green);font-size:12px}
@media(max-width:1100px){.topic-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.topic-grid{grid-template-columns:1fr}.topic-card>a{min-height:96px}}
:root{
  --text:#f4f8ff;
  --muted:#aebbd0;
  --body:#cbd6e6;
  --heading:#ffffff;
  --green:#47dda0;
  --cyan:#76b6ff;
}
body{
  color:var(--text);
  -webkit-font-smoothing:antialiased;
  text-rendering:optimizeLegibility;
}
.main,.doc,.cheatsheet,.cheatsheet-content{
  color:var(--body);
}
.doc-title,.doc h1,.doc h2,.doc h3,
.category-page h1,.cheatsheet-header h1,
.topic-card h2,.index-section-heading h2{
  color:var(--heading);
}
.doc h1{font-size:44px;line-height:1.25}
.doc h2{
  color:#eaf7ff;
  font-size:27px;
  line-height:1.35;
  border-bottom-color:#31506b;
}
.doc h3{
  color:#8fc4ff;
  font-size:20px;
  line-height:1.45;
}
.doc p,.doc li,.cheatsheet-content p,.cheatsheet-content li{
  color:var(--body);
  font-size:16px;
  line-height:1.9;
}
.doc strong,.cheatsheet-content strong{
  color:#f7fbff;
  font-weight:700;
}
.doc blockquote{
  color:#d4e1ef;
  border-left-color:var(--green);
  background:linear-gradient(90deg,rgba(71,221,160,.10),rgba(13,25,40,.86));
}
.doc a,.cheatsheet-content a{
  color:#82baff;
  text-decoration:underline;
  text-decoration-color:rgba(130,186,255,.5);
  text-underline-offset:4px;
}
.doc a:hover,.cheatsheet-content a:hover{
  color:#aad1ff;
  text-decoration-color:#aad1ff;
}
.doc code{
  color:#9ce9bd;
  background:rgba(8,17,31,.72);
  border-radius:4px;
  padding:.12em .32em;
}
.doc pre{
  background:#050c16;
  border:1px solid #29445f;
  box-shadow:0 12px 30px rgba(0,0,0,.22);
}
.doc pre code{
  color:#d0f1df;
  background:transparent;
  padding:0;
  line-height:1.75;
}
.breadcrumbs,.lead,.hero-copy>p,.cheatsheet-header p{
  color:var(--muted);
}
.topic-card-category,.item-index,.on-this-page strong{
  color:#78c2d8;
}
.topic-card h2{
  color:#f1f6ff;
}
.topic-card-link,.item-arrow{
  color:#63e5a9;
  font-weight:700;
}
.cheat-table th{
  color:#f4f8ff;
  background:#15304a;
  font-weight:700;
}
.cheat-table td{
  color:#cad6e5;
  background:#0b1726;
}
.cheat-table tbody tr:nth-child(even) td{
  background:#0e1d2e;
}
.checklist li{
  color:#d2ddeb;
}
.callout{
  color:#d5e5ef;
  background:linear-gradient(90deg,rgba(71,221,160,.12),rgba(13,25,40,.88));
}
.callout strong{
  color:#71e7b3;
}
.search-modal a span{
  color:#edf5ff;
}
.search-modal small{
  color:#b1bed0;
}
::selection{
  color:#08111f;
  background:#75dda8;
}
:root{
  --topic-title:#ffffff;
  --h2-title:#67e6aa;
  --h3-title:#77baff;
  --h4-title:#f6c978;
  --bold:#ffffff;
  --subtext:#c6d3e4;
  --vector-accent:#6de2a9;
}
.doc-title{
  color:var(--topic-title)!important;
  font-weight:800;
  text-shadow:0 2px 24px rgba(103,230,170,.10);
}
.doc h2{
  color:var(--h2-title)!important;
  font-weight:800;
  letter-spacing:-.012em;
}
.doc h3{
  color:var(--h3-title)!important;
  font-weight:800;
  letter-spacing:-.005em;
}
.doc h4{
  color:var(--h4-title)!important;
  font-size:17px;
  font-weight:800;
  margin:22px 0 8px;
}
.doc strong,.doc b,
.cheatsheet-content strong,.cheatsheet-content b{
  color:var(--bold)!important;
  font-weight:800;
}
.doc p,.doc li,
.cheatsheet-content p,.cheatsheet-content li{
  color:var(--subtext);
  font-weight:550;
}
.doc blockquote{
  color:#e1edf8;
  font-weight:650;
}
.doc table td{
  color:#cbd8e8;
  font-weight:600;
}
.doc table th{
  color:#f7fbff;
  font-weight:800;
}
.doc ol li::marker,.doc ul li::marker{
  color:var(--vector-accent);
  font-weight:800;
}
.doc pre code{
  color:#d9f8e7;
  font-weight:650;
}
.topic-card h2{
  color:#f7fbff;
  font-weight:800;
}
.topic-card-category{
  color:#80c9e6;
  font-weight:800;
}
.topic-card-link{
  color:#66dea5;
  font-weight:800;
}
.index-section-heading h2{
  color:#67e6aa;
  font-weight:800;
}
.index-section-heading p{
  color:#b9c8dc;
  font-weight:550;
}
.cheatsheet-list-item strong{
  color:#edf5ff;
  font-weight:800;
}
.cheatsheet-list-item:hover strong{
  color:#66dea5;
}
.on-this-page a{
  color:#aebfd3;
  font-weight:650;
}
.on-this-page a:hover{
  color:#67e6aa;
  font-weight:800;
}
.eyebrow,.section-heading span,.cheatsheet-header .eyebrow{
  color:#67e6aa;
  font-weight:800;
}
"""
    (docs / "assets" / "style.css").write_text(css, encoding="utf-8")

    js = r"""const script=document.querySelector('script[src$="/assets/search.js"]');
const base=script?script.src.replace(/assets\/search\.js$/, ''):location.href.replace(/[^/]*$/, '');
const overlay=document.getElementById('search-overlay');
const input=document.getElementById('search-input');
const results=document.getElementById('search-results');
let items=[];
fetch(base+'search.json').then(r=>r.json()).then(d=>items=d).catch(()=>{});
function openSearch(){overlay.hidden=false;input.focus();}
function closeSearch(){overlay.hidden=true;input.value='';results.innerHTML='';}
document.getElementById('search-button')?.addEventListener('click',openSearch);
document.getElementById('hero-search')?.addEventListener('click',openSearch);
document.getElementById('search-close')?.addEventListener('click',closeSearch);
overlay?.addEventListener('click',e=>{if(e.target===overlay)closeSearch();});
document.addEventListener('keydown',e=>{
  if(e.key==='/'&&!overlay.hidden===false){e.preventDefault();openSearch();}
  if(e.key==='Escape')closeSearch();
});
input?.addEventListener('input',()=>{
  const q=input.value.trim().toLowerCase();
  if(!q){results.innerHTML='<small style="display:block;padding:12px">টপিকের নাম বা বিভাগ লিখুন</small>';return;}
  const matches=items.filter(x=>(x.title+' '+x.category).toLowerCase().includes(q)).slice(0,12);
  results.innerHTML=matches.map(x=>`<a href="${base}${x.url}"><span>${x.title}</span><small>${x.category}</small></a>`).join('')||'<small style="display:block;padding:12px">কোনো ফলাফল পাওয়া যায়নি</small>';
});
document.getElementById('menu-button')?.addEventListener('click',()=>document.getElementById('sidebar').classList.toggle('open'));
"""
    (docs / "assets" / "search.js").write_text(js, encoding="utf-8")


def main() -> None:
    for category_slug, _, _ in CATEGORIES:
        for topic in TOPICS[category_slug]:
            write_topic(category_slug, topic)
    build_categories()
    build_readme()
    build_support_files()
    build_attack_surface_cheatsheet()
    build_cheatsheet_index()
    build_site()
    count = sum(len(topics) for topics in TOPICS.values())
    print(f"Generated {count} topic pages across {len(CATEGORIES)} categories.")


if __name__ == "__main__":
    main()
