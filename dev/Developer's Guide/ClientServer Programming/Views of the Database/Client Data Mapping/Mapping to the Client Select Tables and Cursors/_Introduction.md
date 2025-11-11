# Mapping to the Client: Select Tables and Cursors

## Select Tables

A select table is a table of results that belongs to a session. When you send a SQL `SELECT` statement to the server and there is no error, the results of the `SELECT` become available to Omnis as the select table for the current session. 

The select table can be empty. In this case, the flag is true after the execution of the select and is only set false when you attempt to fetch the first row after the end of the select table.

## Mapping Methods

You can map the data in the select table into Omnis data in three ways:

- Declare cursor, Map fields to host, and Fetch next row
- Build list from select table
- Retrieve rows to file

## Data Type Conversion

When you fetch data from the server, Omnis does its best to convert data types between the native SQL server and the Omnis data type, including numeric precision. Where there is a rare total mismatch between Omnis field types and SQL column types, you can lose information or get a SQL error. 

See the appendix **DAM Data Type Mappings** for details on how each DAM maps SQL data types into Omnis and vice versa.