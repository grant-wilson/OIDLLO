# Enable relational finds

This command causes all Find tables to be built relationally, ignoring the main file. When enabled, the file list specifies which files are joined, and if `Use connections` is specified, all connections between the joined files are made when building the table.

**Platform:** All

**Parameters:**
- `Use connections` (optional) - When specified, uses internal Omnis connections to provide the relational joins
- `file1,file2[,file3]...` - List of files to be joined

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Enable relational finds [(Use connections)] {file1,file2[,file3]...}
```

## Detailed Description

When `Use connections` is specified, the connections provide the relational joins (e.g., "sequence number = sequence number"). For example, if there are three files: F1, F2, and F3, with F1 (child file) connected to F2 (parent file) and F2 connected to F3:

```omnis
Enable relational finds (Use connections) {F1,F2,F3}
Print report
```

This will result in a child/parent/grandparent report. If no other search conditions were provided, the SQL WHERE clause for this report would be generated from the internal Omnis connections and would look like this:

```sql
...where F1.connection_number = F2.sequence_number and F2.connection_number = F3.sequence_number
```

When key fields are used to join records, a search is used to set up the WHERE condition. For example:

```omnis
Set search as calculation {(F1.city=F2.city) & (F1.date>=#D)}
Enable relational finds {F1,F2}
Build list from file (Use search)
```

This will generate a list containing fields from records from F1 and F2 which have the same values in the `city` fields and with `F1.date` greater than today's date (ignoring the connection between F1 and F2 as well as the main file).

When relational finds are enabled, the index field specified for `Find` and `Build list` commands is ignored. It is necessary to use a `Sort` command to determine the order of the table.

The `Disable relational finds` command causes a reversion to the default situation where the main file and its connected parent files are joined using the connections. Both `Enable relational finds` and `Disable relational finds` commands are reversible and do not affect the flag.