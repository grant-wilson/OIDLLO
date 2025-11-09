# Describe database

Creates a select table containing either tables or views available to the current session.

**Platform:** All

**Parameters:** Tables or Views option

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Describe database (Tables|Views)
```

## Description

This command creates a select table for either Tables or Views available to the current session by sending a data dictionary query to the server. The select table can be read into a list using `Build list from select table`.

### Tables

When the `Tables` option is specified, the `Describe database` command creates a select table with one row for each table available to the current session.

**Column 1:** Table name

### Views

When the `Views` option is specified, the `Describe database` command creates a select table with one row for each view available to the current session.

**Column 1:** View name

## Examples

Build a select table of available tables and read it into the current list:

```omnis
Format variable TLIST (List)
Set current list TLIST
Define list {#S5}
Describe database (Tables)
Build list from select table
```

Build a list of available views and create special file formats within Omnis so that server data can be mapped to them:

```omnis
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
```

## See also

Describe results, Describe table