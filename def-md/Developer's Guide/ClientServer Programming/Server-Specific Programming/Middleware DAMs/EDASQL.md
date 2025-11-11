EDA/SQL
You use the following keywords to call FOCUS procedures on an EDA/SQL Server:

q <RPC>

executes a remote procedure on the host

q <ACCEPT>

Retrieves messages into a variable

q <WAIT>

waits until any currently executing remote procedure finishes processing

The <RPC> keyword has the following syntax:

<RPC>proc_name [[varname=]value[,[varname=]value]...]

The <ACCEPT> keyword has the following syntax:

<ACCEPT>listvar

You should define the list variable as follows:

Define list { MSGTYPE, MSGORIGIN, MSGCODE, MSGTEXT }

The fields in this list are as follows:

q MSGTYPE (numeric)
the message type

Message type 1 is a system error message, and message type 2  is a message sent from the remote procedure.

q MSGORIGIN (character)
the originator of the message

This string is "EDA" for system error messages (type 1 above) or is otherwise specific to the remote
procedure.

q MSGCODE (numeric)

numeric code returned from the remote procedure

q MSGTEXT (Character)

Message text returned from the remote procedure

(cid:73)(cid:32) These variables are case-sensitive, but the order is not important.
You can use the variable #LM (maximum number of lines in list) to control the number of messages
returned in each call to <ACCEPT>.
(cid:73)(cid:32) The difference between <ACCEPT> and sys(131) and sys(132) is that <ACCEPT> returns
all messages from the server.  The sys() functions return only the first system error
message.

; Call the example remote procedure TABLIST.FEX

Server specific keyword { <RPC>TABLIST }

If sys(131)<>0

  OK message {[sys(131)]//[sys(132)]}

  Redraw windows

  Quit procedure

End If

Redraw windows

Wait until the server is done executing the RPC.

Server specific keyword { <WAIT> }

If sys(131)<>0

  OK message {[sys(131)]//[sys(132)]}

  Redraw windows

  Quit procedure

End If

Redraw windows

Bring the results back from the server.  This call must be made every time an RPC is called.

If server("EXECUTING")

  Redraw windows

  Quit procedure

End If

Set up the message list and retrieve all the waiting messages into it.

Set current list MSGLIST

Define list {MSGTYPE,MSGORIGIN,MSGCODE,MSGTEXT}

Server specific keyword { <ACCEPT>MSGLIST }

If sys(131)<>0

  OK message {[sys(131)]//[sys(132)]}

  Redraw windows

  Quit procedure

End If

Fetch all the rows in the result set into another list.

Set current list RESULT_LIST

Define list {NAME,FILLER1,CREATOR,FILLER2}

Build list from select table

If flag false

  OK message {[sys(131)]//[sys(132)]}

  Redraw windows

  Quit procedure

End If

Redraw windows

