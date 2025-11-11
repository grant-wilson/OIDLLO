# INSERT Statement

The `INSERT` statement inserts rows into an Omnis table. The first list of columns names the columns you are creating; this exists to let you reorder the list to match your list of values or `SELECT` statement.

There are two alternative ways to supply values to the `INSERT` statement:

- You can supply actual values through a `VALUES` clause that contains a list of values
- You can give a `SELECT` statement that creates a table of data matching the insert list

See the SELECT statement section for details on `SELECT`.

## Syntax

```omnis
insert_value ::=
    literal | NULL
```

An insert value is a literal value or the `NULL` value specified by the string "NULL".

# UPDATE Statement

## Syntax

```omnis
update_statement_searched ::=
    UPDATE table SET assignment_comma_list [ where_clause ]

assignment ::=
    column_reference = { value_expression | NULL }
```

The searched update statement updates all rows that satisfy the predicate in the `WHERE` clause by assigning the indicated value or `NULL` to the column.

## Extended Syntax

Omnis SQL allows you to preface the column name in the assignment with the library and table names (a `column_reference`). This extends the ANSI standard. There is no reason to specify the additional names, but the statement will function identically whether you specify them or not. If you specify a table other than the table in the `UPDATE` table clause, you will get an error.