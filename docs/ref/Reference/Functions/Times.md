# Time Conversion Functions

The `tim()` function converts numeric values to time format, using either the default time format or a specified format string.

## tim()

### Syntax:
```omnis
tim(number[,timeformat])
```

The `tim()` function converts a number to a time value determined by the `timeformat` argument. If no format is specified, the `#FT` system variable is used as the time formatting string. 

When the first argument is already a date/time value, the function changes its format to the format specified by the second argument.

The `#FT` string defaults to `'H:N'`, which means `tim(number)` interprets the number as minutes. If you supply a different format string such as `'N.S'`, the number will be interpreted according to that format (e.g., as seconds).

### Examples:
```omnis
tim(1)  ;; returns 00:01 when #FT is H:N (the default)
tim(950)  ;; returns 15:50
tim(950,'H:N.S')  ;; returns 00:15.50, that is 950 seconds
```

### Notes:
With a second argument, `tim()` is equivalent to `dat()` with two arguments. The format string determines how the conversion is carried out.