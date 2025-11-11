# Describing the Database Schema

This section shows you how to use Omnis commands in procedures to describe the database schema. It discusses schemas and data dictionaries and details how the different database managers implement them, but focuses on the standard access to this information that Omnis provides. There is a reference to the data mapping charts in the appendix.

## Data Dictionaries

Most relational databases have integrated data dictionaries. A data dictionary is a repository that details the database schema as defined above. All SQL data dictionaries contain information about tables, columns, indexes, and views, though each has different information. Each DBMS structures the data dictionary differently; usually, it is a set of tables belonging to some administrative user that you can query, possibly with access restrictions. See your DBMS documentation for details about an individual data dictionary.

Omnis provides a set of commands that give you access to basic data dictionary information about any database to which you can connect through a DAM. Using these commands, you can code database-independent procedures to describe your server database, no matter what its type. These commands work by creating select tables as though you had queried the information from the database. You then use standard commands to fetch the data into Omnis, as above.

## Describe database (Tables)

`Describe database (Tables)` creates a select table with one row for each server table accessible to the current session. The single column contains the table name.

The following procedure builds a list of tables available for the specified session:

```omnis
Parameter PList (List)

Local variable LV_Table_Name (Character 31)

Set current list [PList]

Define list { LV_Table_Name }

Describe database (Tables)

Build list from select table
```