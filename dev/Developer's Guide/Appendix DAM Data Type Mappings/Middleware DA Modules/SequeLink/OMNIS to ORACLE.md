# Omnis to Oracle Data Type Mapping

## Character Data Types

| Omnis Data Type | Server Data Type |
|---|---|
| national <=255 | VARCHAR |
| national >255 | LONG VARCHAR |
| national 2100 | LONG VARCHAR |
| character <=255 | VARCHAR |
| character >255 | LONG VARCHAR |
| character 2100 | LONG VARCHAR |

## Date/Time Data Types

| Omnis Data Type | Server Data Type |
|---|---|
| short date 1900 - 1999 | DATE |
| short date 1980 - 2079 | DATE |
| short date 2000 - 2099 | DATE |
| short time | DATE |
| date time (#FDT) | DATE |

## Number Data Types

| Omnis Data Type | Server Data Type |
|---|---|
| short integer (0-255) | SMALLINT |
| long integer | INTEGER |
| short number 0dp | INTEGER |
| short number 2dp | NUMBER(18,2) |
| number floating dp | FLOAT |
| number 0dp | NUMBER(18,0) |
| number 2dp | NUMBER(18,2) |
| number 3dp | NUMBER(18,3) |
| number 4dp | NUMBER(18,4) |
| number 5dp | NUMBER(18,5) |
| number 6dp | NUMBER(18,6) |
| number 8dp | NUMBER(18,8) |
| number 10dp | NUMBER(18,10) |
| number 12dp | NUMBER(18,12) |
| number 14dp | NUMBER(18,14) |

## Other Data Types

| Omnis Data Type | Server Data Type |
|---|---|
| boolean | VARCHAR(5) |
| sequence | INTEGER |
| picture | LONG RAW |
| binary | LONG RAW |
| list | LONG RAW |