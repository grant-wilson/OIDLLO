# Value

A value object holds the current value of a file format field, a hash variable, or library, format, or local variables. There are no additional properties for this object; generally, you will use the `$obj` property to access the value and the `$type`, `$subtype`, and `$sublen` properties to describe the value.

# List Column

A list column is a field or variable that is part of the structure of a list. Each column has a name (`$fieldname`) and type information (`$coltype`, `$colsubtype`, and `$colsublen`).

## Properties

- `$colsublen`
- `$colsubtype`
- `$coltype`
- `$fieldname`

# Report Sort Field

The sort field defines the report breaking structure for subtotals. For reports on data files and lists, Omnis also sorts the data using the sort fields. See the Report Section Detail for more details.

The attributes of an individual sort field correspond to the options of the Sort field dialog:

- The field name on which to break or sort (`$fieldname`)
- The sort order (`$descending`)

## Properties

- `$descending`
- `$fieldname`
- `$newpage`
- `$subtotals`
- `$upper`