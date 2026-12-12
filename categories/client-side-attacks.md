# 🖥️ Client-Side Attacks

ব্রাউজার, DOM, cache এবং ক্লায়েন্ট-কনটেক্সটের নিরাপত্তা

## Topics

- [x] [XSS](../topics/client-side-attacks/xss.md)
- [x] [DOM Clobbering](../topics/client-side-attacks/dom-clobbering.md)
- [x] [Clickjacking](../topics/client-side-attacks/clickjacking.md)
- [x] [Tabnabbing](../topics/client-side-attacks/tabnabbing.md)
- [x] [CSRF](../topics/client-side-attacks/csrf.md)
- [x] [Client Side Path Traversal](../topics/client-side-attacks/client-side-path-traversal.md)
- [x] [XS-Leak](../topics/client-side-attacks/xs-leak.md)
- [x] [Prototype Pollution](../topics/client-side-attacks/prototype-pollution.md)
- [x] [Web Cache Deception](../topics/client-side-attacks/web-cache-deception.md)
- [x] [Headless Browser Attacks](../topics/client-side-attacks/headless-browser-attacks.md)
- [x] [CSP Bypass](../topics/client-side-attacks/csp-bypass.md)

## সাধারণ যাচাই নিয়ম

1. Written authorization এবং scope নিশ্চিত করুন।
2. Baseline capture করে পরে একক পরিবর্তন করুন।
3. Inert marker ব্যবহার করুন; destructive exploit বাদ দিন।
4. Logs, response এবং side effect মিলিয়ে impact নিশ্চিত করুন।
5. Test data এবং session clean করে পুনরায় পরীক্ষা করুন।

[← README](../README.md)
