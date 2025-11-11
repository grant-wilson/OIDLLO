# Clear data

Clears data from a specified field or the current selection without placing it on the clipboard.

**Platform:** All

**Parameters:**
- `field-name` (optional): The name of the field to clear
- `Redraw field` (optional): Redraws the field after clearing
- `All windows` (optional): Applies the redraw to all windows

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Clear data [field-name] [([Redraw field][,All windows])]
```

This command clears the data from the specified field or current selection. The data is lost and is not placed on the clipboard. In the case of a null selection when the cursor is merely flashing in a field and no characters are selected, the `Clear data` command will literally clear "nothing".

**Examples:**

```omnis
; clears the current selection in the current field
; and redraws the field
Clear data (Redraw field)
```