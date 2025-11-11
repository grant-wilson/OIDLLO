# SequeLink

## Host Name Format

The SequeLink host name takes the form:

```
p1/:p2:p3:...:pn
```

Where:
- `p1` is connect parameter 1
- `p2` through `pn` are connect parameters 2 onwards (as described in the SequeLink documentation)

### Examples of p1 Parameter

- `ssp AppleTalk`
- `ssp DECnet`
- `ssp ADSP`
- `ssp APPC`
- `ssp MacTCP`

## Network-Specific Connect Parameters

The additional parameters depend on the network type being used.

### DECnet

For DECnet, the connect parameters are:

```
:service:node:user:password
```

Where:
- `service` is the SequeLink service name
- `node` is the DECnet node name of the host
- `user` and `password` are VMS logon parameters

### TCP

For TCP, the connect parameters are:

```
:host:service:user:password
```

Where:
- `host` is the name of the TCP host
- `service` is the name of the SequeLink service
- `user` and `password` are host logon parameters

### AppleTalk (ADSP)

For AppleTalk (ADSP) networks, the connect parameters are:

```
:service:zone:user:password
```

Where:
- `service` is the name of the SequeLink service
- `zone` is the AppleTalk zone name of the server
- `user` and `password` are host system logon parameters

## User Name and Password Parameters

User name and password correspond to `logon1` and `logon2` in the TechGnosis documentation.

**Platform Behavior:**
- **Macintosh**: If you don't supply all the parameters, the DAM prompts you for them
- **Windows**: May give you an error message if parameters are missing

### Parameter Meanings by Database

#### User Name

| Database  | Meaning                                    |
|-----------|-------------------------------------------|
| AS/400    | unused                                    |
| DB2       | DB2 username                              |
| OS/2      | OS/2 EE DBM database name                 |
| ORACLE    | ORACLE user name                          |
| INGRES    | INGRES database name                      |
| SYBASE    | SQL Server user name                      |
| Rdb       | VAX filename for Rdb database file        |
| INFORMIX  | unused                                    |

#### Password

| Database  | Meaning                                                                              |
|-----------|--------------------------------------------------------------------------------------|
| AS/400    | see Programming Tips section below                                                   |
| DB2       | DB2 password                                                                         |
| OS/2      | OS/2 EE DBM user id and password                                                     |
| ORACLE    | ORACLE password                                                                      |
| INGRES    | INGRES user name                                                                     |
| SYBASE    | SYBASE password                                                                      |
| Rdb       | unused                                                                               |
| INFORMIX  | optional but can take SHARED or EXCLUSIVE (SHARED is the default)                    |