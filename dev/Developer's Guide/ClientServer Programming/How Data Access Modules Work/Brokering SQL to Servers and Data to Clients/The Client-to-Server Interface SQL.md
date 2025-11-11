# ODBC and SequeLink Support

- ODBC for Windows
- SequeLink for Macintosh and Windows

## Database Gateways

A gateway is a channel through one database manager to another database manager. You can, for example, query data in a DB2 database using an ORACLE query once you set up the connection in the ORACLE database.

Omnis can access any gateway supported by the middleware and direct DAM servers.

> **Note:** Blyth does not test Omnis with gateways; if you have problems, please consult the vendors of the server software.

## Multiple Sessions

Omnis goes one step further in helping you with client/server interfaces in that it permits you to establish sessions with several data managers at once (or multiple sessions with a single database manager if that is possible). *Developing Client/Server Applications in Omnis* gives you an overview of this multiple-session process. See the section below on multiple sessions for details on commands.

## The Client-to-Server Interface: SQL

For various reasons, the relational database language SQL (Structured Query Language) has emerged as the foremost client-to-server request language. The client builds a SQL statement and sends it to the server, usually as text. The server parses the statement into data access requests, optimizes the requests based on its server architecture, executes the requests, and returns the requested data to the client.

### SQL Capabilities

One reason for the success of SQL is that the language supports more than just queries; it also provides statements for inserting, updating, and deleting data. As well, the language contains a complete database administration language for creating, modifying, and dropping the various objects that constitute the database. SQL is a complete database access language.

However, SQL is not a complete programming language, as it has no looping statements (for example, no `while` or `for` loops) and no conditional statements (`if-then-else`). You just get data back as a table, and you must embed the SQL in a programming language to access the rows of the table.

### SQL Standards and Variations

As well, not all SQLs are created equal, despite there being an ANSI standard for the language. The ANSI standard provides a minimal set of functions needed for most database access tasks, but most database programmers need more than that to be maximally effective in creating server requests. As a result, most database management systems provide extended versions of SQL with many more features than the standard. While this makes them more powerful and flexible, it also means that it is difficult for database programmers to write SQL that you can use with more than one database manager. Using standard SQL usually requires more application coding to do things the standard does not have, such as string manipulation.

### Design Considerations

One of the first decisions you must make in designing a client/server application is whether to make the code portable between data managers or to take advantage of the special DBMS language features. Taking the first path lets you make your application available to a more diverse client base; the second path focuses on performance and minimizing application code.

### Embedding SQL in Applications

Having made this decision, you must decide how to embed SQL in your application. Using SQL with a third-generation language such as FORTRAN or C, you usually have the choice of using the proprietary application programming interface (API) the vendor supplies or using embedded SQL (ESQL), a standardized extension to the standard SQL language that lets you embed SQL in a programming language using the same syntax for different languages. On the client side, ESQL provides a way to build the SQL