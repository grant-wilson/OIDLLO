# Date External Functions

Extended date functions return date information relative to a specified date, such as the date of the previous day, the date of the end of the quarter, the first day of the week, and so on. These functions use a datepart constant to specify what part of a date to add, diff, return, and so on.

Before using these functions in calculations involving quarters, you must set the fiscal year end using the `setfye()` function. Similarly, before using these functions in calculations involving days of the week, you must set the start day of the week using the `setws()` function. All the datepart constants are listed in the Field names window.

**Functions in this category:** `dadd()`, `ddiff()`, `dname()`, `dpart()`, `fday()`, `lday()`, `nday()`, `pday()`, `getfye()`, `setfye()`, `getws()`, `setws()`

## dadd()

**Syntax:**
```omnis
dadd(datepart, number, date)
```

Adds a number of date parts to a date, for example, a number of days, months, or quarters. The `number` is interpreted as the number of date or time parts or units specified by a datepart constant. 

The `number` argument must be an integer when specifying `datepart` as `kYear`, `kMonth`, `kWeek`, `kQuarter`, or `kCentiSecond` (the fractional part of a number is ignored). Fractions can be used for the other date parts.

The datepart constants that can be used are: `kYear`, `kMonth`, `kWeek`, `kQuarter`, `kDay`, `kHour`, `kMinute`, `kSecond`, `kCentiSecond`

**Examples:**
```omnis
; examples assume #DT is June 9, 1994
dadd(kDay,3,#DT)      ;; returns June 12, 1994
                      ;; that is, 3 days are added
dadd(kWeek,1.2,#DT)   ;; returns June 16, 1994
                      ;; that is, one week is added, the fraction is ignored
```

## ddiff()

**Syntax:**
```omnis
ddiff(datepart, date1, date2)
```

Returns the difference between two dates, `date1` and `date2`, in the units specified by a datepart constant. The specified dates are included in the evaluation. 

When you specify one of the day of the week constants (`kSunday` thru `kSaturday`) as the `datepart` argument, you get the number of occurrences of that day between the two dates.

The datepart constants that can be used are: `kYear`, `kMonth`, `kWeek`, `kQuarter`, `kDay`, `kSunday` thru `kSaturday`, `kHour`, `kMinute`, `kSecond`, `kCentiSecond`

**Examples:**
```omnis
; assumes #DT is June 9, 1994
ddiff(kDay,"5/9/94",#DT)  ;; returns 31, the number of days
                          ;; between the two dates
```

## dname()

**Syntax:**
```omnis
dname(datepart, date)
```

Returns the name of the day or month of a specified date. The `datepart` constant can be `kMonth` or `kDay`.

**Examples:**
```omnis
; assumes #DT is June 9, 1994
dname(kMonth,#DT)  ;; returns June
```

## dpart()

**Syntax:**
```omnis
dpart(datepart, date)
```

Returns a number that represents a part of the specified date depending on the datepart constant used. This is useful when you want to know the week number (that is, the week of the year; use `kWeek`), the day of the year, the day of the week, and so on.

The datepart constants that can be used are: `kYear`, `kMonth`, `kWeek`, `kDayofYear`, `kQuarter`, `kMonthofQuarter`, `kWeekofQuarter`, `kDayofQuarter`, `kWeekofMonth`, `kDay`, `kDayofWeek`, `kHour`, `kMinute`, `kSecond`, `kCentiSecond`

**Examples:**
```omnis
; the following assume #DT is June 9, 1994
dpart(kWeek,#DT)   ;; returns 23 (the week number)
dpart(kMonth,#DT)  ;; returns 6
```

## fday()

**Syntax:**
```omnis
fday(datepart, date)
```

Returns the date of the first day of the year, month, week, or quarter in which the specified date falls. The period is specified using one of the following datepart constants: `kYear`, `kQuarter`, `kMonth`, `kWeek`

**Examples:**
```omnis
fday(kWeek,#DT)    ;; returns June 6, 1994 if the start of
                   ;; the week is set to kMonday
fday(kQuarter,#DT) ;; returns April 1, 1994, that is, the
                   ;; first day of the quarter in which #DT (June 9, 1994) falls
```

## lday()

**Syntax:**
```omnis
lday(datepart, date)
```

Returns the date of the last day of the year, month, week, or quarter in which the specified date falls. The period is specified using one of the following datepart constants: `kYear`, `kQuarter`, `kMonth`, `kWeek`

**Examples:**
```omnis
; the following assume #DT is June 9, 1994
lday(kWeek,#DT)   ;; returns June 12, 1994 if the start of
                  ;; the week is set to kMonday
lday(kMonth,#DT)  ;; returns June 30, 1994, that is the
                  ;; last day of the month
```

## nday()

**Syntax:**
```omnis
nday(datepart, date)
```

Returns the date of the day after the specified date when the `datepart` constant is set to `kDay`. However, if one of the day of the week constants is used, this function returns the date of that day of the week following the specified date.

The datepart constants that can be used are: `kDay`, `kSunday`, `kMonday`, `kTuesday`, `kWednesday`, `kThursday`, `kFriday`, `kSaturday`

**Examples:**
```omnis
; the following assume #DT is June 9, 1994 which is a Thursday
nday(kDay,#DT)      ;; returns June 10, 1994
nday(kTuesday,#DT)  ;; returns June 14, 1994 which is the
                    ;; next Tuesday after #DT
```

## pday()

**Syntax:**
```omnis
pday(datepart, date)
```

Returns the date of the day before the specified date when the `datepart` constant is set to `kDay`. However, if one of the day of the week constants is used, this function returns the date of that day of the week preceding the specified date.

The datepart constants that can be used are: `kDay`, `kSunday`, `kMonday`, `kTuesday`, `kWednesday`, `kThursday`, `kFriday`, `kSaturday`

**Examples:**
```omnis
; the following assume #DT is June 9, 1994, a Thursday
pday(kDay,#DT)      ;; returns June 8, 1994
pday(kTuesday,#DT)  ;; returns June 7, 1994 which is the
                    ;; Tuesday before #DT
```

## getfye()

**Syntax:**
```omnis
getfye()
```

Returns the end date of the current fiscal year.

## setfye()

**Syntax:**
```omnis
setfye(date)
```

Sets the date of the fiscal year end. The `date` does not have to be in the current year. This setting affects all other date functions that involve quarters. It returns the previous value so that it can be saved for later use.

## getws()

**Syntax:**
```omnis
getws()
```

Returns the day of the week which is set as the beginning of the week. The day of the week is returned as one of the datepart constants: `kSunday`, `kMonday`, `kTuesday`, `kWednesday`, `kThursday`, `kFriday`, `kSaturday`

## setws()

**Syntax:**
```omnis
setws(datepart)
```

Sets the day of the week which is to be the beginning of the week, specified using one of the day of the week datepart constants. It returns the previous value so that it can be saved for later use. If the `datepart` is invalid, this function still returns the week start but does not change it.

The datepart constants that can be used are: `kSunday`, `kMonday`, `kTuesday`, `kWednesday`, `kThursday`, `kFriday`, `kSaturday`