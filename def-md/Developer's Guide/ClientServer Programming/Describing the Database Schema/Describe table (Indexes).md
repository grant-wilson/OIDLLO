Describe results

Describe results builds an Omnis list of information similar to Describe table (Columns) for the current
select table.  It builds the list directly rather than requiring you to fetch the rows, since this is describing an
internal data structure, not a part of the server data dictionary.

Describe table (Indexes)

Describe table (Indexes) { tablename } creates a select table that lists the unique indexes for the specified
table.  Each row has the following columns:

Column
1
2
3

Meaning
the name of the indexed column
the name of the index used for the column (in column 1)
the numeric position of the column within a composite
index (defaults to 1 for non-composite indexes)

You can obtain the list of non-unique indexes by adding the /N switch to the command:

Describe table (Indexes) {MyTable /N}

With the /A switch, you obtain a list of all indexes.  /U is the default:  unique indexes only.

