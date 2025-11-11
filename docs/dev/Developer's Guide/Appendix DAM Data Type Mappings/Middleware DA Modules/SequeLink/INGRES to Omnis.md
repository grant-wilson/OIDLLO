# INGRES to Omnis

## Data Type Mapping

| Server Data Type | Describe Data Type | File Format Data Type |
|------------------|--------------------|-----------------------|
| `CHARACTER` | `CHARACTER` | character |
| `CHAR` | `CHARACTER` | character |
| `C` | `CHARACTER` | character |
| `VARCHAR` | `CHARACTER` | character |
| `TEXT` | `CHARACTER` | character |
| `DATE/TIME` | `DATETIME` | date time (#FDT) |
| `DATE` | `DATETIME` | date time (#FDT) |
| `NUMBER` | `INT` | integer |
| `INTEGER1` | `INT` | integer |
| `SMALLINT` | `INT` | integer |
| `INTEGER` | `INT` | integer |
| `MONEY` | `NUMBER` | number 2dp |
| `FLOAT4` | `FLOAT` | number 24dp |
| `FLOAT` | `FLOAT` | number 24dp |