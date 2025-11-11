# Set sort field

Specifies a field on which a list or report is to be sorted.

**Platform:** All

**Parameters:**
- **Field name** - The field to sort on
- **Descending** (optional) - Sort in descending order
- **Upper case** (optional) - Convert lower case characters to upper case for sorting
- **Subtotals** (optional) - Print the Subtotal section when the field value changes
- **New page** (optional) - Start a new page when the field value changes

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Set sort field field-name [([Descending][,Upper case][,Subtotals][,New page])]
```

## Description

The report generator systematically works through the records in the main and connected files and prints them using the report format definition. Sort fields can be used to sort the records into a specific index order.

Each report can be sorted on up to nine fields. The fields can be specified in the report format or by using `Set sort field`.

When a report name is selected, the report format sort fields are used. These sort fields can be overridden by clearing them and specifying new sort fields with the `Set sort field` command. For nine sort fields, the `Set sort field` command is used nine times in succession. Using this method, however, can be slower than sorting on fields that are already indexed.

The `Set sort field` command is used to set the sort fields for lists. The `Sort list` command sorts the current list in the order specified by the current sort fields. Note that lists have to be explicitly redrawn before the results of a sort can be viewed.

If used within a reversible block, the sort field reverts to its former setting when the procedure terminates.

### Optional Parameters

The **Descending** option sorts the records in descending order. The **Upper Case** option converts lower case characters to upper case for the purpose of sorting. The **Subtotals** option causes the Subtotal section in the report to be printed when the value of the sort field changes. Thus, in the example below, when `AREA` changes, subtotals 1 is printed, when `DEPT` changes, subtotals 2 is printed, and so on. The **New Page** option starts a new page when the field value changes.

## Examples

To sort a report on fields `AREA`, `DEPT` and `NAME`:

```omnis
Set report name RCOMMISSION
Clear sort fields
Set sort field {AREA}
Set sort field {DEPT}
Set sort field {NAME}
Print report
```

## See also

- Clear sort fields
- Sort list