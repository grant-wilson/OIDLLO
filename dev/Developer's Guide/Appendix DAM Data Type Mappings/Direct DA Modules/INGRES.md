# INGRES Data Type Mappings

## Omnis to Server Data Type Mapping

### CHARACTER

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| national <= 255 | VARCHAR(n) |
| national > 255 | VARCHAR(n) |
| character <= 255 | VARCHAR(n) |
| character > 255 | VARCHAR(n) |

> **Note:** n must be less than or equal to 2000; otherwise, you will get a runtime error.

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

> **Note:** The INTEGER1 data type is signed; you should therefore use INTEGER2 to handle Omnis short integer values greater than 128.

### OTHER

| Omnis Data Type | Server Data Type |
|----------------|------------------|
| boolean | CHAR(5) |
| sequence | FLOAT |
| picture | VARCHAR(2000) |
| binary | VARCHAR(2000) |
| list | VARCHAR(2000) |
| item reference | VARCHAR(2000) |

## Server to Omnis Data Type Mapping

### CHARACTER

| Server Data Type | Describe Data Type | File Format Data Type |
|-----------------|-------------------|----------------------|
| CHAR(1-2000) | CHARACTER(N) | character(n) |
| Cn(n=1-2000) | CHARACTER(N) | character(n) |
| VARCHAR(1-2000) | CHARACTER(N) | character(n) |

### DATE/TIME

| Server Data Type | Describe Data Type | File Format Data Type |
|-----------------|-------------------|----------------------|
| DATE | DATETIME | date time (#FDT) |

### NUMBER

| Server Data Type | Describe Data Type | File Format Data Type |
|-----------------|-------------------|----------------------|
| INTEGER1 (1byte) | NUMBER (0 dps) | number 0dp |
| INTEGER4 (4bytes) | NUMBER (0 dps) | number 0dp |
| SMALLINT(2bytes) | NUMBER (0 dps) | number 0dp |
| FLOAT(4bytes) | NUMBER (0 dps) | number 0dp |
| FLOAT(8bytes) | NUMBER (0 dps) | number 0dp |