# Describe Table (Columns)

`Describe table (Columns) {tablename}` creates a select table with one row for each column of the specified remote database table. Each row contains the following columns:

| Column | Meaning |
|--------|---------|
| 1 | The column name |
| 2 | The equivalent Omnis data type (`CHARACTER`, `NUMBER`, `DATETIME`, etc.) |
| 3 | The column width (for character columns) |
| 4 | The number of decimal places (for numeric columns), empty for floating numbers |
| 5 | `NULL` or `NOT NULL` |
| 6 | Included for future expansion; this is currently empty |
| 7 | The remarks or description for the column where available |

# Describe Database (Views)

`Describe database (Views)` creates a select table with one row for each view available to the current session. The single column contains the view name.