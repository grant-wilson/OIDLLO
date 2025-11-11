# Blobs and `<WRITEBLOB>`

The SQL Server DAM can send and retrieve text and image fields that are larger than 32K (blobs, or "binary large objects") to and from SYBASE and Microsoft SQL Servers. When dealing with blobs, you need to take some limitations into account.

Transferring blobs is very memory intensive, since each layer of software has a copy of at least part of the blob. Thus, sending a simple 40K picture can demand several times that amount of RAM before it gets passed over to the DBMS.

The SQL Server DAM provides different ways to send and fetch blobs. You can send or fetch the fields using the standard Omnis commands, with certain limitations; or you can use the `<WRITEBLOB>` keyword to update a text or image field on the DBMS and the implicit functionality to retrieve a large text or image field.

## Using Standard SQL Commands

The standard SQL commands (`Perform SQL`, `Fetch next row`, and so on) let you pass a large character, picture, list or binary field by binding them into SQL statements or mapping SQL results into Omnis fields. There are platform-specific limits on how large values can be.

### Windows Limitations

On Windows, you cannot have values larger than 32,767 bytes. If you send a value larger than this, it generates an error message (31,955 for Omnis-to-SQL Server, 31,966 for SQL Server-to-Omnis), which means that it was unable to send the value. It then aborts the current transaction. This means that the DAM discards any text sent since the last `Execute SQL` script or `Perform SQL`. For data being retrieved, the DAM returns a NULL value to the mapped Omnis field.

### Macintosh Limitations

On the Macintosh, the limit is much less well defined. It is a combination of the memory you allocate to Omnis and the DAM and of the limits on the size of a query that the SQL Server can process. You should be careful, therefore, to allocate sufficient memory for the DAM and Omnis if you want to use blobs.

> **Note:** There are no limitations, aside from memory concerns, on sending multiple blobs in one SQL script.

## Fetching Blobs

To fetch a blob larger than these limits, you can select the particular column of values by itself, and then use normal retrieval operations such as `Fetch next row` or `Build list from select table`. This special fetching mode is otherwise completely invisible. For example, if you have an image column named `myPhoto` in a table called `myTable`:

```omnis
Perform SQL {select myPhoto from myTable}
```

If `photoNum` is an integer column in the same table:

```omnis
Perform SQL {select photoNum, myPhoto from myTable}
```

This command truncates the blob, since there are two columns in this select table.

> **Tip:** Aside from allowing you to retrieve larger blobs, this blob fetching feature may also allow you to retrieve blobs on the Macintosh in a way that uses less memory than the standard method. Retrieving blobs as single select-list elements is thus always a good idea for optimization.

### Setting the textsize Parameter

No matter how you fetch the blobs, you should not forget to set the `textsize` parameter on the SQL Server. This parameter tells the server not to truncate all outgoing values to this setting (see your SQL Server documentation for more details). Therefore, if you set the `textsize` parameter to the default of 32,767, and you select a 500K image, you get a 32,767 byte value in Omnis.

```omnis
Perform SQL { set textsize 123456 }
```

This sets the `textsize` parameter, for this session, to about 123K.

> **Note:** This setting is for fetching values only. When fetching blobs on the Macintosh using the standard commands, you should not set this parameter to its largest value. When you increase this, it also causes Open Client to allocate more memory to deal with the larger blobs. Therefore, setting this too small will truncate your fetched data and setting it too large may cause Open Client to kill your connection (resulting in a dead DBPROCESS). If you are retrieving a variety of blobs, you should try to set this as closely as you can to the size of the largest blob. You can set this separately for each SQL script you send. You can also use the SQL Server `datalength()` function to find out how long the value is you want to retrieve, and use this value to set the `textsize` parameter.

> **Warning:** If you try to display a picture corrupted through truncation, Omnis may crash.

## Memory Allocation on Macintosh

On the Macintosh, you can increase the memory allocated to the DAM in two ways: When you install Omnis, the installer prompts you to select an allocation size for the SQL Server DAM. If you need to change this later, you can use the Macintosh ResEdit utility to change the four numbers in the two SIZE resources in the DAM. You should set all four to be the same number, which is the number of bytes to allocate to the SQL Server DAM. After you do this, you should set the Omnis memory allocation through the Get Info command to be the sum of its current value and the increase in DAM memory allocation, since the DAM's memory is allocated out of Omnis' memory. If you expect to be building lists of blobs, you should give Omnis even more memory.

## Using the `<WRITEBLOB>` Keyword

If you need to handle data larger than the limitations above allow, you can use the server-specific keyword `<WRITEBLOB>`. To use `<WRITEBLOB>`, you must already have the row in the database. `<WRITEBLOB>` updates data rather than inserting it. This means that you must qualify the use of `<WRITEBLOB>` to identify the particular row. Also, the particular database column value must have data in it, not a NULL. You would usually create the row with a blank (`' '`) in the column, for instance, then use `<WRITEBLOB>` to update the value with the large blob.

```omnis
Perform SQL { insert into mytable (x, mycol) values (2, ' ') }

Server specific keyword {<WRITEBLOB> /Use1 mytable.mycol, pictureField, where x = 2}
```

This command places the value of the Omnis field `pictureField` into the column `mycol` of the table `mytable` in the row where `x` has the value of two. Thus, the keyword places a single blob value into a location that you specify. The clause after the name of the Omnis blob field (in the example, this is the `where x = 2`) uniquely specifies an existing row into which to place the blob.

### Syntax

The syntax of the keyword is:

```omnis
<WRITEBLOB> [/Log|/Nolog] [/Use1|/Use2] table.column, OmnisField, where-clause
```

### Options

#### `/Log` or `/Nolog`

Specifies whether to log this action in the transaction log.

If you do not log the action, you cannot roll it back. Using `/Nolog` requires that the select into/bulkcopy option be set to true with `sp_dboption` for the database on the DBMS. If you wish to use the `/Nolog` option, you must consult your documentation and system administrator since setting this option can have significant ramifications on being able to backup and recover your database. `/Log` is the default.

#### `/Use1` or `/Use2`

Specifies whether to use a single session or two sessions to write a blob.

By default, the `<WRITEBLOB>` keyword opens a second session when it writes a blob. This results in one or more "changed database context" messages. This lets you process a result set in the select table, then write blob values back to the server in parallel. However, if you use the `/Use1` option, you force `<WRITEBLOB>` to use the same session. You should specify `/Use1` unless you can guarantee that the table you are writing to will not have any transactions running against it, including the main session. If you can't guarantee this, you risk a deadlock situation. For example, the user might try to write a blob to a table that the main session locks. This call never returns, since the transaction never releases the lock on the first.

> **Note:** `/Use1` discards any pending select tables and clears `sys(133)`, `sys(134)`, and `sys(138)`. You can actually specify the options in any order and in upper, lower, or mixed case. You must separate them by spaces. The commas between the parameters are optional.