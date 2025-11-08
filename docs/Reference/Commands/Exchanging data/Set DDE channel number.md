Set DDE channel number

Platform: Win only
Parameters:
Syntax:

Reversible:

YES
Channel number (can be a calculation)

Flag affected:

YES

Set DDE channel number {number}

DDE command, Omnis as client. This command sets the channel number to be used in subsequent DDE
commands.. Each channel number identifies a particular conversation.

The channels are numbered from 1 to 8, and the flag is cleared if an invalid channel number is used. The
channel number in a newly selected library defaults to 1. The channel number selected can be the result of a
calculation. All subsequent channel commands function on the current channel number. To select another
channel, a new Set DDE channel number command must be used.
Set DDE channel number {2}
Open DDE channel {OMNIS7|COUNTRY}
If flag false

OK message {Country library not running}

Else

Send command {Call procedure MINV/22}
Call procedure DDE/10 {transfer data}

End If

