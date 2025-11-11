# Test clipboard

This command tests whether the data on the clipboard is suitable for pasting into a specified field or the current selection.

**Platform:** All

**Parameters:** Field name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Test clipboard [field-name]
```

The command sets the flag to true if and only if there is data on the clipboard "suitable" for pasting into the specified or current field. "Suitability" is defined by the standard type conversion built into Omnis. A text field must be presented with text, and a picture field with something that can be handled as a picture, such as a bitmap, meta file, PICT, or OLE object.

## Examples

```omnis
Test clipboard #S1
If flag true
  Paste from clipboard #S1 (Redraw field)
End If
```