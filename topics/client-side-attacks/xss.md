# XSS

> **Category:** 🖥️ Client-Side Attacks

## Summary

XSS তখন গুরুত্বপূর্ণ হয় যখন untrusted data application-এর parsing, authorization বা execution boundary অতিক্রম করে। এখানে লক্ষ্য অপারেশনাল exploitation নয়—সুরক্ষিত lab/staging-এর মধ্যে reproducible behavior প্রমাণ, কারণ এবং remediation নির্দেশ করা।

**এই টopic-এ যাচাই করা হবে**

- Control plane / data flow কোথায় ভাঙছে
- একক baseline থেকে আলাদা পার্থক্য কী
- কী evidence impact প্রমাণ করবে
- কীভাবে server, browser এবং edge layer থেকে প্রতিরোধ করা যায়

## Tools

- Browser DevTools, Burp Suite, Playwright, OWASP ZAP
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
Baseline marker: <script>document.title='xss-test'</script>
Altered marker:  <img src=x onerror="document.title='xss-test'">
```

**ব্যাখ্যা:** DOM sink এবং reflected input; একচেটিয়া body, attribute বা JavaScript context আলাদাভাবে যাচাই করুন।

**নির্দেশনা**

- payload একবারে পুরো URL বা source পরিবর্তন না করে একটি field-এ সীমিত রাখুন।
- secret, private file বা অন্য ব্যবহারকারীর data পড়ার চেষ্টা করবেন না।
- WAF, parser বা encoding behavior পরীক্ষা করতে HTTP response—not exploit chain—রেকর্ড করুন।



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

- [PortSwigger Web Security Academy — topic guide and authorized labs](https://portswigger.net/web-security/cross-site-scripting)
- [OWASP Cheat Sheet — topic-specific prevention guidance](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [MDN Web Docs](https://developer.mozilla.org/)

## রিপোর্টে কী লিখবেন

- Endpoint, parameter ও component
- Exact baseline এবং minimal reproducer
- Request/response evidence
- Security impact and affected scope
- Root cause ও recommended remediation
- Re-test instructions এবং cleanup status

[← Category index](../../categories/client-side-attacks.md)
