# 💉 Injection Attacks

ইনপুট, পার্সার এবং টেমপ্লেট লেয়ারে অননুমোদিত কমান্ড বা কোয়েরি চালনার ঝুঁকি

## Topics

- [x] [SQL Injection](../topics/injection-attacks/sql-injection.md)
- [x] [Command Injection](../topics/injection-attacks/command-injection.md)
- [x] [CRLF Injection](../topics/injection-attacks/crlf-injection.md)
- [x] [CSS Injection](../topics/injection-attacks/css-injection.md)
- [x] [CSV Injection](../topics/injection-attacks/csv-injection.md)
- [x] [LDAP Injection](../topics/injection-attacks/ldap-injection.md)
- [x] [LaTeX Injection](../topics/injection-attacks/latex-injection.md)
- [x] [GraphQL Injection](../topics/injection-attacks/graphql-injection.md)
- [x] [Server Side Include (SSI) Injection](../topics/injection-attacks/server-side-include-ssi-injection.md)
- [x] [Server Side Template Injection (SSTI)](../topics/injection-attacks/server-side-template-injection-ssti.md)
- [x] [XPATH Injection](../topics/injection-attacks/xpath-injection.md)
- [x] [XSLT Injection](../topics/injection-attacks/xslt-injection.md)
- [x] [XXE (XML External Entity) Injection](../topics/injection-attacks/xxe-xml-external-entity-injection.md)
- [x] [SAML Injection](../topics/injection-attacks/saml-injection.md)
- [x] [Prompt Injection (AI/LLM)](../topics/injection-attacks/prompt-injection-ai-llm.md)
- [x] [MySQL Injection](../topics/injection-attacks/mysql-injection.md)
- [x] [PostgreSQL Injection](../topics/injection-attacks/postgresql-injection.md)
- [x] [MSSQL Injection](../topics/injection-attacks/mssql-injection.md)
- [x] [OracleSQL Injection](../topics/injection-attacks/oraclesql-injection.md)
- [x] [SQLite Injection](../topics/injection-attacks/sqlite-injection.md)
- [x] [NoSQL Injection](../topics/injection-attacks/nosql-injection.md)
- [x] [Cassandra Injection](../topics/injection-attacks/cassandra-injection.md)
- [x] [DB2 Injection](../topics/injection-attacks/db2-injection.md)
- [x] [BigQuery Injection](../topics/injection-attacks/bigquery-injection.md)

## সাধারণ যাচাই নিয়ম

1. Written authorization এবং scope নিশ্চিত করুন।
2. Baseline capture করে পরে একক পরিবর্তন করুন।
3. Inert marker ব্যবহার করুন; destructive exploit বাদ দিন।
4. Logs, response এবং side effect মিলিয়ে impact নিশ্চিত করুন।
5. Test data এবং session clean করে পুনরায় পরীক্ষা করুন।

[← README](../README.md)
