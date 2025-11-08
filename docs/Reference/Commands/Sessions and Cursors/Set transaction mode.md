Set transaction mode

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

Automatic, Generic, or Server

Set transaction mode (Automatic|Generic|Server)

This command manages SQL transactions and controls when a transaction is committed to the dbms. Set
transaction mode has three options: Automatic, Generic, and Server.

With the Automatic option Set transaction mode behaves much like Autocommit (On) whereby each Omnis
Execute/Perform SQL script is treated as a separate transaction which gets committed to the dbms
automatically. An error will cause Omnis to roll back the transaction.

With the Generic option the DA Module in use will maintain a “generic” transaction environment.

With the Server option the DA Module in use takes complete control and uses the server SQL dialect.

