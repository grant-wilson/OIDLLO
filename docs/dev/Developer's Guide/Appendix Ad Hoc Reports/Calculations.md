# Calculations

So far, all the entries in the Field list have been either fields or Boolean operators such as `AND` and `OR`. You can also add calculated values to the list; calculations are based on fields taken from the current line in the table, or values read from the current record buffer and hash variables.

The calculations are created by selecting **Add calculation** from the Field popup menu. Each calculation is named so that it appears in the report with a column/field label.

## SQL Query Considerations

You cannot include an Omnis expression in the query line for a SQL query, but the literal text for a Calculated field can be included. 

For example, a calculation called `CALC1` with character data type and value `[#S1]` can be added to a query as `CALC1` so that the value of `#S1` is included in the SQL statement.