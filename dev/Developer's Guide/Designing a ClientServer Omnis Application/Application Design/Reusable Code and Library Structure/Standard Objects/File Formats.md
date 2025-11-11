# Menu Organization

## Common Menu (MN_Common)

A menu that serves as a code repository within a project (complex SQL queries against a shared database, for example).

## Universal Menu (MN_Universal)

A menu that serves as a code repository throughout all applications in your organization (standard error handling, help routines, and similar procedures).

## Lists Menu (MN_Lists)

A menu that serves as a repository for global lists, making it easy to track list definitions and simplifying list housekeeping.

## Menu Structure and Organization

Most menus correspond to subsystems of your application. You can organize reusable code and variables for the subsystem by putting them into the appropriate menu as procedures (see below for a suggested numbering scheme for menu procedures). 

For example, if you built standard, reusable SQL procedures that insert, update, delete, and query based on the mapping from the client data dictionary to the server data dictionary, you can group these procedures in a SQL menu. Bear in mind that these procedures do not need to appear as menu items in the menu; they are just procedures in the menu procedure container.

# File Formats

Client Server Programming goes into more detail on using file formats in client/server programming, but in anticipation, you can use file format objects to represent the structure of data that your application sees. File formats provide a useful way of organizing fields into groups that correspond to objects in your application, and that you can fill in with data from a database using SQL. If you carefully design your application view of the database, you can treat the file formats as the local data dictionary for your application data.