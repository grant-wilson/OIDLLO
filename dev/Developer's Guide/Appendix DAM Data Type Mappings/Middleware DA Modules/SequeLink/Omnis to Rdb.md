# Omnis to Rdb Data Type Mapping

## CHARACTER Data Types

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| national ≤255 | VARCHAR |
| national >255 | LONG VARCHAR |
| character ≤255 | VARCHAR |
| character >255 | LONG VARCHAR |

## DATE/TIME Data Types

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| short date 1900-1999 | DATE |
| short date 1980-2079 | DATE |
| short date 2000-2099 | DATE |
| short time | DATE |
| date time (`#FDT`) | DATE |

## NUMBER Data Types

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| short integer (0-255) | SMALLINT |
| long integer | INTEGER |
| short number 0dp | INTEGER |
| short number 2dp | NUMERIC (16,2) |
| number floating dp | FLOAT |
| number 0dp | NUMERIC (16,0) |
| number 2dp | NUMERIC (16,2) |
| number 3dp | NUMERIC (16,3) |
| number 4dp | NUMERIC (16,4) |
| number 5dp | NUMERIC (16,5) |
| number 6dp | NUMERIC (16,6) |
| number 8dp | NUMERIC (16,8) |
| number 10dp | NUMERIC (16,10) |
| number 12dp | NUMERIC (16,12) |
| number 14dp | NUMERIC (16,14) |

## OTHER Data Types

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| boolean | VARCHAR(5) |
| sequence | INTEGER |
| picture | LIST OF BYTE VARYING |
| binary | LIST OF BYTE VARYING |
| list | LIST OF BYTE VARYING |