# Cut to clipboard

Cuts the contents of a specified field or current selection and places it on the clipboard.

**Platform:** All

**Parameters:**
- `field-name` - The name of the field to cut from
- `Redraw field` - Redraws the field after the cut operation
- `All windows` - Applies the redraw to all windows

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Cut to clipboard [field-name] [([Redraw field][,All windows])]
```

This command cuts the contents of the specified field or current selection and places it on the clipboard. In the case of a null selection when the cursor is merely flashing in a field and no characters are selected, the `Cut to clipboard` command will literally cut "nothing".

## Examples

```omnis
Cut to clipboard FIELD1 (Redraw field)
Paste from clipboard FIELD2 (Redraw field)
```