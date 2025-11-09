# Dates and Times

## System Variables

### `#D`

Read-only string variable which is set to the operating system date when Omnis starts, and changed during the operation of Omnis only if the system date is changed using the control panel. `#D` is actually a Date and time data type but is made to look like a Short date because its formatting string is `#FD`. Thus, `dat(#D,#FDT)` returns the full date and time.

### `#T`

Read-only string variable which is set to the operating system time, that is, the value of `#T` is updated from the system clock each time it is used in a format. `#T` is actually a Date and time data type but is made to look like a Short time data type because its formatting string is `#FT`. Thus `dat(#T,#FDT)` returns the full time and date.

## Date and Time Formatting Variables

The display of all date and time variables is controlled by the date and time formatting variables. `#FD` is the date format string which is used to display short dates, `#FT` is the date format string which is used to display short times, and `#FDT` is the default date format string which is used to display long dates.

You can set the format of the date and time formatting variables using a number of special characters which denote the different parts of a date or time. For example, `Y` represents the year part of a date, `M` represents the month, `H` represents the hour, `S` represents seconds, and so on. Also, there are options to display the hour in 24 or 12 hour format with an AM/PM position. All other parts of a date string are unchanged by the date formatting variables (for example, colon used as a date separator). The Date codes item in the Field names window contains a list of all the special date formatting characters. Note that `N` is the character for displaying minutes (`M` and `m` having been reserved for the month).

The numeric value of a date or time variable in a calculation depends on the date format string for that variable. If a variable has the date format `H:N` it has a numeric value equal to a number of minutes, but if it has the date format `H:N:S` it has a numeric value equal to a number of seconds. Addition and subtraction involving two date/times cause the numeric value of each to be adjusted so that the two values are based on a common denominator.

### `#FD`

String variable used to specify the display format of a Short date field value. The default value of `#FD` depends on the language version of Omnis you are using. For example, European versions of Omnis set `#FD` to `D m Y`, but it can be assigned a new value using a subset of the date formatting symbols:

| Symbol | Description |
|--------|-------------|
| `Y` | Year (89) |
| `y` | Year (1989) |
| `C` | Century (19) |
| `M` | Month (06) |
| `m` | Month (JUN) |
| `n` | Month (June) |
| `D` | Day (12) |
| `d` | Day (12th) |
| `W` | Day of week (5) |
| `w` | Day of week (Friday) |
| `V` | Short day of week (Fri) |
| `E` | Day of year (1â€“366) |
| `G` | Week of year (1â€“52) |
| `F` | Week of month (1â€“6) |

The effect of different values of `#FD` can be seen from the following table, showing the display of a fixed date, JUN 12 97, for various values of `#FD`:

| `#FD` | Date display |
|-------|--------------|
| `m D CY` | JUN 12 1997 |
| `M/D/Y` | 06/12/97 |
| `MDY` | 061297 |
| `D-m-y` | 12-JUN-1997 |

### `#FDT`

String variable used to specify the display format of a Long date data type, that is, a Date and time field value.

The default value of `#FDT` depends on the language version of Omnis you are using. For example, European versions of Omnis set `#FDT` to `D m Y  H:N:S`, but it can be assigned a new value using the following date formatting symbols:

| Symbol | Description |
|--------|-------------|
| `Y` | Year (89) |
| `y` | Year (1989) |
| `C` | Century (19) |
| `M` | Month (06) |
| `m` | Month (JUN) |
| `n` | Month (June) |
| `D` | Day (12) |
| `d` | Day (12th) |
| `W` | Day of week (5) |
| `w` | Day of week (Friday) |
| `H` | Hour (0..23) |
| `h` | Hour (1..12) |
| `N` | Minutes |
| `S` | Seconds |
| `s` | Hundredths |
| `A` | AM/PM |
| `V` | Short day of week (Fri) |
| `E` | Day of year (1â€“366) |
| `G` | Week of year (1â€“52) |
| `F` | Week of month (1â€“6) |

The Field names list (displayed by pressing F9 in Windows or Cmnd-9 on the Macintosh) contains a list of the codes as given above.

The effect of different values of `#FDT` can be seen from the following table, showing the display of a fixed date JUN 12 97, at a fixed time 15:45:

| `#FDT` | Date and Time display |
|--------|----------------------|
| `m D CY H:N.S.s` | JUN 12 1997 15:45.00.00 |
| `D m Y H:N A` | 12 JUN 97 3:45 PM |
| `M/D/Y H.N` | 06/12/97 15.45 |
| `D-m-19Y` | 12-JUN-1997 |

> **Note:** You can create up to 30 date field subtypes with preset formatting strings using the Preferences menu option Change Date Formats. The date types are stored in the format `#DFORMS` in the library file.

### `#FT`

String variable used to specify the display format of a Short time field value. The default value of `#FT` is `H:N`, but it can be assigned a new value using a subset of the date formatting symbols:

| Symbol | Description |
|--------|-------------|
| `H` | Hour (0..23) |
| `h` | Hour (1..12) |
| `N` | Minutes |
| `S` | Seconds |
| `s` | Hundredths |
| `A` | AM/PM |

The effect of different values of `#FT` can be seen from the following table, showing the display of a fixed time, 15:45, for various values of `#FT`:

| `#FT` | Time display |
|-------|--------------|
| `H:N` | 15:45 |
| `h N A` | 3 45 PM |
| `H:N.S.s` | 15:45.00.00 |