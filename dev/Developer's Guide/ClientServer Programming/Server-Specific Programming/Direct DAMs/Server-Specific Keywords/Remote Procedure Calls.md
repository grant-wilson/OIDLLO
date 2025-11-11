# Remote Procedure Calls

The SQL Server DAM provides commands that allow the Omnis developer to invoke Remote Procedure Calls (RPCs) to SQL Servers (V.4 Sybase and V.2 Microsoft) and products built with Sybase Open Server technology.

When used with a SQL Server, these allow you to invoke a stored procedure without using the Transact SQL `exec` statement. An RPC has two advantages over the `exec` statement:

- The RPC call avoids converting the parameters to and from ASCII, thus potentially offering faster calling times
- More significantly, the RPC commands allow the DAM to return output parameters from a stored procedure to your program automatically

Using an RPC is easy with the SQL Server DAM. For example, the following statements invoke a stored procedure with one parameter.

With a TSQL stored procedure call:

```omnis
Perform SQL { exec MyStoredProc('[oField]') }
```

To do the same thing with an RPC:

```omnis
Server specific keyword { <RPC> MyStoredProc(char:oField) }
```

## RPC Commands

The SQL Server DAM provides three server-specific keywords related to issuing Remote Procedure Calls:

- `<RPC>` - define and execute an RPC
- `<RPCRESULTS>` - process output from an RPC
- `<RPCPASSWORD>` - set passwords for remote connections

### `<RPC>`

`<RPC>` defines and executes the remote procedure. This affects the flag, `sys(131)` to `sys(134)` and `sys(138)`.

Its arguments have the following format:

```
<RPC>name([parameter[;parameter]*])[status]
```

#### Arguments

**name**

The name of the remote procedure you want to call.

You can get access to group stored procedures by appending the number to the name; for example, to access procedure 4 in procedure group "helpme", the name would be "helpme;4".

**parameter**

One of up to 255 specifiers for the parameters to the remote procedure, in the format described below.

If more than one is specified, they must be separated by semicolons.

**status**

The name of an Omnis Long integer field into which the DAM places the return status code from the RPC (see `<RPCRESULTS>`, below).

If the remote procedure executes successfully without errors or does not explicitly set the return status, the return value is 0. This parameter is optional.

#### Parameter Format

The parameter has the following format:

```
type:field[option]*
```

**type**

This is one of the following SQL Server data types: `bit`, `tinyint`, `smallint`, `int`, `smallmoney`, `money`, `real`, `float`, `char`, `varchar`, `binary`, `varbinary`, `smalldatetime`, `datetime`, or `binchar` (see below).

You cannot pass either `image` or `text` fields in an RPC call. This data type is what the SQL Server DAM reports the parameter to the remote procedure as, and thus it should match the type defined in the declaration of the remote procedure.

**field**

The name of the Omnis field that you want to pass to the remote procedure.

This field should have a type analogous to the type specified just before this (for example, for `tinyint`, `smallint`, `int`, or `float` types, you should use an Omnis number field). However, Omnis can do a wide variety of datatype conversions, and so you can actually get away with things like passing a long integer field as a char type. The DAM silently truncates fields with values longer than 255 bytes to that length when it sends them to the server.

#### Parameter Options

An option for a parameter is a colon followed by one of the following three items. Note that all options are optional, and that you can specify them in any order you wish.

**@name**

The name of the parameter in the remote procedure call.

The DAM uses this parameter only if the order of the parameters in the `<RPC>` call is different from the order defined by the remote procedure. The character "@" is compulsory if you use this parameter.

**OUTput**

Whether the parameter can receive output values from SQL Server.

If the data specifier includes this constant, the DAM passes the field by reference and not by value. After the remote procedure executes successfully and the DAM processes all results rows, a call to `<RPCRESULTS>` updates these Omnis fields with the return values. Note that only the first three letters of this option are significant. If you declare your parameters as OUTput, you must pass them to `<RPC>` in the same order they were declared in the remote procedure. The SQL Server DAM cannot return output values if the parameters are not in the defined order.

**ISNULL**

Forces the value in the field to be treated as NULL.

If the parameter includes this option, the DAM passes NULL to the remote procedure. This is generally an obsolete option since you can pass a NULL value directly by calculating the field to be `#NULL`.

#### Usage Notes

> **Note:** While it is legal to pass no parameters to a remote procedure, you must still include the open and close parentheses. For example:
>
> ```omnis
> Server specific keyword { <RPC> JustDoIt() }
> ```

You may include spaces around any of the delimiters in the RPC argument string (that is, around '(', ')', ':', and ';').

You cannot pass bind variables with `@[]` in an RPC call.

#### RPC Execution Phases

There are two phases involved in invoking an RPC with the SQL Server DAM:

1. In the first phase, the DAM parses the arguments to the `<RPC>` keyword and locates the relevant Omnis variables. If any errors occur, it will report information through the standard error handling mechanism about what the syntax error in the string was.

2. Otherwise, it starts an RPC call to the server and passes the parameters to it. If any errors occur here, both the server and the DAM pass the error reports through the standard error handling system.

#### The `binchar` Type

The `binchar` type is specific to the SQL Server DAM. It allows you to pass binary data as an ASCII hex string. This string must start with "0X" or "0x" followed by hexadecimal digits (for example, "0x001102FF008A45"). The `<RPC>` command converts this data to a binary value, and then passes this to the server.

For example:

```
create proc appendbyte as @param varbinary(2) select @param = @param+0x35
```

You could then issue the following `<RPC>` call:

```omnis
Local variable MYBINCHAR (Character 512)
Calculate MYBINCHAR as '0x34'
Server specific keyword { <RPC>appendbyte (binchar:MYBINCHAR:OUT) }
```

After this, `MYBINCHAR` will contain the string "0x3435". You must take care when defining the character field for the type `binchar`. The maximum length allowed for data sent through the RPC interface is 255 bytes. When the data is retrieved, it is converted back to ASCII, which becomes 512 characters at maximum (255 bytes × 2 when converted to ASCII + 2 for the '0x').

### `<RPCRESULTS>`

`<RPCRESULTS>` returns data into any parameters marked as OUTput in the `<RPC>` call. This also returns the return status value into the field specified in the `<RPC>` call. If the stored procedure did not return a status, the DAM puts a 0 into the target field. This keyword affects the flag, fields defined as OUTput in the `<RPC>` call, a field defined for return status, `sys(131)`, and `sys(132)`. `<RPCRESULTS>` takes no parameters.

#### Example

Here is a more detailed example using both `<RPC>` and `<RPCRESULTS>`. Consider a table called `person_data` where the age for Karen Salt is 38.

```
create proc GetAge @name varchar(23), @age int output as select @age =
(select person_age from person_data where person_name = @name)
return 105
```

One could then invoke this as follows:

```omnis
Local variable THENAME (Character 32)
Local variable THEAGE (Long integer)
Local variable THESTATUS (Long integer)
Calculate THENAME as "Karen Salt"
Server specific keyword {<RPC> GetAge (varchar:THENAME; int:THEAGE:OUT) THESTATUS }
```

At this point, if you look at the value of `THEAGE`, it would contain the value it started out with. If the next line of the Omnis procedure were:

```omnis
Server specific keyword { <RPCRESULTS> }
```

As soon as this command was executed, the Omnis variable `THEAGE` would contain the number 38, and `THESTATUS` would contain 105.

### `<RPCPASSWORD>`

`<RPCPASSWORD>` sets the password for remote servers. It affects the flag, the session, `sys(131)`, and `sys(132)`.

---

## WRITEBLOB Parameters

**table.column**

The table and column to which to write the blob.

**OmnisField**

The name of an Omnis field from which to copy the blob.

**where-clause**

A where clause for a select statement, including the word 'where'.

If your where-clause is ambiguous, then Omnis updates the first blob value it finds. Therefore, the value that gets updated may not be the one you intended. Make sure your where clause specifies a unique row.

If there are any errors, Omnis sets the flag, `sys(131)`, and `sys(132)` appropriately.

> **Note:** `<WRITEBLOB>` reports an error and rolls back the transaction if you try to update a NULL value or a column that is something other than a text or image type. The command cannot send NULL or empty fields itself, but it can send any field that is at least one byte long.