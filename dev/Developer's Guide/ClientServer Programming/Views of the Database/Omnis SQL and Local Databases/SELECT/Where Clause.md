# WHERE Clause

## Syntax

```omnis
where_clause ::=
    WHERE search_condition

search_condition ::=
    boolean_term | search_condition OR boolean_term

boolean_term ::=
    boolean_factor | boolean_term AND boolean_factor

boolean_factor ::=
    [ NOT ] boolean_primary

boolean_primary ::=
    predicate | ( search_condition )
```

## Overview

The `WHERE` clause lets you select a subset of the input rows using a logical predicate. The above grammar defines the precedence of the logical operators `AND`, `OR`, and `NOT`.

## Predicate Types

```omnis
predicate ::=
    comparison_predicate
    | between_predicate
    | in_predicate
    | like_predicate
    | relation_predicate
    | null_predicate
```

> **Note:** The ANSI standard has, in addition to the above predicates, the quantified and exists predicates (nested selects), which Omnis does not support. The `relation_predicate` is an Omnis extension to the standard that lets you use Omnis connections; see below.

## Comparison Predicate

### Syntax

```omnis
comparison_predicate ::=
    value_expression comparison_operator value_expression

comparison_operator ::=
    < | > | = | <> | != | >= | <= | *= | =*
```

### Description

The standard comparison predicate involves one of the relational operators (greater than, less than, and so on).

> **Note:** ANSI SQL also allows you to use a nested select statement in place of the right-hand `value_expression`; Omnis does not support that. Omnis adds the `!=`, `*=`, and `=*` operators (not equal, left outer join, and right outer join, respectively) to the ANSI standard operators.

### Outer Joins

An outer join is a join that includes all the rows in the tables regardless of the matching of the rows.

- The `*=` operator includes all rows from the table on the left that satisfy the rest of the `WHERE` clause.
- The `=*` operator includes all rows from the table on the right that satisfy the `WHERE` clause.

Rows from the other table (right and left, respectively) contribute values if there is a match and NULLs if not. This syntax is similar to the SYBASE outer join syntax.

## BETWEEN Predicate

### Syntax

```omnis
between_predicate ::=
    value_expression [ NOT ] BETWEEN value_expression AND value_expression
```