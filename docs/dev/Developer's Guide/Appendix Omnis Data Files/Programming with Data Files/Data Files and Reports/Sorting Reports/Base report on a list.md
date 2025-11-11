# Sorting Reports

## Main File

If this box is left empty, the current main file at the time of printing is used. The choice of main file is often obvious, but when designing multi-file libraries, make sure that the selected main file is connected to the appropriate parent files used on the report. Only the main and its connected files are automatically read into the report record buffer as each record section is printed.

The `Set report main file` command overrides the main file setting defined in the current report.

## Base Report on a List

The **Base report on a list** check box allows you to specify a list name from which to print a report. The list becomes, in effect, the main file: one record section is printed for each line in the list and field values are read from the list. The index field is, by default, the line number `#L` and the sort fields (from fields in the list) can be set up in the normal way. Sorting, subtotals, searches, and so on, all work in the normal way.

The `Set report main list` command overrides the main file setting defined in the current report.

> **Note:** When you print record-by-record with a `Prepare for print` and `Print record` procedure, the current main file or current list settings override any parameters given in the report definition.