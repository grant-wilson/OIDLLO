Describe table (Columns)

Describe table (Columns) { tablename } creates a select table with one row for each column of the specified
remote database table.  Each row contains the following columns:

Column
1
2

3
4

5
6
7

Meaning
the column name
the equivalent Omnis data type (CHARACTER, NUMBER,
DATETIME, etc)
the column width (for character columns)
the number of decimal places (for numeric columns), empty
for floating numbers
NULL or NOT NULL
included for future expansion; this is currently empty
the remarks or description for the column where available.

Describe database (Views)

Describe database (Views) creates a select table with one row for each view available to the current session.
The single column contains the view name.

