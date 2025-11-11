# Set database version

Sets the server type or version used by the current DA Module.

**Platform:** All

**Parameters:** Server type

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Set database version {server-type}
```

This command sets the server type or version used by the current DA Module. It should be issued after the `Start session` command and before the `Logon to host` command. With Oracle5 and Oracle6, it can be issued at any time and causes the calls to the data dictionary used by the DA Module's interface to be modified.

For example:

```omnis
Start session {ORACLE}
Set database version {ORACLE5}
```

At the time of writing, the implemented `Set database version` parameters are:

| DA Module  | Server type(s) |
|------------|----------------|
| ORACLE     | ORACLE5, ORACLE6 |
| SQLSERVE   | SQLSERVE, GATEWAY |
| SQLINK     | ORACLE5, ORACLE6, INGRES, SQLSERVE, RDB, OS/2EE, AS/400, DB2, INFORMIX |
| O7DAL      | None |
| O7RDB      | None |
| O7EDA      | None |
| OMNISSQL   | None |