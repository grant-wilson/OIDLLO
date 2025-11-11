# Retrieve rows to file

This command copies the select table, row by row, into the current client import file. A `Retrieve rows to file` must follow a `Select` statement. Any data returned by the remote computer is appended to the import file in tab-delimited format.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Retrieve rows to file
```

## Description

This command is used to efficiently copy data from a SQL query result into the current client import file. The command must be preceded by a `Select` statement executed via `Perform SQL`. The retrieved data is automatically appended to the import file in tab-delimited format.

It is faster to use `Retrieve rows to file` than to use `Fetch`/`Export` loops for bulk data extraction.

## Examples

```omnis
Set client import file name {test}
Open client import file
Perform SQL {Select * from table}
Retrieve rows to file
Close client import file
```

## See also

`Fetch next row`, `Perform SQL`, `Execute SQL script`