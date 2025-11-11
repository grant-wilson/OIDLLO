# DAL SQL Server to Omnis

## Data Type Mapping

| Server Data Type | Describe Data Type | File Format Data Type |
|------------------|-------------------|----------------------|
| **CHARACTER** | | |
| `CHAR(255)` | Character | character |
| `VARCHAR(VAR 255)` | Character | character |
| `TEXT(2,147,483,647 CHAR)` | Unknown | character |
| **DATE/TIME** | | |
| `DATETIME` | Datetime | date time (`#FDT`) |
| `SMALLDATETIME` | Datetime | date time (`#FDT`) |
| **NUMBER** | | |
| `TINYINT(0-255)` | Number | number floating dp |
| `SMALLINT` | Number | number floating dp |
| `INT` | Number | number floating dp |
| `REAL (4bytes)` | Unknown | number 0dp |
| `FLOAT(8bytes)` | Number | number floating dp |
| `SMALLMONEY` | Number(2) | number 2dp |
| `MONEY` | Number(2) | number 2dp |
| **OTHER** | | |
| `BIT` | Boolean | boolean |
| `IMAGE (2,147,483,647 binary)` | Unknown | character |
| `BINARY (fixed 255)` | Binary | binary |
| `VARBINARY (var 255 bit)` | Binary | binary |
| `TIMESTAMP` | Unknown | Unknown |