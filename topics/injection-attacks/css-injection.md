# CSS Injection

> **Category:** 💉 Injection Attacks

## Summary

CSS Injection তখন গুরুত্বপূর্ণ হয় যখন untrusted data application-এর parsing, authorization বা execution boundary অতিক্রম করে। এখানে লক্ষ্য অপারেশনাল exploitation নয়—সুরক্ষিত lab/staging-এর মধ্যে reproducible behavior প্রমাণ, কারণ এবং remediation নির্দেশ করা।

**এই টopic-এ যাচাই করা হবে**

- Control plane / data flow কোথায় ভাঙছে
- একক baseline থেকে আলাদা পার্থক্য কী
- কী evidence impact প্রমাণ করবে
- কীভাবে server, browser এবং edge layer থেকে প্রতিরোধ করা যায়

## Tools

- Browser DevTools, Burp Suite, OWASP ZAP, Playwright/local HTTP collector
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
- `CSS Injection`-এর জন্য inert marker হিসাবে একাধিক 50-vector section ব্যবহার করুন।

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

01. `bsref-CSSINJECTION-01`
02. `'bsref-CSSINJECTION-02'`
03. `"bsref-CSSINJECTION-03"`
04. `<bsref-CSSINJECTION-04>`
05. `&lt;bsref-CSSINJECTION-05&gt;`
06. `%26lt%3Bbsref-CSSINJECTION-06%26gt%3B`
07. `bsref-CSSINJECTION-07%00`
08. `bsref+CSSINJECTION+08`
09. `bsref%20CSSINJECTION%2009`
10. `..%2Fbsref-CSSINJECTION-10`
11. `{{bsref-CSSINJECTION-11}}`
12. `{{bsref-CSSINJECTION-12}}`
13. `{{bsref-CSSINJECTION-13}}`
14. `{{bsref-CSSINJECTION-14}}`
15. `{{bsref-CSSINJECTION-15}}`
16. `{{bsref-CSSINJECTION-16}}`
17. `{{bsref-CSSINJECTION-17}}`
18. `{{bsref-CSSINJECTION-18}}`
19. `{{bsref-CSSINJECTION-19}}`
20. `{{bsref-CSSINJECTION-20}}`
21. `${bsref-CSSINJECTION-21}`
22. `${bsref-CSSINJECTION-22}`
23. `${bsref-CSSINJECTION-23}`
24. `${bsref-CSSINJECTION-24}`
25. `${bsref-CSSINJECTION-25}`
26. `${bsref-CSSINJECTION-26}`
27. `${bsref-CSSINJECTION-27}`
28. `${bsref-CSSINJECTION-28}`
29. `${bsref-CSSINJECTION-29}`
30. `${bsref-CSSINJECTION-30}`
31. `[CSSINJECTION-21]`
32. `{CSSINJECTION-22}`
33. `(bsref:CSSINJECTION:23)`
34. `{"marker":"CSSINJECTION-24"}`
35. `[CSSINJECTION-25]`
36. `{CSSINJECTION-26}`
37. `(bsref:CSSINJECTION:27)`
38. `{"marker":"CSSINJECTION-28"}`
39. `[CSSINJECTION-29]`
40. `{CSSINJECTION-30}`
41. `bsref://lab/CSSINJECTION/31`
42. `bsref://lab/CSSINJECTION/32`
43. `bsref://lab/CSSINJECTION/33`
44. `bsref://lab/CSSINJECTION/34`
45. `bsref://lab/CSSINJECTION/35`
46. `bsref://lab/CSSINJECTION/36`
47. `bsref://lab/CSSINJECTION/37`
48. `bsref://lab/CSSINJECTION/38`
49. `bsref://lab/CSSINJECTION/39`
50. `bsref://lab/CSSINJECTION/40`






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
