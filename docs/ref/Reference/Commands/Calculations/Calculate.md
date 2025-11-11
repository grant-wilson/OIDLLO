# Calculate

Assigns a new value to a specified field or variable through direct assignment or calculated expression.

**Platform:** All

**Parameters:**
- Field name
- Calculation (leave blank for null values)
- Use fld() of name (optional)
- Redraw field (optional)
- All windows (optional)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Calculate field-name as [calculation] [([Use fld() of name][,Redraw field][,All windows])]
```

## Description

This command assigns a new value to the specified field or variable. The form of the command is "Calculate X as Y", where X is a valid field or variable name and Y is either a valid field or variable name, value, calculation, or expression.

`Calculate` does not redraw the calculated field unless the Redraw field option is used.

The state of the flag is unchanged unless `#F` is recalculated by this command.

`Calculate` can be used in a reversible command block, in which case the field returns to its initial value when the procedure containing the block of reversible commands finishes. See `Begin reversible block`.

### Use fld() of name

If the Use fld() of name option is enabled, the contents of the specified field is used as the field name. For example, if you wanted to store a result in a field which could be chosen by the user:

1. Allow the user to enter the field name in a window and store in `#S1`
2. Use the `Calculate #S1 as ...` command and select the Use fld() of name option

Without the Use fld() of name option, the value would be stored in `#S1`.

### Redraw Field and All windows

The Redraw field option causes the `Calculate` command to redraw the contents of the calculated field on the top window only. With the All windows option in addition to Redraw field, occurrences of the field on all open windows are redrawn.

### Operator Precedence

Mathematical expressions are evaluated using operator precedence so that in the absence of brackets, `*` and `/` operations are evaluated before `+` and `-`. The full ordering from highest to lowest precedence is:

1. unary minus
2. `*` and `/`
3. `+` and `-`
4. `>`, `<`, `>=`, `<=`, `<>`, `=`
5. `&` and `|`

The Omnis programs Quartz and Omnis 3 Plus evaluate calculations from left to right. For example, `10-2*3` is calculated as `(10-2)*3=24`.

## Examples

```omnis
Calculate #1 as #2
; sets field #1 equal to the contents of #2

Calculate PRICE as 100.50

Calculate PRICE as COST*(1+MARKUP/100)

Calculate #10 as 10-2*3
OK message {10-2*3=[#10]}
; The resulting OK message displays the result '10-2*3=4'
```