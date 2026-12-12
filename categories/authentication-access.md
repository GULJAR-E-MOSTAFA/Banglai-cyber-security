# 🔐 Authentication & Access Control

পরিচয়, সেশন, অধিকার, API টোকেন এবং অ্যাক্সেস নিয়ন্ত্রণ

## Topics

- [x] [Account Takeover](../topics/authentication-access/account-takeover.md)
- [x] [MFA Bypass](../topics/authentication-access/mfa-bypass.md)
- [x] [Brute Force & Rate Limit Bypass](../topics/authentication-access/brute-force-and-rate-limit-bypass.md)
- [x] [IDOR](../topics/authentication-access/idor.md)
- [x] [JWT Attacks](../topics/authentication-access/jwt-attacks.md)
- [x] [OAuth Misconfiguration](../topics/authentication-access/oauth-misconfiguration.md)
- [x] [Mass Assignment](../topics/authentication-access/mass-assignment.md)
- [x] [Insecure Randomness](../topics/authentication-access/insecure-randomness.md)
- [x] [API Key & Token Leaks](../topics/authentication-access/api-key-and-token-leaks.md)

## সাধারণ যাচাই নিয়ম

1. Written authorization এবং scope নিশ্চিত করুন।
2. Baseline capture করে পরে একক পরিবর্তন করুন।
3. Inert marker ব্যবহার করুন; destructive exploit বাদ দিন।
4. Logs, response এবং side effect মিলিয়ে impact নিশ্চিত করুন।
5. Test data এবং session clean করে পুনরায় পরীক্ষা করুন।

[← README](../README.md)
