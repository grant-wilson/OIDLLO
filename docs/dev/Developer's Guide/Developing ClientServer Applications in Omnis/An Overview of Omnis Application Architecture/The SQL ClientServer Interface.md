# The Current Record Buffer and SQL Client/Server Interface

When a procedure calculates a variable, Omnis puts the calculated value into the CRB. For example, in the figure above there is a local variable D and has a parameter C, both values stored in the CRB. When you retrieve data from a server, Omnis puts the retrieved row into the corresponding file format record in the CRB. For example, in the figure, servers S1 and S2 supply the rows for the Customer and Invoice file formats in the CRB; the `wCustomer` and `wInvoice` windows display and set these values, also in the CRB.

Chapter 6 goes into more detail on the way the CRB manages client memory as views of the server data.

## The SQL Client/Server Interface

Omnis provides connections, called Data Access Modules (DAMs), to all the leading relational DBMSs. This section summarizes the client/server process; a later chapter goes into more detail on how to use the client/server features of Omnis.

The DAM lets your client application connect to one or more servers. The DA session is one connection to a server. You can connect multiple sessions to one server or to different servers, depending on the capabilities of the underlying server software. At any given time, SQL commands you issue apply to the current session. You can switch from session to session within your application by changing the current session.

### Establishing a Connection

The first thing you do after starting the session is to logon to the server using the appropriate server name (host name in Omnis), user name, and password for the server and database.

### Working with Transactions

Once you've established a session, you start a transaction: a logical unit of work. Most servers automatically start a transaction for you. You can then submit multiple SQL statements to the server until you have finished the sequence of commands that constitute a unit of work. For example, a travel agent application could add a tour and all the specific tour dates as a single unit of work, since they go together. Once you've completed the work, you tell the server by committing the transaction, and it finalizes the database changes. Or, you can at any time roll back the transaction, removing all the work done back to the start of the transaction. Some systems permit you to mark points in the middle of the transaction (savepoints or checkpoints) that give you even more control over rolling back.

### Data Manipulation and Querying

Within the transaction, you can either manipulate data or query it. Data manipulation operations include insert, update, and delete—all SQL statements. All of these statements can take client data and use it to perform the operation: adding, changing, or removing data from the server database. You can build a SQL script, a sequence of SQL statements, or you can immediately perform a single SQL statement.

Querying data is more complex because you not only have to map data to the server, you have to map multiple rows of data coming back to the client from the server. To facilitate this, SQL provides a cursor, a named pointer to the current record in the select table being retrieved from the server. You create the cursor with a SQL SELECT statement, send the SQL to the server, then fetch the rows returned one (or even several) at a time in a loop. You can have several cursors, with one being the current cursor, and you can switch between them either explicitly or implicitly using cursor names.

### Retrieving Data

You have several choices for ways to map and to retrieve data into your client application:

- Define a list and build it from the select table
- Map the select table columns to Omnis fields and fetch a row
- Retrieve the select table into an export file

You can retrieve the entire select table at once into a suitably defined list of records, so you don't need to loop at all. You can map the data to fields in several ways: field by field, using a file format, a combination of the two, or any other way of identifying a field name. Once mapped, you fetch a row at a time. Retrieving the list directly into an export file is a shortcut that lets you avoid the overhead of transferring the data through the application.

After committing or rolling back the transaction, you then start another transaction or logoff the server.

### Server-Specific Features

Omnis lets you access many of the special features that different database servers offer, such as large, binary objects; special transaction and cursor features; database procedures and programming languages; and date handling. Using these features presents you with a tradeoff: you can either make your client code able to run against any SQL server, or you can target it to a specific type of server and exploit the special features on that server. Which you choose to do depends entirely on the requirements for your application.

## Session Object Capabilities

The session object lets you:

- Start, quit, or reset a session
- Set host name, user name, password, and database version
- Set batch size (number of rows fetched in one fetch)
- Logon or logoff
- Prepare current session (sets up the current cursor for execution)
- Commit or roll back the transaction
- Set the transaction mode (automatic, generic, or server)
- Describe sessions and cursors
- Set character mapping (mapping two different character sets)
- Set session preferences
- Set current session

## Database Information

Once you connect to a database, you can get information about the database and its tables:

- Describe database (tables or views)
- Describe table (columns or indexes)

## SQL Operations

To use SQL, you can:

- Begin, add to, execute, or end a SQL script
- Get or set a SQL script
- Perform a SQL statement

### Cursor Operations

For a query using a cursor, you can:

- Declare and open a cursor
- Set current cursor
- Build list from select table
- Map fields to host
- Describe results
- Fetch next, previous, first, last, or current row

## Learning SQL

If you want to learn SQL, there are several good books on the subject:

- James N. Groff and Paul N. Weinberg, *Using SQL*, Osborne McGraw-Hill, 1990.
- George Koch and Robert J. Muller, *ORACLE7: The Complete Reference*, 2nd Edition, Osborne McGraw-Hill, 1993.
- Aloke Nath, *The Guide to SQL Server*, Addison-Wesley, 1990.
- Peter Stephenson and Genn Hartwig, *SQL: Self-Teaching Guide*, Wiley, 1992.
- J. Harvey Trimble, Jr., and David Chappell, *A Visual Introduction to SQL*, Wiley, 1989.
- Wellesley Software, *Learning Advanced SQL*, Prentice Hall, 1992.

The book *SQL and Relational Basics*, by Fabian Pascal, M&T Books, 1990, gives you a good background education in relational databases as well as in elementary SQL.

## Omnis Data Files

In addition to third-party relational servers, you can also use Omnis data files, a basic, non-SQL database with some special Omnis commands. See the appendix on Omnis Data Files for more detail on using Omnis data files. You can also use Omnis data files through the Omnis SQL DAM, which provides a version of ANSI SQL that works with the underlying Omnis database management software. You can even share data files on a network server; but Omnis data files do not provide full client/server functionality, even through the DAM. One use for data files is as a local database that you can use instead of having to connect to a server during development of your client application.