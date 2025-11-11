# Omnis to INGRES Data Type Mapping

## CHARACTER Data Types

| Omnis Data Type | Server Data Type |
|---|---|
| national ≤255 | VARCHAR |
| national >255 | VARCHAR |
| national 2100 | VARCHAR |
| character ≤255 | VARCHAR |
| character >255 | VARCHAR |
| character 2100 | VARCHAR |

## DATE/TIME Data Types

| Omnis Data Type | Server Data Type |
|---|---|
| short date 1900 - 1999 | DATE |
| short date 1980 - 2079 | DATE |
| short date 2000 - 2099 | DATE |
| short time | DATE |
| date time (`#FDT`) | DATE |

## NUMBER Data Types

| Omnis Data Type | Server Data Type |
|---|---|
| short integer (0-255) | INTEGER2 |
| long integer | INTEGER4 |
| short number 0dp | INTEGER2 |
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

## OTHER Data Types

| Omnis Data Type | Server Data Type |
|---|---|
| boolean | CHAR(5) |
| sequence | INTEGER4 |
| picture | VARCHAR(2000) |
| binary | VARCHAR(2000) |
| list | VARCHAR(2000) |
| item reference | VARCHAR(2000) |