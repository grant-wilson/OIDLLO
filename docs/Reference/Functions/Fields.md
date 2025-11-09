# Field Reference Functions

Omnis provides functions to dynamically reference and retrieve field information at runtime. These functions allow you to access field values and names using string expressions, enabling flexible data manipulation and field comparison.

Functions in this category: `fld()`, `nam()`

## fld()

**Syntax:**
```omnis
fld(string1[,string2]...)
```

Returns the value of the field whose name is formed by concatenating one or more string values. This function enables dynamic field access by constructing field names from string expressions.

The function accepts one or more string parameters which are concatenated together to form the target field name. It then returns the current value stored in that field.

**Examples:**
```omnis
;; If RATE1 = 10 and RATE2 = 15:
fld('RATE','1')  ;; returns 10
fld('RATE','2')  ;; returns 15
```

## nam()

**Syntax:**
```omnis
nam(fieldname)
```

Returns the name of a field as a string. The `fieldname` parameter must be a field name or variable, not a constant or an expression.

This function is particularly useful for comparing field names with system variables like `#EN` (current field name in events) without requiring calculation updates when fields are renamed.

**Examples:**
```omnis
nam(CCODE)  ;; returns the string 'CCODE'

;; Checking if the current field is CCODE:
If (#EM=3) & (#EN = nam(CCODE))
```