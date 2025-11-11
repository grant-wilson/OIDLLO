# Variable Buffer Sizing

When you specify a bind variable, the ORACLE DAM allocates space that is the greater of the current size of the variable and the default minimum size (256 bytes for Character; 1,024 bytes for Picture and Binary). In some cases, you may need a variable that is much larger than either the default minimum or the current size of the variable. In this case, you can put the size of the buffer after the bind variable, like this:

```omnis
:myvar:2048
```

where `myvar` is the name of the variable and the size you want to give it is 2048 bytes.

The size is a positive integer in bytes. This size format is a new concept and may change in future versions of Omnis.

## Picture Field Limitations

Currently, the DAM cannot return Omnis picture fields from PL/SQL on the Macintosh through updatable bind variables. You can bring picture fields into Omnis by means of a normal SQL select statement.

# Miscellaneous Tips

The ORACLE DAM lets you send and receive null data, both in SQL statements and in PL/SQL programs. This works for both input and output variables. You can set the null display feature for the Omnis fields to see the results.

The ORACLE DAM, in some cases, concatenates multiple error messages to give you more information.

# Rdb

To send square brackets to the server, you must enter two open brackets in the statement. The Rdb DAM translates this to a single open bracket. For example: