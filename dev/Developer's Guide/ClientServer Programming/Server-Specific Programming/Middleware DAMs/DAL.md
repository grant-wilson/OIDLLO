# RPCPASSWORD

```omnis
<RPCPASSWORD>server:password
```

## Parameters

- **server**: The name of the remote server, which comes from the `srvname` column of its `sysservers` system table
- **password**: The password that the server to which you are logged on uses to access the server specified in the first part of this command

## Description

An RPC or stored procedure can invoke procedures on another server. To do this, the server that the first procedure is running on must log into the other server. You can set up a password to use when logging onto that server. This associates the specified password with the specified server with this connection to the DBMS. You can call this multiple times to establish passwords for different servers.

If the server name is empty (that is, you provide no text before the colon), then the password is a 'universal' password that you can use with any server for which you haven't already established a password.

> **Note:** You can put spaces before and after the colon; the DAM ignores these and does not consider them part of the servername or password.

---

# Middleware DAMs

## DAL

You can break into a long query in DAL by pressing Ctrl/Cmnd-. (period). The DAL DAM checks for this periodically and breaks back into your procedure.