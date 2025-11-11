# SQL Server

## Host Name Configuration

The host name is the name of the SQL Server alias.

### Macintosh

On the Macintosh, you will find this name in the `interfaces` file. Look for a line starting with the word `query`. The name above this line is the SQL Server alias.

### Windows

On Windows, look in the `WIN.INI` file for the `[SQLSERVER]` section. Each server alias has a line starting with the alias followed by an equal sign and the server information.

## Authentication

The user name and password are the SQL Server logon user name and password.

## Additional Configuration

If you need to set up or change the alias and server information, see the SQL Server documentation or call SQL Server technical support.