Fetch current row

Platform:
Parameters:

All

Reversible:

NO
Cursor name (Current is the default)
List of files and/or fields

Flag affected:

YES

Syntax:

Fetch current row [from cursor-name] [into {file|field1[,file|field2]...}]

This command fetches or reads the current row of the select table. The flag is set if a row is fetched. If a list
of fields is added to the Fetch, the current map is overwritten and the columns are mapped into the fields
listed.

See the Fetch next row command for more information about fetching data.

