âœ— Start documentation review
   $ Write-Output "Processing markdown content..."
   Permission denied and could not request permission from user

# Find first

Automatically locates the first record in a file using the index for the specified field.

**Platform:** All

**Parameters:**
- Field name (must be indexed)
- Use search (optional)
- Use sort (optional)

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Find first on field-name [([Use search][,Use sort])]
```

## Description

This command automatically locates the first record in a file using the index for the specified field. If no field is given, the record sequence number is used. The main and connected files are read into the Current Record Buffer (CRB) if a valid first record is found. The flag is set false if no record can be found.

The `Use search` option is used in conjunction with the specified indexed field to select the first record which fulfills the search specification. If the search is a calculation, the optimizer will choose the best index if the index field is left blank.

The `Use sort` option works in conjunction with the current sort fields (see `Set sort field`) to create a table of entries from the data file which are sorted into an order set by up to 9 sort fields. Refer to the `Find` command for details of the Find table and its use.

### Find Table Clearing

The Find table is cleared if:

1. A `Clear Find table` command is executed with the same main file setting.
2. A new `Find` is carried out on the same file.
3. A `Next`/`Previous` command with a new (non-blank) index or a `Use search` or `Exact match` option where the original `Find` had none, is used.

### Reversible Behavior

If the `Find first` command is used within a reversible command block, it is reversed when the procedure finishes, that is, the main and connected records are restored. However, if the data within the original record has been deleted or changed, it will not be possible to completely restore the buffer.

## Examples

```omnis
Begin reversible block
Clear sort fields
Set sort field NAME
Set sort field TOWN
Set main file {FINVOICES}
Find first on INV_NUMBER (Use sort)
End reversible block

Repeat
   Enter data
   Next
Until flag false
```