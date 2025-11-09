# Test if list line selected

Tests whether a specified line in the current list is selected and sets the flag accordingly.

**Platform:** All

**Parameters:** Line number (can be calculation, default is current line)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Test if list line selected [{line-number}]
```

This command tests the specified line of the current list and sets the flag if it is selected. You can specify a particular line in the list by entering either a number or a calculation. If the line number is not specified, the test is performed on the current line of the list (the line number held in `#L`).

## Examples

The following example loads the current line of the list if it has been selected:

```omnis
Set current list #L1
Test if list line selected
If flag true
  Load from list
Else
  Quit procedure (flag clear)
End If
```

## See also

`Select list line(s)`, `Deselect list line(s)`, `Save selection for line(s)`