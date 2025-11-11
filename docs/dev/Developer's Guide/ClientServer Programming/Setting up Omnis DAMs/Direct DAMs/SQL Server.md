# SQL Server DAM Configuration

## Rdb Transport Type Configuration

Use the Rdb-specific keyword `SETTRANSPORTTYPE` with `ATK` as the parameter. This will cause all subsequent logons to use Appletalk instead of DECnet.

Alternatively, use the SQL/Services control panel to select the desired protocol.

For TCP/IP, you can either use the SQL Services control panel or the `SETTRANSPORTTYPE` keyword with `TCPIP` as the parameter.

## SQL Server

The SQL Server DAM software lets Omnis connect to Microsoft or SYBASE SQL Server.

### Requirements

You will need the following software to use the SQL Server DAM:

- **For Macintosh**: Version 4.0.2 or later of Open Client (from Sybase Corporation)
- **For Windows**: Version 4.2 or later of Open Client (from Microsoft Corporation)

### Configuration

You need to make sure that your Macintosh interfaces file or your Windows `WIN.INI` file contain the correct SQL Server sections for connecting through the right network library and to the correct server. See the SQL Server and Open Client documentation for more information, or call SQL Server Technical Support for assistance in setting up your client machine properly.