# Test for valid calculation

Tests whether a calculation string is valid before evaluation.

**Platform:** All

**Parameters:** Calculation (string expression to validate)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Test for valid calculation {calculation}
```

## Description

This command tests a calculation before it is evaluated. It is essential to test strings to be evaluated by the `eval()`, `evalf()`, and `fld()` functions before allowing them to be evaluated.

The flag is set to True if the calculation is valid.

## Examples

```omnis
Calculate #S1 as 'SALARY >= #5'
Test for valid calculation {evalf(#S1)}
If flag true
    Set search as calculation {evalf(#S1)}
End If
Find first on SALARY (Use search)
```

## See also

- `eval()` function (chapter 1)
- `evalf()` function (chapter 1)