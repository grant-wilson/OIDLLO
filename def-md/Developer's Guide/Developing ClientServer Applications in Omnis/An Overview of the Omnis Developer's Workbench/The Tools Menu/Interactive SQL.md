q Revert

goes back to the options as they were before you changed them

q Delete

removes the logon definition from the list

q Modify

saves any changes you have made to the current logon definition

q Add

saves any changes you have made as a new logon definition

q Finished

closes the Logon Manager

Interactive SQL

The Interactive SQL window lets you execute SQL statements in any active session.  Before using
Interactive SQL, you should logon to a server through the Logon Manager or Object Browser.  Using
Interactive SQL, you can maintain your database interactively or you can test SQL statements you are
oding in procedures before putting them into the code.  See the SQL History window below for a way of
copying previously executed SQL statements into your code.

SQL pane

results pane

Interactive SQL has a tool bar and two scrolling panes, the SQL pane and the results pane.  The SQL pane
lets you enter any SQL statement valid for the server to which you are logged on, and if the server supports
it, multiple SQL statements.  The results pane displays any results for a query with column names taken
from the database column names.

(cid:73)(cid:32) For Omnis SQL, If you use an expression in the SQL select list, the column name is
“OmnisSQLCalc__n”, where “n” is the number of the expression in the select list.

You can send any SQL statement to the server, not just a SELECT query statement, but
you won’t see results in the result pane for anything but a SELECT.

The tool bar has the following pushbuttons:

q Session Dropdown List

drops down a list of the active sessions, letting you switch between sessions

q Run SQL

runs the SQL statement or statements in the SQL pane

q Fetch Next Select Table

fills the result table with additional result batches for a SQL Server query

q Print Results

prints a report using the data in the results pane

q Set Column Styles

displays style formatting dialog for a selected column (click on the column header to select it); you can
also double-click on the column header to get this dialog

q Clear Column Styles

sets the style for a selected column to the defaults; holding down Shift while you click this button sets
all the column styles to the defaults

q Stored SQL Dropdown List

drops down a list of the SQL statements you have saved

q Stored Query Manager

displays the Stored Query Manager (see next section below), which lists all of the SQL statements you
have saved and gives you some additional options for each of them

q Save SQL

stores a SQL statement for later use; prompts for a name and description for the SQL statement; Shift-
click updates the current stored query with the new text

To run a SQL statement,
•  Type your SQL statement into the SQL pane; don’t use a semicolon or other delimiter at the end unless

you are typing in multiple SQL statements in a format the server accepts

•  Click on the Run SQL pushbutton

If the SQL statement has a syntax error or some other problem, you will see an error message in the
message bar at the bottom of the window.  This bar displays the server error number and the error message.

If the SQL statement is OK, the message bar tells you that and executes the SQL statement, then displays
the results in the results pane.  Interactive SQL also tells you how many rows it returned in the results and
how long the statement took in ticks (a measure of CPU time relative to your type of computer, see your
microprocessor hardware manual or other documentation for details).

You can change the size of the columns in the report pane by dragging the line between the columns to the
left or right.
(cid:73)(cid:32) You have to drag the line in the data area, not the header area; the latter has no effect on

the size of the columns.

