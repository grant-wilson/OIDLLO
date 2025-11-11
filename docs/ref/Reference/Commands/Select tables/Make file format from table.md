# Make file format from table

Creates an Omnis file format from a select table of column definitions.

**Platform:** All

**Parameters:** File format name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Make file format from table {file-name}
```

## Description

This command creates an Omnis file format from a select table of column definitions. It is typically used after `Describe table (Columns)`, which creates a select table defining a table on the server. It is particularly useful when creating an Omnis file to correspond with a remote server table.

`Make file format from table {file-name}` creates or redefines an Omnis file format using the current select table. The select table should be in the same format as that created by `Describe table (Columns)`. One field in the file format is defined for each row in the select table. The command will generate an Omnis file format with the same field names as the column names, provided that the column names are valid Omnis field names.

The `Make file format from table` command does its best to convert field names and types to the Omnis file format and does not usually generate errors. In some cases, however, it may be necessary to manually modify the file format to produce the desired result.

If the file name already exists, the old format will be completely overwritten by the new one. Any references throughout the library to fields from the old file, either as field names or in calculations, will become references to the fields in the same positions in the new file format. This does not apply to literals containing the field names, such as parameters to the `fld()` function. The data type mapping between SQL server data types and Omnis is documented in the Omnis Quick Reference.

`Make file format from table` works in a multi-user situation, but other workstations may not immediately be aware of the new file format or field names. There is no mechanism within Omnis to force it to reload the file formats from disk.

## Making a file format from a list

The `Make file format from table` command can also be used to create a file format from a file definition held in an Omnis list by using the `^` notation, for example:

```omnis
Make file format from table {FileName,^LIST}
```

You can use the `Make file format from table` command to generate file formats even when not using the DA Module.

## File Specification Format

The file specification used by `Make file format from table` and created by `Describe table (Columns)` is:

| Column | Description |
|--------|-------------|
| Col 1 | Column name |
| Col 2 | Omnis data type* for each column |
| Col 3 | Column width |
| Col 4 | Number of decimal places (for numeric columns); empty for floating point numbers |
| Col 5 | NULL or NOTNULL; for some servers only |
| Col 6 | Empty; for future expansion |
| Col 7 | Description for the column where available |

\* Character, National, Number, Boolean, Date, Time, Datetime, Sequence, Picture, or Binary

## Examples

```omnis
Describe table (Columns) {TableName}
Make file format from table {SQL_File}
```

The following example creates a set of Omnis files for each available table on the server:

```omnis
Set current list LTABLES
; LTABLES contains a column called TABLE
Describe database (Tables)
Build list from select table
If #LN>0
    Calculate #L as 1
    Repeat
        Describe table (Columns) {[lst(TABLE)]}
        Make file format from table {[lst(TABLE)]}
        Calculate #L as #L+1
    Until #L>#LN
End If
```

## See also

Describe table