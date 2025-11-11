# IBM to Omnis

This table details both the AS/400 data types and the DB2 data types.

## Data Type Mapping

| Server Data Type | Describe Data Type | File Format Data Type |
|------------------|--------------------|-----------------------|
| **CHARACTER** | | |
| CHAR | CHARACTER | character |
| VARCHAR | CHARACTER | character |
| GRAPHIC | CHARACTER | character |
| VARG | CHARACTER | character |
| **DATE/TIME** | | |
| DATE | DATE | short date 1980-2079 |
| TIME | TIME | date time (#FDT) |
| TIMESTAMP | DATETIME | date time (#FDT) |
| **NUMBER** | | |
| SMALLINT | INT | integer |
| INTEGER | INT | integer |
| DECIMAL | NUMBER | number dp |
| NUMERIC | NUMBER | number dp |
| REAL | NUMBER | number 24dp |
| DOUBLE PRE | NUMBER | number 24dp |
| FLOAT | FLOAT | number 24dp |
| **LONGVAR** | | |
| LONGVAR | LONG | national |
| LONGVARG | LONG | national |