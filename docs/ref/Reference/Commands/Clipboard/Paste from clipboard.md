# Paste from clipboard

Pastes the contents of the clipboard into a field, replacing its entire contents, or inserts the clipboard content at the current selection or insertion point within the active field.

**Platform:** All

**Parameters:**
- `Field name` - Target field to receive clipboard contents
- `Redraw field` - Redraws the field after pasting
- `All windows` - Redraws all windows after pasting

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Paste from clipboard [field-name] [([Redraw field][,All windows])]
```

## Description

This command pastes the contents of the clipboard into the specified field, current selection, or at the insertion point.

When the `field-name` parameter is specified, the `Paste from clipboard` command pastes the contents of the clipboard into the field, replacing the entire contents of the field. 

When the `field-name` parameter is not specified, the command pastes the contents of the clipboard at the current selection (a range of selected characters) or at the insertion point within the current field.

## Examples

```omnis
; copies one field to another and then
; clears the first field
Copy to clipboard C_NAME
Paste from clipboard C_COMPANY (Redraw field)
Clear data C_NAME (Redraw field)
```