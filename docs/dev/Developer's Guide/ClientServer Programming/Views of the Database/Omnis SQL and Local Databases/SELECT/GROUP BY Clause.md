# IN Predicate

```omnis
in_predicate ::=
value_expression [ NOT ] IN ( literal_comma_list )
```

**Note:** The ANSI standard allows you to use a subquery (a nested select) as well as a literal list; Omnis does not support this.

# LIKE Predicate

```omnis
like_predicate ::=
column_reference [ NOT ] LIKE literal
```

**Note:** The ANSI standard adds an `ESCAPE` clause to the `like_predicate` to let you specify an escape character so you can match a `%` or `_`; Omnis does not implement this.

# NULL Predicate

```omnis
null_predicate ::=
column_reference IS [ NOT ] NULL
```

# Relation Predicate

```omnis
relation_predicate ::=
{ CHILD | PARENT } OF table
```

The `relation_predicate` lets you test the current row as being either a child or a parent of rows in the specified table. See the appendix on Omnis Data Files for more information on parent-child connection relationships.

# GROUP BY Clause

```omnis
group_by_clause ::=
GROUP BY column_reference_comma_list [ HAVING search_condition ]
```