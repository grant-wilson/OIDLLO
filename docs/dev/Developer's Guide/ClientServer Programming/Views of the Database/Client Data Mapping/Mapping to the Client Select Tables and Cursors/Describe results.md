# Describe Results

You can use the `Describe results` command at any point to create a list (the current list) that describes the columns in the select table. This does not affect the select table and fetches no data.

## Returned Information

The information returned by `Describe results` is:

- **Column 1**: The column name
- **Column 2**: The data type for the columns in the select table (CHARACTER, NUMBER, DATETIME, and so on)
- **Column 3**: The maximum data length
- **Column 4**: The number of decimal places for numeric columns, empty for floating numbers. DAL returns this column only for some servers.

## Usage

Having retrieved the column widths for the select table, you can use the values in column three to format a list field dynamically on an Omnis window as described in Chapter 3.

See the DAM Data Type Mappings appendix for tables showing the exact format of the strings that Omnis returns in column 2.