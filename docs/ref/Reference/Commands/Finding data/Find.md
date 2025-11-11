# Find

The `Find` command builds a Find table and then locates the first record in the table by loading the main and connected files into the current record buffer. The flag is set to false and the buffer is cleared if no record is found.

**Platform:** All

**Parameters:**
- Field name (must be indexed)
- Calculation
- Exact match (optional)
- Use search (optional)

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Find on field-name [([Exact match][,Use search])] [{calculation}]
```

## Description

The `Find` command is used to locate records within a file. When no search is used, the file is searched in the order specified by the indexed field until the value given in the calculation line is matched. In this case, the current Find table is the same as the chosen Index.

When the closest match is found, the main and connected files are read into the current record buffer and the flag is set true. If the indexed field is from a connected file, the search is repeated automatically until the record having a connected entry in the main file is found.

A blank calculation indicates that the Find is to be performed using the current value of the selected index field. Thus, if you precede the command with a `Clear main file`, it is the same as a Find first.

Omnis can perform a Find with an Exact match requirement. In this case, the value in the "field found" record must correspond in every detail (for example, upper or lower case characters) to the current value of the indexed field in the current record buffer. A flag true indicates a successful Find, otherwise a flag false results, and the main and its connected files are cleared.

The exact match requirement is used to locate child records connected to a current parent record as illustrated in example 2 below.

### Clearing the Find table

The Find table is cleared if:

1. A `Clear Find table` command is executed with the same main file setting.
2. A new `Find` is carried out on the same file.
3. A `Next`/`Previous` command with a new (non-blank) index or a Use search or Exact match option where the original Find had none, is used.

### Reversibility

If a `Find` command is used as a reversible command block, the records disturbed by the Find are restored when the procedure finishes. Although the main and connected records are recovered, the data within the record may not be recovered if it has been deleted or changed. The current index is not reversed.

## Examples

### Example: Find table used to print and process records

```omnis
Set main file {F_CLIENTS}
Set search as calculation {C_CREDIT>=1000}
Clear main file
Find on C_NAME (Use search)
If flag true
    Prepare for print
    Repeat
        Print record
        Call procedure MINVOICES/76 {Log print out}
        Next
    Until flag false
    End print
End If
```

### Example 1: Delete records with confirmation using a search

```omnis
; Deletes records with confirmation using a search
Set main file {LCUST}
Set search name SRCH001
Clear main file
Find on LNAME (Use search)
If flag true
    Repeat
        Working message (Repeat count)
        Delete with confirmation {Delete record the [LNAME]?}
        Next (Use search)
    Until flag false
End If
```

### Example 2: Find children

```omnis
; Finds all connected children for current parent
Begin reversible block
    Single file find on P_CODE (Exact match)
End reversible block
; The reversible block ensures that the parent
; record is restored when the procedure ends
Set main file {F_CHILD}
Clear main file
Find on P_CODE (Exact match)
If flag true
    Repeat
        OK message {Found child [C_CODE]}
        Next on P_CODE (Exact match)
    Until flag false
End If
; Note that parent has been lost by the last
; Next command - but it is restored when the
; reversible block reverses
```