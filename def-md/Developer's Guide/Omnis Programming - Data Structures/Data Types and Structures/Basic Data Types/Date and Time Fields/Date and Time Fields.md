Omnis supports three kinds of date arithmetic in expressions:
q Addition of days—Date + Days = Date (forward)
q Subtraction of days—Date - Days = Date (back)
q Subtraction of dates to yield number of days between the dates—Date1 - Date2 = Number of Days

between the dates.

#FD is a string variable used by Omnis to define the display format of dates.  There are also several date
functions that let you manipulate the date strings.  See the Omnis Reference manual.

Time

Time types have two-byte values in the form HH:NN.  The range of possible time values is from 00:00 to
23:59.

You can use time in expressions.  Omnis automatically converts the time into numeric values using the
conversion HH*60+NN, giving the total number of minutes.  The #FT hash variable controls conversions
between time and string types; see the Omnis Reference manual.

Date and Time Fields

The combined date time type can hold a complete date and time to 1/100th second.  It has various subtypes
depending on the display format you select (including #FDT)  and uses 8 bytes in the data files.

