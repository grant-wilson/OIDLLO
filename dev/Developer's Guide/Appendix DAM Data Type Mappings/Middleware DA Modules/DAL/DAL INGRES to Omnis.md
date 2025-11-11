# Data Type Mapping

## DAL INGRES to Omnis

### Server Data Types

| Server Data Type | Omnis Data Type | File Format Data Type |
|-----------------|-----------------|----------------------|
| **CHARACTER Types** | | |
| CHARACTER | Character | character |
| CHAR(1-2000) | Character | character |
| Cn(n=1-2000) | Character | character |
| VARCHAR(1-2000) | Character | character |
| TEXT(1-2000) | Character | character |
| **DATE/TIME Types** | | |
| DATE | Datetime | date time (#FDT) |
| **NUMBER Types** | | |
| INTEGER1 (1 byte) | Number | number 0dp |
| INTEGER4 (4 bytes) | Number | number 0dp |
| SMALLINT (2 bytes) | Number | number 0dp |
| FLOAT (4 bytes) | Number | number floating dp |
| FLOAT (8 bytes) | Number (2) | number 2dp |