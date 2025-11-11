# Database Connectivity

## Statement Handling

Semicolons in statements are passed unchanged to the server. Other versions have the DAM remove semicolons between statements. When connecting to some database managers such as DB2 through a SQL Server gateway product, you may need to pass semicolons straight through to the remote server.

## Logging On and Off

Each kind of database server has a distinct way of logging on. The following sections give the specific format of the commands you need to use to log on to your chosen server.

### Logoff from Host

`Logoff from host` logs off the current session from the server but does not free the resources (such as cursors) associated with the session. You can log on to another server with another `Set hostname`, `Set username`, `Set password`, and `Logon to host` sequence.

### Start Session

`Start session` logs you off of a server if you are connected to one when you issue it.

### Quit Cursor(s)

`Quit cursor(s)` logs you off the server and also frees the memory associated with the session, such as cursors and select tables.

- **Quit cursors (Current)**: Quits the current session
- **Quit cursor(s) (All)**: Quits all open sessions; automatic when Omnis quits