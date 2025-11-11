# Parameter Validation Examples

## Basic Range Validation

```omnis
Parameter P_Price (number 2 dp)

If P_Price < 50
   P_Price = 50
Else if P_Price > 5000
   P_Price = 5000
End if
```

## Alternative: Quit with Flag

Alternatively, you could quit the procedure, setting the flag for later testing:

```omnis
Parameter P_Price (number 2 dp)

If P_Price < 50 | P_Price > 5000
   Quit procedure (flag set)
End if

Quit procedure (flag clear)
```

# Omnis SQL and Local Databases

Not all development of client/server applications is done using client/server technology. Often, you will want to develop your applications on a personal computer not even connected to a network. But you also want the assurance of using exactly the same interfaces and commands you will use in the finished application.

The Omnis SQL DAM lets you develop your application using Omnis data files. The appendix on Omnis data files details what you can do with direct Omnis commands; this section describes how to use Omnis SQL. It assumes a working knowledge of SQL and covers only those SQL elements that differ from ANSI standard SQL.

> **Note:** Omnis SQL is not a complete implementation of SQL, and you will eventually want to move to the target server DBMS to complete your programming. Omnis SQL provides a kind of prototyping facility, not a comprehensive, client/server development environment. The following description of Omnis SQL assumes a knowledge of ANSI SQL and limits itself to explaining features added to the ANSI definition or departures from the ANSI definition. See any of the books on SQL cited in Developing Client/Server Applications in Omnis for more information on using SQL, and the books on ANSI SQL or the standard itself for information on the standard.

## SQL Grammar Conventions

The following sections show the grammar of Omnis SQL using BNF (Backus-Naur Form) diagrams. These diagrams show how to construct a valid SQL statement using the following conventions:

### Keywords

SQL keywords are special words that appear in upper case in the syntax diagrams; you can use mixed case, but Omnis does not distinguish upper from lower case with SQL; you cannot name objects such as file formats, fields, or variables you use in SQL statements with keyword names; see the appendix on SQL Keywords for a list of keywords.

### Parameters

SQL statements use objects of various kinds; the syntax diagram uses lower case italics parameters to show when to use a particular kind of object; for example, `table_name` indicates a table name and `column_name` a column name. A literal is any of a number, real number (expressed in scientific notation with a mantissa and exponent), or string in single quotes (`'string'`).

### Elements

The named syntax diagrams show different SQL elements which you can use in various parts of SQL statements; use of a lower case word indicates an element defined in another diagram.

### Diagrams

The syntax diagrams below use the standard BNF notation from the ANSI standard:
- Vertical bars (`|`) indicate alternatives
- Square brackets (`[]`) indicate optional elements
- Ellipses (`...`) indicate repeating elements
- Braces (`{}`) group sequences of elements
- The phrase "comma list" indicates a list of elements separated by commas (element 1, element 2, element 3, for example)

Each statement includes a note specifying what parts of the statement depart from the ANSI 1989 standard for SQL.