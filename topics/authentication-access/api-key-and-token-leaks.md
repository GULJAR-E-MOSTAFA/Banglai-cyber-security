# API Key & Token Leaks

> **Category:** 🔐 Authentication & Access Control

## Summary

API Key & Token Leaks তখন গুরুত্বপূর্ণ হয় যখন untrusted data application-এর parsing, authorization বা execution boundary অতিক্রম করে। এখানে লক্ষ্য অপারেশনাল exploitation নয়—সুরক্ষিত lab/staging-এর মধ্যে reproducible behavior প্রমাণ, কারণ এবং remediation নির্দেশ করা।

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

01. `bsref-APIKEYANDTOKENLEAKS-01`
02. `'bsref-APIKEYANDTOKENLEAKS-02'`
03. `"bsref-APIKEYANDTOKENLEAKS-03"`
04. `<bsref-APIKEYANDTOKENLEAKS-04>`
05. `&lt;bsref-APIKEYANDTOKENLEAKS-05&gt;`
06. `%26lt%3Bbsref-APIKEYANDTOKENLEAKS-06%26gt%3B`
07. `bsref-APIKEYANDTOKENLEAKS-07%00`
08. `bsref+APIKEYANDTOKENLEAKS+08`
09. `bsref%20APIKEYANDTOKENLEAKS%2009`
10. `..%2Fbsref-APIKEYANDTOKENLEAKS-10`
11. `{{bsref-APIKEYANDTOKENLEAKS-11}}`
12. `{{bsref-APIKEYANDTOKENLEAKS-12}}`
13. `{{bsref-APIKEYANDTOKENLEAKS-13}}`
14. `{{bsref-APIKEYANDTOKENLEAKS-14}}`
15. `{{bsref-APIKEYANDTOKENLEAKS-15}}`
16. `{{bsref-APIKEYANDTOKENLEAKS-16}}`
17. `{{bsref-APIKEYANDTOKENLEAKS-17}}`
18. `{{bsref-APIKEYANDTOKENLEAKS-18}}`
19. `{{bsref-APIKEYANDTOKENLEAKS-19}}`
20. `{{bsref-APIKEYANDTOKENLEAKS-20}}`
21. `${bsref-APIKEYANDTOKENLEAKS-21}`
22. `${bsref-APIKEYANDTOKENLEAKS-22}`
23. `${bsref-APIKEYANDTOKENLEAKS-23}`
24. `${bsref-APIKEYANDTOKENLEAKS-24}`
25. `${bsref-APIKEYANDTOKENLEAKS-25}`
26. `${bsref-APIKEYANDTOKENLEAKS-26}`
27. `${bsref-APIKEYANDTOKENLEAKS-27}`
28. `${bsref-APIKEYANDTOKENLEAKS-28}`
29. `${bsref-APIKEYANDTOKENLEAKS-29}`
30. `${bsref-APIKEYANDTOKENLEAKS-30}`
31. `[APIKEYANDTOKENLEAKS-21]`
32. `{APIKEYANDTOKENLEAKS-22}`
33. `(bsref:APIKEYANDTOKENLEAKS:23)`
34. `{"marker":"APIKEYANDTOKENLEAKS-24"}`
35. `[APIKEYANDTOKENLEAKS-25]`
36. `{APIKEYANDTOKENLEAKS-26}`
37. `(bsref:APIKEYANDTOKENLEAKS:27)`
38. `{"marker":"APIKEYANDTOKENLEAKS-28"}`
39. `[APIKEYANDTOKENLEAKS-29]`
40. `{APIKEYANDTOKENLEAKS-30}`
41. `bsref://lab/APIKEYANDTOKENLEAKS/31`
42. `bsref://lab/APIKEYANDTOKENLEAKS/32`
43. `bsref://lab/APIKEYANDTOKENLEAKS/33`
44. `bsref://lab/APIKEYANDTOKENLEAKS/34`
45. `bsref://lab/APIKEYANDTOKENLEAKS/35`
46. `bsref://lab/APIKEYANDTOKENLEAKS/36`
47. `bsref://lab/APIKEYANDTOKENLEAKS/37`
48. `bsref://lab/APIKEYANDTOKENLEAKS/38`
49. `bsref://lab/APIKEYANDTOKENLEAKS/39`
50. `bsref://lab/APIKEYANDTOKENLEAKS/40`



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

[← Category index](../../categories/authentication-access.md)
