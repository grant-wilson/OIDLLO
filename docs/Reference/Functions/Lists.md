# List Functions

The list functions return field values from the current or specified list. `lst()` returns a single field value at the current or specified line, while `tot()` and `totc()` return totals of the stored values in the list. See the `con()` and `jst()` functions for list column formatting.

## lst()

**Syntax:**
```omnis
lst([[listname,]linenumber,]fieldname)
```

Returns the value of `fieldname` from a line specified by `linenumber` in a list specified by `listname`.

The `fieldname` argument must be a field stored in the list, not a constant or expression. If `listname` is not specified, the current list is used. If only the `fieldname` argument is specified, the current line of the current list is used. 

As a special case, if `fieldname` is `#L`, `#LM`, `#LN`, or `#LSEL`, the line number is ignored and the value of `#L`, `#LM`, `#LN`, or `#LSEL` for the specified list is returned.

**Examples:**
```omnis
lst(#L3,23,PRICE)
; returns PRICE field value stored at line 23 of list #L3

lst(23,PRICE)
; returns PRICE field value stored in line 23 of the current list

lst(PRICE)
; returns PRICE field value stored at current line of current list

lst(#L3,0,#LM)
; returns the max no of lines in list #L3
```

## tot()

**Syntax:**
```omnis
tot([listname,]fieldname)
```

Returns the total of the stored values of `fieldname` in a list specified by `listname`. The `fieldname` argument must be a field stored in the list, not a constant or expression. If the `listname` argument is not specified, the current list is used.

If `fieldname` is not a numeric field, all values are converted to their numeric equivalents before being accumulated.

**Examples:**
```omnis
tot(#L5,COST)
; returns total of all COST field values stored in list #L5

tot(COST)
; returns the total of all COST field values stored in current list

tot(#LSEL)
; returns the total number of selected lines in the current list
```

## totc()

**Syntax:**
```omnis
totc([listname,]expression)
```

Returns the total of an expression evaluated for a list specified by `listname`. If the `listname` argument is not specified, the current list is used.

This is a more general version of the `tot()` function. The expression is totaled for the lines in the specified list.

**Examples:**
```omnis
totc(#L1,NUMBER*NUMBER)
; returns the sum of the squares of all the values of NUMBER in list #L1

; note that totc(#L1,NUMBER) is the same as tot(#L1,NUMBER)
```