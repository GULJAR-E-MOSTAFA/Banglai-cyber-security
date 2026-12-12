# Open Redirect

> **Category:** 🌐 Server-Side Attacks

## Summary

Open Redirect তখন গুরুত্বপূর্ণ হয় যখন untrusted data application-এর parsing, authorization বা execution boundary অতিক্রম করে। এখানে লক্ষ্য অপারেশনাল exploitation নয়—সুরক্ষিত lab/staging-এর মধ্যে reproducible behavior প্রমাণ, কারণ এবং remediation নির্দেশ করা।

**এই টopic-এ যাচাই করা হবে**

- Control plane / data flow কোথায় ভাঙছে
- একক baseline থেকে আলাদা পার্থক্য কী
- কী evidence impact প্রমাণ করবে
- কীভাবে server, browser এবং edge layer থেকে প্রতিরোধ করা যায়

## Tools

- Burp Suite, OWASP ZAP, curl, tcpdump/Wireshark
- `curl` বা equivalent HTTP client
- Browser Developer Tools
- Local disposable lab/staging environment

## Tools কীভাবে ব্যবহার করবেন

### ১. Tool ও Lab প্রস্তুত

- Primary tool: **Burp Suite + curl**
- **Local vulnerable service বা reverse-proxy lab চালু করুন**
- `lab.example` ও `127.0.0.1`—শুধু local/self-hosted lab অনুমোদিত।
- পরীক্ষার আগে scope, account, endpoint এবং cleanup location লিখে রাখুন।

### ২. Baseline সংগ্রহ

```bash
curl -i "http://lab.example/"
```

Baseline-এ status code, `Content-Type`, `Set-Cookie`, headers, response length এবং application log সংরক্ষণ করুন। কোনো একক request পরিবর্তন করার আগে এই ফলাফল রেখে দিন।

### ৩. Topic-নির্দিষ্ট কমান্ড

```bash
curl -i --get --data-urlencode "target=http://127.0.0.1:8080/marker" "http://lab.example/forward"
```

**পরের ধাপ:** Burp Repeater-এ request, body এবং timing পৃথক করে পাঠান।

### ৪. Proxy বা Browser দিয়ে Re-test

- Burp বা ZAP proxy browser-এর traffic-এর মাধ্যমে চালান।
- Request-এর একটিই field/parameter পরিবর্তন করুন।
- Response, redirect, timing ও side effect রেকর্ড করুন।
- `Open Redirect`-এর জন্য inert marker হিসাবে একাধিক 50-vector section ব্যবহার করুন।

### ৫. Evidence ও Cleanup

```bash
Application, proxy এবং loopback log correlate করুন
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
Baseline marker: https://evil.example/
Altered marker:  //evil.example/
```

**ব্যাখ্যা:** redirect allowlist এবং protocol/host validation যাচাই করুন।

**নির্দেশনা**

- payload একবারে পুরো URL বা source পরিবর্তন না করে একটি field-এ সীমিত রাখুন।
- secret, private file বা অন্য ব্যবহারকারীর data পড়ার চেষ্টা করবেন না।
- WAF, parser বা encoding behavior পরীক্ষা করতে HTTP response—not exploit chain—রেকর্ড করুন।

## ৫০টি Inert Lab Payload / Validation Vector

নিচের ভেক্টরগুলো মূলত benign marker এবং parser boundary পরীক্ষা জন্য। প্রতিটি payload আপনার নিজস্ব lab fixture-তে পাঠান এবং অন্য কোনো বাস্তব সিস্টেমে চালাবেন না।

01. `bsref-OPENREDIRECT-01`
02. `'bsref-OPENREDIRECT-02'`
03. `"bsref-OPENREDIRECT-03"`
04. `<bsref-OPENREDIRECT-04>`
05. `&lt;bsref-OPENREDIRECT-05&gt;`
06. `%26lt%3Bbsref-OPENREDIRECT-06%26gt%3B`
07. `bsref-OPENREDIRECT-07%00`
08. `bsref+OPENREDIRECT+08`
09. `bsref%20OPENREDIRECT%2009`
10. `..%2Fbsref-OPENREDIRECT-10`
11. `{{bsref-OPENREDIRECT-11}}`
12. `{{bsref-OPENREDIRECT-12}}`
13. `{{bsref-OPENREDIRECT-13}}`
14. `{{bsref-OPENREDIRECT-14}}`
15. `{{bsref-OPENREDIRECT-15}}`
16. `{{bsref-OPENREDIRECT-16}}`
17. `{{bsref-OPENREDIRECT-17}}`
18. `{{bsref-OPENREDIRECT-18}}`
19. `{{bsref-OPENREDIRECT-19}}`
20. `{{bsref-OPENREDIRECT-20}}`
21. `${bsref-OPENREDIRECT-21}`
22. `${bsref-OPENREDIRECT-22}`
23. `${bsref-OPENREDIRECT-23}`
24. `${bsref-OPENREDIRECT-24}`
25. `${bsref-OPENREDIRECT-25}`
26. `${bsref-OPENREDIRECT-26}`
27. `${bsref-OPENREDIRECT-27}`
28. `${bsref-OPENREDIRECT-28}`
29. `${bsref-OPENREDIRECT-29}`
30. `${bsref-OPENREDIRECT-30}`
31. `[OPENREDIRECT-21]`
32. `{OPENREDIRECT-22}`
33. `(bsref:OPENREDIRECT:23)`
34. `{"marker":"OPENREDIRECT-24"}`
35. `[OPENREDIRECT-25]`
36. `{OPENREDIRECT-26}`
37. `(bsref:OPENREDIRECT:27)`
38. `{"marker":"OPENREDIRECT-28"}`
39. `[OPENREDIRECT-29]`
40. `{OPENREDIRECT-30}`
41. `bsref://lab/OPENREDIRECT/31`
42. `bsref://lab/OPENREDIRECT/32`
43. `bsref://lab/OPENREDIRECT/33`
44. `bsref://lab/OPENREDIRECT/34`
45. `bsref://lab/OPENREDIRECT/35`
46. `bsref://lab/OPENREDIRECT/36`
47. `bsref://lab/OPENREDIRECT/37`
48. `bsref://lab/OPENREDIRECT/38`
49. `bsref://lab/OPENREDIRECT/39`
50. `bsref://lab/OPENREDIRECT/40`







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

- [PortSwigger Web Security Academy — topic guide and authorized labs](https://portswigger.net/web-security/redirects)
- [OWASP Cheat Sheet — topic-specific prevention guidance](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html)
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [MDN Web Docs](https://developer.mozilla.org/)

## রিপোর্টে কী লিখবেন

- Endpoint, parameter ও component
- Exact baseline এবং minimal reproducer
- Request/response evidence
- Security impact and affected scope
- Root cause ও recommended remediation
- Re-test instructions এবং cleanup status

[← Category index](../../categories/server-side-attacks.md)
