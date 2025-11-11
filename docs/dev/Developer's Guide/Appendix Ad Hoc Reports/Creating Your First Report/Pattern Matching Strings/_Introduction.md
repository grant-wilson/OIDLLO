# AND Logic

A query with more than one equal operator will always assume that the connecting logic is OR (as described earlier). A comparison with `<`, `>`, `<=`, `>=`, `<>` assumes AND logic.

When the query line is being edited, the check and X pushbuttons are effectively OK and Cancel and can be used to confirm or cancel the last edit (just as you would in a spreadsheet program). The Return key is the equivalent to the check pushbutton.

## Numeric Fields

Numeric fields can include query lines with calculated values:

```omnis
C_BALANCE >= #1*12/100
```

## Boolean Fields

Boolean fields take values of `YES`, `1`, `NO`, `0`, `''` (empty), or `Null`.

## Date and Time Fields

Date and time values are entered according to the formatting string selected for the field in the file format. For example, `PO_DATE` is a date field with format `Y,m,d`. The query line used to select dates before 23 Nov 90 is:

```omnis
PO_DATE <=90 Nov 23, not null
```

## Pattern Matching Strings

When working with the Query view of the Field list, you can use the comparison popup menu in the operators box to search character strings with the `Like`, `Not like`, `Begins with`, and `Contains` comparisons. When a SQL database is used, the popup menu has a slightly different selection of options.