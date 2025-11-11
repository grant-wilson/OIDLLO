# SYBASE to Omnis Data Type Mapping

## Server Data Types

### CHARACTER
- `CHAR`
- `VARCHAR`
- `TEXT`

### DATE/TIME
- `DATETIME`
- `DATETIMN`

### NUMBER
- `TINYINT`
- `SMALLINT`
- `SHORT`
- `INTN`
- `MONEY`
- `MONEYN`
- `FLOAT`
- `FLOATN`

### OTHER
- `BIT`
- `IMAGE`
- `VARBINARY`

## Data Type Conversion

| Server Data Type | Describe Data Type | File Format Data Type |
|-----------------|-------------------|----------------------|
| `CHAR` | `CHARACTER` | character |
| `VARCHAR` | `CHARACTER` | character |
| `TEXT` | `CHARACTER` | character |
| `DATETIME` | `DATETIME` | date time (`#FDT`) |
| `DATETIMN` | `DATETIME` | date time (`#FDT`) |
| `TINYINT` | `TINYINT` | integer |
| `SMALLINT` | `INT` | integer |
| `SHORT` | `INT` | integer |
| `INTN` | `INT` | integer |
| `MONEY` | `NUMBER` | number 2dp |
| `MONEYN` | `NUMBER` | number 2dp |
| `FLOAT` | `FLOAT` | number 24dp |
| `FLOATN` | `FLOAT` | number 24dp |
| `BIT` | `BOOLEAN` | boolean |
| `IMAGE` | `PICTURE` | picture |
| `VARBINARY` | `BINARY` | binary |