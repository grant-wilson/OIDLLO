# Getting Back Data

Getting data back from the server is really the main reason for the existence of database systems. You will find, looking at the commands in Omnis, that most of the commands have to do with getting the data into your program once the server returns it. See the section below on cursors for details on using those commands.

# Getting Back Status

You get data back from a `SELECT` statement, but you get status back from every SQL statement. The status tells you whether the server had a problem executing your request or gives you details about the successful execution of the request. See the section below on error handling for specifics about server status and what to do with it.

# Server Diversity and the Spice of Life

One of the joys of working with client/server systems is the diversity of vendor database management software. It is also one of the curses. You can find a database manager that does just about anything you want. Usually, though, you will find that any given database manager does only part of what you want, and that you have to make some hard tradeoffs in choosing the base for your application.

## Common Tradeoffs

Some of the tradeoffs include:

- Performance versus capability
- Ease of programming versus flexibility in different situations
- Hardware support versus software limitations

For example, you can find a server that blazes for certain kinds of applications but that has limited features for handling strings. Or you can find a server that has interesting extensions to SQL for handling specific problems but it can't quite handle the problem that you have. Or you need a database manager to run on the server you bought cheaply from a used computer salesman, but the only one that does requires three system programmers to install the thing.

## SQL Variations and Interface Capabilities

You will find with experience that many of the issues with database management software come down to the kind of SQL the system supports and what additional interface capabilities the system has. Since that is also the only problem that Omnis has to deal with, it is the focus for the remaining material in this chapter.

Again, the main tradeoff in using a SQL system is deciding whether you want to commit yourself to a particular version of SQL or whether you want to write applications that run on several different servers. Even if you choose the latter course, you can do it in two ways:

- Use only standard SQL
- Write separate subsystems for the different database managers

## ANSI SQL Standards

The ANSI standard for SQL (ANSI-1989) is a limited standard based on versions of SQL available in the early 1980s. Still, not all database managers provide the full range of features that the standard calls for. Omnis SQL, for example, is not intended for full-scale server use and therefore supports only a subset of the ANSI standard.

For a detailed look at the ANSI-1989 standard, see:

- Chris J. Date, *A Guide to the SQL Standard*, 3rd edition, Addison-Wesley, 1993.

In any case, most programmers will find that limiting themselves to ANSI standard syntax generally means losing a great deal of power, performance, and flexibility. Most vendor SQL implementations are much more powerful than the standard. As well, some systems add in stored procedures using a proprietary programming language (ORACLE7, SQL Server, EDA/SQL) that let you actually write part of your program in the database language instead of in your application programming language. This has all kinds of advantages from higher performance to being able to share code between applications; but it is not standard, and you can't move the stored code to another database manager.

The latest ANSI standard (ANSI-1992) is much more full-featured, but there are no implementations of this standard at this writing.

For a detailed look at this standard, see:

- Jim Melton and Alan R. Simon, *Understanding the New SQL: A Complete Guide*, Morgan Kaufmann, 1993.

Thus, the limitations of the standard and the advantages of the vendor implementations of SQL give you a very hard choice to make in deciding whether to write portable SQL or to focus on a particular database manager (or write separate libraries for different managers).

## Omnis Features for Portability

Omnis does have some features that can make your porting job easier. See the section below on using the name functions for database manager independence.