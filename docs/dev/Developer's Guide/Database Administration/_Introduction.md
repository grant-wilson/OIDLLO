# Database Administration

There are a series of tasks involving a database that are outside the scope of application development. Developing an application only requires that you have access to a database, but that database does not appear as a magical act of creation—somebody has to build it and maintain it. The person charged with these tasks is the database administrator.

## Administrator Responsibilities

Usually, each database is the responsibility of a single database administrator or database administration group (for larger databases). Tasks these administrators perform depend on the nature of the DBMS software, but usually include:

- Creating, changing, and dropping tables
- Indexing tables for improved performance
- Managing the space allocation for data and indexes
- Managing security through building sets of users and assigning privileges to those users
- Managing stored procedures and other database objects shared by several applications
- Managing database failure recovery
- Backup and restoration of data
- Transfer of data from database to database

## Omnis SQL Object Browser

Omnis includes a tool to help you administer your database, the Omnis SQL Object Browser, introduced in Chapter 1. When you load the Workbench, Omnis automatically starts the SQL Object Browser. You can use it to log on to one or more servers and to accomplish several administrative tasks from the above list.

> **ℹ️ Note:** The SQL Object Browser accesses servers using Omnis SQL, ORACLE, and SQL Server only, and the features supporting Omnis SQL are limited to managing sessions and getting session information. Each of these servers has a different array of objects specific to that type of server. The pushbuttons on the tool bar change to reflect these differences, and you will see different dialogs that reflect the differences in the server dialect of SQL.

> **⚠️ Warning:** If at any point in working with the SQL Object Browser or other Omnis tools you experience a problem that crashes Omnis while logged on to a server, you should restart your workstation to clear the problem before attempting to start Omnis again. Often a crash will leave the software that connects to the server in an unpredictable state with no way to recover.

> **💡 Tip (Macintosh):** If it seems to you that it takes a long time to display lists of database objects such as tables or views in the SQL Object Browser, you may have a less-than-optimal memory allocation in your DAM. See Client/Server Programming to set this memory allocation resource in the DAM file.

> **💡 Tip:** Many of the more advanced options available in the SQL Object Browser will not seem to make sense if you are not a SQL Server or ORACLE expert. This manual does not attempt to document all the aspects of the underlying servers. As with most things that don't make sense, you're probably better off getting help from an expert rather than trying to make it do what you want. Please do experiment with the features, but you should realize that most of them relate directly to the way the underlying server (SQL Server, Omnis, and ORACLE) do things. Going to the source, with expert help, is a better idea than trying to use SQL Object Browser features you don't understand.