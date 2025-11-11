# Omnis to Informix-SE Data Type Mapping

## CHARACTER Data Types

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| national ≤255 | CHAR |
| national >255 | CHAR |
| character ≤255 | CHAR |
| character >255 | CHAR |

## DATE/TIME Data Types

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| short date 1900-1999 | DATETIME YEAR TO FRACTION |
| short date 1980-2079 | DATETIME YEAR TO FRACTION |
| short date 2000-2099 | DATETIME YEAR TO FRACTION |
| short time | DATETIME |
| date time (`#fdt`) | DATETIME YEAR TO FRACTION |

## NUMBER Data Types

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| short integer (0-255) | SMALLINT |
| long integer | INTEGER |
| short number 0dp | INTEGER |
| short number 2dp | DECIMAL(16,2) |
| number floating dp | FLOAT |
| number 0dp | DECIMAL(16,0) |
| number 2dp | DECIMAL(16,2) |
| number 3dp | DECIMAL(16,3) |
| number 4dp | DECIMAL(16,4) |
| number 5dp | DECIMAL(16,5) |
| number 6dp | DECIMAL(16,6) |
| number 8dp | DECIMAL(16,8) |
| number 10dp | DECIMAL(16,10) |
| number 12dp | DECIMAL(16,12) |
| number 14dp | DECIMAL(16,14) |

## OTHER Data Types

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| boolean | CHAR(5) |
| sequence | INTEGER |
| picture | CHAR(32511) |
| binary | CHAR(32511) |
| list | CHAR(32511) |