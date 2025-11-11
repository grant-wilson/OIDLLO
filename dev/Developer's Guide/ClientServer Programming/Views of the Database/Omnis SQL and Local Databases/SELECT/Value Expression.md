# Row Locking and SQL Query Syntax

## Row Locking Behavior

In summary, Omnis keeps the current row locked as long as necessary to ensure you can update it with the assurance that your update will update the row you selected and that no other transaction has changed it in the interim.

## Order By Clause

**Note:** The `order_by` clause is separated out in ANSI SQL so that there is only one ordering for a query. Since Omnis SQL does not have any set operators (such as `UNION`), there is no need to separate out the ordering clause.

## For Update Clause

The ANSI 1989 standard has no `for_update` clause. This comes from embedded SQL, a different part of SQL. The syntax there is `FOR UPDATE OF column_name_list`.

## Value Expression

```omnis
value_expression ::=
    term
    | value_expression { + | - } term

term ::=
    factor
    | term { * | / } factor

factor ::=
    [ { + | - } ] primary
```