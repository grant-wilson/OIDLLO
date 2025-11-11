# Fetch previous row

Fetches the previous row from a select table cursor, moving backwards through the result set.

**Platform:** All

**Parameters:**
- Cursor name (optional, Current is the default)
- List of files and/or fields (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Fetch previous row [from cursor-name] [into {file|field1[,file|field2]...}]
```

This command fetches or reads the previous row of the select table, moving backwards through the result set. The flag is set if a row is successfully fetched. If a list of fields is specified with the `into` clause, the current map is overwritten and the columns are mapped into the fields listed.

A series of `Fetch previous row` commands enables the select table to be processed on a row-by-row basis in descending order.

See also the `Fetch next row` command for more information about fetching data.