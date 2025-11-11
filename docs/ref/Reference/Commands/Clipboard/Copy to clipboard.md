# Copy to clipboard

This command copies the contents of the specified field or current selection and places it on the clipboard.

**Platform:** All

**Parameters:** Field name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Copy to clipboard [field-name]
```

When a field name is specified, the entire contents of that field are copied to the clipboard. If the command is used with a field that has a text selection, only the selected text is copied.

In the case of a null selection when the cursor is merely flashing in a field and no characters are selected, the `Copy to clipboard` command will literally copy "nothing".

## Examples

```omnis
; copies one field to another and then
; clears the first field
Copy to clipboard C_NAME
Paste from clipboard C_COMPANY (Redraw field)
Clear data C_NAME (Redraw field)
```