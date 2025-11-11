# Calculation Functions

Omnis provides functions to test and evaluate calculations stored as strings before executing them. These functions allow dynamic calculation evaluation at runtime.

Functions in this category: `eval()`, `evalf()`

---

## eval()

**Syntax:**
```omnis
eval(fieldname|variable)
```

Evaluates a calculation held as a string in the specified field or variable. For example, if `#S1` contains the string `'3*4/2'`, then `eval(#S1)` returns the result `6`.

This function should be used with extreme care because a runtime error will occur if the string is not a valid calculation. Use the `Test for valid calculation` command to test a string before attempting to evaluate it.

**Example:**
```omnis
Calculate #S1 as '3*#1/15.5'
Test for valid calculation {eval(#S1)}
If flag true
  Calculate TAX as eval(#S1)
End If
```

---

## evalf()

**Syntax:**
```omnis
evalf(fieldname|variable)
```

Evaluates a calculation held as a string and stores the calculation in tokenized form back in the field or variable. The `evalf()` function is faster than the equivalent `eval()` and should be used when your code will repeat an evaluation several times. It is particularly useful in the `Set search as calculation` command and as the calculation for a window list field.

The `evalf()` function takes a single argument that must be a field name or variable. If the contents of this field or variable is the text for a valid calculation, `evalf()` returns the result of the calculation; otherwise, a runtime error occurs. At the same time, the tokenized form of the calculation is stored back in the field or variable, so that the next time the `evalf()` function is called, there is no need to tokenize or check the string.

Tokenizing a string is part of the interpretation process. Once done, Omnis can evaluate the calculation quickly. If you change the contents of the field or variable that `evalf()` uses, Omnis will recognize that the new string requires checking and tokenizing.

**Example:**
```omnis
Test for valid calculation {evalf(SEARCH)}
If flag true
  Set search as calculation {evalf(SEARCH)}
End If
Find first on TOWN (Use search)
Calculate #S1 as 'TAX*100'
Calculate TOTAL as VALUE + evalf(#S1)
```