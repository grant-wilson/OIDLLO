# Records

The Record section defines a repeating sequence of printed records that can extend over more than one page. You can print each record more than once, or not at all, using the record Repeat factor from the Parameters dialog (see the section on Report Parameters below). You can also use the Parameters dialog to print address labels across a row.

# Sort Fields

Sort fields define how Omnis subtotals the records when printing a report. With no sort fields, Omnis displays records in the order they return from the server. When you add sort fields to the report, the report prints subtotals when the values change in the sort fields. This is called a Report section break. See the section on subtotals below.

> **Note:** If you are working with Omnis data files or lists, sort fields also reorder the data as you select from the data file. See the appendix on Omnis Data Files for more information.

## Specifying Sort Fields

To specify sort fields, choose the **Modify >> Sort Fields** menu item or click the **Sort Fields** button on the Format Browser toolbar. The Sort fields dialog appears. This dialog has a list of nine fields on the left, a display box for the current sort field, and a set of options.

> **Note:** You can ignore the **Main file** option, which is relevant only for reports based on Omnis data files (see the appendix on Omnis Data Files for more information). The **Base report on a list** check box is useful if you want to select data into a list, then print the report from the list; see the section on printing from procedures below for more information.

Using the list, you can specify up to nine sort fields by clicking on the required line and entering the field name. These sort fields form a nested sequence of sorts on the records that can trigger printing of nested subtotal sections.

> **Tip:** You can use the Field Names window to enter field names (F9/Cmd-9).

> **Note:** To subtotal a field, place a copy of the field in the Subtotal section and select the appropriate Totaling attribute for that field. This is independent of the sort fields, which trigger the printing of the Subtotal sections. See below.

## Sort Field Options

Each sort field has four options:

### Descending sort

A toggle switch to sort the fields in descending (Z to A and 9 to 0) instead of the default ascending (A to Z and 0 to 9) order.

### Upper case conversion

A toggle switch to convert field values to upper case before sorting, so the use of mixed case in the database does not affect subtotaling or sorting.

### Subtotals when field changes

A toggle switch telling Omnis to print subtotals using the correspondingly numbered subtotal section (1-9) when the value of the field changes. See below.

### New page when field changes

A toggle switch that starts a new page as well as printing a subtotal when the value of the field changes.