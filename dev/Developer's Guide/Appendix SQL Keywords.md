# Appendix: SQL Keywords

This appendix contains a complete list of SQL reserved words. The table shows whether the reserved word is reserved in the ANSI-1989 or ANSI-1992 standards and whether it is reserved in any of the direct DBMS versions of SQL, as well as in Omnis SQL.

For maximum portability of your application between data managers, you should not use any of the reserved words in this list as file format or variable names.

## Reserved Words Reference Table

| Reserved Word | ANSI-1989 | ANSI-1992 | INFORMIX | INGRES | Omnis | ORACLE V6 | ORACLE7 | SQL Server |
|---------------|-----------|-----------|----------|---------|-------|-----------|---------|------------|
| ABORT | | | | | | X | | |
| ABS | | | | | | X | | |
| ABSOLUTE | | X | | | | | | |
| ACCESS | | | | X | | | | |
| ACOS | | | | | | X | | |
| ACTION | | X | | | | | | |
| ADD | | X | X | X | X | X | X | X |
| ALL | X | X | X | X | X | X | X | X |
| ALLOCATE | | X | | | | | | |
| ALTER | | X | X | X | X | X | X | X |
| AND | X | X | X | X | X | X | X | X |
| ANY | X | X | X | X | X | X | X | X |
| ARE | | X | | | | | | |
| ARITH_OVERFLOW | | | | | | | | X |
| AS | X | X | X | X | X | X | X | X |
| ASC | X | X | X | X | X | X | X | X |
| ASCII | | | | | | X | | |
| ASIN | | | | | | X | | |
| ASSERTION | | X | | | | | | |
| AT | | X | | | | | | |
| ATAN | | | | | | X | | |
| ATAN2 | | | | | | X | | |
| AUDIT | | | | | | X | X | |
| AUTHORIZATION | X | X | X | X | X | | | X |
| AVG | | | X | X | X | X | X | X |
| BEGIN | | X | X | X | X | | | X |
| BETWEEN | X | X | X | X | X | X | X | X |
| BIT | | X | | | | | | |
| BIT_LENGTH | | X | | | | | | |
| BOTH | | X | | | | | | |
| BREAK | | | | | | | | X |
| BROWSE | | | | | | | | X |
| BULK | | | | | | | | X |
| BY | X | X | X | X | X | X | X | X |
| CASCADE | | X | | | | | | |
| CASCADED | | X | | | | | | |
| CASE | | X | | | | | | X |
| CAST | | X | | | | | | |
| CATALOG | | X | | | | | | |
| CHAR | X | X | X | X | X | X | X | X |
| CHAR_CONVERT | | | | | | X | | |
| CHAR_LENGTH | | X | | | | | | |
| CHARACTER | X | X | X | | X | | | X |
| CHARACTER_LENGTH | | X | | | | | | |
| CHARINDEX | | | | | | | | X |
| CHECK | X | X | X | X | X | X | X | X |
| CHECKPOINT | | | | | | | | X |
| CHILD | | | | | | X | | |
| CHR | | | | | | X | | |
| CLOSE | | X | X | X | X | | | X |
| CLUSTER | | | | | | X | X | |
| CLUSTERED | | | | | | | | X |
| COALESCE | | X | | | | | | |
| COBOL | | X | | | | | | |
| COLLATE | | X | | | | | | |
| COLLATION | | X | | | | | | |
| COLUMN | | X | X | X | X | X | X | X |
| COMMENT | | | | X | | X | X | |
| COMMIT | | X | X | X | X | X | X | X |
| COMPRESS | | | | | | X | X | |
| COMPUTE | | | | | | | | X |
| CONFIRM | | | | X | | | | |
| CONNECT | | X | X | X | X | X | X | |
| CONNECTION | | X | | | | | | |
| CONNECTIONS | | | | X | | | | |
| CONSTRAINT | | X | | | | | | |
| CONSTRAINTS | | X | | | | | | |
| CONTINUE | X | X | | | | | | X |
| CONTROLROW | | | | | | | | X |
| CONVERT | | X | | | | | | X |
| COPY | | | | X | | | | |
| CORRESPONDING | | X | | | | | | |
| COS | | | | | | X | | |
| COUNT | | | X | X | X | X | X | X |
| CREATE | | X | X | X | X | X | X | X |
| CROSS | | X | | | | | | |
| CURRENT | | X | X | X | X | X | X | X |
| CURRENT_DATE | | X | | | | | | |
| CURRENT_TIME | | X | | | | | | |
| CURRENT_TIMESTAMP | | X | | | | | | |
| CURRENT_USER | | X | | | | | | |
| CURSOR | | X | X | X | X | | | X |
| DATA-PGS | | | | | | X | | |
| DATABASE | | | X | | | | | X |
| DAT | | | | | | X | | |
| DATE | | | X | X | X | X | X | X |
| DAY | | X | | | | | | |
| DBA | | | | X | | | | |
| DBCC | | | | | | | | X |
| DEALLOCATE | | X | | | | | | |
| DEC | X | X | X | X | X | | | |
| DECIMAL | X | X | X | X | X | | | X |
| DECLARE | | X | X | X | X | | | X |
| DEFAULT | | X | X | X | X | X | X | X |
| DEFERRABLE | | X | | | | | | |
| DEFERRED | | X | | | | | | |
| DEFINE | | | | X | | | | |
| DELETE | X | X | X | X | X | X | X | X |
| DESC | X | X | X | X | X | X | X | X |
| DESCRIBE | | X | X | X | X | | | |
| DESCRIPTOR | | X | | | | | | |
| DIAGNOSTICS | | X | | | | | | |
| DIM | | | | | | X | | |
| DISCONNECT | | X | | | | | | |
| DISK | | | | | | | | X |
| DISTINCT | X | X | X | X | X | X | X | X |
| DOMAIN | | X | | | | | | |
| DOUBLE | | X | X | | X | | | |
| DROP | | X | X | X | X | X | X | X |
| DTCY | | | | | | X | | |
| DTD | | | | | | X | | |
| DTM | | | | | | X | | |
| DTW | | | | | | X | | |
| DTY | | | | | | X | | |
| DUMMY | | | | | | X | | |
| DUMP | | | | | | | | X |
| ELSE | | | X | X | X | X | X | X |
| END | | X | | | | | | |
| END-EXEC | X | X | | | | | | |
| ENDDATA | | | | X | | | | |
| ENDTRAN | | | | | | | | X |
| ERRLEVEL | | | | | | | | X |
| ERROREXIT | | | | | | | | X |
| ESCAPE | X | X | X | X | X | X | X | |
| EXCEPT | | X | | | | | | |
| EXCEPTION | | X | | | | | | |
| EXCLUSIVE | | | X | X | X | X | X | |
| EXEC | | X | X | X | X | | | X |
| EXECUTE | | X | | | | | | X |
| EXISTS | | | X | X | X | X | X | X |
| EXIT | | | | X | | | | |
| EXP | | | | | | X | | |
| EXTERNAL | | X | | | | | | |
| EXTRACT | | X | | | | | | |
| FALSE | | X | | | | | | |
| FETCH | | X | X | X | X | | | X |
| FILLFACTOR | | | | | | | | X |
| FILE | | | X | X | X | X | X | |
| FIRST | | X | | | | | | |
| FLOAT | | X | X | X | X | | | X |
| FLOAT_TYPE | | | | | | X | | |
| FOR | | X | X | X | X | X | X | X |
| FOREIGN | | X | | | | | | |
| FORTRAN | | X | | | | | | |
| FOUND | | X | X | X | X | | | |
| FROM | X | X | X | X | X | X | X | X |
| FULL | | X | | | | | | |
| GET | | X | | | | | | |
| GLOBAL | | X | | | | | | |
| GO | | | X | X | X | | | X |
| GOTO | | | X | X | X | | | X |
| GRANT | | X | X | X | X | X | X | X |
| GRAPHIC | | | | | | X | | |
| GROUP | X | X | X | X | X | X | X | X |
| HAVING | X | X | X | X | X | X | X | X |
| HELPFILE | | | | | | | | X |
| HOLDLOCK | | | | | | | | X |
| HOUR | | X | | | | | | |
| IDENTIFIED | | | | | | X | X | |
| IDENTITY | | | | | | | | X |
| IDENTITY_INSERT | | | | | | | | X |
| IF | | | | X | | | | X |
| IMMEDIATE | | X | X | X | X | | | |
| IN | X | X | X | X | X | X | X | X |
| INCLUDE | | | | | | | | X |
| INCREMENT | | | | | | X | X | |
| INDEX | | | X | X | X | X | X | X |
| INDICATOR | X | X | X | X | X | | | |
| INITCAP | | | | | | X | | |
| INITIAL | | | | | | X | X | |
| INITIALLY | | X | | | | | | |
| INITRANS | | | | | | X | | |
| INNER | | X | | | | | | |
| INPUT | | X | | | | | | |
| INSENSITIVE | | X | | | | | | |
| INSERT | X | X | X | X | X | X | X | X |
| INT | | X | X | X | X | | | X |
| INTEGER | X | X | X | X | X | | | X |
| INTEGRITY | | | | X | | | | |
| INTERSECT | | X | | X | | X | X | |
| INTERVAL | | X | | | | | | |
| INTO | X | X | X | X | X | X | X | X |
| IS | X | X | X | X | X | X | X | X |
| ISOLATION | | X | | | | | | |
| JOIN | | X | | | | | | |
| KEY | | X | | | | | | |
| KILL | | | | | | | | X |
| LANGUAGE | | X | | | | | | |
| LAST | | X | | | | | | |
| LEADING | | X | | | | | | |
| LEFT | | X | | | | | | X |
| LENGTH | | | | | | X | | |
| LEVEL | | | | | | X | X | |
| LIKE | X | X | X | X | X | X | X | X |
| LINENO | | | | | | | | X |
| LIST | | | | X | | | | |
| LOAD | | | | | | | | X |
| LOCAL | | X | | | | | | |
| LOCK | | | X | X | X | X | X | |
| LOG | | | | | | X | | |
| LOG10 | | | | | | X | | |
| LONG | | | | | | X | X | |
| LOWER | | X | | | | X | | |
| MATCH | | X | | | | | | |
| MAX | | | X | X | X | X | X | X |
| MAXEXTENTS | | | | | | X | X | |
| MIN | | | X | X | X | X | X | X |
| MINUS | | | | | | X | X | |
| MINUTE | | X | | | | | | |
| MIRROR | | | | | | | | X |
| MIRROREXIT | | | | | | | | X |
| MOD | | | | | | X | | |
| MODE | | | X | X | X | X | X | |
| MODIFY | | | | X | | X | X | |
| MODULE | X | X | | | | | | |
| MONTH | | | | | | X | | |
| NAMES | | X | | | | | | |
| NATIONAL | | X | | | | | | |
| NATURAL | | X | | | | | | |
| NCHAR | | X | | | | | | |
| NEW | | | | | | X | | |
| NEXT | | X | | | | | | |
| NO | | X | | | | | | |
| NOAUDIT | | | | | | X | X | |
| NOCOMPRESS | | | | | | X | X | |
| NOHOLDLOCK | | | | | | | | X |
| NONCLUSTERED | | | | | | | | X |
| NOT | X | X | X | X | X | X | X | X |
| NOWAIT | | | | | | X | X | |
| NULL | X | X | X | X | X | X | X | X |
| NULLIF | | X | | | | | | |
| NUMBER | | | | | | X | | |
| NUMERIC | X | X | X | X | X | | | X |
| NUMERIC_TRUNCATION | | | | | | | | X |
| OCTET_LENGTH | | X | | | | | | |
| OF | X | X | X | X | X | X | X | X |
| OFF | | | | | | | | X |
| OFFLINE | | | | | | X | X | |
| OFFSETS | | | | | | | | X |
| ON | | | X | X | X | X | X | X |
| ONCE | | | | | | | | X |
| ONLINE | | | | | | X | X | |
| ONLY | | X | | | | | | |
| OPEN | | X | X | X | X | | | X |
| OPTION | | X | X | X | X | X | X | |
| OR | X | X | X | X | X | X | X | X |
| ORDER | X | X | X | X | X | X | X | X |
| OUTER | | X | | | | | | X |
| OUTPUT | | | | | | | | X |
| OVER | | | | | | | | X |
| OVERLAPS | | X | | | | | | |
| PAD | | X | | | | | | |
| PARENT | | | | | | X | | |
| PARTIAL | | X | | | | | | |
| PASCAL | | X | | | | | | |
| PCTFREE | | | | | | X | X | |
| PERM | | | | X | | | | |
| PERMANENT | | | | X | | | | |
| PERMIT | | | | X | | | | |
| PICTURE | | | | | | X | | |
| PLAN | | | | | | | | X |
| PLI | | X | | | | | | |
| POSITION | | X | | | | | | |
| POWER | | | | | | X | | |
| PRECISION | X | X | X | X | X | | | X |
| PREPARE | | X | X | X | X | | | |
| PRESERVE | | X | | | | | | |
| PRIMARY | | X | X | X | X | | | X |
| PRINT | | | | | | | | X |
| PRIOR | | | | | | X | X | |
| PRIVILEGES | | X | X | X | X | X | X | |
| PROC | | | | | | | | X |
| PROCEDURE | | X | X | X | X | | | X |
| PROCESSEXIT | | | | | | | | X |
| PUBLIC | | | X | X | X | X | X | X |
| QUERY | | | | X | | | | |
| RAISERROR | | | | | | | | X |
| RAW | | | | | | X | X | |
| READ | | X | | | | | | X |
| READTEXT | | | | | | | | X |
| REAL | X | X | X | X | X | | | X |
| RECONFIGURE | | | | | | | | X |
| REFERENCES | | X | | | | | | |
| RELATIVE | | X | | | | | | |
| RELEASE | | | | X | | | | |
| RELOCATE | | | | X | | | | |
| RENAME | | | | X | | X | X | |
| REPEATED | | | | X | | | | |
| REPLACE | | | | | | X | | |
| RESERVED_PAGES | | | | | | | | X |
| RESOURCE | | | | | | X | X | |
| RESTRICT | | X | | | | | | |
| RETURN | | | | | | | | X |
| REVOKE | | X | X | X | X | X | X | X |
| RIGHT | | X | | | | | | X |
| ROLE | | | | | | X | X | |
| ROLLBACK | | X | X | X | X | X | X | X |
| ROUND | | | | | | X | | |
| ROW | | X | | | | | | |
| ROWCNT | | | | | | X | | |
| ROWCOUNT | | | | | | | | X |
| ROWID | | | | | | X | X | |
| ROWLABEL | | | | | | X | X | |
| ROWNUM | | | | | | X | X | |
| ROWS | | X | | | | | | |
| RULE | | | | | | | | X |
| SAVE | | | | X | | | | |
| SAVEPOINT | | | | | | X | X | |
| SCHEMA | | X | | | | | | |
| SCROLL | | X | | | | | | |
| SECOND | | X | | | | | | |
| SECTION | X | X | | | | | | |
| SELECT | X | X | X | X | X | X | X | X |
| SENSITIVE | | | | | | X | | |
| SEQUENCE_TYPE | | | | | | X | | |
| SESSION | | | | X | | | | |
| SESSION_USER | | X | | | | | | |
| SET | | X | X | X | X | X | X | X |
| SETUSER | | | | | | | | X |
| SHARE | | | | X | | X | X | |
| SHARED | | | | X | | X | X | |
| SHUTDOWN | | | | | | | | X |
| SIN | | | | | | X | | |
| SIZE | | X | X | X | X | X | X | |
| SMALLINT | | X | X | X | X | | | X |
| SOME | X | X | X | X | X | X | X | |
| SPACE | | | | | | | | X |
| SQL | | X | X | | X | | | |
| SQLCODE | | X | X | X | X | | | |
| SQLERRM | | | | | | X | | |
| SQLERROR | | | X | X | X | | | |
| SQLSTATE | | X | | | | | | |
| SQRT | | | | | | X | | |
| START | | | | X | | X | X | |
| STATISTICS | | | | | | | | X |
| STOP | | | | X | | | | |
| STRING | | | | | | X | | |
| STRIPE | | | | | | | | X |
| SUBMENU | | | | | | X | | |
| SUBSTR | | | | | | X | | |
| SUBSTRING | | X | | | | X | | |
| SUCCESSFUL | | | X | X | X | | | |
| SUM | | | X | X | X | X | X | X |
| SYNONYM | | | | | | X | X | |
| SYB_IDENTITY | | | | | | | | X |
| SYB_RESTREE | | | | | | | | X |
| SYSDATE | | | | | | X | X | |
| SYSTEM | | | | X | | | | |
| SYSTEM_USER | | X | | | | | | |
| TABLE | X | X | X | X | X | X | X | X |
| TAN | | | | | | X | | |
| TEMP | | | | | | X | | |
| TEMPORARY | | X | X | | | | | |
| TEXTSIZE | | | | | | | | X |
| THEN | | | X | X | X | X | X | X |
| TIME | | X | | | | | | |
| TIMESTAMP | | X | | | | | | |
| TIMEZONE_HOUR | | X | | | | | | |
| TIMEZONE_MINUTE | | X | | | | | | |
| TINYINT | | | | | | | | X |
| TO | | X | X | X | X | X | X | X |
| TRAILING | | X | | | | | | |
| TRAN | | | | | | | | X |
| TRANSACTION | | X | | | | | | X |
| TRANSLATE | | X | | | | | | |
| TRANSLATION | | X | | | | | | |
| TRIGGER | | | | | | X | X | |
| TRIM | | X | | | | | | |
| TRUE | | X | | | | | | |
| TRUNCATE | | | | | | | | X |
| TSEQUAL | | | | | | | | X |
| UID | | | | | | X | X | |
| UNION | X | X | X | X | X | X | X | X |
| UNIQUE | X | X | X | X | X | X | X | X |
| UNKNOWN | | X | | | | | | |
| UNTIL | | | | X | | | | |
| UPDATE | X | X | X | X | X | X | X | X |
| UPPER | | X | | | | X | | |
| USAGE | | X | | | | | | |
| USED_PGS | | | | | | X | | |
| USER | X | X | X | X | X | X | X | X |
| USER_OPTION | | | | X | | | | |
| USING | | X | X | X | X | | | |
| VALIDATE | | | | X | | | | |
| VALIDROW | | | | | | X | | |
| VALUE | | X | | | | | | |
| VALUES | X | X | X | X | X | X | X | X |
| VARBINARY | | | | | | | | X |
| VARCHAR | | X | X | X | X | | | X |
| VARCHAR2 | | | | | | X | X | |
| VARGRAPHIC | | | | | | X | | |
| VARYING | | X | | | | | | |
| VIEW | X | X | X | X | X | X | X | X |
| WAITFOR | | | | | | | | X |
| WHEN | | X | | | | | | X |
| WHENEVER | X | X | X | X | X | | | X |
| WHERE | X | X | X | X | X | X | X | X |
| WHILE | | | | | | | | X |
| WITH | X | X | X | X | X | X | X | X |
| WORK | | X | X | X | X | | | X |
| WRITE | | | | | | | | X |
| WRITETEXT | | | | | | | | X |
| YEAR | | X | | | | X | | |
| ZONE | | X | | | | | | |