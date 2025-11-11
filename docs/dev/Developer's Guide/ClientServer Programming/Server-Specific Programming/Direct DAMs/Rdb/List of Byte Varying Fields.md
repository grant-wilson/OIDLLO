# Omnis Rdb DAM Error Codes and Data Types

## Error Codes

### SQL/Service Error Codes

SQL/Service error codes range from -2000 to -2500. The Rdb DAM embeds some error messages, but many SQL/Service error messages do not have a corresponding error message returned by `sys(132)`. Refer to Appendix B of the VAX Rdb/VMS SQL Reference Manual for more information about SQL/Services errors.

### Rdb Error Codes

Rdb error codes range from -1 to 1999. Rdb directly returns error messages. Refer to Appendix B of the VAX Rdb/VMS SQL Reference Manual for more information about Rdb errors.

### Extraneous Error -1015

Whenever you use the Rdb commands `SET CONNECT`, `CONNECT`, and `DISCONNECT`, the DAM returns error -1015. You should ignore this error with error handling similar to the following:

```omnis
Perform SQL {set connect default}
If #F=0&sys(131)<>-1015
  OK message {[sys(131)]//[sys(132)]}
End If
```

## List of Byte Varying Fields

Omnis supports Rdb `LIST OF BYTE VARYING` columns in the DAM with few restrictions. All SQL statements can refer to `LIST OF BYTE VARYING` columns, allowing you to use standard SQL statements without special logic or processing. The following examples assume that you have pasted a picture into the Omnis variable `PICTURE_1`.

```omnis
Format variable PICTURE_1 (Picture)
```

### Insert Operation

```omnis
Begin SQL script
SQL: INSERT INTO PICTURE (PICTURE_1) VALUES (@[PICTURE_1])
End SQL script
Execute SQL script
```

### Update Operation

```omnis
Begin SQL script
SQL: UPDATE PICTURE SET PICTURE_1 = @[PICTURE_1] WHERE
SQL: PICTURE_1 IS NULL
End SQL script
Execute SQL script
```

### Select Operation

```omnis
Begin SQL script
SQL: SELECT PICTURE_1 FROM PICTURE
End SQL script
Execute SQL script
Map fields to host {PICTURE_1}
Fetch next row
; Fetch the rest of the rows here...
```

**Note:** The `Build list from select table` command does not support picture or binary data types. Use the `Fetch next row` command in a loop as a workaround.

### Delete Operation

```omnis
Begin SQL script
SQL: DELETE FROM PICTURE WHERE PICTURE_1 IS NULL
End SQL script
Execute SQL script
```

### Segment Size Limitations

The maximum size for the first segment is 65,508 bytes and 65,522 bytes for the second segment. The Rdb DAM uses the declared segment size unless the size is one or you do not explicitly declare the size. In the latter cases, the Module inserts each segment with length 512.