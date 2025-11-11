# Date and Time Data Types

## Date Arithmetic

Omnis supports three kinds of date arithmetic in expressions:

- **Addition of days**: `Date + Days = Date` (forward)
- **Subtraction of days**: `Date - Days = Date` (back)
- **Subtraction of dates**: `Date1 - Date2 = Number of Days` (yields the number of days between the dates)

The `#FD` hash variable is a string variable used by Omnis to define the display format of dates. There are also several date functions that let you manipulate date strings. See the Omnis Reference manual for details.

## Time

Time types have two-byte values in the form `HH:NN`. The range of possible time values is from `00:00` to `23:59`.

You can use time in expressions. Omnis automatically converts the time into numeric values using the conversion `HH*60+NN`, giving the total number of minutes. The `#FT` hash variable controls conversions between time and string types. See the Omnis Reference manual for details.

## Date and Time Fields

The combined date time type can hold a complete date and time to 1/100th second. It has various subtypes depending on the display format you select (including `#FDT`) and uses 8 bytes in data files.