Date and Time Fields
The date and time group of field types contains three basic subtypes:  a four-byte (short) date, a two-byte
(short) time, and an eight-byte (long) date and time.  The following table summarizes the date and time
subtypes:

Date Time subtypes

short date
short date
short date
short time
date time(#FDT)

Storage
(bytes)
4
4
4
2
8

date time(D m Y)

8

Range

1900..1999
1980..2079
2000..2099
Minute resolution
Formatted #FDT, to
centiseconds
Formatted D m Y,
to centiseconds

You can format dates using the display formats you define with the field attributes tool box for windows or
reports (see above).  You can also set these in the Change date formats dialog, which you can display
through the File>>Omnis Preferences>>Change Date Formats menu item.
(cid:73)(cid:32) the long date and time subtypes are identical in value, only displaying differently in fields.

