<div align="center">

# 🛡️ BanglaSecRef — বাংলা ভাষার সম্পূর্ণ Web Security Payload Reference

### 🇧🇩 বাংলা ভাষায় Web Application Security Cheatsheet

**এখানে payload নয়—এখানে নিরাপদ যাচাই, detection এবং mitigation-এর বাংলা roadmap।**

</div>

> ⚠️ এই repository-এর সব payload এবং পরীক্ষণ অবশ্যই নিজস্ব lab, staging বা লিখিত অনুমোদিত scope-এ ব্যবহার করুন।

## 📚 95টি Security Topic

### 💉 Injection Attacks
01. [x] [SQL Injection](topics/injection-attacks/sql-injection.md)
02. [x] [Command Injection](topics/injection-attacks/command-injection.md)
03. [x] [CRLF Injection](topics/injection-attacks/crlf-injection.md)
04. [x] [CSS Injection](topics/injection-attacks/css-injection.md)
05. [x] [CSV Injection](topics/injection-attacks/csv-injection.md)
06. [x] [LDAP Injection](topics/injection-attacks/ldap-injection.md)
07. [x] [LaTeX Injection](topics/injection-attacks/latex-injection.md)
08. [x] [GraphQL Injection](topics/injection-attacks/graphql-injection.md)
09. [x] [Server Side Include (SSI) Injection](topics/injection-attacks/server-side-include-ssi-injection.md)
10. [x] [Server Side Template Injection (SSTI)](topics/injection-attacks/server-side-template-injection-ssti.md)
11. [x] [XPATH Injection](topics/injection-attacks/xpath-injection.md)
12. [x] [XSLT Injection](topics/injection-attacks/xslt-injection.md)
13. [x] [XXE (XML External Entity) Injection](topics/injection-attacks/xxe-xml-external-entity-injection.md)
14. [x] [SAML Injection](topics/injection-attacks/saml-injection.md)
15. [x] [Prompt Injection (AI/LLM)](topics/injection-attacks/prompt-injection-ai-llm.md)
16. [x] [MySQL Injection](topics/injection-attacks/mysql-injection.md)
17. [x] [PostgreSQL Injection](topics/injection-attacks/postgresql-injection.md)
18. [x] [MSSQL Injection](topics/injection-attacks/mssql-injection.md)
19. [x] [OracleSQL Injection](topics/injection-attacks/oraclesql-injection.md)
20. [x] [SQLite Injection](topics/injection-attacks/sqlite-injection.md)
21. [x] [NoSQL Injection](topics/injection-attacks/nosql-injection.md)
22. [x] [Cassandra Injection](topics/injection-attacks/cassandra-injection.md)
23. [x] [DB2 Injection](topics/injection-attacks/db2-injection.md)
24. [x] [BigQuery Injection](topics/injection-attacks/bigquery-injection.md)
### 🔐 Authentication & Access Control
25. [x] [Account Takeover](topics/authentication-access/account-takeover.md)
26. [x] [MFA Bypass](topics/authentication-access/mfa-bypass.md)
27. [x] [Brute Force & Rate Limit Bypass](topics/authentication-access/brute-force-and-rate-limit-bypass.md)
28. [x] [IDOR](topics/authentication-access/idor.md)
29. [x] [JWT Attacks](topics/authentication-access/jwt-attacks.md)
30. [x] [OAuth Misconfiguration](topics/authentication-access/oauth-misconfiguration.md)
31. [x] [Mass Assignment](topics/authentication-access/mass-assignment.md)
32. [x] [Insecure Randomness](topics/authentication-access/insecure-randomness.md)
33. [x] [API Key & Token Leaks](topics/authentication-access/api-key-and-token-leaks.md)
### 🖥️ Client-Side Attacks
34. [x] [XSS](topics/client-side-attacks/xss.md)
35. [x] [DOM Clobbering](topics/client-side-attacks/dom-clobbering.md)
36. [x] [Clickjacking](topics/client-side-attacks/clickjacking.md)
37. [x] [Tabnabbing](topics/client-side-attacks/tabnabbing.md)
38. [x] [CSRF](topics/client-side-attacks/csrf.md)
39. [x] [Client Side Path Traversal](topics/client-side-attacks/client-side-path-traversal.md)
40. [x] [XS-Leak](topics/client-side-attacks/xs-leak.md)
41. [x] [Prototype Pollution](topics/client-side-attacks/prototype-pollution.md)
42. [x] [Web Cache Deception](topics/client-side-attacks/web-cache-deception.md)
43. [x] [Headless Browser Attacks](topics/client-side-attacks/headless-browser-attacks.md)
44. [x] [CSP Bypass](topics/client-side-attacks/csp-bypass.md)
### 🌐 Server-Side Attacks
45. [x] [SSRF](topics/server-side-attacks/ssrf.md)
46. [x] [Insecure Deserialization](topics/server-side-attacks/insecure-deserialization.md)
47. [x] [Request Smuggling](topics/server-side-attacks/request-smuggling.md)
48. [x] [Reverse Proxy Misconfiguration](topics/server-side-attacks/reverse-proxy-misconfiguration.md)
49. [x] [Type Juggling](topics/server-side-attacks/type-juggling.md)
50. [x] [Race Condition](topics/server-side-attacks/race-condition.md)
51. [x] [Business Logic Errors](topics/server-side-attacks/business-logic-errors.md)
52. [x] [Denial of Service (DoS)](topics/server-side-attacks/denial-of-service-dos.md)
53. [x] [Zip Slip](topics/server-side-attacks/zip-slip.md)
54. [x] [ORM Leak](topics/server-side-attacks/orm-leak.md)
55. [x] [Open Redirect](topics/server-side-attacks/open-redirect.md)
56. [x] [Virtual Hosts](topics/server-side-attacks/virtual-hosts.md)
57. [x] [Web Sockets](topics/server-side-attacks/web-sockets.md)
58. [x] [Java RMI](topics/server-side-attacks/java-rmi.md)
59. [x] [Google Web Toolkit (GWT)](topics/server-side-attacks/google-web-toolkit-gwt.md)
### 🔑 API & Data Exposure
60. [x] [Hidden Parameters](topics/api-data-exposure/hidden-parameters.md)
61. [x] [HTTP Parameter Pollution](topics/api-data-exposure/http-parameter-pollution.md)
62. [x] [External Variable Modification](topics/api-data-exposure/external-variable-modification.md)
63. [x] [Encoding & Transformations](topics/api-data-exposure/encoding-and-transformations.md)
64. [x] [ReDoS](topics/api-data-exposure/redos.md)
### ☁️ Infrastructure Misconfiguration
65. [x] [CORS Misconfiguration](topics/infrastructure-misconfiguration/cors-misconfiguration.md)
66. [x] [DNS Rebinding](topics/infrastructure-misconfiguration/dns-rebinding.md)
67. [x] [Insecure Management Interface](topics/infrastructure-misconfiguration/insecure-management-interface.md)
68. [x] [Insecure Source Code Management](topics/infrastructure-misconfiguration/insecure-source-code-management.md)
69. [x] [Dependency Confusion](topics/infrastructure-misconfiguration/dependency-confusion.md)
70. [x] [Directory Traversal](topics/infrastructure-misconfiguration/directory-traversal.md)
71. [x] [File Inclusion (LFI/RFI)](topics/infrastructure-misconfiguration/file-inclusion-lfi-rfi.md)
### 📁 File & Upload Attacks
72. [x] [Upload Insecure Files](topics/file-upload-attacks/upload-insecure-files.md)
73. [x] [Apache .htaccess Tricks](topics/file-upload-attacks/apache-htaccess-tricks.md)
### 🧭 Methodology & Resources
74. [x] [Active Directory Attacks](topics/methodology-resources/active-directory-attacks.md)
75. [x] [Bind & Reverse Shell Cheatsheet](topics/methodology-resources/bind-and-reverse-shell-cheatsheet.md)
76. [x] [Cloud Pentest (AWS, Azure)](topics/methodology-resources/cloud-pentest-aws-azure.md)
77. [x] [Container Pentest (Docker, Kubernetes)](topics/methodology-resources/container-pentest-docker-kubernetes.md)
78. [x] [Cobalt Strike Cheatsheet](topics/methodology-resources/cobalt-strike-cheatsheet.md)
79. [x] [Application Escape / Breakout](topics/methodology-resources/application-escape--breakout.md)
80. [x] [HTML Smuggling](topics/methodology-resources/html-smuggling.md)
81. [x] [Hash Cracking](topics/methodology-resources/hash-cracking.md)
82. [x] [Initial Access Techniques](topics/methodology-resources/initial-access-techniques.md)
83. [x] [Linux Evasion / Persistence / Privilege Escalation](topics/methodology-resources/linux-evasion--persistence--privilege-escalation.md)
84. [x] [Windows AMSI / DPAPI / Mimikatz / Persistence](topics/methodology-resources/windows-amsi--dpapi--mimikatz--persistence.md)
85. [x] [MSSQL Server Cheatsheet](topics/methodology-resources/mssql-server-cheatsheet.md)
86. [x] [Metasploit Cheatsheet](topics/methodology-resources/metasploit-cheatsheet.md)
87. [x] [Bug Hunting Methodology & Enumeration](topics/methodology-resources/bug-hunting-methodology-and-enumeration.md)
88. [x] [Network Discovery & Pivoting](topics/methodology-resources/network-discovery-and-pivoting.md)
89. [x] [Office Document Attacks](topics/methodology-resources/office-document-attacks.md)
90. [x] [PowerShell Cheatsheet](topics/methodology-resources/powershell-cheatsheet.md)
91. [x] [Subdomain Enumeration](topics/methodology-resources/subdomain-enumeration.md)
92. [x] [Vulnerability Report Writing](topics/methodology-resources/vulnerability-report-writing.md)
93. [x] [Bug Bounty Workflow](topics/methodology-resources/bug-bounty-workflow.md)
### 🧩 Misc / Advanced
94. [x] [CVE Exploits](topics/misc-advanced/cve-exploits.md)
95. [x] [Prompt Injection (LLM-specific)](topics/misc-advanced/prompt-injection-llm-specific.md)

## 🗺️ Cheat Sheets

- [x] [Attack Surface Analysis](attack-surface-analysis.md) — OWASP-style Bangla analysis guide

## 🗺️ Cheat Sheet Index

- [সব 95টি Cheat Sheet দেখুন](docs/cheatsheets/index.html)
- [Attack Surface Analysis](docs/cheatsheets/attack-surface-analysis.html)

## ✅ Progress

![Progress](https://img.shields.io/badge/Progress-95%2F95%20Topics-brightgreen?style=for-the-badge)

৯টি প্রান্তিক grouping বাদ দিয়ে সব 95টি topic সরাসরি সাজানো হয়েছে।

প্রতিটি topic-এ **Summary, Tools, Methodology, Payload Examples, Detection, Mitigation, Labs এবং References** রাখা হয়েছে।

প্রতিটি topic-এ আরও রয়েছে **৫০টি inert lab validation vector**—copy-paste করে শুধুমাত্র authorized fixture/lab-এ ব্যবহারযোগ্য।

## 🌐 Live Demo

**GitHub Pages:** https://guljar-e-mostafa.github.io/Banglai-cyber-security/

Pages enable করতে repository-এর **Settings → Pages → Source: GitHub Actions** নির্বাচন করুন।

## ⚙️ GitHub Setup

- GitHub Pages: Settings → Pages → GitHub Actions
- Project board: name `banglasecref`
- Repository topics: `bangla`, `cybersecurity`, `web-security`, `payloads`, `cheat-sheet`, `pentest`

## 🤝 Contribute

নিরাপদ, reproduce করা যায় এমন contribution পাঠাতে `CONTRIBUTING.md` দেখুন।

## ⚖️ License

এই project MIT License-এর অধীনে প্রকাশিত।
