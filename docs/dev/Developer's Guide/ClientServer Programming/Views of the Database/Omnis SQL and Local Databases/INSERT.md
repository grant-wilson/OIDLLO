# GROUP BY and HAVING Clauses

The `group_by_clause` lets you group the input rows into groups according to a set of columns. The `HAVING` clause lets you select the groups (as opposed to the `WHERE` clause, which selects the rows going into the groups).

> **Note:** ANSI SQL has no ordering dependency between `GROUP BY` and `HAVING`, and you can have a `HAVING` clause without an accompanying `GROUP BY`. Omnis does not allow this.

## ORDER BY Clause

### Syntax

```omnis
order_by_clause ::=
ORDER BY order_column_comma_list

order_column ::=
column_reference [ ASC | DESC ]
```

### Description

The `order_by_clause` lets you sort the output rows of the SQL statement using columns from the input tables.

> **Note:** The ANSI standard lets you sort by value_expressions in the select list by specifying the number of the expression; Omnis does not.

## INSERT Statement

### Syntax

```omnis
insert_statement ::=
INSERT INTO table [ ( column_reference_comma_list ) ]
{ VALUES ( insert_value_comma_list ) | select_statement }
```