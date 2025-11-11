# Fetch last row

Fetches or reads the last row of the select table.

**Platform:** All

**Parameters:**
- `cursor-name` (optional): The cursor to fetch from. Defaults to Current if not specified.
- `file|field1[,file|field2]...` (optional): List of files and/or fields to map the fetched data into.

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Fetch last row [from cursor-name] [into {file|field1[,file|field2]...}]
```

This command fetches or reads the last row of the select table. The flag is set if a row is fetched successfully.

If a list of fields is added to the `Fetch` command, the current map is overwritten and the columns are mapped into the fields listed.

A `Fetch last row` command followed by a series of `Fetch previous row` commands enables the select table to be processed on a row-by-row basis in descending order.

**See also:** Fetch next row