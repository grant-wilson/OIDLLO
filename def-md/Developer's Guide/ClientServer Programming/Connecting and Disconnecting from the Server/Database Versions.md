Database Versions

The Set database version command has a set of options that let you identify the version of the database to
use.  For direct DAMs, this may mean versions of the software, such as ORACLE V6 or ORACLE7.  For
middleware Modules, this may mean the database manager to which you want to connect through the
middleware.  The following table shows the various database version  names and what they mean.

(cid:112)(cid:32) Many DAMs have a default database version; the table marks these as "(default)".  If you
don't use the Set database version command, you get this version by default.  You should
usually supply the database version to avoid problems with mismatching server access and
server type.

DAM
DAL

DAL

Database Version
DAL
INGRES
ORACLE5
ORACLE6
OS/2EE
RDB
SQLSERVE
SQLSERVER
SYBASE

Description
default
INGRES
ORACLE
ORACLE V6
OS/2 Extended Edition
Rdb
SQL Server
SQL Server
SYBASE

DAM
EDA/SQL
INFORMIX INFORMIX

Database Version
EDASERVER

INFORMIX-ONLINE
INFORMIX-SE

INGRES

ODBC

Omnis SQL

ORACLE

Rdb
SequeLink

ORACLE6
ORACLE7
RDB
ORACLE5
ORACLE6
INGRES
SQLSERVE
RDB
OS/2EE
DB2

Description
EDA/SQL (optional)
INFORMIX
Same as INFORMIX (default)
Maps character columns by
createnames differently (see below)
No database version; do not use the Set
database version command
No database version; do not use the Set
database version command
No database version; do not use the Set
database version command
ORACLE V6
ORACLE7 (default)
Rdb (default)
ORACLE V5
ORACLE V6
INGRES
SQL Server
Rdb
OS/2 Extended Edition
DB2

DAM
SequeLink
(contd)

SQL Server

Database Version
AS/400

Description
AS/400

INFORMIX
INFORMIX-SE
INFORMIX-ONLINE
SQLSERVER
SQLSERVE
SYBASE
MSSQLSERVER
MSSQLSERVE
MICROSOFT
DB2
GATEWAY

INFORMIX
INFORMIX-SE
INFORMIX-ONLINE
SQL Server (default)
Synonym for SQLSERVER
Synonym for SQLSERVER
Microsoft SQL Server
Synonym for MSSQL SERVER
Synonym for MSSQLSERVER
Gateways to DB2
Generic gateways

(cid:73)(cid:32) DAL does nothing with the several database version parameters.  EDA/SQL uses the host
name to set the type of database server; see the section below on Logging On for details.

When you logoff from a SQL Server session, the DAM resets the database version to SQLSERVER.  Most
of the versions behave identically.  The Microsoft versions differ by reporting the maximum size of text and
image fields as 64K rather than as 2G bytes.  When you use the DB2 version, the DAM passes any

