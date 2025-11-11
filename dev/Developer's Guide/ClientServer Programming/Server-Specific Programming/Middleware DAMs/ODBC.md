# ODBC

## Transaction Control

The ODBC DAM turns the server autocommit off when you logon to let Omnis directly control transaction behavior. Consequently, you may need to modify `ODBC.INI` for some ODBC data sources for various data isolation levels.

### DDL Operations

When Omnis autocommit is off, any DDL operation (`CREATE`, `ALTER`, `DROP`) or `GRANT` and `REVOKE` causes the current transaction to commit immediately.

A DDL operation in a multiple-statement block causes an error.

### Result Sets and Transactions

A result set from a select operation is not valid across transaction boundaries. If you commit or roll back a transaction, you should execute the select again.

### Autocommit Behavior

When autocommit is on, Omnis commits only groups of statements containing `UPDATE`, `INSERT`, or `DELETE` statements, and then only if there is no pending result set.

Within a group of statements beginning with `Begin SQL script` and ending with `End SQL script`, Omnis immediately executes each statement as soon as it parses the statement rather than at the subsequent `Execute SQL script` command.

Generally, turning autocommit off results in much increased performance because the DAM does not force a commit after each statement.

## Data Types and SQL Compatibility

For best results, the ODBC driver should conform to the core SQL language. However, many drivers support core SQL with only minimal data types. You should use the `createnames()` function to create a suitable SQL column specification rather than relying on a fixed data type syntax in an explicit SQL statement. If a back-end database cannot map a data type, `createnames()` returns the string `"(#####)"`. This function does not set the flag.

### The /N Modifier

If you use the `/N` modifier in the `createnames()` function with Omnis 7 version 2.0, your library may not be portable, as `/N` causes `createnames()` to insert the column modifier `NULL`. The ODBC DAM ignores the `/N` modifier, as `NULL` is the default in ISO and X/OPEN SQL. For SQL Server bit columns, the DAM automatically appends `NOT NULL` to the column.

### Driver-Specific Variations

It is possible to get different results using `createnames()` while connected to the same database, depending on the particular ODBC driver used for the Data Source. For example, when performing a `createnames()` for a Number 2 dp type, the resulting type is `NUMERIC` with the dBase ODBC driver but `FLOAT(15,2)` with the Q+E dBASE driver.

### Omnis Data Type Mappings

**Binary and Picture Types**

Omnis Binary and Picture data types will map to `VARBINARY(32000)` with `createnames()`.

**Boolean Types**

Omnis maps boolean values to the closest representation possible on the target server. If `BIT` is not available, Omnis will generally map a boolean to a numeric type. It represents `TRUE` and `FALSE` values by 1 and 0, respectively. When these values come into Omnis target variables of type `BOOLEAN`, Omnis converts them. Otherwise, Omnis converts the values to appropriately sized `NUMBER` values.

**Numeric and Boolean Bind Variables**

Omnis currently expands numeric and boolean deferred bind variables inline rather than deferring the binding.

**Date and Timestamp Types**

When you map date and timestamp data types in the commands `Describe table (columns)`, `Describe results`, and `Make file format from table`, the types map to Omnis types `Date1980` and `DateTime1980`, respectively. Omnis maintains the correct date; the 1980 in the type name refers to setting the default if you don't supply the full year.