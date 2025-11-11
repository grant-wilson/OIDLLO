# Fetch first row

This command fetches or reads the first row of the select table.

**Platform:** All

**Parameters:**
- Cursor name (Current is the default)
- List of files and/or fields

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Fetch first row [from cursor-name] [into {file|field1[,file|field2]...}]
```

The flag is set if a row is fetched. If a list of fields is added to the `Fetch` command, the current map is overwritten and the columns are mapped into the fields listed.

A `Fetch first row` command followed by a series of `Fetch next row` commands enables the select table to be processed on a row-by-row basis in a descending order.

## See also

- `Fetch next row` command