# ODBC

ODBC has a single data type mapping each way, since it has a standard set of types rather than passing through the types of the underlying server DBMS.

## Omnis to Server Data Type Mapping

### CHARACTER

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| national <= 255 | VARCHAR |
| national > 255 | VARCHAR |
| character <= 255 | VARCHAR |
| character > 255 | VARCHAR |

### DATE/TIME

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| short date 1900-1999 | DATE |
| short date 1980-2079 | DATE |
| short date 2000-2099 | DATE |
| short time | TIME |
| date time (#FDT) | TIMESTAMP |

### NUMBER

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| short integer (0 to 255) | SMALLINT |
| long integer | INTEGER |
| short number 0dp | NUMERIC(9, 0) |
| short number 2dp | NUMERIC(9, 2) |
| number floating dp | DOUBLE PRECISION |
| number 0dp | NUMERIC(15, 0) |
| number 2dp | NUMERIC(15, 2) |
| number 3dp | NUMERIC(15, 3) |
| number 4dp | NUMERIC(15, 4) |
| number 5dp | NUMERIC(15, 5) |
| number 6dp | NUMERIC(15, 6) |
| number 8dp | NUMERIC(15, 8) |
| number 10dp | NUMERIC(15, 10) |
| number 12dp | NUMERIC(15, 12) |
| number 14dp | NUMERIC(15, 14) |

### OTHER

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| boolean | SMALLINT |
| sequence | INTEGER |
| picture | VARBINARY(32000) |
| binary | VARBINARY(32000) |
| list | VARBINARY(32000) |
| item reference | VARBINARY(32000) |

## Server to Omnis Data Type Mapping

### CHARACTER

| Server Data Type | Describe Data Type | File Format Data Type |
|------------------|--------------------|-----------------------|
| CHAR | Character | character |
| VARCHAR | Character | character |
| CHAR FBD | Character(16000) | character(16000) |
| VARCHAR FBD | Character(16000) | character(16000) |

### DATE/TIME

| Server Data Type | Describe Data Type | File Format Data Type |
|------------------|--------------------|-----------------------|
| DATE | Short date | date |
| TIME | Short time | time |
| TIMESTAMP | Date and time (#FDT) | date and time (#FDT) |

### NUMBER

| Server Data Type | Describe Data Type | File Format Data Type |
|------------------|--------------------|-----------------------|
| INTEGER | Int | long integer |
| SMALLINT | Smallint | short number |
| FLOAT | Float | number floating dp |
| REAL | Float | number floating dp |
| DOUBLE PRECISION | Float | number floating dp |
| DECIMAL(10, 0) | Number(10, 0) | number 0dp |
| DECIMAL(10, 5) | Number(10, 5) | number 5dp |
| NUMBER(10, 0) | Number(10, 0) | number 0dp |
| NUMBER(10, 5) | Number(10, 5) | number 5dp |