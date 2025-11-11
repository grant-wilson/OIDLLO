# Oracle Data Type Mappings

## Omnis to Oracle Server Data Types

### CHARACTER

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| national <= 255 | VARCHAR(n) |
| national > 255 | VARCHAR(n) |
| national 2100 | LONG |
| character <= 255 | VARCHAR(n) |
| character > 255 | VARCHAR(n) |
| character 2100 | LONG |

### DATE/TIME

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| short date 1900-1999 | DATE |
| short date 1980-2079 | DATE |
| short date 2000-2099 | DATE |
| short time | DATE |
| date time (#FDT) | DATE |

### NUMBER

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| short integer (0 to 255) | NUMBER(3, 0) |
| long integer | NUMBER(11, 0) |
| short number 0dp | NUMBER(10, 0) |
| short number 2dp | NUMBER(10, 2) |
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

### OTHER

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| boolean | VARCHAR2(3) |
| sequence | NUMBER(11, 0) |
| picture | LONG RAW |
| binary | LONG RAW |
| list | LONG RAW |
| item reference | LONG RAW |

## Oracle Server to Omnis File Format

### CHARACTER

| Server Data Type | Describe Data Type | File Format Data Type |
|------------------|--------------------|-----------------------|
| CHAR | Char | character |
| VARCHAR2 | Character | character |
| LONG | Long | character |
| RAW | Binary | binary |
| LONG RAW | Picture | picture |

### DATE/TIME

| Server Data Type | Describe Data Type | File Format Data Type |
|------------------|--------------------|-----------------------|
| DATE | Datetime | date time (#FDT) |

### NUMBER

| Server Data Type | Describe Data Type | File Format Data Type |
|------------------|--------------------|-----------------------|
| NUMBER | Number(10,14) | number floating dp |
| NUMBER(10) | Number(10,14) | number floating dp |
| NUMBER(10, 8) | Number(10,14) | number floating dp |
| NUMBER(18) | Number(10,14) | number floating dp |
| NUMBER(16, 15) | Number(10,14) | number floating dp |
| NUMBER(18, 15) | Number(10,14) | number floating dp |
| FLOAT | Number(10,14) | number floating dp |
| FLOAT(30) | Number(10,14) | number floating dp |