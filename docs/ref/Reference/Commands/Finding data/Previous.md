# Previous

Locates the previous record using the current Find table, working through records systematically without redrawing the screen.

**Platform:** All

**Parameters:** 
- Field name (must be indexed)
- Exact match
- Use search

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Previous [on field-name] [([Exact match][,Use search])]
```

## Description

The `Previous` command locates the previous record using the current Find table. It works in the same way as the corresponding option on the Commands menu but with no redraw, allowing you to work through a file. It is usually used after a `Find` command which creates a table of records.

If the Index field, Exact match and/or Search option used in the `Previous` is incompatible with the preceding `Find`, a new table is built. Normally, the parameters in this command are left blank so that the current Find table is used.

If the `Previous` command does not follow a `Find`, a Find table is built for the current main file before doing the `Previous`.

If an indexed field is specified (for example, `Previous on SU_NAME`), the Find table is just the index order for the field. The Use search option creates a table for the current main file in which the search specification is implicitly stored. Thus, changes to the search do not affect the Find table once it is created.

Once the previous record is located, the main and connected files are read into the current record buffer.

An error occurs whenever a `Previous on FIELD` command is performed on a non-indexed field.

If the previous record is found, the flag is set; otherwise, the flag is cleared.

If the Exact match option is chosen, the previous record with the same index value is found, or the flag is cleared if no previous records exist with the same index value.

If `Previous` is used with a search, `Previous` finds the previous record listed on the index table which meets the search criteria.

## Examples

In the following example, `Previous` is used without an exact match in order to work systematically through the file. As each previous record is found, the flag is set and the commands in the loop are executed. When a previous record cannot be found, the flag is cleared and the `Repeatâ€¦Until` loop terminated.

```omnis
Find last on SEQ
;  This creates a table equal to the SEQ index
While flag true
   Working message {Processing records}
   Prepare for edit
   Calculate PRICE as PRICE*1.2
   Update files
   Previous
End While
```