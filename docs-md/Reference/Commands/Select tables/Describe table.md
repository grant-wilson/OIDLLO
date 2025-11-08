Describe table

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

YES

Columns or Indexes option
Table name

Syntax:

Describe table (Columns|Indexes) {table-name}

This command creates a select table which describes the Columns or Indexes for the specified remote
database table and provides a standard way of getting information about a Table.

Columns
When the Columns option is specified, the Describe table command creates a select table with one row for
each Column of the specified remote database table.  The information about the Columns of a remote
database table is listed as follows:

Col 1
Col
name

Col 2
Omnis
data
type for
each
col

Col 3
Col
length
(for Char
cols)

Col 4
No. of dp
(for
numeric
cols),
empty for
floating
No.’s

Col 5
NULL or
NOTNULL;
where
available

Col 6
Empty;
reserved
for index
info

Col 7
Desc for
the col;
where
available

The information is obtained by issuing a query to the server data dictionary and then converting the base
data types to the Omnis equivalent.
Format variable CLIST (List)
Set current list CLIST
Format variable COL1 (Character)
Format variable COL2 (Character)
Format variable COL3 (Character)
Define list {COL1,COL2,COL3}
Describe table (Columns)
Build list from select table
OK message {There are [#LN] columns}

Indexes
When the Indexes option is specified, the Describe table command creates a select table which lists the
unique indexes for the specified remote database table.

Column 1
Unique indexed
column name

Column 2
Name of the index used for
the column (in column 1 of
the list)

Column 3
Numeric position of the column
within a composite index
(defaults to 1 for non-composite
indexes)

You can obtain a list of non-unique indexes by adding the /N switch to the command, for example
Describe table (Indexes) {MyTable/N}

By adding the /A switch, you obtain a list of all indexes. The default switch /U lists the unique indexes, and
can be left in or out of the command. This command allows you to write general purpose data handling
procedures, for example

Parameter TABLE (Character)
; Call me with the name of the table
; to delete the current row
Set current list KEY_LIST
Define list {KEY_NAME}
Describe table (Indexes) {[TABLE]}
Build list from select table
Begin SQL script
SQL: Delete from CUSTOMERS where
SQL: wherenames(^KEY_LIST)
End SQL script
Execute SQL script
If flag false

OK message {can't delete row for [TABLE]}

Else

OK message {Row deleted}

End If
; Assumes that you have set up a specification
; for the record to delete in the Omnis field

See also Build list from select table and Describe results, (which automatically builds a list of column
definitions).

