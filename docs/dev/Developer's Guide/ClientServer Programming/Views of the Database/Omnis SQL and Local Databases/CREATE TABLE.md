# CREATE TABLE

## Syntax

```omnis
create_table_statement ::=
CREATE TABLE table ( table_element_comma_list )
CONNECTIONS ( table_comma_list )
```

The `CONNECTIONS` clause is an Omnis extension that lets you specify a list of file formats to which to connect a file format. Connections are parent-child relationships between file formats. See the appendix on Omnis Data Files for more information about connections.

> **Note:** The `CONNECTIONS` clause is not in the ANSI standard for SQL.

## Table Element

```omnis
table_element ::=
column_definition | UNIQUE ( column_comma_list )
```

You can define a file format using the SQL `CREATE TABLE` statement. The fields in the format come from the list of column definitions. You can also specify that the values for a group of columns are unique, taken together, with the `UNIQUE` constraint. You can have more than one `UNIQUE` constraint. All the columns in a `UNIQUE` constraint must be defined with the `NOT NULL` qualifier (see below).

> **Note:** The ANSI standard contains several other table constraints (`PRIMARY KEY`, `FOREIGN KEY`, and `CHECK`) that Omnis SQL does not implement.

## Column Definition

```omnis
column_definition ::=
column_data [ [ NOT ] NULL ]
```

The `NOT NULL` constraint specifies that when you insert a row, the value for this column must not be `NULL`.

> **Note:** The ANSI standard specifies a default clause that lets you define a default value for the column. It also lets you specify that the column is `UNIQUE`, `REFERENCES` a primary key in another table, or satisfies a `CHECK` constraint. Omnis SQL does not implement any of these features.

## Column Data

```omnis
column_data ::=
column_name data_type
```

## Data Types

```omnis
data_type ::=
[ LONG ] VARBINARY
| BIT
| VARCHAR ( NUMBER )
| CHAR ( NUMBER )
| NATIONAL CHAR[ACTER] VARYING ( NUMBER )
| NCHAR VARYING ( NUMBER )
| SEQUENCE_TYPE
| DATE [ ( { 1900..1999 | 1980..2079 | 2000..2099 } ) ]
| TIME
| TIMESTAMP
| TINYINT
| SMALLINT
| INTEGER
| NUMERIC ( number, integer )
| DEC[IMAL] ( number, integer )
| FLOAT_TYPE [ ( integer ) ]
| REAL
| LIST
| PICTURE
```

See Omnis Programming—Data Structures for the Omnis data types. Part of the word in square brackets indicates that you can abbreviate the word (`DEC` instead of `DECIMAL`, for example).