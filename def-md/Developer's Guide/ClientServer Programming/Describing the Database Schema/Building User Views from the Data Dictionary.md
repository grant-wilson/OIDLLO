This command allows you to write general purpose data handling procedures, e.g.

Parameter TABLE (Character)

Local variable LV_KEY_LIST (List)

Local variable LV_KEY_NAME (Character 31)

Set current list LV_KEY_LIST

Define list {LV_KEY_NAME}

Describe table (Indexes) {[TABLE] }

Build list from select table

Perform SQL { DELETE FROM Customers WHERE wherenames( ^KEY_LIST) }
(cid:73)(cid:32)  Indexes can have multiple columns.

Building User Views from the Data Dictionary

Using the Describe table (Columns) command (above), you can get column information about any
accessible table in a server database.  Omnis can use this information to build file formats that correspond to
the tables with the Make file format from table command.  This can give you a basis for creating your user
views; it can also let you develop dynamic user views based on the structure of a server database.  You can,
for example, attach to the server, get a list of accessible tables, get a list of columns for each table, then
build a file format for each table.  Once you have the file format, you can then use it in further Omnis

programming, including data retrieval from the database using a standard Fetch next row loop.  You can
even share the file format by sharing the library in which you store it.

So, for example, to build a file format that corresponds to the Agent table, you would execute these
commands:

Describe table (Columns) { Agent }

Make file format from table { fAgent }

The first command builds a select table with the column information.  The second command reads the
current select table and builds a file format called fAgent from the column information.

You can also build a file format from a list containing the column information in the structure shown above
for the Describe table (Columns) command.  Just use the caret list marker in front of the list name:

Make file format from table { fAgent, ^AGENT_LIST }

