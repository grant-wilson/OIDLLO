# wherenames()

The `wherenames()` function is a shortcut for creating `SELECT`, `UPDATE`, or `DELETE` statements which include constraining `WHERE` clauses. The function builds a SQL expression in the `WHERE` clause using a one-to-one correspondence between a variable name and a SQL column name.

## Basic Usage

Omnis expands:

```omnis
Perform SQL {SELECT * FROM Agent WHERE wherenames('=', AGENTID) }
```

to:

```omnis
SELECT * FROM Table WHERE AGENTID = @[AGENTID]
```

## Using with Parameters

When you create procedures that you call with parameters such as the table name and unique key name, you can use square bracket notation to generalize the expression:

```omnis
Parameter KEY (Character)
Parameter TABLE (Character)

; Call me with the name of the table and the key
Perform SQL { SELECT * FROM [TABLE] WHERE wherenames('=',[KEY]) }
```

## Function Parameters

The `wherenames()` function takes three parameters:

1. A SQL comparison operator (`=`, `>=`, `<=`, `>`, `<`, `<>`, `LIKE`, `NOT LIKE`, `!=`) that defaults to `=` when you don't supply it
2. A logical operator (`AND`, `OR`) that defaults to `AND`
3. A list of field names

You separate the comparison and logical operator parameters with commas and enclose them in single quotes. The list of field names can be an Omnis list with the names of the fields to use in the `WHERE` clause in the first column of the list.

## Examples

### Single Field with Comparison Operator

```omnis
wherenames('>=', PCODE)
```

becomes:

```omnis
PCODE >= @[PCODE]
```

### Multiple Fields with Default Logical Operator

```omnis
wherenames('<=',PCODE,PTOWN)
```

becomes:

```omnis
PCODE <= @[PCODE] AND PTOWN <= @[PTOWN]
```

### Multiple Fields with OR Logical Operator

```omnis
wherenames('>','OR',PCODE,PTOWN)
```

becomes:

```omnis
PCODE > @[PCODE] OR PTOWN > @[PTOWN]
```

## Qualified Column Names

Putting `/Q` after a field or file causes the column names to be qualified by the table name.

```omnis
wherenames('>','OR',AGENTID/Q,PTOWN)
```

becomes:

```omnis
AGENT.AGENTID > @[AGENTID] OR PTOWN > @[PTOWN]
```

Qualified names are useful when you are referring to tables you don't own or to multiple tables in a single SQL statement.