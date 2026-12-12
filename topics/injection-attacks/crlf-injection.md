# CRLF Injection

> **Category:** 💉 Injection Attacks

## Summary

CRLF Injection তখন গুরুত্বপূর্ণ হয় যখন untrusted data application-এর parsing, authorization বা execution boundary অতিক্রম করে। এখানে লক্ষ্য অপারেশনাল exploitation নয়—সুরক্ষিত lab/staging-এর মধ্যে reproducible behavior প্রমাণ, কারণ এবং remediation নির্দেশ করা।

**এই টopic-এ যাচাই করা হবে**

- Control plane / data flow কোথায় ভাঙছে
- একক baseline থেকে আলাদা পার্থক্য কী
- কী evidence impact প্রমাণ করবে
- কীভাবে server, browser এবং edge layer থেকে প্রতিরোধ করা যায়

## Tools

- Burp Suite, OWASP ZAP, sqlmap (শুধু lab), browser DevTools
- `curl` বা equivalent HTTP client
- Browser Developer Tools
- Local disposable lab/staging environment

## Tools কীভাবে ব্যবহার করবেন

### ১. Tool ও Lab প্রস্তুত

- Primary tool: **Burp Suite + OWASP ZAP**
- **OWASP ZAP/Burp proxy চালু করুন**
- `lab.example` ও `127.0.0.1`—শুধু local/self-hosted lab অনুমোদিত।
- পরীক্ষার আগে scope, account, endpoint এবং cleanup location লিখে রাখুন।

### ২. Baseline সংগ্রহ

```bash
curl -i "http://lab.example/"
```

Baseline-এ status code, `Content-Type`, `Set-Cookie`, headers, response length এবং application log সংরক্ষণ করুন। কোনো একক request পরিবর্তন করার আগে এই ফলাফল রেখে দিন।

### ৩. Topic-নির্দিষ্ট কমান্ড

```bash
curl -i --get --data-urlencode "q=bsref-inert-marker" "http://lab.example/search"
```

**পরের ধাপ:** Proxy থেকে শুধু `/search?q=...` request-টি Repeater-এ পাঠান।

### ৪. Proxy বা Browser দিয়ে Re-test

- Burp বা ZAP proxy browser-এর traffic-এর মাধ্যমে চালান।
- Request-এর একটিই field/parameter পরিবর্তন করুন।
- Response, redirect, timing ও side effect রেকর্ড করুন।
- `CRLF Injection`-এর জন্য inert marker হিসাবে একাধিক 50-vector section ব্যবহার করুন।

### ৫. Evidence ও Cleanup

```bash
একটি marker পাঠানোর পরে response/status/log compare করুন
rm -rf /tmp/banglasecref-lab
```

- অন্য কোনো target, user বা data স্পর্শ না করে ফলাফল সংরক্ষণ করুন।
- Temporary proxy history, test account, lab files এবং session token সরান।
- `curl`, `nmap`, `ffuf` বা অন্য scanner চালানো আগেও target-টির written authorization নিশ্চিত করুন।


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
Baseline marker: ${{7*7}}
Altered marker:  {{7*7}}
```

**ব্যাখ্যা:** template context অনুযায়ী inert arithmetic marker দিয়ে parser execution অনুমান যাচাই করুন।

**নির্দেশনা**

- payload একবারে পুরো URL বা source পরিবর্তন না করে একটি field-এ সীমিত রাখুন।
- secret, private file বা অন্য ব্যবহারকারীর data পড়ার চেষ্টা করবেন না।
- WAF, parser বা encoding behavior পরীক্ষা করতে HTTP response—not exploit chain—রেকর্ড করুন।

## ৫০টি Inert Lab Payload / Validation Vector

নিচের ভেক্টরগুলো মূলত benign marker এবং parser boundary পরীক্ষা জন্য। প্রতিটি payload আপনার নিজস্ব lab fixture-তে পাঠান এবং অন্য কোনো বাস্তব সিস্টেমে চালাবেন না।

01. `bsref-CRLFINJECTION-01`
02. `'bsref-CRLFINJECTION-02'`
03. `"bsref-CRLFINJECTION-03"`
04. `<bsref-CRLFINJECTION-04>`
05. `&lt;bsref-CRLFINJECTION-05&gt;`
06. `%26lt%3Bbsref-CRLFINJECTION-06%26gt%3B`
07. `bsref-CRLFINJECTION-07%00`
08. `bsref+CRLFINJECTION+08`
09. `bsref%20CRLFINJECTION%2009`
10. `..%2Fbsref-CRLFINJECTION-10`
11. `{{bsref-CRLFINJECTION-11}}`
12. `{{bsref-CRLFINJECTION-12}}`
13. `{{bsref-CRLFINJECTION-13}}`
14. `{{bsref-CRLFINJECTION-14}}`
15. `{{bsref-CRLFINJECTION-15}}`
16. `{{bsref-CRLFINJECTION-16}}`
17. `{{bsref-CRLFINJECTION-17}}`
18. `{{bsref-CRLFINJECTION-18}}`
19. `{{bsref-CRLFINJECTION-19}}`
20. `{{bsref-CRLFINJECTION-20}}`
21. `${bsref-CRLFINJECTION-21}`
22. `${bsref-CRLFINJECTION-22}`
23. `${bsref-CRLFINJECTION-23}`
24. `${bsref-CRLFINJECTION-24}`
25. `${bsref-CRLFINJECTION-25}`
26. `${bsref-CRLFINJECTION-26}`
27. `${bsref-CRLFINJECTION-27}`
28. `${bsref-CRLFINJECTION-28}`
29. `${bsref-CRLFINJECTION-29}`
30. `${bsref-CRLFINJECTION-30}`
31. `[CRLFINJECTION-21]`
32. `{CRLFINJECTION-22}`
33. `(bsref:CRLFINJECTION:23)`
34. `{"marker":"CRLFINJECTION-24"}`
35. `[CRLFINJECTION-25]`
36. `{CRLFINJECTION-26}`
37. `(bsref:CRLFINJECTION:27)`
38. `{"marker":"CRLFINJECTION-28"}`
39. `[CRLFINJECTION-29]`
40. `{CRLFINJECTION-30}`
41. `bsref://lab/CRLFINJECTION/31`
42. `bsref://lab/CRLFINJECTION/32`
43. `bsref://lab/CRLFINJECTION/33`
44. `bsref://lab/CRLFINJECTION/34`
45. `bsref://lab/CRLFINJECTION/35`
46. `bsref://lab/CRLFINJECTION/36`
47. `bsref://lab/CRLFINJECTION/37`
48. `bsref://lab/CRLFINJECTION/38`
49. `bsref://lab/CRLFINJECTION/39`
50. `bsref://lab/CRLFINJECTION/40`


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

- [PortSwigger Web Security Academy — topic index and authorized labs](https://portswigger.net/web-security)
- [OWASP Cheat Sheet Series — defensive guidance](https://cheatsheetseries.owasp.org/)
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [MDN Web Docs](https://developer.mozilla.org/)

## রিপোর্টে কী লিখবেন

- Endpoint, parameter ও component
- Exact baseline এবং minimal reproducer
- Request/response evidence
- Security impact and affected scope
- Root cause ও recommended remediation
- Re-test instructions এবং cleanup status

[← Category index](../../categories/injection-attacks.md)
