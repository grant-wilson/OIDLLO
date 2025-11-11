# Client/Server Programming

This chapter tells you what you need to know to connect to a myriad of server databases. Although it contains some references to programming, it is important to gain an understanding of the client/server interface before diving deeply into the Omnis programming language.

## How Data Access Modules Work

This section gives you an overview of the Omnis data access architecture with the goal of providing you with an understanding of the different pieces that make it possible to develop a client/server application. This section expands on the overview in Developing Client/Server Applications in Omnis.

### Brokering SQL to Servers and Data to Clients

The two essential features of client/server computing are the sending of requests from the client to the server and the resultant transmission of data from the server to the client. In the best of all possible worlds, the client asks exactly for what it needs and the server responds with exactly that much data. The key reasons for this architecture are:

- To minimize the amount of data transmitted over the network
- To minimize the need for the client workstation to process data requests
- To enable standard data access mechanisms to reduce the application programming workload

So the key to understanding client/server computing is to understand the interface between the client and the server. Data Access Modules provide this interface for three kinds of software for database manager access:

- Vendor APIs
- Middleware
- Gateways

The vendor application programming interface (API) provides a direct connection to a particular kind of server. For example, Oracle Corporation, SYBASE Corporation, Informix Corporation, and ASK Corporation all provide APIs for their products (ORACLE, SYBASE, INFORMIX, and INGRES, respectively). Data Access Modules that use these interfaces are called direct DAMs because they access the underlying DBMS directly through the API.

> **Note:** Certain DAMs use the interface from Omnis 7 version 2.2 and are backward compatible with that release (indicated with the annotation "2.2"); others require the current version of Omnis.

#### Direct DAMs

Omnis provides the following direct DAMs:

- **INFORMIX** - connects to INFORMIX for Windows
- **INGRES** - connects to INGRES for Windows (2.2)
- **Omnis SQL** - connects to Omnis data files through the local Omnis SQL interface
- **ORACLE** - connects to ORACLE version 6 and ORACLE7 with full use of PL/SQL for Macintosh and Windows
- **Rdb** - connects to Rdb for Macintosh and Windows (2.2)
- **SQL Server** - connects to SQL Server for Macintosh and Windows

#### Middleware DAMs

Middleware is software that provides a common API for several different vendor database managers. For example, you can use ORACLE directly, or you can use it through DAL, SequeLink, EDA/SQL, or ODBC middleware. As well as providing support to relational database managers, middleware often supports nonrelational systems as well. The middleware accepts standard SQL and translates it into or passes it through to the underlying data access mechanism. So, for example, you can use ODBC to request data from dBase databases as well as from relational databases.

Omnis provides the following middleware DAMs:

- **DAL** for Macintosh and Windows (2.2)
- **EDA/SQL** for Macintosh and Windows (2.2)