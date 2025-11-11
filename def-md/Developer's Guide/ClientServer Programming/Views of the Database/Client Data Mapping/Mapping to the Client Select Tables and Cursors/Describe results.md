Describe results

You can use the Describe results command at any point to create a list (the current list) that describes the
columns in the select table.  This does not affect the select table and fetches no data.  The information
returned by Describe results is:

Column 1
Column 2

Column 3
Column 4

the column name
the data type for the columns in the select table (CHARACTER,
NUMBER, DATETIME, and so on)
the maximum data length
the number of decimal places for numeric columns, empty for
floating numbers.  DAL returns this column only for some servers.

Having retrieved the column widths for the select table, you can use the values in column three to format a
list field dynamically on an Omnis window as described in Chapter 3.  See the DAM Data Type Mappings
appendix for tables showing the exact format of the strings that Omnis returns in column 2.

