# Redraw named fields

Redraws a range of named fields in the current or all open windows. The command retrieves data from the Current Row Buffer (CRB) and updates the display of the specified fields.

**Platform:** All

**Parameters:**
- `first-field-name` - The first field in the range to redraw
- `final-field-name` - The last field in the range to redraw
- `All windows` - Optional parameter to redraw fields in all open windows

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Redraw named fields first-field-name to final-field-name [(All windows)]
```

## Description

This command redraws a range of named fields. The range is specified by entering the first and final field names from the Field names window. The ordering of fields is defined by the Field names window, that is, the order in which the file formats and fields are listed.

All field types can be redrawn. Omnis also redraws any fields which are local to the redrawn fields.

Hash variables are treated the same as fields in files. The ordering of hash variables is: `#S1..#S5`, `#L1..#L8`, `#1..#60`. For example, `Redraw #S3 to #2` will redraw `#S3`, `#S4`, `#S5`, `#L1..#L8`, `#1`, and `#2`.

For normal fields, this command gets its data from the CRB. Changes made to field values in the CRB are not shown on the window until the fields are redrawn.

The command can be executed for fields either in the top window or in all open windows. The command does nothing if there are no open windows.

## Examples

```omnis
; Redraw #S1 to #2
Redraw named fields #S1 to #2
```