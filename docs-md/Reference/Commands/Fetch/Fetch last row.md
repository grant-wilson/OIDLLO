Fetch last row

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

Fetch last row [from cursor-name] [into {file|field1[,file|field2]...}]

This command fetches or reads the last row of the select table. The flag is set if a row is fetched. If a list of
fields is added to the Fetch, the current map is overwritten and the columns are mapped into the fields
listed.

A Fetch last row command followed by a series of Fetch previous row commands enables the select table to
be processed on a row-by-row basis in an ascending order.

See the Fetch next row command for more information about fetching data.

