# ORACLE

The ORACLE DAM does not use the `Set hostname` command. Use the `Set username` command to specify the entire ORACLE logon string:

```omnis
Set username {username/password@T:server:SID}
```

Alternatively, specify the user name and password separately in the `Set username` and `Set password` commands. The `T` refers to the TCP/IP protocol; use `AT` for AppleTalk. The `server` is the name of the server. The `SID` is the name of the database on the server, which Netware servers don't require.

# RDB

The host name is the name of the VAX/VMS Rdb server node. The user name and password are the logon user name and password for the Rdb database. After you logon to Rdb, you must attach to a database. Use the Rdb SQL statement `ATTACH` for this purpose. You can use `ATTACH` to switch all the cursors between different databases. For example:

```omnis
Perform SQL {ATTACH 'FILENAME SYS$COMMON:[[SYSHLP.EXAMPLES.RDBVMS]PERSONNEL'}
```

Make sure to use two open square brackets when you want to send one to the server.

> **Note:** You can only use the `ATTACH` statement when no transaction is active. Use `Commit current session` or `Rollback current session` to end the current transaction before using the `ATTACH` statement.