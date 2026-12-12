# Linux Evasion / Persistence / Privilege Escalation

> **Category:** 🧭 Methodology & Resources

## সংক্ষিপ্ত পরিচিতি

Linux Evasion / Persistence / Privilege Escalation তখন গুরুত্বপূর্ণ হয় যখন application-এর যাচাইকৃত আউটপুট, authorization, parsing বা execution boundary-এর বাইরে data চলে যায়। নিজের lab, staging বা লিখিত অনুমোদিত পরীক্ষায় এই বিষয়টি সীমাবদ্ধ রাখুন।

## কী পরীক্ষা করবেন

1. স্বাভাবিক বৈধ request baseline সংরক্ষণ করুন।
2. একবারে একটি মাত্র inert marker পরিবর্তন করুন।
3. response, status, timing, logs এবং side effect তুলনা করুন।
4. impact ঠিকভাবে প্রমাণ করুন, অতিরিক্ত data read বা destructive action করবেন না।

## ন্যূনতম যাচাই উদাহরণ

```text
Baseline marker: test-marker
Altered marker:  baseline-vs-altered-request
```

**নোট:** inert marker, disposable account এবং টার্গেট-নির্দিষ্ট authorized scope ব্যবহার করুন।

## Detection / Review

- Application এবং edge-log থেকে অনিয়মিত input encoding, repeated requests বা unexpected sink কল correlate করুন।
- প্রাসঙ্গিক parameter, header, session, object ID এবং server-side trace capture করুন।
- Production-impactful action-এর আগে replay বা confirmation দ্বারাই তা যাচাই করুন।

## Mitigation

- Server-side allowlist এবং context-aware encoding ব্যবহার করুন।
- Least privilege; parameterized API, query এবং parser configuration প্রয়োগ করুন।
- Sensitive action-এ authorization, CSRF, audit log এবং monitoring বাধ্যতামূলক করুন।
- নিরাপদ default-এ exceptions fail করুন এবং untrusted data সীমায় validation করুন।

## রিপোর্টে কী লিখবেন

- সঠিক endpoint বা component
- reproducible request sequence
- baseline এবং একক perubahan
- evidence ও impact
- remediation এবং re-test result
- scope/authorization context

## নিরাপদ পুনরায় পরীক্ষা

পরীক্ষণ শেষে test data সরান, session revoke করুন এবং মূল configuration/feature flag ফিরে আনুন। শুধুমাত্র reproducer বা marker ব্যবহার করুন; production data বা user account দিয়ে পরীক্ষার চেষ্টা করবেন না।

[← Category index](../../categories/methodology-resources.md)
