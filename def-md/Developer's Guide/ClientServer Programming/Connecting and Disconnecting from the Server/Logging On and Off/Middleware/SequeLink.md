SequeLink

The SequeLink host name takes the form

p1/:p2:p3:...:pn

where p1 is connect parameter 1 and p2 through pn are connect parameters 2 onwards in the SequeLink
documentation.  Some examples of p1 are:  ssp AppleTalk, ssp DECnet, ssp ADSP, ssp APPC, or ssp
MacTCP.  The other parameters depend on the network.  For DECnet the connect parameters are:

:service:node:user:password

where service is the SequeLink service name, node is the DECnet node name of the host, user and password
are VMS logon parameters.  For TCP the connect parameters are:

:host:service:user:password

where host is the name of the TCP host, service is the name of the SequeLink service, user and password are
host logon parameters.  For AppleTalk (ADSP) networks, the connect parameters are:

:service:zone:user:password

where service is the name of the SequeLink service, zone is the AppleTalk zone name of the server, and
user and password are host system logon parameters.

User name and password correspond to logon1 and logon2 in the TechGnosis documentation.  If you don't
supply all the parameters on the Macintosh, the DAM prompts you for them.  The Windows version may
give you an error message.  The tables below show the meanings of the various user names and passwords.

User Name
AS/400
DB2
OS/2
ORACLE
INGRES
SYBASE
Rdb
INFORMIX

Password
AS/400
DB2
OS/2
ORACLE
INGRES
SYBASE
Rdb
INFORMIX

Meaning
unused
DB2 username
OS/2 EE DBM database name
ORACLE user name
INGRES database name
SQL Server user name
VAX filename for Rdb database file
unused

Meaning
see Programming Tips section below
DB2 password
OS/2 EE DBM user id and password
ORACLE password
INGRES user name
SYBASE password
unused
optional but can take SHARED or
EXCLUSIVE (SHARED is the default)

