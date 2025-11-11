# Omnis to SYBASE Data Type Mapping

## CHARACTER Data Types

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| national ≤255 | VARCHAR |
| national >255 | TEXT |
| national 2100 | TEXT |
| character ≤255 | VARCHAR |
| character >255 | TEXT |
| character 2100 | TEXT |

## DATE/TIME Data Types

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| short date 1900 - 1999 | DATETIME |
| short date 1980 - 2079 | DATETIME |
| short date 2000 - 2099 | DATETIME |
| short time | DATETIME |
| date time (`#FDT`) | DATETIME |

## NUMBER Data Types

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| short integer (0-255) | TINYINT |
| long integer | INT |
| short number 0dp | INT |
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
|-----------------|------------------|
| boolean | BIT |
| sequence | INT |
| picture | IMAGE |
| binary | IMAGE |
| list | IMAGE |