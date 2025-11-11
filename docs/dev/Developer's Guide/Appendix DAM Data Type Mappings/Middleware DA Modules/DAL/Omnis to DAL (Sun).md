# Omnis to DAL (Sun) Data Type Mapping

## CHARACTER

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| national <= 255 | VARCHAR |
| national > 255 | TEXT |
| national 2100 | TEXT |
| character <= 255 | LONGCHAR |
| character > 255 | LONGCHAR |
| character 2100 | LONGCHAR |

## DATE/TIME

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| short date 1900-1999 | DATETIME |
| short date 1980-2079 | DATETIME |
| short date 2000-2099 | DATETIME |
| short time | DATETIME |
| date time (#FDT) | DATETIME |

## NUMBER

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| short integer (0 to 255) | FLOAT |
| long integer | FLOAT |
| short number 0dp | FLOAT |
| short number 2dp | FLOAT |
| number floating dp | FLOAT |
| number 0dp | FLOAT |
| number 2dp | FLOAT |
| number 3dp | FLOAT |
| number 4dp | FLOAT |
| number 5dp | FLOAT |
| number 6dp | FLOAT |
| number 8dp | FLOAT |
| number 10dp | FLOAT |
| number 12dp | FLOAT |
| number 14dp | FLOAT |

## OTHER

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| boolean | BIT |
| sequence | FLOAT |
| picture | IMAGE |
| binary | IMAGE |
| item reference | IMAGE |