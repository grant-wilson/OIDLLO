# Multiple Select Tables

Certain DAMs (SQL Server at the moment) let you run more than one SQL SELECT statement at once and return multiple select tables, one after the other. You need to do some special processing in order to process all the tables.

Ordinarily, when the flag turns false on a `Fetch next row`, it means there is no more data. With multiple select tables, there may be more data. There is a special system function, `sys(138)`, which is true if there are more rows (regardless if the flag is false) and false if there are no more rows. As you process several select tables, the flag turns false when you retrieve the last row from a table.

> **Note:** The `Build list from select table` command retrieves data into a list up to the limit `#LM` (number of items in list). You can thus get a list full, flag true, and `sys(138)` true, which means there are more rows in the select table to fetch because you filled up the list. If the flag is false, you have exhausted the current select table, but `sys(138)` can still indicate more rows, meaning there are more select tables.

## Executing Multiple SELECT Statements

One way to do multiple SELECTs is to code a procedure to execute on the server that contains several SELECT statements. The following example executes the following procedure (assuming the `#LM` value is adequate to contain all the rows returned, for simplicity):

```omnis
create proc multi_select as

SELECT firstName, lastName FROM Agents

SELECT id, name FROM Customers
```

To execute this in an Omnis procedure and to fetch the results:

```omnis
Perform SQL { exec multi_select }

Set current list { LV_List1 }

Define list { aFirstName, aLastName }

Build list from select table

If #F = kFalse & sys(138)  = 1

; flag is false and sys(138) is 1

Set current list { LV_List2 }

Define list { anID, aName }

Build list from select table

End if
```

> **Warning:** You need to be careful about handling errors from the server for each SQL statement, or you may lose the error before seeing it. Sometimes a server will return multiple errors and Omnis will not be able to tell you because only the last one gets passed through to you through the error handling mechanism (see below). You should use multiple SQL statements sparingly for this reason. See the SQL Server section below for specifics on multiple-error handling.