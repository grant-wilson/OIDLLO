# INFORMIX

## Omnis to INFORMIX Data Type Mapping

### CHARACTER

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| national, character < 32767 | CHAR (Informix OnLine) |
| national, character => 32767 | TEXT (Informix OnLine) |
| national, character < 32511 | CHAR (Informix SE) |
| national, character >= 32511 | Not supported (Informix SE) |

### DATE/TIME

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| short date 1900 - 1999 | DATE |
| short date 1980 - 2079 | DATE |
| short date 2000 - 2099 | DATE |
| short time | DATETIME HOUR TO MINUTE |
| date time (#FDT) | DATETIME YEAR TO FRACTION |

### NUMBER

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| short integer (0-255) | SMALLINT |
| long integer | INTEGER |
| short number 0dp | DECIMAL(15,0) |
| short number 2dp | DECIMAL(15,2) |
| number floating dp | FLOAT |
| number 0dp | DECIMAL(15,0) |
| number 2dp | DECIMAL(15,2) |
| number 3dp | DECIMAL(15,3) |
| number 4dp | DECIMAL(15,4) |
| number 5dp | DECIMAL(15,5) |
| number 6dp | DECIMAL(15,6) |
| number 8dp | DECIMAL(15,8) |
| number 10dp | DECIMAL(15,10) |
| number 12dp | DECIMAL(15,12) |
| number 14dp | DECIMAL(15,14) |

### OTHER

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| boolean | CHAR(5) |
| sequence | SERIAL |
| picture | BYTE |
| binary | BYTE |
| list | BYTE |