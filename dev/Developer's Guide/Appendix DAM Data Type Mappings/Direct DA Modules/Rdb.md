# Rdb Data Type Mapping

## Omnis to Server Data Type Mapping

### CHARACTER

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| national <= 255 | VARCHAR |
| national > 255 | VARCHAR |
| character <= 255 | VARCHAR |
| character > 255 | VARCHAR |

### DATE/TIME

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| short date 1900-1999 | DATE |
| short date 1980-2079 | DATE |
| short date 2000-2099 | DATE |
| short time | DATE |
| date time (#FDT) | DATE |

### NUMBER

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| short integer (0 to 255) | DECIMAL(16, 0) |
| long integer | DECIMAL(16, 0) |
| short number 0dp | DECIMAL(16, 0) |
| short number 2dp | DECIMAL(16, 2) |
| number float dp | DECIMAL(16, 24) |
| number 0dp | DECIMAL(16, 0) |
| number 2dp | DECIMAL(16, 2) |
| number 3dp | DECIMAL(16, 3) |
| number 4dp | DECIMAL(16, 4) |
| number 5dp | DECIMAL(16, 5) |
| number 6dp | DECIMAL(16, 6) |
| number 8dp | DECIMAL(16, 8) |
| number 10dp | DECIMAL(16, 10) |
| number 12dp | DECIMAL(16, 12) |
| number 14dp | DECIMAL(16, 14) |

### OTHER

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| boolean | VARCHAR(3) |
| sequence | DECIMAL(16, 0) |
| picture | LIST OF BYTE VARYING |
| binary | LIST OF BYTE VARYING |
| list | LIST OF BYTE VARYING |
| item reference | LIST OF BYTE VARYING |

> **Note:** Rdb TINYINT is signed; therefore, you should use long integer for values between -128 and -1. Rdb BIGINT is 8 bytes; therefore, you should use number floating dp for larger values, noting that some rounding errors may occur.

## Server to Omnis Data Type Mapping

### CHARACTER

| Server Data Type | Describe Data Type | File Format Data Type |
|-----------------|-------------------|----------------------|
| CHAR(1-2000) | CHARACTER | character |
| VARCHAR(1-2000) | CHARACTER | character |
| VARCHAR(1-2000) | CHARACTER | character |

### DATE/TIME

| Server Data Type | Describe Data Type | File Format Data Type |
|-----------------|-------------------|----------------------|
| DATE | DATETIME | date time (#FDT) |

### NUMBER

| Server Data Type | Describe Data Type | File Format Data Type |
|-----------------|-------------------|----------------------|
| TINYINT | NUMBER 0 DPS | number 0dp |
| SMALLINT | NUMBER 0 DPS | number 0dp |
| INTEGER | NUMBER 0 DPS | number 0dp |
| BIGINT | NUMBER 0 DPS | number 0dp |
| FLOAT | FLOAT | number floating dp |
| REAL | FLOAT | number floating dp |
| DOUBLE | FLOAT | number floating dp |

### OTHER

| Server Data Type | Describe Data Type | File Format Data Type |
|-----------------|-------------------|----------------------|
| LIST OF BYTE VARYING | BINARY | binary |