# Date and Time Calculations

The numeric value of a date or time variable in an expression depends on the format string for that variable.

For example, if `DT1` has date format string `H:N` and `DT2` has date format string `H:N:S`, then `DT1` has a numeric value equal to the number of minutes since midnight and `DT2` has a numeric value equal to the number of seconds since midnight. It follows that `DT1+1` adds 1 minute to `DT1` and `DT2+60` adds 1 minute to `DT2`.

Addition and subtraction involving two date/times cause the numeric value of each to adjust so that they are both based on a common denominator. Thus `DT1-DT2` returns a numeric value equal to the correct difference between the two times in seconds. However, `DT1*1-DT2*1` loses the information that `DT1` and `DT2` represent date times and returns a meaningless difference between the `DT1` value in minutes and the `DT2` value in seconds, for example, 500 minutes - 600 seconds.

> **Warning:** Arithmetic for combined dates and times does not work properly if the date part is before 1900.

## Date Comparisons

Comparisons between two date/times with different date format strings work properly.

> **Note:** When you compare parts of dates—for example, the month part of a date, `dtm('11 June 92')`—Omnis compares the string representation of the month unless some calculation forces it to use the number representation of the month. Thus the expression `dtm('11 Dec 92')` is less than `dtm('11 June 92')` because 'D' is before 'J' in the alphabet. To force a correct numeric comparison, add 0. For example,