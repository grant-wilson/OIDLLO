SQL Statement
SQL_statement ::=

create_table_statement
| create_index_statement
| delete_statement_searched
| drop_index_statement
| drop_table_statement
| insert_statement
| select_statement
| update_statement_searched
| update_statement_positioned
| alter_table_statement

The SQL statement is the text that goes in the Perform SQL command or in a SQL script starting with
Begin SQL script.  The rest of the grammar depends on this main element.
(cid:73)(cid:32) ANSI SQL does not have any DROP or AltER statements or index-related statements, so

the create index, drop index, drop table, and alter table statements are not ANSI SQL.

ANSI SQL has the following statements that Omnis does not implement.  Most statement
involve cursors, and Omnis implements these as commands rather than as SQL
statements.

q close_statement

closes a cursor (see the Close cursor, Quit cursor, and Reset cursors commands)

q commit_statement

commits a transaction (see the Commit current session command)

q declare_cursor

declares a cursor (but see the Declare cursor command, an Omnis command that does something
similar but not as a SQL statement)

q delete_statement_positioned

deletes a row based on current cursor position

q fetch_statement

fetches a row using the current cursor (see the Fetch commands)

q open_statement

opens a cursor (see the Open cursor command)

q create_schema_statement

creates a schema containing tables and views; Omnis does not support schemas

q create_view_statement

creates a view; Omnis does not support views

q grant_privilege

grants an access privilege on an object to a user; Omnis does not implement any SQL security

