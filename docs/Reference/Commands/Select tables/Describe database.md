Describe database

All

Platform:
Parameters:
Syntax:

Reversible:

NO

Tables or Views option

Describe database (Tables|Views)

Flag affected:

YES

This command creates a select table for either Tables or Views available to the current session.

Tables
When the Tables option is specified, the Describe database command creates a select table with one row for
each Table available to the current session.

Column 1
Table name

A data dictionary query is sent to the server and the select table can be read into a list using Build list from
select table. This example builds a select table of available Tables and reads it into the current list:
Format variable TLIST (List)
Set current list TLIST
Define list {#S5}
Describe database (Tables)
Build list from select table

Views
When the Views option is specified, the Describe database command creates a select table with one row for
each View available to the current session.

Column 1
View name

This example builds a list of available views and then creates special file formats within Omnis so that
server data can be mapped to them:
Set current list LVIEWS
; LVIEWS contains a column called VIEWNAME
Describe database (Views)
Build list from select table
Calculate #L as 1
While #L<=#LN

Describe table (Columns) {[lst(VIEWNAME)]}
Make file format from table {[lst(VIEWNAME)]}
Calculate #L as #L+1

End While

See Describe results, Describe table.

