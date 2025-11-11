# Value Expressions

```
primary ::=
    literal
    | column_reference
    | function_reference
    | ( value_expression )
```

A value expression is a key element of SQL that lets you calculate a value using an arithmetic expression language. You build an expression out of literal numbers and strings, references to columns, or parenthesized, nested expressions. You can combine expressions with any of the four arithmetic operators.

The grammar above expresses the precedence relationships between the operators: unary `+` and `-` take precedence over `*` and `/`, all of which take precedence over binary `+` and `-`. All of this conforms to ANSI SQL.

## Column and Table References

### Column Reference

```
column_reference ::=
    [ table . ] column_name
    | [ alias . ] column_name
```

The column name corresponds to a field in a file format.

### Table Reference

```
table ::=
    [ library_name . ] table_name
```

The table name corresponds to a file format or to a table alias in the same `SELECT` statement, and the library name corresponds to a library. The table must belong to the library.