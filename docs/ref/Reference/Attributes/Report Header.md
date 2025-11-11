# Report Header

**Notation**

```omnis
[$root.$libs.LIBRARYNAME.]$reports.REPORTNAME.$head.Attribute
```

A report header stores the complete definition of a report: the margin settings, the label parameters (if the report is a label report), a list of sort fields, and so on. This attribute provides access to report format header attributes.

Attributes that return a measurement are in inches or centimeters depending on `$root.$prefs.$usecms`.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$topmargin` | YES | Report top margin |
| `$leftmargin` | YES | Report left margin |
| `$bottommargin` | YES | Report bottom margin |
| `$recordspacing` | YES | Report record spacing |
| `$repeatfactor` | YES | Report repeat factor |
| `$islabel` | YES | True for a label report |
| `$labelcount` | YES | Number of labels across the page |
| `$labelwidth` | YES | Width of each label |
| `$isexport` | YES | True if you print the report using an export format |
| `$exportformat` | YES | Export format used by the report: `kEXdif`, `kEXsylk`, `kEXdBase`, `kEXlotus`, `kEXcommas` (comma-delimited), `kEXtabs` (tab-delimited), `kEXopl` (one field per line), or `kEXodt` (Omnis data transfer) |
| `$islist` | YES | True if the report uses data from a list |
| `$mainfile` | YES | Name of the main file |
| `$mainlist` | YES | Report main list |
| `$sorts` | NO | Group of report sort fields |
| `$showgrid` | YES | True if show grid is enabled |
| `$aligntogrid` | YES | True if align to grid is enabled |
| `$sizetogrid` | YES | True if size to grid is enabled |
| `$horzgrid` | YES | Horizontal grid size |
| `$vertgrid` | YES | Vertical grid size |
| `$showprinterpagesize` | YES | True if design mode shows the width of the printer page, after taking margins into account |
| `$horzpages` | YES | True if the report is to print horizontal pages |