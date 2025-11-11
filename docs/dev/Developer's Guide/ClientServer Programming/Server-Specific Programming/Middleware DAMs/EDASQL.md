# EDA/SQL

You use the following keywords to call FOCUS procedures on an EDA/SQL Server:

- **`<RPC>`** - executes a remote procedure on the host
- **`<ACCEPT>`** - retrieves messages into a variable
- **`<WAIT>`** - waits until any currently executing remote procedure finishes processing

## `<RPC>` Keyword

The `<RPC>` keyword has the following syntax:

```omnis
<RPC>proc_name [[varname=]value[,[varname=]value]...]
```

## `<ACCEPT>` Keyword

The `<ACCEPT>` keyword has the following syntax:

```omnis
<ACCEPT>listvar
```

You should define the list variable as follows:

```omnis
Define list { MSGTYPE, MSGORIGIN, MSGCODE, MSGTEXT }
```

### Message List Fields

The fields in this list are as follows:

- **`MSGTYPE`** (numeric) - the message type. Message type 1 is a system error message, and message type 2 is a message sent from the remote procedure.

- **`MSGORIGIN`** (character) - the originator of the message. This string is "EDA" for system error messages (type 1 above) or is otherwise specific to the remote procedure.

- **`MSGCODE`** (numeric) - numeric code returned from the remote procedure.

- **`MSGTEXT`** (character) - message text returned from the remote procedure.

> **Note:** These variables are case-sensitive, but the order is not important.

You can use the variable `#LM` (maximum number of lines in list) to control the number of messages returned in each call to `<ACCEPT>`.

> **Note:** The difference between `<ACCEPT>` and `sys(131)` and `sys(132)` is that `<ACCEPT>` returns all messages from the server. The `sys()` functions return only the first system error message.

## Example

Call the example remote procedure TABLIST.FEX:

```omnis
Server specific keyword { <RPC>TABLIST }

If sys(131)<>0
  OK message {[sys(131)]//[sys(132)]}
  Redraw windows
  Quit procedure
End If

Redraw windows
```

Wait until the server is done executing the RPC:

```omnis
Server specific keyword { <WAIT> }

If sys(131)<>0
  OK message {[sys(131)]//[sys(132)]}
  Redraw windows
  Quit procedure
End If

Redraw windows
```

Bring the results back from the server. This call must be made every time an RPC is called:

```omnis
If server("EXECUTING")
  Redraw windows
  Quit procedure
End If
```

Set up the message list and retrieve all the waiting messages into it:

```omnis
Set current list MSGLIST
Define list {MSGTYPE,MSGORIGIN,MSGCODE,MSGTEXT}
Server specific keyword { <ACCEPT>MSGLIST }

If sys(131)<>0
  OK message {[sys(131)]//[sys(132)]}
  Redraw windows
  Quit procedure
End If
```

Fetch all the rows in the result set into another list:

```omnis
Set current list RESULT_LIST
Define list {NAME,FILLER1,CREATOR,FILLER2}
Build list from select table

If flag false
  OK message {[sys(131)]//[sys(132)]}
  Redraw windows
  Quit procedure
End If

Redraw windows
```