# OAuth Misconfiguration

> **Category:** 🔐 Authentication & Access Control

## Summary

OAuth Misconfiguration তখন গুরুত্বপূর্ণ হয় যখন untrusted data application-এর parsing, authorization বা execution boundary অতিক্রম করে। এখানে লক্ষ্য অপারেশনাল exploitation নয়—সুরক্ষিত lab/staging-এর মধ্যে reproducible behavior প্রমাণ, কারণ এবং remediation নির্দেশ করা।

**এই টopic-এ যাচাই করা হবে**

- Control plane / data flow কোথায় ভাঙছে
- একক baseline থেকে আলাদা পার্থক্য কী
- কী evidence impact প্রমাণ করবে
- কীভাবে server, browser এবং edge layer থেকে প্রতিরোধ করা যায়

## Tools

- Burp Suite, OWASP ZAP, jwt.io, Browser DevTools
- `curl` বা equivalent HTTP client
- Browser Developer Tools
- Local disposable lab/staging environment

## Tools কীভাবে ব্যবহার করবেন

### ১. Tool ও Lab প্রস্তুত

- Primary tool: **Burp Suite + Postman**
- **Disposable account ও local/auth lab চালু করুন**
- `lab.example` ও `127.0.0.1`—শুধু local/self-hosted lab অনুমোদিত।
- পরীক্ষার আগে scope, account, endpoint এবং cleanup location লিখে রাখুন।

### ২. Baseline সংগ্রহ

```bash
curl -i "http://lab.example/"
```

Baseline-এ status code, `Content-Type`, `Set-Cookie`, headers, response length এবং application log সংরক্ষণ করুন। কোনো একক request পরিবর্তন করার আগে এই ফলাফল রেখে দিন।

### ৩. Topic-নির্দিষ্ট কমান্ড

```bash
curl -i -H "Authorization: Bearer LAB_TOKEN" "http://lab.example/api/profile"
```

**পরের ধাপ:** Burp Repeater/Postman-এ একই request ও একটি benign second account ব্যবহার করুন।

### ৪. Proxy বা Browser দিয়ে Re-test

- Burp বা ZAP proxy browser-এর traffic-এর মাধ্যমে চালান।
- Request-এর একটিই field/parameter পরিবর্তন করুন।
- Response, redirect, timing ও side effect রেকর্ড করুন।
- `OAuth Misconfiguration`-এর জন্য inert marker হিসাবে একাধিক 50-vector section ব্যবহার করুন।

### ৫. Evidence ও Cleanup

```bash
401/403, role, expiry এবং object ownership compare করুন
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
Baseline marker: test-marker
Altered marker:  baseline-vs-altered-request
```

**ব্যাখ্যা:** inert marker, disposable account এবং টার্গেট-নির্দিষ্ট authorized scope ব্যবহার করুন।

**নির্দেশনা**

- payload একবারে পুরো URL বা source পরিবর্তন না করে একটি field-এ সীমিত রাখুন।
- secret, private file বা অন্য ব্যবহারকারীর data পড়ার চেষ্টা করবেন না।
- WAF, parser বা encoding behavior পরীক্ষা করতে HTTP response—not exploit chain—রেকর্ড করুন।

## ৫০টি Inert Lab Payload / Validation Vector

নিচের ভেক্টরগুলো মূলত benign marker এবং parser boundary পরীক্ষা জন্য। প্রতিটি payload আপনার নিজস্ব lab fixture-তে পাঠান এবং অন্য কোনো বাস্তব সিস্টেমে চালাবেন না।

01. `bsref-OAUTHMISCONFIGURATION-01`
02. `'bsref-OAUTHMISCONFIGURATION-02'`
03. `"bsref-OAUTHMISCONFIGURATION-03"`
04. `<bsref-OAUTHMISCONFIGURATION-04>`
05. `&lt;bsref-OAUTHMISCONFIGURATION-05&gt;`
06. `%26lt%3Bbsref-OAUTHMISCONFIGURATION-06%26gt%3B`
07. `bsref-OAUTHMISCONFIGURATION-07%00`
08. `bsref+OAUTHMISCONFIGURATION+08`
09. `bsref%20OAUTHMISCONFIGURATION%2009`
10. `..%2Fbsref-OAUTHMISCONFIGURATION-10`
11. `{{bsref-OAUTHMISCONFIGURATION-11}}`
12. `{{bsref-OAUTHMISCONFIGURATION-12}}`
13. `{{bsref-OAUTHMISCONFIGURATION-13}}`
14. `{{bsref-OAUTHMISCONFIGURATION-14}}`
15. `{{bsref-OAUTHMISCONFIGURATION-15}}`
16. `{{bsref-OAUTHMISCONFIGURATION-16}}`
17. `{{bsref-OAUTHMISCONFIGURATION-17}}`
18. `{{bsref-OAUTHMISCONFIGURATION-18}}`
19. `{{bsref-OAUTHMISCONFIGURATION-19}}`
20. `{{bsref-OAUTHMISCONFIGURATION-20}}`
21. `${bsref-OAUTHMISCONFIGURATION-21}`
22. `${bsref-OAUTHMISCONFIGURATION-22}`
23. `${bsref-OAUTHMISCONFIGURATION-23}`
24. `${bsref-OAUTHMISCONFIGURATION-24}`
25. `${bsref-OAUTHMISCONFIGURATION-25}`
26. `${bsref-OAUTHMISCONFIGURATION-26}`
27. `${bsref-OAUTHMISCONFIGURATION-27}`
28. `${bsref-OAUTHMISCONFIGURATION-28}`
29. `${bsref-OAUTHMISCONFIGURATION-29}`
30. `${bsref-OAUTHMISCONFIGURATION-30}`
31. `[OAUTHMISCONFIGURATION-21]`
32. `{OAUTHMISCONFIGURATION-22}`
33. `(bsref:OAUTHMISCONFIGURATION:23)`
34. `{"marker":"OAUTHMISCONFIGURATION-24"}`
35. `[OAUTHMISCONFIGURATION-25]`
36. `{OAUTHMISCONFIGURATION-26}`
37. `(bsref:OAUTHMISCONFIGURATION:27)`
38. `{"marker":"OAUTHMISCONFIGURATION-28"}`
39. `[OAUTHMISCONFIGURATION-29]`
40. `{OAUTHMISCONFIGURATION-30}`
41. `bsref://lab/OAUTHMISCONFIGURATION/31`
42. `bsref://lab/OAUTHMISCONFIGURATION/32`
43. `bsref://lab/OAUTHMISCONFIGURATION/33`
44. `bsref://lab/OAUTHMISCONFIGURATION/34`
45. `bsref://lab/OAUTHMISCONFIGURATION/35`
46. `bsref://lab/OAUTHMISCONFIGURATION/36`
47. `bsref://lab/OAUTHMISCONFIGURATION/37`
48. `bsref://lab/OAUTHMISCONFIGURATION/38`
49. `bsref://lab/OAUTHMISCONFIGURATION/39`
50. `bsref://lab/OAUTHMISCONFIGURATION/40`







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

- [PortSwigger Web Security Academy — topic guide and authorized labs](https://portswigger.net/web-security/oauth)
- [OWASP Cheat Sheet — topic-specific prevention guidance](https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html)
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [MDN Web Docs](https://developer.mozilla.org/)

## রিপোর্টে কী লিখবেন

- Endpoint, parameter ও component
- Exact baseline এবং minimal reproducer
- Request/response evidence
- Security impact and affected scope
- Root cause ও recommended remediation
- Re-test instructions এবং cleanup status

[← Category index](../../categories/authentication-access.md)
