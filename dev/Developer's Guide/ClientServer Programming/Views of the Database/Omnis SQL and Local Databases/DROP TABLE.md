# SQL Data Types and Table Operations

## ANSI Data Types

ANSI data types include `CHARACTER`, `NUMERIC`, `DECIMAL`, `INTEGER`, `INT`, `SMALLINT`, `FLOAT`, `REAL`, and `DOUBLE PRECISION`. 

Omnis does not implement `FLOAT` and `DOUBLE PRECISION` directly, though `FLOAT_TYPE` is similar to `FLOAT`. The other data types are Omnis specific. 

The integer value in the `NUMERIC`, `DECIMAL`, and `FLOAT_TYPE` types corresponds to the Omnis subtypes for numbers; 0-8, 10, 12, and 14 are the possible values.

> **Note:** The `ALTER TABLE` statement does not exist in the 1989 ANSI standard.

## ALTER TABLE

### Syntax

```omnis
ALTER TABLE table ADD
{ column_data | ( column_data_comma_list ) }
```

### Description

The `ALTER TABLE` statement lets you add a column to an already existing table using the same syntax as in `CREATE TABLE`.

> **Note:** The `ALTER TABLE` statement does not exist in the 1989 ANSI standard.

## DROP TABLE

### Syntax

```omnis
DROP TABLE table_name
```

### Description

The `DROP TABLE` statement removes a file format from a library and any data for that file format from an Omnis data file.

> **Note:** The `DROP TABLE` statement does not exist in the 1989 ANSI standard.