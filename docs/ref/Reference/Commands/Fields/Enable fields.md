# Enable fields

Enables fields within a specified range, reversing the effect of `Disable fields` or temporarily converting display fields into entry fields.

**Platform:** All

**Parameters:**
- `first-field-number` - The field number of the first field in the range to enable
- `final-field-number` - The field number of the last field in the range to enable (optional)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Enable fields first-field-number to final-field-number
```

This command reverses the `Disable fields` command. It can also be used to turn display fields into entry fields temporarily. The range is specified by entering the window format field numbers. It is possible to specify only the first field number, in which case Omnis assumes you want to enable only that field.

## Examples

```omnis
; example 1
Enable fields 4 to 10
Prepare for insert
Enter data
Update files if flag set
Disable fields 4 to 10
```

```omnis
; example 2
Enable fields [$cwind.$objs.fieldname.$ident] to [$cwind.$objs.fieldname.$ident]
```