semicolons in statements unchanged to the server.  The other versions have the DAM remove semicolons
between statements.  Connecting to some database managers such as DB2 through a SQL Server gateway
product, you may need to pass semicolons straight through to the remote server.

Logging On and Off

Each kind of database server has a distinct way of logging on.  The following sections give the specific
format of the commands you need to use to logon to your chosen server.

Logoff from host logs off the current session from the server but does not free the resources (such as cursors)
associated with the session.  You can logon to another server with another Set hostname, Set username, Set
password, and Logon to host sequence.

Start session logs you off of a server if you are connected to one when you issue it.

Quit cursor(s) logs you off the server and also frees the memory associated with the session, such as cursors
and select tables.
q Quit cursors (Current)
quits the current session

q Quit cursor(s) (All)

quits all open sessions; automatic when Omnis quits

