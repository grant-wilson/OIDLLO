# Boolean Fields

To test a Boolean field, the string values can be `YES`, `NO` or empty. `Y`, `N` and `''` can also be entered as comparison values; characters other than `Y` or `N` are converted to empty.

> **Note:** Searching on a Boolean field can produce unexpected results if you have not initialized the field to `'NO'` or zero and you have used a check box for data entry. If the user does not click on the check box, then an empty value (not a `'NO'`) is stored in the data file. See Building Windows for a more detailed description of Boolean fields.

# Dates and Times

Date and time comparisons are carried out by converting the date/time to a string using the appropriate conversion string. Short dates are converted using the string held in `#FD`, short time fields use `#FT`, date and time fields use `#FDT`. 

For example, if the `#FD` date format string is `'m D CY'`, the short date field is converted to `'JUN 12 1994'`. A search line of:

```omnis
1 DATE_FIELD Begins with J
```

passes. But if a new `#FD` value is used such as `'D m Y'`, the search fails because the date converts to `12 JUN 94`.

The following example shows the combined use of a comparison and calculations involving date and time functions:

| FIELD | MODE | VALUE/CALCULATION |
|-------|------|-------------------|
| 1 | CAL | `DATESTART>=11-05-94` |
| 2 | CAL | `DATEFINISH<=dat('11-06-94')` |
| 3 | CAL | `TIMEFINISHED<=tim('18:30')` |

Remember that you can obtain a complete list of all format strings for date and time fields by clicking on the **Date codes** line in the Field names window.