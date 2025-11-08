Request field

Platform: Win only
Parameters:

Reversible:

NO

Field name
Server data item name

Flag affected:

YES

Syntax:

Request field field-name [{server-data-item-name}]

DDE command, Omnis as client. This command requests a data item from the DDE channel. An error
occurs if the channel is not open. The command takes the Omnis field name and the server data item name
as parameters. The data item name can contain square bracket notation. If the data item name is not
specified, the Omnis field name is used. The flag is set if the command is successful.

See the following example.

Set DDE channel number {1}
Calculate #11 as 1
; Keeps trying until conversation opened or
; number of tries greater than 10
Repeat

Open DDE channel {OMNIS7|DDE2}
Calculate #11 as #11+1

Until #F|#11>10
Calculate #S1 as '[TakeControl]'
Send command {[#S1]}
If flag false

OK message {Error: [#S1], Open tries = [#11]}

End If
Request field C_COMPANY {C_COMPANY}
Request field C_ADDRESS {C_ADDRESS}
Prepare for insert with current values
Enter data
Update files if flag set

