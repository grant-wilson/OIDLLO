# EDA/SQL

There is no EDA/SQL-to-Omnis data type mapping, since you cannot create tables using EDA/SQL.

## Data Type Mappings

### Omnis to Server Data Types

#### CHARACTER

| Omnis Data Type | Server Data Type |
|---|---|
| national <= 255 | CHAR(n) |
| national > 255 | CHAR(255)[trunc] |
| character <= 255 | CHAR(n) |
| character > 255 | CHAR(255)[trunc] |

#### DATE/TIME

| Omnis Data Type | Server Data Type |
|---|---|
| short date 1900-1999 | CHAR(30) |
| short date 1980-2079 | CHAR(30) |
| short date 2000-2099 | CHAR(30) |
| short time | CHAR(30) |
| date time (#FDT) | CHAR(30) |

#### NUMBER

| Omnis Data Type | Server Data Type |
|---|---|
| short integer (0 to 255) | INTEGER |
| long integer | Unknown |
| short number 0dp | INTEGER |
| short number 2dp | DOUBLE PRECISION |
| number floating dp | DOUBLE PRECISION |
| number 0dp | INTEGER |
| number 2dp | DOUBLE PRECISION |
| number 3dp | DOUBLE PRECISION |
| number 4dp | DOUBLE PRECISION |
| number 5dp | DOUBLE PRECISION |
| number 6dp | DOUBLE PRECISION |
| number 8dp | DOUBLE PRECISION |
| number 10dp | DOUBLE PRECISION |
| number 12dp | DOUBLE PRECISION |
| number 14dp | DOUBLE PRECISION |

#### OTHER

| Omnis Data Type | Server Data Type |
|---|---|
| boolean | CHAR(3) |
| sequence | INTEGER |
| picture | CHAR(255)[trunc] |
| binary | CHAR(255)[trunc] |
| list | CHAR(255)[trunc] |
| item reference | Unknown |

## Notes

**[trunc] types:** These types do not report a warning to Omnis when truncation occurs.

**INTEGER data types:** `INTEGER` data is a 32-bit signed int on most platforms, while `SMALLIT` is a 16-bit signed integer and `DOUBLE PRECISION` is a 64-bit float.