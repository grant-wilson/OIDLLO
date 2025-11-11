# Reports

## Report Variables

Omnis provides special system variables for tracking report execution state. `#P` and `#R` store the page number and record number of the currently executing report; they can be placed on a report format either as fields or within square brackets in text strings. `#SUBFLD` stores the name of the report subtotal field.

### #P

Numeric variable which stores the current page number during the printing of a report.

`#P` can be placed on a report format either as a field or within square brackets in text strings, for example:

```omnis
"Page number [#P]"
```

### #R

Numeric variable which stores the current number of records printed during the printing of a report.

`#R` can be placed on a report format either as a field or within square brackets in text strings, for example:

```omnis
"Record number [#R]"
```

The value of `#R` in a report subtotal section is set to the number of records printed in that particular subtotal section.

### #SUBFLD

String variable which stores the name of the report subtotal field which triggered that subtotal.

Thus `nam(#SUBFLD)` returns a string containing the name of the subtotal field and `[#SUBFLD]` placed in the subtotal section returns the subtotal value.