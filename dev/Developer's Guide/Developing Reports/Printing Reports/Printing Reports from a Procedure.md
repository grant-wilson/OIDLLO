# Printing Reports from a Procedure

When you deploy your application, the end user does not have access to the Modify menu and its Print Report item, nor to the printing tools of the Workbench. Your application must let the end user print reports through procedures attached to menu items or buttons installed in your application.

Refer to the Omnis Reference manual for descriptions of all commands.

## Printing Client/Server Reports

To print a client/server report from a procedure, you must do the following:

- Select the data from the server
- Set the report name
- Set the report destination
- Print the records from the server

See Client/Server Programming for complete details on working with server data. For reporting, you need to perform a SQL statement on the server, map the data into the report fields using a file format (or possibly a list of fields), then retrieve the rows of data from the server and print them, one at a time.

### Basic Example

The following simple example selects all the data from the Client table and prints a report formatted by the report object `R_CLIENT`. The `F_CLIENT` file format mirrors the structure of the Client table.

```omnis
Perform SQL { SELECT selectnames(F_CLIENT) FROM Client }

Map fields to host { F_CLIENT }

Set report name R_CLIENT

Send to printer

Prepare for print

Repeat

Print record

Fetch row

Until flag false

End print
```

### Prompting the User

Instead of specifying the report name and destination in the procedure, you can prompt the user for them, as in the following version of the above example:

```omnis
Format variable FV_CLIENT_LIST (List)

Set current list FV_CLIENT_LIST

Define list { F_CLIENT }

Perform SQL { SELECT selectnames(F_CLIENT) FROM Client }

Prompt for report

Prompt for destination

Build list from select table

Set report main list FV_CLIENT_LIST

Print report
```

> **Note:** If you use sort fields in a report to break for subtotals and print it from a list, the sort fields will actually sort the list before breaking, which may not be what you expect. You may find sorting faster when you do it through the `ORDER BY` clause of the SQL statement, as well. Finally, you should check the Sort fields dialog check box **Base report on a list** if you use sort fields.