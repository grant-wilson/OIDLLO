# Client/Server Functions

The client/server functions in Omnis allow you to construct SQL statements dynamically by generating string representations of field names and table structures. These functions enable you to write general-purpose procedures that work with any server and reduce the need to type lengthy SQL statements. They are most beneficial when your Omnis file formats map directly to server tables.

Most of these functions (`createnames()`, `insertnames()`, `selectnames()`, `updatenames()`, and `wherenames()`) are used within SQL statements and take a field name list as an argument, evaluating to a string of text that is automatically inserted into the SQL buffer. The `server()` function is differentâ€”it returns information about the server itself.

Functions in this category: `createnames()`, `insertnames()`, `selectnames()`, `server()`, `updatenames()`, `wherenames()`

## Field Name List Syntax

The field name list allows you to specify which fields and files to include in the generated SQL string. You combine file and field names using various formatting conventions to control the output.

### Basic Format

**Syntax:**
```omnis
functionname(File1,File2,field1,field3)
```

Specify files and fields separated by commas.

### Range of Fields

**Syntax:**
```omnis
(field1..field3)
```

Creates a sequence of consecutive fields within the same file.

### Field and All Following

**Syntax:**
```omnis
(field4..)
```

Includes field4 and all subsequent fields in the same file.

### All Fields in a File

**Syntax:**
```omnis
(filename)
```

Includes all fields from the specified file.

### Excluding Fields

**Syntax:**
```omnis
(File1,-FSEQ)
```

Remove specific fields from the clause by inserting a minus sign before the field name. In this example, the sequence field `FSEQ` is excluded from File1.

## createnames()

Generates a CREATE TABLE clause string for SQL statements.

## insertnames()

Generates an INSERT INTO clause string for SQL statements.

## selectnames()

Generates a SELECT clause string for SQL statements.

## server()

Returns information about the connected database server.

## updatenames()

Generates an UPDATE clause string for SQL statements.

## wherenames()

Generates a WHERE clause string for SQL statements.