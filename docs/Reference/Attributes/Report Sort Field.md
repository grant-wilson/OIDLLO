# Report Sort Field

**Notation**

```omnis
[$root.$libs.LIBRARYNAME.]$reports.REPORTNAME.$head.$sorts.SORTNAME.Attribute
```

A sort field defines how Omnis sorts the records when printing a report. You can specify up to nine sort fields for each report object.

`$sorts` is the group of report sort fields for the specified report and is an attribute of the report header. The notation `$reports.REPORTNAME.$head.$sorts.$add(fieldname)` adds a new sort field.

## Attributes

| Attribute | Can assign | Description |
|-----------|------------|-------------|
| `$fieldname` | YES | Field name of the object |
| `$descending` | YES | True for descending order sorts |
| `$upper` | YES | True for upper case sorts |
| `$newpage` | YES | True if the report starts a new page when the sort field changes |
| `$subtototals` | YES | True if the report prints subtotals when the sort field changes |