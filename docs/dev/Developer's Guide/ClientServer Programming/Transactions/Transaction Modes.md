# Transaction Modes

There are as many types of transaction processing as there are server DBMS packages. Omnis provides some options for transactions that lets you choose how server-specific you want to be.

## Setting Transaction Modes

The `Set transaction mode` command lets you set transaction processing in the current session to one of these values:

### Automatic

Commit or roll back each SQL statement automatically as soon as the next SQL command starts (`Begin SQL script`, `Perform SQL`, or `Reset cursor` command) or the statement fails.

### Generic

Implement basic transaction processing using the `Commit current session` and `Rollback current session` commands.

### Server

Rely on server transaction processing commands only; see the DBMS documentation for the default transaction mode.

## Important Considerations

> **Note:** The SQL Server DAM defines automatic transaction mode as committing after the execution of each SQL statement; it uses SQL Server transaction management, so the commit happens as part of the SQL Server processing rather than on the return to the Omnis client.

> **Warning:** Unless you can code a full unit of work with a single SQL statement, leaving the default automatic commit on is probably not what you want to do. It's fine if all you are doing is selecting data from the server, but if you are changing data, you will probably want to have more control over the transaction.

> **Note:** With INFORMIX, you should not use Automatic transaction mode. INFORMIX closes all cursors at the end of each transaction. If you automatically end the transaction after each SQL statement and you are using multiple cursors, any SQL statement with one cursor will close all the other cursors. Although this is somewhat drastic, similar considerations apply in most DBMSs with anything more than simple, one-statement SQL code.

## Managing Transactions

With **generic transaction mode**, you can:
- Commit the current session and transaction with the `Commit current session` command
- Roll back the session and transaction with the `Rollback current session` command

With **server transaction mode**, you must use the server-specific SQL statements or functions to implement transactions. You can also commit and roll back with the standard SQL commands `COMMIT WORK` and `ROLLBACK WORK`, if your database manager provides that command, in server mode.

> **Warning:** It's generally better to use the generic Omnis commands rather than SQL, as the Omnis commands can take care of some Omnis-specific issues when you commit or roll back.

> **Note:** The server may commit or roll back the transaction under certain circumstances such as errors of a certain type, server shutdown, procedures with embedded commits and rollbacks, or data definition (DDL) statements such as `CREATE TABLE`. See your DBMS documentation for more information about transaction management in your type of server.

## Compatibility

The `Set autocommit` command exists for compatibility with previous versions of Omnis and is equivalent to the `Set transaction mode` command options automatic and server.

## Transaction Workflow Diagram

```
Transaction 1        Transaction 2        Transaction 3        Transaction 4
     |                    |                    |                    |
Start session            |                    |                    |
     |                    |                    |                    |
Acquire Locks            |                    |                    |
     |              Acquire Locks             |                    |
     |                    |              Acquire Locks             |
     |                    |                    |              Acquire Locks
     |                    |                    |                    |
     |              Commit current            |                    |
     |                 session                |                    |
     |                    |             Rollback current           |
     |                    |                 session                |
     |                    |                    |              Close session
     |                    |                    |                    |
Release Locks       Release Locks       Release Locks       Release Locks
     |                    |                    |                    |
     v                    v                    v                    v
                            Database
```