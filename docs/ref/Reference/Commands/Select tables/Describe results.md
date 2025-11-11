# Describe results

This command creates a list which describes the columns in the select table. The data returned by `Describe results` is placed automatically into the current list.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Describe results
```

## Description

When processing a select table, you can use the `Describe results` command at any point to create a list which describes the columns in the select table. This is done without disturbing the select table and no fetches are done. Also, no calls to `Build list from select table` or `Fetch next row` are required.

The information returned by `Describe results` is as follows:

| Column | Description |
|--------|-------------|
| Col 1  | Column name |
| Col 2  | Omnis data type for each column in the select table |
| Col 3  | Defined or maximum data length (for Character columns only) |
| Col 4  | Number of dp (for numeric columns); empty for floating numbers* |
| Col 5  | NULL or NOTNULL** |

\* DAL returns this column only for some servers.  
\*\* For SQL Server only.

The `Describe results` command allows you to create file formats and lists that are mapped to a view, or any other select table structure.

## Examples

This example builds a simple select table and then uses `Describe results` to make a list of columns and their types:

```omnis
Set current list LIST_RESULTS
Define list {COL1..COL7}
Begin SQL script
SQL: Select Name, Town, Tel from Clients
SQL: Where Town = 'London'
End SQL script
Execute SQL script
Describe results
```

The following example creates a view and then a file format which has the fields to receive data from the select table:

```omnis
Set current list LIST_RESULTS
Define list {COL1..COL7}
Begin SQL script
SQL: Create view FJOIN as Select * from Table1,
SQL: Table2 Where Table1.key = Table2.key
End SQL script
Execute SQL script
Describe results
Make file format from table {File_Results,^LIST_RESULTS}
```