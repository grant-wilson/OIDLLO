# Database Versions

The `Set database version` command has a set of options that let you identify the version of the database to use. For direct DAMs, this may mean versions of the software, such as ORACLE V6 or ORACLE7. For middleware Modules, this may mean the database manager to which you want to connect through the middleware. The following table shows the various database version names and what they mean.

> **Note:** Many DAMs have a default database version; the table marks these as "(default)". If you don't use the `Set database version` command, you get this version by default. You should usually supply the database version to avoid problems with mismatching server access and server type.

## Database Version Reference

### DAL

| Database Version | Description |
|-----------------|-------------|
| DAL | default |
| INGRES | INGRES |
| ORACLE5 | ORACLE |
| ORACLE6 | ORACLE V6 |
| OS/2EE | OS/2 Extended Edition |
| RDB | Rdb |
| SQLSERVE | SQL Server |
| SQLSERVER | SQL Server |
| SYBASE | SYBASE |

### EDA/SQL

| Database Version | Description |
|-----------------|-------------|
| EDASERVER | EDA/SQL (optional) |

> **Important:** DAL does nothing with the several database version parameters. EDA/SQL uses the host name to set the type of database server; see the section below on Logging On for details.

### INFORMIX

| Database Version | Description |
|-----------------|-------------|
| INFORMIX | INFORMIX |
| INFORMIX-ONLINE | Same as INFORMIX (default) |
| INFORMIX-SE | Maps character columns by createnames differently (see below) |

### INGRES

No database version; do not use the `Set database version` command.

### ODBC

No database version; do not use the `Set database version` command.

### Omnis SQL

No database version; do not use the `Set database version` command.

### ORACLE

| Database Version | Description |
|-----------------|-------------|
| ORACLE6 | ORACLE V6 |
| ORACLE7 | ORACLE7 (default) |

### Rdb

| Database Version | Description |
|-----------------|-------------|
| RDB | Rdb (default) |

### SequeLink

| Database Version | Description |
|-----------------|-------------|
| ORACLE5 | ORACLE V5 |
| ORACLE6 | ORACLE V6 |
| INGRES | INGRES |
| SQLSERVE | SQL Server |
| RDB | Rdb |
| OS/2EE | OS/2 Extended Edition |
| DB2 | DB2 |
| AS/400 | AS/400 |
| INFORMIX | INFORMIX |
| INFORMIX-SE | INFORMIX-SE |
| INFORMIX-ONLINE | INFORMIX-ONLINE |

### SQL Server

| Database Version | Description |
|-----------------|-------------|
| SQLSERVER | SQL Server (default) |
| SQLSERVE | Synonym for SQLSERVER |
| SYBASE | Synonym for SQLSERVER |
| MSSQLSERVER | Microsoft SQL Server |
| MSSQLSERVE | Synonym for MSSQLSERVER |
| MICROSOFT | Synonym for MSSQLSERVER |
| DB2 | Gateways to DB2 |
| GATEWAY | Generic gateways |

## Special Behavior Notes

When you logoff from a SQL Server session, the DAM resets the database version to `SQLSERVER`. Most of the versions behave identically. The Microsoft versions differ by reporting the maximum size of text and image fields as 64K rather than as 2G bytes. When you use the `DB2` version, the DAM passes any