# Date Format Strings

The display formats of all date and time fields are controlled by date format strings. `#FD` is the date format string which is used to display short dates, `#FT` is the date format string which is used to display short times, and `#FDT` is the default date format string which is used to display long dates.

Date format strings contain twenty special characters that denote the positions where the string displays the year, month, day, hour, minute, second or hundredths of second. All other characters in the date format string display unchanged (note, for example, the colons in the sample strings below). The **Date codes** item in the **Field names** window contains a list of all the special date format characters. There are options to display the hour in 24 or 12 hour format with an AM/PM position.

**Note:** `N` is the character for displaying minutes; `M` and `m` indicate the month.

## Example

Using the date and time of 20 minutes past 1 p.m. on the 12th of January 1994, a date time value displays as:

- `12 JAN 94  13:20` if `#FDT` is `'D m Y  H:N'`
- `12 JAN 94  1:20 PM` if `#FDT` is `'D m Y  h:N A'`
- `12th 01 1994  13:20:00.00` if `#FDT` is `'d M y  H:N:S.s'`

See the description of the formatting variable `#FDT` in the Omnis Reference manual for more details of the formatting strings.