# Query Menu

The Query menu offers the more advanced options for relational queries and complex logic.

## Subtotals

If the selected field is totaled (see Field popup menu), selecting the **Subtotals** option causes the field to trigger a subtotal section when its value changes. This can be selected only for fields in the sort list.

## Show Structure Only

Displays the query as a set of blocks linked by Boolean operators.

Indents are used to show the logical structure of the query. See the earlier section entitled Creating More Complex Queries.

## Do Not Show Indents

Turning off the indents may help you to read the longer lines in the query but will hide the structure of the logical groups.

## Normalize Query Structure

Normalization indents groups of fields so that the logical grouping is made clear.

## Automatic Connections

Uses Omnis connections to relate tables. Not used in client/server reports.

## Distinct Rows Only

Deletes identical rows from the output table.

**Note:** You can temporarily remove a field from the output by selecting the **Invisible** attribute. This option allows the table to be manipulated so that duplicate rows can be removed.

## Maximum Table Rows

Sets up the maximum number of rows.

The default is to allow the table to extend until memory is used up or 100,000 rows are reached (whichever comes first). Long tables will take time to build and can be cut short by pressing `Ctrl-Break`/`Cmd-Period`, or by setting a maximum with this option.

## Clear All Queries

Deletes all the query text entered for the current report.