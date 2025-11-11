# Aggregate Functions

The aggregate functions correspond to the functions in the ANSI standard.

> **Note:** There are some departures from the ANSI standard for `DISTINCT` aggregates: you can use only one such function in a given SQL statement, and you cannot use aggregate functions in expressions in a `GROUP BY` clause or `WHERE` clause. These are limitations of the Omnis data manager.

## From Clause

### Syntax

```omnis
from_clause ::=
    FROM table_reference_comma_list

table_reference ::=
    table_name [ AS ] [ alias ]
```

### Description

The `FROM` clause lets you specify the table to input into the SQL statement. Multiple tables in the list indicate a join, and the `WHERE` clause specifies the join condition. 

Each table reference can have an optional alias that lets you refer to the table in other parts of the SQL statement by the alias. You can use this to abbreviate references to the table in the other clauses.

> **Note:** The ANSI standard does not have the optional `AS` keyword.