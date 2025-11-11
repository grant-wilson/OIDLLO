# Short Date

The short date type spans the range JAN/1/0000 to DEC/31/9999. For compatibility with previous versions of Omnis, there are three specific ranges: 1900 to 1999, 1980 to 2079, and 2000 to 2099. By choosing the appropriate range, you can enter just two digits for the year and Omnis guesses the century correctly. For example, if you select the range as 2000 to 2099, a date you enter as `7,12,57` will be read as `7,12,2057` rather than `1957`. To enter a date outside the three specific year ranges, you need to set up your own display format.

## Date Format Entry

Omnis automatically accepts dates in different formats, with the exact set depending on whether your system is a US or European system. For example, you could enter the 7th of December, 1992, as any of the following strings:

| US system | European system |
|-----------|-----------------|
| 07-12-92  | 12-7-92         |
| 7/12/92   | 12/7/92         |
| 7%12%92   | 12%7%92         |
| 7 DEC 92  | DEC 7 92        |

> **Note:** The US and UK versions of Omnis have different date displays because their default date format strings are different.

You can use any character to delimit the day and month figures. If you don't specify the year or month and year, Omnis assumes the current year or month and year, respectively.