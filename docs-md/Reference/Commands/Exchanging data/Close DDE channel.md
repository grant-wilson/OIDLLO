Close DDE channel

Platform: Win only
Parameters:
Syntax:

Reversible:
¤ All channels

NO

Close DDE channel [(All channels)]

Flag affected:

NO

DDE command, Omnis as client. This command closes the current channel. If the All channels option is
chosen, then all open DDE channels are closed. No error occurs if the current channel is not open.
Set DDE channel number {2}
Open DDE channel {OMNIS7|COUNTRY}
If flag false

OK message {Country library not running}

Else

Call procedure DDE/10 {Transfer data}
Close DDE channel
OK message {Update finished}

End If

