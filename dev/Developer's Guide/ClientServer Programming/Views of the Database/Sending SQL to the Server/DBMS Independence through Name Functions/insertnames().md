# SQL Helper Functions

## selectnames()

The `selectnames()` function produces a comma-separated list of field names suitable for inclusion in a SQL `SELECT` statement and elsewhere:

```
NAME1,NAME2,.....
```

In the following examples, where the File format `FTEL` is used, `FTEL` contains two fields, `FTNAME` and `FTNUM`. `FTEL` is also a table on the server.

```omnis
Perform SQL {SELECT selectnames(FTEL) FROM FTel}
```

sends the statement `"SELECT FTNAME, FTNUM from FTel"` and

```omnis
Perform SQL {SELECT selectnames(FTEL,-FTNUM) FROM FTel}
```

sends the statement `"Select FTNAME from FTEL"`.

## insertnames()

The `insertnames()` function produces a field name list and a values list suitable for inclusion in a SQL `INSERT` statement:

```
(NAME1,NAME2,.....) VALUES (@[NAME1],@[NAME2],....)
```

When inserting a complete row for which you have a corresponding set of Omnis fields, use: