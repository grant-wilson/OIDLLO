# Sorting on Expressions

Sort fields are normally fields from the database file formats, not memory-only variables. You can also sort a report on an expression in a hash variable. Omnis evaluates the field placed on the first line of a report and sorts the records using the results obtained for each record.

If you define a data field on the first line of a report format using the hash variable name (for example, `#S5`), giving the field the **Calculated** and **Invisible** attributes, then supply a calculation expression such as `mid(CODE,2,2)`, and specify the hash variable as a sort field, the report breaks on the second and third characters of the field `CODE` (the calculated value of the hash variable `#S5`).

> **Note:** You must select **Subtotals when field value changes** in the Sort fields dialog box if you want subtotals. You can also change the value with a procedure, giving you complete control over report breaks. Hash variables are not reset after each section to enable you to calculate values based on data outside the report. Omnis only allows one calculated sort field in a report.

# Positioning Sections

The Positioning section divides a section into two or more subsections. This allows you to put part of a section somewhere else on the printed page. For example, using a positioning section, you could divide a heading section into two parts to print the report description at the top of the page and the report date at the bottom of the page.