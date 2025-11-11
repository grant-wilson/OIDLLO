# Clear range of fields

Clears a specified range of fields from the current record buffer or a range of internal variables.

**Platform:** All

**Parameters:**
- **First field name** - The starting field in the range
- **Final field name** - The ending field in the range

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Clear range of fields first-field-name to final-field-name
```

## Description

This command clears the specified range of fields from the current record buffer. The fields must be from the same file. The fields can be selected from the Field names window which always lists the fields in field number order. If, for example, fields three and six are selected as the first and last fields in the range, then Omnis clears fields three through, and including, six only.

The command can also be used to clear a range of internal variables where the ordering is `#S1..#S5`, `#L1..#L8`, `#1..#60`. For example:

```omnis
Clear range of fields #L3 to #L8
```

This will clear `#L3` to `#L8`. The ordering of `#` variables is displayed in the Field names window.

When used in a reversible block, the fields cleared are restored when the procedure terminates.

## Examples

```omnis
Local variable Char1 (Character 10000000)
Local variable Char2 (Character 10000000)
Local variable Char3 (Character 10000000)
Call procedure (Char1,Char2,Char3) {Initialize}
Clear range of fields Char1 to Char3
```