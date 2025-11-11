# Define list

Sets the structure and column definitions for the current list by specifying field names and their data types.

**Platform:** All

**Parameters:** 
- `Store long data` (optional) - Enables variable-width storage format for the list
- List of file and/or field names

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Define list [(Store long data)] {file|field1[,file|field2]...}
```

## Description

This command follows a `Set current list` command and defines the field names used as the column definitions for the list. The fields used in the definition also describe the data type for each column of data held, and can be file format fields or variables. The current list is cleared when this command executes. The list definition is part of the list data structure and is stored along with the data in the list. When reversed, the contents and definition of the list are restored to their former values.

### String variables and Fixed Length format

When used in a list definition, the variables `#S1`, `#S2`, `#S3`, `#S4`, and `#S5` create columns with widths 80, 80, 40, 20, and 15, respectively.

For lists which do not store long data (see below), the lengths of fields stored in the list are set by the field definition. For character and national fields, the maximum number of characters stored is 240. This type of list is called "Fixed length" and each field is allocated the same storage space whether it is filled up or not. However, you can truncate fields in lists which do not store long data by using the `Fieldname/NNN` notation. For example, to store the first 10 characters of `#S1` use `#S1/10`.

### Store long data option

The `Store long data` option allows you to create a list in which the columns are stored in a variable width format. This list option creates a list which is slower if the data has many lines, is sorted, or has lines added and deleted. For fields of variable length such as character fields, the `Store long data` option is more memory efficient and allows you to store long character fields, lists, pictures, and so on. It is possible to have a list of lists, or a list of pictures; however, you cannot display the contents of such a list as a standard list field (you could extract the data from the list and print a report, or send the report to a window field).

## Examples

```omnis
Define list {Fieldname1,Fieldname2,Fieldname3}
```

```omnis
; Include all fields from Fieldname1 through Fieldname3 in file format definition order
Define list {Fieldname1..Fieldname3}
```

```omnis
; Include Fieldname2 and all subsequent fields to end of format
Define list {Fieldname2..}
```

```omnis
; Include all the fields in the file format
Define list {FileName}
```

```omnis
; Include all fields in File1 plus #S1 through #S5
Define list {File1,#S1..#S5}
```

```omnis
; Store the first 10 characters of #S1
Define list {#S1/10}
```