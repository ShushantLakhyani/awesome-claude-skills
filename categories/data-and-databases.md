# Data and Databases

SQL, schemas, pipelines and analysis. [Back to the full list](../README.md) or [search everything](https://shushantlakhyani.github.io/awesome-claude-skills/).

## adding-dbt-unit-test

Writes dbt unit tests with small mock inputs and expected rows, so you can check your SQL logic before it reaches the warehouse.

Try saying: *Add unit tests for the discount logic in my order_totals model.*

```bash
npx skills add dbt-labs/dbt-agent-skills --skill adding-dbt-unit-test -a claude-code
```

[Source](https://github.com/dbt-labs/dbt-agent-skills/tree/HEAD/skills/dbt/skills/adding-dbt-unit-test) by dbt-labs/dbt-agent-skills. Apache-2.0. No code files. Checked at [b8facde](https://github.com/dbt-labs/dbt-agent-skills/tree/b8facde20b7a92c40ce3e6b86b71c4b92aa44040/skills/dbt/skills/adding-dbt-unit-test) on 2026-12-31.

## clickhouse-best-practices

ClickHouse's own rules for designing tables, writing queries and loading data, so Claude can check your setup and say which rule it broke.

Try saying: *Review this ClickHouse table definition before we create it.*

```bash
npx skills add ClickHouse/agent-skills --skill clickhouse-best-practices -a claude-code
```

[Source](https://github.com/ClickHouse/agent-skills/tree/HEAD/skills/clickhouse-best-practices) by ClickHouse/agent-skills. Apache-2.0. No code files. Checked at [2ffc335](https://github.com/ClickHouse/agent-skills/tree/2ffc33593fe04ea9325a8e537b3839f6ebb7ad11/skills/clickhouse-best-practices) on 2027-01-01. Mentions installing packages. Mentions network requests.

## prisma-client-api

Prisma's own reference for reading and writing data with Prisma Client, including filters, relations, transactions and safe raw SQL.

Try saying: *Write a Prisma query for all orders over 50 dollars with their customers.*

```bash
npx skills add prisma/skills --skill prisma-client-api -a claude-code
```

[Source](https://github.com/prisma/skills/tree/HEAD/prisma-client-api) by prisma/skills. MIT. No code files. Checked at [f55a9ed](https://github.com/prisma/skills/tree/f55a9ed43bdd62cb51b6037c61618c8885151404/prisma-client-api) on 2027-01-02.

## supabase-postgres-best-practices

Postgres know-how from the Supabase team covering slow queries, indexes, table design and access rules. Works with any Postgres.

Try saying: *Why is this query slow, and which index would fix it?*

```bash
npx skills add supabase/agent-skills --skill supabase-postgres-best-practices -a claude-code
```

[Source](https://github.com/supabase/agent-skills/tree/HEAD/skills/supabase-postgres-best-practices) by supabase/agent-skills. MIT. No code files. Checked at [c9be0e9](https://github.com/supabase/agent-skills/tree/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices) on 2026-12-29.
