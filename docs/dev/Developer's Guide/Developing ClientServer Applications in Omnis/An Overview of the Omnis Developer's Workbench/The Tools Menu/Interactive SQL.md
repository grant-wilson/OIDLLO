# Logon Manager

The Logon Manager provides several options for managing logon definitions:

## Options

- **Revert** - Goes back to the options as they were before you changed them
- **Delete** - Removes the logon definition from the list
- **Modify** - Saves any changes you have made to the current logon definition
- **Add** - Saves any changes you have made as a new logon definition
- **Finished** - Closes the Logon Manager

# Interactive SQL

The Interactive SQL window lets you execute SQL statements in any active session. Before using Interactive SQL, you should logon to a server through the Logon Manager or Object Browser. Using Interactive SQL, you can maintain your database interactively or you can test SQL statements you are coding in procedures before putting them into the code. See the SQL History window below for a way of copying previously executed SQL statements into your code.

## Window Components

Interactive SQL has a toolbar and two scrolling panes:

- **SQL pane** - Lets you enter any SQL statement valid for the server to which you are logged on, and if the server supports it, multiple SQL statements
- **Results pane** - Displays any results for a query with column names taken from the database column names

> **Note for Omnis SQL**: If you use an expression in the SQL select list, the column name is `OmnisSQLCalc__n`, where `n` is the number of the expression in the select list.

You can send any SQL statement to the server, not just a `SELECT` query statement, but you won't see results in the result pane for anything but a `SELECT`.

## Toolbar Buttons

- **Session Dropdown List** - Drops down a list of the active sessions, letting you switch between sessions
- **Run SQL** - Runs the SQL statement or statements in the SQL pane
- **Fetch Next Select Table** - Fills the result table with additional result batches for a SQL Server query
- **Print Results** - Prints a report using the data in the results pane
- **Set Column Styles** - Displays style formatting dialog for a selected column (click on the column header to select it); you can also double-click on the column header to get this dialog
- **Clear Column Styles** - Sets the style for a selected column to the defaults; holding down Shift while you click this button sets all the column styles to the defaults
- **Stored SQL Dropdown List** - Drops down a list of the SQL statements you have saved
- **Stored Query Manager** - Displays the Stored Query Manager (see next section below), which lists all of the SQL statements you have saved and gives you some additional options for each of them
- **Save SQL** - Stores a SQL statement for later use; prompts for a name and description for the SQL statement; Shift-click updates the current stored query with the new text

## Running a SQL Statement

To run a SQL statement:

1. Type your SQL statement into the SQL pane; don't use a semicolon or other delimiter at the end unless you are typing in multiple SQL statements in a format the server accepts
2. Click on the **Run SQL** pushbutton

If the SQL statement has a syntax error or some other problem, you will see an error message in the message bar at the bottom of the window. This bar displays the server error number and the error message.

If the SQL statement is OK, the message bar tells you that and executes the SQL statement, then displays the results in the results pane. Interactive SQL also tells you how many rows it returned in the results and how long the statement took in ticks (a measure of CPU time relative to your type of computer, see your microprocessor hardware manual or other documentation for details).

## Adjusting Column Width

You can change the size of the columns in the report pane by dragging the line between the columns to the left or right.

> **Note**: You have to drag the line in the data area, not the header area; the latter has no effect on the size of the columns.