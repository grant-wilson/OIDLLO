# Transactions

The overview introduced the basics of transaction management. To manage transactions in Omnis, you have several commands in addition to the native SQL facilities for transaction management.

## Transaction Lifecycle

A transaction, as noted earlier, is a complete, logical unit of work. When you start a session and log on to a server, you start a transaction. You then progress through SQL statements, acquiring read and write locks on data rows and tables, until you finish the unit of work or encounter a problem.

If you finish successfully, you commit the transaction; if you encounter an error, you roll back the transaction. Both actions finalize the transaction in the server database:

- **Commit** finalizes the changes
- **Rollback** restores the database to what it was at the beginning of the transaction

The commit or rollback frees all locks (more or less, depending on the server type) and clears various other server and client resources, such as cursors. You can then either logoff the server or start another transaction. The diagram below shows the life cycle of a session.