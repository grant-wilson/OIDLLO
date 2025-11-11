# UPDATE

## Positioned Update Statement

```omnis
UPDATE table SET assignment_comma_list
WHERE CURRENT OF cursor
```

The positioned update statement updates the current row—the row to which the current cursor points. See the description of the `Declare cursor` command in the Omnis Reference. The `WHERE CURRENT OF cursor` clause works with the `SELECT ... FOR UPDATE` statement (see `select_statement` above) to update rows locked for update.

# DELETE

## Searched Delete Statement

```omnis
DELETE FROM table [ where_clause ]
```

The `DELETE` statement deletes rows from the Omnis data file based on the predicate in the `WHERE` clause. Omnis deletes all rows that satisfy the predicate.