# CREATE INDEX

## Syntax

```omnis
create_index_statement ::=

CREATE [CASE SENSITIVE] [UNIQUE] INDEX index
ON table ( index_column_comma_list )

index_column ::=

column_reference [ ASC ]
```

## Description

The `CREATE INDEX` statement lets you create an index on an Omnis data file column. You can make the index `UNIQUE`, asserting that no two rows of the data file have the same value for this combination of columns. You can also make the index `CASE SENSITIVE`, so that searches take case into account when searching rows using these columns.

The index column list contains columns from the table, and the table must already exist. You can also specify `ASC` on an individual column to sort it in ascending, as opposed to descending, order.

> **Note:** The `CREATE INDEX` statement does not exist in the 1989 ANSI standard.

---

# DROP INDEX

## Syntax

```omnis
drop_index_statement ::=

DROP INDEX index
```

## Description

The `DROP INDEX` statement removes the named index, which must already exist.

> **Note:** The `DROP INDEX` statement does not exist in the 1989 ANSI standard.