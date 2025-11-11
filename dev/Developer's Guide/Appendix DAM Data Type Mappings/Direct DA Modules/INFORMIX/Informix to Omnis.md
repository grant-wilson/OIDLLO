# Informix to Omnis Data Type Mapping

## Server Data Type to Omnis Mapping

| Server Data Type | Describe Data Type | File Format Data Type | Omnis Data Type |
|------------------|--------------------|-----------------------|-----------------|
| **CHARACTER** | | | |
| `SQLCHAR` | CHAR | CHAR | national |
| `SQLVCHAR` | CHAR | CHAR | national |
| **DATE/TIME** | | | |
| `SQLDATE` | DATE | DATE | short date 1980-2079 |
| `SQLDTIME` | DATETIME | DATETIME | date time (#FDT) |
| **NUMBER** | | | |
| `SQLSMINT` | INT | INT | integer |
| `SQLINT` | INT | INT | integer |
| `SQLINTERVAL` | NUMBER | NUMBER | number 0dp |
| `SQLSERIAL` | NUMBER | NUMBER | number 0dp |
| `SQLMONEY` | NUMBER | NUMBER | number 4dp |
| `SQLDECIMAL` | NUMBER | NUMBER | number dp |
| `SQLFLOAT` | FLOAT | FLOAT | number 24dp |
| `SQLSMFLOAT` | FLOAT | FLOAT | number 24dp |
| **OTHER** | | | |
| `SQLTEXT` | LONG | LONG | national |
| `SQLBYTES` | PICTURE | PICTURE | picture |
| `SQLNULL` | UNKNOWN | UNKNOWN | national |