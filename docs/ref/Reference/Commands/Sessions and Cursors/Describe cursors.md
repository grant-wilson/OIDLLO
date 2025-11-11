# Describe cursors

This command creates a select table that lists all the available cursors within the current session. There is one row for each open cursor.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Describe cursors
```

## Description

The resulting list has one column only:

**Column 1:** Cursor name

You can read the select table into a list using the `Build list from select table` command. When you create a session with multiple cursors, you can build a list of the cursors as follows:

```omnis
Format variable CLIST (List)
Format variable COL (Character 10000000)
Set current list CLIST
Define list {COL}
Describe cursors
Build list from select table
```

## See also

`Build list from select table`