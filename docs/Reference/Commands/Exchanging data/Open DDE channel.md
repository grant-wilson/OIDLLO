Open DDE channel

Platform: Win only
Parameters:
Syntax:

Reversible:

YES

Flag affected:

YES

Program name|Topic name (include the pipe)

Open DDE channel {program-name|topic-name}

This command opens the current channel for exchanging data. If there is a valid response, the flag is set
and the channel is successfully opened. If the channel is already open, the existing conversation is closed.

When entering the command in a procedure, you use the parameters to specify the program and the topic to
which the message is to be addressed. Note that the "pipe" (or vertical bar) between the program name and
topic name is required.

This command is reversible, that is, a previous conversation can be re-opened if this command is contained
within a reversible command block.

When the command is used as part of a procedure containing a reversible command block, if a new
conversation is initiated using the same channel number as an existing conversation, the original continues
to process incoming messages only, and at the end of the procedure, the new conversation is stopped and the
original becomes fully active.

See the following example.

Set DDE channel number {2}
Open DDE channel {OMNIS7|COUNTRY}
If flag false

OK message {Country library not running}

Else

Call procedure DDE/10 {transfer data}
Close DDE channel
OK message {Update finished}

End If

