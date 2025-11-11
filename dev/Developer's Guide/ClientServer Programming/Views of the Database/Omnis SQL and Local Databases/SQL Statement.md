# SQL Statement

## Syntax

```omnis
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
```

## Overview

The SQL statement is the text that goes in the `Perform SQL` command or in a SQL script starting with `Begin SQL script`. The rest of the grammar depends on this main element.

## ANSI SQL Compatibility

### Non-ANSI Extensions

ANSI SQL does not have any `DROP` or `ALTER` statements or index-related statements, so the `create_index`, `drop_index`, `drop_table`, and `alter_table` statements are not ANSI SQL.

### Unsupported ANSI SQL Statements

ANSI SQL has the following statements that Omnis does not implement. Most statements involve cursors, and Omnis implements these as commands rather than as SQL statements.

#### `close_statement`
Closes a cursor (see the `Close cursor`, `Quit cursor`, and `Reset cursors` commands)

#### `commit_statement`
Commits a transaction (see the `Commit current session` command)

#### `declare_cursor`
Declares a cursor (but see the `Declare cursor` command, an Omnis command that does something similar but not as a SQL statement)

#### `delete_statement_positioned`
Deletes a row based on current cursor position

#### `fetch_statement`
Fetches a row using the current cursor (see the `Fetch` commands)

#### `open_statement`
Opens a cursor (see the `Open cursor` command)

#### `create_schema_statement`
Creates a schema containing tables and views; Omnis does not support schemas

#### `create_view_statement`
Creates a view; Omnis does not support views

#### `grant_privilege`
Grants an access privilege on an object to a user; Omnis does not implement any SQL security