# ☁️ Infrastructure Misconfiguration

CORS, DNS, সার্ভিস ইন্টারফেস এবং source/network কনফিগারেশন

## Topics

- [x] [CORS Misconfiguration](../topics/infrastructure-misconfiguration/cors-misconfiguration.md)
- [x] [DNS Rebinding](../topics/infrastructure-misconfiguration/dns-rebinding.md)
- [x] [Insecure Management Interface](../topics/infrastructure-misconfiguration/insecure-management-interface.md)
- [x] [Insecure Source Code Management](../topics/infrastructure-misconfiguration/insecure-source-code-management.md)
- [x] [Dependency Confusion](../topics/infrastructure-misconfiguration/dependency-confusion.md)
- [x] [Directory Traversal](../topics/infrastructure-misconfiguration/directory-traversal.md)
- [x] [File Inclusion (LFI/RFI)](../topics/infrastructure-misconfiguration/file-inclusion-lfi-rfi.md)

## সাধারণ যাচাই নিয়ম

1. Written authorization এবং scope নিশ্চিত করুন।
2. Baseline capture করে পরে একক পরিবর্তন করুন।
3. Inert marker ব্যবহার করুন; destructive exploit বাদ দিন।
4. Logs, response এবং side effect মিলিয়ে impact নিশ্চিত করুন।
5. Test data এবং session clean করে পুনরায় পরীক্ষা করুন।

[← README](../README.md)
