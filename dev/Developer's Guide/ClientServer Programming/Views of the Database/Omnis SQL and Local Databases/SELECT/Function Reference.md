# Omnis SQL Function Reference

## Alias Limitations

Omnis SQL does not support the ANSI standard syntax `alias.*`, meaning all the columns from the table to which the alias refers. Also, if you use something other than a library name, or a name that Omnis cannot recognize as a library name, you will get a syntax error.

## Function Reference

```omnis
function_reference ::=
    scalar_function
    | aggregate_function
```

A function reference is either a scalar function or an aggregate function. Scalar functions operate on each row of data in the select; aggregate functions operate on groups of rows.

**Note:** The ANSI SQL standard has no scalar functions.

### Scalar Functions

```omnis
scalar_function ::=
    scalar_function_name ( value_expression_comma_list )
```

There are quite a number of scalar functions:

| Function | Purpose | Parameters |
|----------|---------|------------|
| `ABS` | Absolute value of a number | number |
| `ACOS` | Angle in radians, the cosine of which is a specified number | number |
| `ASCII` | ASCII character corresponding to an integer between 0 and 255, inclusive | integer |
| `ASIN` | The angle in radians whose sine is the specified number | number |
| `ATAN` | The angle in radians whose tangent is the specified number | number |
| `ATAN2` | The angle in radians whose tangent is one number divided by another number | number 1, number 2 |
| `CHARINDEX` | The starting character position of one string in a second string | index string, source string |
| `CHR` | ASCII character corresponding to an integer between 0 and 255, inclusive | integer |
| `COS` | Cosine of a number | number |
| `DAT` | Converts a date string or number to a date value using a format string (see Omnis Reference manual for details) | date string or number, format string |
| `DIM` | Increments a date string by some number of months (see Omnis Reference) | date string, months |
| `DTCY` | A string containing the year and century of a date string (see Omnis Reference) | date string |
| `DTD` | A string containing the day part of a date string or a number representing the day of the month, depending on the context (see Omnis Reference) | date string |
| `DTM` | A string containing the month part of a date string or a number representing the month of the year, depending on the context (see Omnis Reference) | date string |
| `DTW` | A string containing the day of the week part of a date string or a number representing the day of the week, depending on the context (see Omnis Reference) | date string |
| `DTY` | A string containing the year part of a date string or a number representing the year, depending on the context (see Omnis Reference) | date string |
| `EXP` | Exponential value of a number (e raised to the number power) | number |
| `INITCAP` | Transforms string by capitalizing the initial letter of each word in the string and lower-casing every other letter | string |
| `LENGTH` | Number of characters in a string | string |
| `LOG` | Natural (base e) logarithm of a number | number |
| `LOG10` | Base 10 logarithm of a number | number |
| `LOWER` | Transforms string by lower-casing all letters | string |
| `MOD` | Modulus of a number given another number | number, modulo number |
| `POWER` | The value of a number raised to the power of another number | number, power |
| `ROUND` | Rounds a number to an integer number of significant digits | number, significant digits |
| `SIN` | Sine of a number | number |
| `SQRT` | Square root of a number | number |
| `STRING` | Concatenates some number of strings into a string | string[, string, ...] |
| `SUBSTRING` | Extracts part of a string starting at a given index and moving a certain number of characters | string, start index, length |
| `TAN` | Tangent of a number | number |
| `UPPER` | Transforms a string by upper-casing all letters | string |

### Aggregate Functions

```omnis
aggregate_function ::=
    COUNT(*)
    | aggregate_function_name ( DISTINCT column_reference )
    | aggregate_function_name ( [ ALL ] value_expression )

aggregate_function_name ::=
    AVG | MAX | MIN | SUM | COUNT
```