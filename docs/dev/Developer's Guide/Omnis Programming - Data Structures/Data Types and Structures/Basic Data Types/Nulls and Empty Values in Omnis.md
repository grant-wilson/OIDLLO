# Nulls and Empty Values in Omnis

## Overview

Any variable or field of a basic data type can be NULL. This means the value is unknown or irrelevant, and that there is therefore no way to operate on the field value.

A null value is distinguishable from an empty value, which represents uninitialized data.

## Defining Null Behavior in File Formats

When defining a file format, you can specify that a field **Can Be Null** or **Cannot Be Null**. This controls the handling of rows written to Omnis data files only and is irrelevant for client/server data, since it doesn't prevent fields from getting null values in Omnis calculations. 

Null data from a SQL database corresponds to null values in Omnis fields and variables, and null values go to a SQL database as SQL nulls.

## Working with Null Values

### The #NULL Variable

The hash variable `#NULL` represents the null value in calculations. For example, to set a variable to null:

```omnis
Calculate LV_Variable as #NULL
```

### Operations on Null Data

The result of arithmetic, comparison, and logical operators on null data is always null. With string functions such as `con()` and `jst()`, however, Omnis translates null to empty.

### Testing for Null Values

The `isnull()` function returns `kTrue` if the value is null and `kFalse` if not.

## Sorting with Null Values

When you use an Omnis sort on fields or variables with nulls, Omnis sorts the nulls first and separately from the empty values (or, for a descending sort, last). In a sorted report the nulls come first and do generate a break.

## Exporting and Importing Null Values

When exporting records in a text format, null values export as an unquoted string `NULL`, unless the particular format doesn't support nulls. In this case, Omnis translates the null to empty. Occurrences of this unquoted string in an import file import as nulls.