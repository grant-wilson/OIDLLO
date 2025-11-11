# SQL Functions

## insertnames()

The `insertnames()` function produces a column specification suitable for inclusion in a SQL `INSERT` statement.

```omnis
SQL: INSERT INTO FTEL insertnames(FTEL)
```

Omnis expands this to the expression:

```omnis
INSERT FTel (ftname, ftnum) VALUES (@[FTNAME], @[FTNUM])
```

### Excluding Columns from INSERT

In cases where you do not want to insert a value into certain columns (taking the default or `NULL` instead), you can eliminate columns from the insert statement:

```omnis
SQL: INSERT FTel insertnames(FTEL,-FTNUM)
```

## updatenames()

The `updatenames()` function produces a `SET` clause suitable for inclusion in a SQL `UPDATE` statement:

```omnis
SET NAME1=@[NAME1], NAME2=@[NAME2],....
```

### Excluding Columns from UPDATE

Where you do not want to update certain columns, you can eliminate them from the update statement:

```omnis
SQL: Update FTEL updatenames(FTEL,-FTNUM)
```

This sends:

```omnis
Update FTEL SET FTNAME=@[FTNAME]
```

## createnames()

The `createnames()` function produces a column specification clause suitable for inclusion in a SQL `CREATE TABLE` statement of the form:

```omnis
NAME1 CHAR(10), NAME2 NUMBER(16,2), NAME3 VARCHAR(n),....
```

### Example

This command creates a temporary table on SQL Server based on the file format `AUTHORS`:

```omnis
SQL: CREATE TABLE Temp ( createnames (AUTHORS) )
```

The file format `AUTHORS` supplies the data definition for the table. The advantage of using `createnames()` over explicit SQL is that the DAM does the work of finding suitable server data types for you. Your SQL in Omnis will be the same for SQL Server, Oracle, SequeLink, and so on, although the actual `CREATE` statements will vary with the servers.

### NULL and NOT NULL Specifications

Some servers default to `NULL` and others to `NOT NULL`. To force the required column type, add `/N` for `NULL` or `/NN` for `NOT NULL` to the appropriate file or field names.

> **Warning:** If your server does not allow the `NULL` keyword for a particular data type, using `/NN` or `/N` will produce an illegal SQL statement. For example, SQL Server does not allow `NULL`s for `BIT` columns.