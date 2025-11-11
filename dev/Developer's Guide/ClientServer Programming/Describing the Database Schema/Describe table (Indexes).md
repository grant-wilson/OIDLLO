# Describe Results

`Describe results` builds an Omnis list of information similar to `Describe table (Columns)` for the current select table. It builds the list directly rather than requiring you to fetch the rows, since this is describing an internal data structure, not a part of the server data dictionary.

# Describe Table (Indexes)

`Describe table (Indexes) {tablename}` creates a select table that lists the unique indexes for the specified table. Each row has the following columns:

| Column | Meaning |
|--------|---------|
| 1 | The name of the indexed column |
| 2 | The name of the index used for the column (in column 1) |
| 3 | The numeric position of the column within a composite index (defaults to 1 for non-composite indexes) |

## Switches

You can obtain the list of non-unique indexes by adding the `/N` switch to the command:

```omnis
Describe table (Indexes) {MyTable /N}
```

- `/A` - Obtain a list of all indexes
- `/N` - Obtain non-unique indexes only
- `/U` - Unique indexes only (default)