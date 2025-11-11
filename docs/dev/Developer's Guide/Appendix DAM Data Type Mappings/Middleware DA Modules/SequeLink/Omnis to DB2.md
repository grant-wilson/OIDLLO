# Omnis to DB2 Data Type Mapping

## CHARACTER

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| national ≤255 | VARCHAR |
| national >255 | LONG VARCHAR |
| character ≤255 | VARCHAR |
| character >255 | LONG VARCHAR |

## DATE/TIME

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| short date 1900-1999 | DATE |
| short date 1980-2079 | DATE |
| short date 2000-2099 | DATE |
| short time | TIME |
| date time (`#FDT`) | TIMESTAMP |

## NUMBER

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| short integer (0-255) | SMALLINT |
| long integer | INTEGER |
| short number 0dp | INTEGER |
| short number 2dp | NUMERIC(15,2) |
| number floating dp | DOUBLE PRECISION |
| number 0dp | NUMERIC(15,0) |
| number 2dp | NUMERIC(15,2) |
| number 3dp | NUMERIC(15,3) |
| number 4dp | NUMERIC(15,4) |
| number 5dp | NUMERIC(15,5) |
| number 6dp | NUMERIC(15,6) |
| number 8dp | NUMERIC(15,8) |
| number 10dp | NUMERIC(15,10) |
| number 12dp | NUMERIC(15,12) |
| number 14dp | NUMERIC(15,14) |

## OTHER

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| boolean | VARCHAR(5) |
| sequence | INTEGER |
| picture | LONG VARCHAR FOR BIT DATA |
| binary | LONG VARCHAR FOR BIT DATA |
| list | LONG VARCHAR FOR BIT DATA |