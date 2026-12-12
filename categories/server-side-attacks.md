# 🌐 Server-Side Attacks

সার্ভার-সাইড রিকোয়েস্ট, প্রটোকল এবং application logic

## Topics

- [x] [SSRF](../topics/server-side-attacks/ssrf.md)
- [x] [Insecure Deserialization](../topics/server-side-attacks/insecure-deserialization.md)
- [x] [Request Smuggling](../topics/server-side-attacks/request-smuggling.md)
- [x] [Reverse Proxy Misconfiguration](../topics/server-side-attacks/reverse-proxy-misconfiguration.md)
- [x] [Type Juggling](../topics/server-side-attacks/type-juggling.md)
- [x] [Race Condition](../topics/server-side-attacks/race-condition.md)
- [x] [Business Logic Errors](../topics/server-side-attacks/business-logic-errors.md)
- [x] [Denial of Service (DoS)](../topics/server-side-attacks/denial-of-service-dos.md)
- [x] [Zip Slip](../topics/server-side-attacks/zip-slip.md)
- [x] [ORM Leak](../topics/server-side-attacks/orm-leak.md)
- [x] [Open Redirect](../topics/server-side-attacks/open-redirect.md)
- [x] [Virtual Hosts](../topics/server-side-attacks/virtual-hosts.md)
- [x] [Web Sockets](../topics/server-side-attacks/web-sockets.md)
- [x] [Java RMI](../topics/server-side-attacks/java-rmi.md)
- [x] [Google Web Toolkit (GWT)](../topics/server-side-attacks/google-web-toolkit-gwt.md)

## সাধারণ যাচাই নিয়ম

1. Written authorization এবং scope নিশ্চিত করুন।
2. Baseline capture করে পরে একক পরিবর্তন করুন।
3. Inert marker ব্যবহার করুন; destructive exploit বাদ দিন।
4. Logs, response এবং side effect মিলিয়ে impact নিশ্চিত করুন।
5. Test data এবং session clean করে পুনরায় পরীক্ষা করুন।

[← README](../README.md)
