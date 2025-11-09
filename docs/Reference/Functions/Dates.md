# Date Functions

The date functions operate on datestrings to return date values or strings representing some part of a date. A datestring is a string recognizable as a date using a date format. `#FD` controls the default date format, and the setting of this depends on the language version of Omnis you are using. For example, European versions of Omnis recognize `'21/1/97'` as the date January 21, 1997; American versions will recognize `'1/21/97'` as that date.

Functions in this category: `dat()` `dtm()` `dim()` `dtw()` `dtcy()` `dty()` `dtd()`

## dat()

**Syntax:**
```omnis
dat(datestring|number[,dateformat])
```

Converts a datestring or number to a date value using a second optional argument, a dateformat string. The date formatting string can be composed of the following symbols:

- `Y` - Year (89)
- `y` - Year (1989)
- `C` - Century (19)
- `M` - Month (06)
- `m` - Month (JUN)
- `n` - Month (June)
- `D` - Day (12)
- `d` - Day (12th)
- `W` - Day of week (5)
- `w` - Day of week (Friday)
- `V` - Short day of week (Fri)
- `E` - Day of year (1â€“366)
- `G` - Week of year (1â€“52)
- `F` - Week of month (1â€“6)

If the second argument is not specified, the first argument is evaluated using `#FD`.

**Examples:**
```omnis
dat('June 7th, 97')  ;; returns '7 JUN 97' if #FD = 'D m Y'
dat('July 8th, 1997','MDY')  ;; returns '070897'
dat(91,'w, d n, y')  ;; returns 'Monday, 1st April, 1901' i.e. the 91st day of the year 1901
```

## dim()

**Syntax:**
```omnis
dim(datestring,number)
```

Increments a datestring by a number of months. Months containing different numbers of days are accounted for. For example, Jan 31 96 increased by one month gives Feb 29 96, but beware, Feb 29 96 decreased by one month (using a negative value) gives Jan 29 96, not Jan 31 96.

**Examples:**
```omnis
dim(dat('4/23/95'),15)  ;; returns 'JUL 23 96' if #FD = 'm D Y'
dim(dat('2/29/96'),-1)  ;; returns 'JAN 29 96' if #FD = 'm D Y'
```

## dtcy()

**Syntax:**
```omnis
dtcy(datestring)
```

Returns the year and century of a datestring as a string.

**Examples:**
```omnis
dtcy(#D)  ;; returns '1994'
dtcy('12 06 96')  ;; returns '1996'
```

## dtd()

**Syntax:**
```omnis
dtd(datestring)
```

Returns the day part of a datestring as a string unless it is part of a calculation when it is returned as a number.

**Examples:**
```omnis
dtd(dat('Jul 21 97'))  ;; returns '21st'
con(dtd(dat('Jul 21 97')),' day')  ;; returns '21st day'
dtd(dat('Jul 21 97')) + 20  ;; returns 41
```

## dtm()

**Syntax:**
```omnis
dtm(datestring)
```

Returns the month part of a datestring as a string unless it is part of a calculation when it is returned as a number.

**Examples:**
```omnis
dtm(dat('Apr 16 1997'))  ;; returns 'April'
dtm(dat('Jul 21 97')) + 20  ;; returns 27
dtm(dat(dat('Jul 21 97')+20))  ;; returns 'August'
```

## dtw()

**Syntax:**
```omnis
dtw(datestring)
```

Returns the day of the week of a datestring as a string unless it is part of a calculation when it is returned as a number.

**Examples:**
```omnis
dtw(dat('Jun 9 1951'))  ;; returns 'Saturday'
dtw(dat('Jul 21 97')) + 20  ;; returns 21
dtw(dat(dat('Jul 21 97')+20))  ;; returns 'Sunday'
```

## dty()

**Syntax:**
```omnis
dty(datestring)
```

Returns the year part of a datestring as a string unless it is part of a calculation when it is returned as a number. The string representation of the year part of a date is the set of numeric characters representing the year, that is, 00, 01, 02, 03, and so on, while the numeric representation is the number of years since the start of the century.

**Examples:**
```omnis
dty(dat('16 Apr 97'))  ;; returns '97'
dty(dat('Jul 12 97')) + 20  ;; returns 117
```