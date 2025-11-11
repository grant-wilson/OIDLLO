# SQL DAM Features

## Return Values

```omnis
execute procedure jeff(id=34) into :LV_Integer;
```

where `LV_INTEGER` is an Omnis integer variable. The return variable can be any Omnis integer variable.

## INGRES

The DAM supports the INGRES `SET` statement but does not allow bind variables. For example:

```omnis
set lockmode session where readlock = nolock
```

This minimizes INGRES locks.

The DAM handles dates and times for all settings of `II_DATEFORMAT`. Bind variables are in local time.

## ORACLE

This section describes the way the ORACLE DAM lets you use PL/SQL and other ORACLE features.

### PL/SQL

The Omnis ORACLE DAM fully supports ORACLE PL/SQL, offering a tremendous increase in functionality for Omnis users. PL/SQL is a procedural language that the server executes. You create a PL/SQL script, send it to ORACLE in the same way as any SQL statement, and the server executes it.

The DAM improves PL/SQL performance by deferring binding for parsing SQL and PL/SQL statements. It also reduces numeric conversions between Omnis and ORACLE variables.

#### Updatable Bind Variables

With PL/SQL support, you can establish updatable bind variables. That is, you can include Omnis variables in a PL/SQL statement, and when the PL/SQL statement executes, it updates the Omnis variables with a new value. For example:

```omnis
BEGIN
  SELECT id INTO :XINT FROM Emp WHERE name = 'Jones';
END;
```

In this example, `:XINT` is a PL/SQL bind variable associated with the Omnis variable `XINT`. After the PL/SQL executes, the Omnis variable `XINT` has the value associated with the column `id` from the row with the name `'Jones'`.

#### Bind Variable Notation

The ORACLE DAM supports the standard Omnis bind variables that allow an Omnis user to send information to a server but that do not allow values to be set by the server. These bind variables have the following notation in Omnis:

```omnis
@[Omnis varname]
```

The DAM also makes available the updatable bind variable. These bind variables have the following notation in Omnis:

```omnis
:OmnisVarname
```

#### Variable Name Mapping

Since ORACLE PL/SQL variable names and Omnis variable names use a different set of characters, the DAM needs to remap some Omnis variables to be able to refer to them in PL/SQL. This is automatic, but there are some mappings that you should be aware of:

- The DAM translates all occurrences of `.` in Omnis variable names to `_`
- For hash variables, the DAM translates `#` to `z`

#### Buffer Allocation

When you create a PL/SQL program and pass Omnis variables to the ORACLE Server, the input and output sizes of the variables may be different for character, picture, and binary fields; the initial size may even be zero. Omnis must allocate a buffer for each updatable bind variable. The size of the buffer is set as the