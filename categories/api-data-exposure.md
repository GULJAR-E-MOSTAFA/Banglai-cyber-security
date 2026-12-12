# 🔑 API & Data Exposure

API প্যারামিটার, encoding, regex এবং অপ্রত্যাশিত ডেটা এক্সপোজার

## Topics

- [x] [Hidden Parameters](../topics/api-data-exposure/hidden-parameters.md)
- [x] [HTTP Parameter Pollution](../topics/api-data-exposure/http-parameter-pollution.md)
- [x] [External Variable Modification](../topics/api-data-exposure/external-variable-modification.md)
- [x] [Encoding & Transformations](../topics/api-data-exposure/encoding-and-transformations.md)
- [x] [ReDoS](../topics/api-data-exposure/redos.md)

## সাধারণ যাচাই নিয়ম

1. Written authorization এবং scope নিশ্চিত করুন।
2. Baseline capture করে পরে একক পরিবর্তন করুন।
3. Inert marker ব্যবহার করুন; destructive exploit বাদ দিন।
4. Logs, response এবং side effect মিলিয়ে impact নিশ্চিত করুন।
5. Test data এবং session clean করে পুনরায় পরীক্ষা করুন।

[← README](../README.md)
