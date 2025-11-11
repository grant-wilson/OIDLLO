# SQL Server Data Type Mappings

## Omnis to SQL Server Mappings

### CHARACTER

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| national 0 | `VARCHAR(1)` |
| national 1 <= n <= 255 | `VARCHAR(n)` |
| national > 255 | `TEXT` |
| character 0 | `VARCHAR(1)` |
| character 1 <= n <= 255 | `VARCHAR(n)` |
| character > 255 | `TEXT` |

### DATE/TIME

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| short date 1900-1999 | `DATETIME` |
| short date 1980-2079 | `DATETIME` |
| short date 2000-2099 | `DATETIME` |
| short time | `DATETIME` |
| date time (#FDT) | `DATETIME` |

### NUMBER

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| short integer (0 to 255) | `TINYINT` |
| long integer | `INT` |
| short number 0dp | `INT` |
| short number 2dp | `FLOAT` |
| number floating dp | `FLOAT` |
| number 0dp | `FLOAT` |
| number 2dp | `FLOAT` |
| number 3dp | `FLOAT` |
| number 4dp | `FLOAT` |
| number 5dp | `FLOAT` |
| number 6dp | `FLOAT` |
| number 8dp | `FLOAT` |
| number 10dp | `FLOAT` |
| number 12dp | `FLOAT` |
| number 14dp | `FLOAT` |

### OTHER

| Omnis Data Type | Server Data Type |
|-----------------|------------------|
| boolean | `BIT` |
| sequence | `INT` |
| picture | `IMAGE` |
| binary | `IMAGE` |
| list | `IMAGE` |
| item reference | Not supported |

## SQL Server to Omnis Mappings

### CHARACTER

| Server Data Type | Describe Data Type | File Format Data Type |
|------------------|--------------------|-----------------------|
| `CHAR(n)` | `CHARACTER(n)` | character n |
| `VARCHAR(n)` | `CHARACTER(n)` | character n |
| `NCHAR(n)` | `CHARACTER(n)` | character n |
| `NVARCHAR(n)` | `CHARACTER(n)` | character n |
| `TEXT` | `CHARACTER` | character 32000 |

### DATE/TIME

| Server Data Type | Describe Data Type | File Format Data Type |
|------------------|--------------------|-----------------------|
| `DATE` | `DATETIME` | date time (#FDT) |
| `SMALLDATETIME` | `DATETIME` | date time (#FDT) |

### NUMBER

| Server Data Type | Describe Data Type | File Format Data Type |
|------------------|--------------------|-----------------------|
| `TINYINT` | `TINYINT` | short integer (0 to 255) |
| `SMALLINT` | `SMALLINT` | short number 0dp |
| `INT` | `INT` | long integer |
| `REAL` | `FLOAT` | number floating dp |
| `FLOAT` | `FLOAT` | number floating dp |
| `MONEY` | `NUMBER (4dp)` | number 4dp |
| `SMALLMONEY` | `NUMBER (4dp)` | number 4dp |

### OTHER

| Server Data Type | Describe Data Type | File Format Data Type |
|------------------|--------------------|-----------------------|
| `BIT` | `BOOLEAN` | boolean |
| `BINARY(n)` | `BINARY` | binary |
| `VARBINARY(n)` | `BINARY` | binary |