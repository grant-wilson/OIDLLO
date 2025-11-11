# Omnis to DAL Data Type Mapping

## CHARACTER

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| national <= 255 | VARCHAR |
| national > 255 | LONGCHAR |
| national 2100 | LONGCHAR |
| character <= 255 | VARCHAR |
| character > 255 | LONGCHAR |
| character 2100 | LONGCHAR |

## DATE/TIME

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| short date 1900-1999 | DATE |
| short date 1980-2079 | DATE |
| short date 2000-2099 | DATE |
| short time | DATE |
| date time (#FDT) | DATE |

## NUMBER

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| short integer (0 to 255) | NUMBER(16, 0) |
| long integer | NUMBER(16, 0) |
| short number 0dp | NUMBER(16, 0) |
| short number 2dp | NUMBER(16, 0) |
| number floating dp | FLOAT |
| number 0dp | NUMBER(16, 0) |
| number 2dp | NUMBER(16, 2) |
| number 3dp | NUMBER(16, 3) |
| number 4dp | NUMBER(16, 4) |
| number 5dp | NUMBER(16, 5) |
| number 6dp | NUMBER(16, 6) |
| number 8dp | NUMBER(16, 8) |
| number 10dp | NUMBER(16, 10) |
| number 12dp | NUMBER(16, 12) |
| number 14dp | NUMBER(16, 14) |

## OTHER

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| boolean | BOOLEAN |
| sequence | NUMBER(16, 0) |
| picture | LBIN |
| binary | LBIN |
| list | LBIN |
| item reference | LBIN |