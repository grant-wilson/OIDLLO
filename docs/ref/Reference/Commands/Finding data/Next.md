# Next

Locates the next record using the current Find table, working through records without redrawing the screen. This command is typically used after a `Find` command to iterate through the resulting Find table.

**Platform:** All

**Parameters:**
- Field name (must be indexed)
- Exact match
- Use search

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Next [on field-name] [([Exact match][,Use search])]
```

## Description

The `Next` command works in the same way as the corresponding option on the Commands menu but with no redraw, allowing you to work through a file. It is usually used after a `Find` command which creates a Find table of records.

If the Index field, Exact match and/or Search option used in the `Next` is incompatible with the preceding `Find`, a new table is built. Normally, the parameters in this command are left blank so that the current Find table is used.

If the `Next` command does not follow a `Find`, a Find table is built for the current main file before executing the `Next`.

If an indexed field is specified (for example, `Next on SU_NAME`), the Find table is just the index order for the field. The Use search option creates a table for the current main file in which the search specification is implicitly stored. Thus, changes to the search do not affect the Find table once it is created.

Once the next record is located, the main and connected files are read into the current record buffer.

An error occurs whenever a `Next on FIELD` command is performed on a non-index field or if the field is not in the main file or its connected files.

If the next record is found, the flag is set; if not, it is cleared.

If the Exact match option is chosen, the next record is loaded where the index value of the field specified matches the current value.

If `Next` is used with a search, `Next` builds a Find table if necessary and finds the next record listed on the table which meets the search criteria.

## Examples

In the following example, `Next` is used without an exact match to work systematically through the file. As each next record is found, the flag is set and the commands in the loop are executed. When a next record cannot be found, the flag is cleared and the `Repeatâ€¦Until` loop terminates.

```omnis
Find first on SEQ
; This creates a table equal to the SEQ index
Repeat

Working message {Processing records}
Prepare for edit
Calculate PRICE as PRICE*1.2
Update files
Next

Until flag false
; Loop terminates at end of table
```

This example finds all the records where `CODE = #S1`:

```omnis
; This finds all the records where CODE = #S1
Single file find on CODE {#S1}
If flag true

While flag true

OK message {Found [NAME]}
Next (Exact match)

End While

End If
```