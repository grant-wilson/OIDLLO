# Map fields to host

This command defines the relationship between columns in a select table and the Omnis fields which will hold the data. It sets up a mapping between Omnis fields and columns in a subsequent select table.

**Platform:** All

**Parameters:**
- `Add to mapped fields` (optional) - When checked, appends files and/or fields to the current field mapping specified in the previous `Map fields to host` command
- `file|field1[,file|field2]...` - List of field or file names

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Map fields to host [(Add to mapped fields)] {file|field1[,file|field2]...}
```

## Description

The `Map fields to host` command is used to define a list of Omnis field names, one for each column of the select table. The `Fetch next row` command is then used to load the column values for a single row of the select table into the defined Omnis fields. The columns map to the fields in the order that they appear in the select table and the `Map fields to host` command.

It is good practice to place the `Map fields to host` command before the Select statement so that your procedures will work with SequeLink.

### Field List Parameter

The syntax of the field list parameter for the `Map fields to host` command can be one of the following:

```omnis
Map fields to host {field1,field2,field3}
```

Or for a sequence of fields in the same file format:

```omnis
Map fields to host {field1..field3}
```

For field1 and all the following fields in the file format:

```omnis
Map fields to host {field1..}
```

For all the fields in the file format (file names should not contain the characters `,` `..` `+` or `>`):

```omnis
Map fields to host {filename}
```

Fields and/or files can be excluded from the list as follows:

```omnis
Map fields to host {field items,- field items}
```

This syntax maps all the fields in the first list but excludes those fields in the second list. For example:

```omnis
Map fields to host {FCLIENT,- PCODE}
```

This maps all fields in `FCLIENT` except the `PCODE` field.

You can combine any or all the methods of specifying fields, for example:

```omnis
Map fields to host {FILENAME1,FILENAME2,-FILENAME3,-FIELD1,^LIST}
```

### Map fields to host from a list

A `^` prefix (caret) can be used to specify the name of a list field as the source of the field names. The first column in the list must contain the field names. For example:

```omnis
Set current list LIST1
Build field names list FCLIENTS (Clear list)
Map fields to host {^LIST1}
```

This is the same as:

```omnis
Map fields to host {FCLIENTS}
```

Combinations of the various field name and file format lists can be used to build up define statements. For example:

```omnis
Map fields to host {^#L1,- FCLIENT,LASTNAME}
```

Omnis builds up the mapping list as follows:

1. The valid fields in column 1 of the list `#L1` are added to the list, for example: `FCLIENT.field1`, `FINVOICE.field1`, `FCLIENT.field2`, etc. In this case, the fields come from various formats, for example, `FCLIENT`, `FINVOICE`.

2. The fields belonging to `FCLIENT` are removed from the list, leaving: `FINVOICE.field1`

3. The field `LASTNAME` is added to the list, to give: `FINVOICE.field1`, `LASTNAME`

Once the field mappings are set up with the `Map fields to host` command, each `Fetch next row` command fetches the next row of the select table and then writes the values from columns 1 and column 2 into the fields `FINVOICE.field1` and `LASTNAME`. Data type conversion is carried out by Omnis if the data types do not match.

## Examples

```omnis
Map fields to host {FCLIENT}
Fetch next row
While flag true
    OK message {value in CRB is [C_NAME]}
    Fetch next row
End While
```

## See also

`Build field names list`, `Fetch next row`