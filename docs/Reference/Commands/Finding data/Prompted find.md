# Prompted find

This command prompts the end-user to enter a value in an indexed field on the current window and locates the record which most closely matches that value. The `Prompted find` command is equivalent to a Find command on the Commands menu.

**Platform:** All

**Parameters:**
- `Exact match` (optional) - When specified, only exact field value matches are located

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Prompted find [(Exact match)]
```

## Description

When executed, the Tab key can be used to select an indexed field. The Find field becomes the current field for the window when the end-user clicks on the OK button.

Once a value is entered in the Find field and OK is clicked, Omnis locates the record most closely matching this value. The main and connected files are read into the current record buffer and the flag is set. If the indexed field is in a connected file, the find continues until a record connected to a valid main file record is located. The current index, as used by `Next` and `Previous`, is set to the Find field.

If the exact field value cannot be matched, the next highest value in the index is located. The `Exact match` option is used if you want only the exact match.

When the system is executing the prompted find, no field procedures are called, `#EDATA` is false, but control procedures continue to operate.

## Examples

```omnis
Set window control procedure MWIN/99 {Find CP}
Prompted find
```