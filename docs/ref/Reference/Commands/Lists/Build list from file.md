# Build list from file

This command builds a list from a file using a specified index field. The records are selected and corresponding field values added to the list in the order of the specified index field. A Main file must have been selected before using the command.

**Platform:** All

**Parameters:**
- Field name (must be indexed)
- Exact match (optional)
- Use search (optional)
- Use sort (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Build list from file on field-name [([Exact match][,Use search][,Use sort])]
```

## Description

The records are selected and corresponding field values added to the list in the order of the specified index field.

If the `Exact match` option is specified, only records matching the current value of the specified field are added to the list. Similarly, if the `Use search` option is selected, only records matching the current search format are added. In both cases, an error occurs if neither a field nor a search format is specified.

When large files are involved, that is, those which may require more than the maximum number of available lines (the value of `#LM`), the flag false condition can be detected and used to detect when an incomplete list is built.

Building a list using this command does not affect the current record buffer and does not clear Prepare for update mode.

The `Use sort` option enables you to use the database records in sorted order without first having to load them into a list (as in Omnis 5 and earlier versions). The `Set sort field` command is first used to specify a sort field and then the `Build list from file (Use sort)` creates a sorted table of records in memory before loading them into the list. The main advantage of this method is that the sort fields do not have to be read into the list at all. The sort field order overrides the index field order but if the sort field is non-indexed, the index is used as the order in which to gather up records before sorting. Multi-level sorts are possible by using repeated `Set sort field` commands to accumulate the required sorting order.

## Examples

This procedure compiles a list of all records for which `CODE` equals the current value of `CODE` in the CRB:

```omnis
Set current list #L1
Build list from file on CODE (Exact match)
```

This next procedure compiles a list of all records sorted in order of descending `PO_NETTOTAL` values and then within each value, in increasing `PO_NUMBER` order:

```omnis
Set current list #L1
Set main file {FPORDERS}
Define list {PO_DATE, PO_NETTOTAL}
Clear sort fields
Set sort field PO_NETTOTAL (Descending)
Set sort field PO_NUMBER
Build list from file on PO_SEQ (Use sort)
; Note PO_NUMBER is not in the list
```