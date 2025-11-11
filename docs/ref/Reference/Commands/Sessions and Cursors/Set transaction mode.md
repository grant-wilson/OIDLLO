# Set transaction mode

This command manages SQL transactions and controls when a transaction is committed to the DBMS.

**Platform:** All

**Parameters:** Automatic, Generic, or Server

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Set transaction mode (Automatic|Generic|Server)
```

## Description

`Set transaction mode` has three options: Automatic, Generic, and Server.

### Automatic
With the Automatic option, `Set transaction mode` behaves much like `Autocommit (On)` whereby each Omnis `Execute`/`Perform SQL script` is treated as a separate transaction which gets committed to the DBMS automatically. An error will cause Omnis to roll back the transaction.

### Generic
With the Generic option, the DAM in use will maintain a "generic" transaction environment.

### Server
With the Server option, the DAM in use takes complete control and uses the server SQL dialect.