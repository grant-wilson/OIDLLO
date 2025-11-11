# Stored Query Manager

The Stored Query Manager is a window that lets you manage a list of SQL statements you have saved through Interactive SQL.

It has a tool bar, a scrolling list of named SQL statements, and a pane with fields for each statement, including the text of the statement.

## SQL Statements List

The list of named SQL statements contains all the SQL statements you have saved. The list displays the name and an internal identifier number. When you select a line in the list, the statement pane displays the details for that statement.

## Statement Pane

The statement pane contains the following fields:

### Name
The name of the statement, also displayed in the list.

### Created
Date and time you created the statement.

### Modified
Date and time you modified the statement.

### DBMS
The database software for which the statement is valid.

### Description
The textual description you gave for the statement when you saved it.

### Query Text
The SQL text of the statement (this can include any text valid for the server DBMS).

You can change the name, description, and query text by clicking on the field and editing the text in it.

## Tool Bar

The tool bar has several pushbuttons for managing the statements:

### Modify Query
Saves any changes to disk.

### Duplicate Query
Makes a copy of the statement, letting you enter a name and description for the copy.

### Print Query
Prints the statement as a report to a report destination.

### Copy Query to Clipboard
Copies the statement text to the clipboard.

### Delete Query
Removes the statement from the list.

### Run Query
Displays Interactive SQL with the selected statement in the SQL pane.

### Find
Locates a statement looking for some text in the statement text or any of the other fields in the statement pane. You can also specify the statement identifier number.