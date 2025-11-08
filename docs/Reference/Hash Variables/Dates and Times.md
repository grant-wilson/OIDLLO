Dates and Times

#D
#FD
#FDT
#FT
#T
The display of all date and time variables is controlled by the date and time formatting variables. #FD is the
date format string which is used to display short dates, #FT is the date format string which is used to display
short times, and #FDT is the default date format string which is used to display long dates. #D is the current
date and time set by the computer's system clock, and #T is the system time; both can be used in
calculations and as fields on windows and reports.

You can set the format of the date and time formatting variables using a number of special characters which
denote the different parts of a date or time. For example, Y represents the year part of a date, M represents
the month, H represents the hour, S represents seconds, and so on. Also, there are options to display the
hour in 24 or 12 hour format with an AM/PM position. All other parts of a date string are unchanged by the
date formatting variables (for example, colon used as a date separator). The Date codes item in the Field
names window contains a list of all the special date formatting characters. Note that N is the character for
displaying minutes (M and m having been reserved for the month).

The numeric value of a date or time variable in a calculation depends on the date format string for that
variable. If a variable has the date format 'H:N' it has a numeric value equal to a number of minutes, but if it
has the date format 'H:N:S' it has a numeric value equal to a number of seconds. Addition and subtraction

involving two date/times cause the numeric value of each to be adjusted so that the two values are based on
a common denominator.

#D

#FD

Read-only string variable which is set to the operating system date when Omnis starts,
and changed during the operation of Omnis only if the system date is changed using
the control panel. #D is actually a Date and time data type but is made to look like a
Short date because its formatting string is #FD. Thus, dat(#D,#FDT) returns the full
date and time.

String variable used to specify the display format of a Short date field value. The
default value of #FD depends on the language version of Omnis you are using. For
example, European versions of Omnis set #FD to 'D m Y', but it can be assigned a new
value using a subset of the date formatting symbols:

Y
y
C
M
m
n
D
d
W
w
V
E
G
F

Year (89)
Year (1989)
Century (19)
Month (06)
Month (JUN)
Month (June)
Day (12)
Day (12th)
Day of week (5)
Day of week (Friday)
Short day of week (Fri)
Day of year (1–366)
Week of year (1–52)
Week of month (1–6)

The effect of different values of #FD can be seen from the following table, showing the
display of a fixed date, JUN 12 97, for various values of #FD:

#FD
m D CY
M/D/Y
MDY
D-m-y

Date display
JUN 12 1997
06/12/97
061297
12-JUN-1997

#FDT

String variable used to specify the display format of a Long date data type, that is, a
Date and time field value.
The default value of #FDT depends on the language version of Omnis you are using.
For example, European versions of Omnis set #FDT to 'D m Y  H:N:S', but it can be
assigned a new value using the following date formatting symbols:

Y
y
C
M
m
n
D
d
W
w
H
h
N
S
s
A
V
E
G
F

Year (89)
Year (1989)
Century (19)
Month (06)
Month (JUN)
Month (June)
Day (12)
Day (12th)
Day of week (5)
Day of week (Friday)
Hour (0..23)
Hour (1..12)
Minutes
Seconds
Hundredths
AM/PM
Short day of week (Fri)
Day of year (1–366)
Week of year (1–52)
Week of month (1–6)

The Field names list (displayed by pressing F9 in Windows or Cmnd-9 on the
Macintosh) contains a list of the codes as given above.

The effect of different values of #FDT can be seen from the following table, showing
the display of a fixed date JUN 12 97, at a fixed time 15:45:

#FDT
m D CY H:N.S.s
D m Y H:N A
M/D/Y H.N
D-m-19Y

Date and Time display
JUN 12 1997 15:45.00.00
12 JUN 97 3:45 PM
06/12/97 15.45
12-JUN-1997

(cid:73)(cid:32) You can create up to 30 date field subtypes with preset formatting strings using the

Preferences menu option Change Date Formats. The date types are stored in the format
#DFORMS in the library file.

#FT

String variable used to specify the display format of a Short time field value. The
default value of #FT is 'H:N', but it can be assigned a new value using a subset of the
date formatting symbols:

H
h
N
S
s
A

Hour (0..23)
Hour (1..12)
Minutes
Seconds
Hundredths
AM/PM

The effect of different values of #FT can be seen from the following table, showing the
display of a fixed time, 15:45, for various values of #FT:

#FT
H:N
h N A
H:N.S.s

Time display
15:45
3 45 PM
15:45.00.00

#T

Read-only string variable which is set to the operating system time, that is, the value of
#T is updated from the system clock each time it is used in a format. #T is actually a
Date and time data type but is made to look like a Short time data type because its
formatting string is #FT. Thus dat(#T,#FDT) returns the full time and date.

