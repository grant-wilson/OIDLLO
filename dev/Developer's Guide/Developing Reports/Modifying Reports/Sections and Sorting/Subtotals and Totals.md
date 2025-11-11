# Subtotals and Totals

## Overview

The Subtotal heading section prints before the first Record section and then before each Record section which follows a Subtotals section. This heading prints the column names and anything else you want to apply to the subtotaled Record section.

The Subtotals section prints whenever the Record section breaks on the corresponding sort field, with the subtotal printing before the record with the changed value. As there are up to 9 sort fields numbered 1 through 9, there can be up to nine Subtotal heading and Subtotals sections numbered 1 through 9 corresponding to those sort fields.

The higher level sort fields are nested within the lower ones and hence change more quickly. That is, sort field 5 changes within sort field 4 which changes within sort field 3, and so on. Correspondingly, the Subtotal heading and Subtotals sections with higher numbers print more often as the sort fields change.

When you have multiple subtotals which print consecutively, the corresponding heading sections print one after another, starting with the one for the last subtotal.

## Subtotal Fields

The actual subtotal is one or more fields you place in the Subtotals section. Subtotals and totals can be aggregations of several kinds, including:

- Sums
- Averages
- Counts
- Minimums
- Maximums

You must give the fields one of the field attributes from the Totaling group in order for Omnis to accumulate the running subtotals (see below). Omnis maintains the total for each subtotal printing, then resets the subtotal to zero for the next one. Omnis also resets file format fields in the CRB to their values before the section prints.

## Totals Section

The Totals section prints at the end of the report. As for subtotals, you place the fields to aggregate in this section, and Omnis accumulates the aggregate values across the entire report. You must give those fields the appropriate field attribute from the Totaling group.

## Example: Sales Report by Department and Office

An example may help to clarify what happens with sorting, subtotals, and totals. The following example of a sales accounting system needs a report on sales for each department. The report thus needs to subtotal the sales for each department. The departments in turn are part of several international sales offices, and the report also needs to subtotal the sales for each office. Finally, the report must total sales over the whole report.

### Sample Data

Consider the following table of data residing in the server database. The table lists the international offices and their departments, the salesperson, and the sales figures in thousands of dollars.

| Office | Department | Name     | Sales |
|--------|-----------|----------|-------|
| UK     | Hardware  | Smith    | 6.23  |
| UK     | Software  | Brown    | 19.34 |
| UK     | Hardware  | Hullis   | 7.14  |
| UK     | Hardware  | Philips  | 7.80  |
| F      | Software  | Hartman  | 8.25  |
| F      | Hardware  | Green    | 2.67  |
| NL     | Software  | Adams    | 12.45 |
| NL     | Hardware  | Pratt    | 4.05  |
| NL     | Software  | Evans    | 14.06 |

### Creating the Report

To create the report, you add:

- A single Record section with these four fields
- Two Subtotal Heading sections for the record
- Two Subtotals sections (for Department and Office with the Sales field being the subtotaled field)
- A Totals section (for Sales)

### Configuring Field Attributes

You need to set certain field attributes for the `Department`, `Office`, and `Sales` fields:

- The `Department` and `Office` fields require the **Duplicates blank** option
- The `Sales` field requires the **Totaled** option from the Totaling group

**Duplicates blank** suppresses printing the values within the subtotal section. **Totaled** accumulates the sum within the subtotal section and the report.

### Setting Up Sort Fields

Finally, set up the sort fields corresponding to the two Subtotals sections:

1. The first is `Office`
2. The second is `Department`

Check the **Subtotals when field changes** box for each field.

When you print the report with **Modify >> Print Report**, you will see the report output.