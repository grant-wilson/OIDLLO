Message timeout

Platform: Win only
Parameters:
Syntax:

Reversible:

NO
Interval (in seconds)

Message timeout {interval}

Flag affected:

NO

This command specifies the time Omnis has to wait for DDE responses to messages sent to other
applications. The command has a default value of 30 seconds when Omnis is started.

The following general purpose procedure sets up a DDE channel by increasing the message timeout by 5
seconds until successful. You pass three parameters to the procedure, that is, the initial timeout, the channel
number and the program 'name|document'.

See the following example.

45. Open DDE
-------------
Parameter LNUM (Short integer (0-255))
Parameter LCHAN (Short integer (0-255))
Parameter LPROGDOC (Character)
Set DDE channel number {LCHAN}
Repeat

Message timeout {LNUM}
Open DDE channel {LPROGDOC}
If flag false

Yes/No message {Give up 'Open DDE channel'?}

End If
Calculate LNUM as LNUM + 5

Until flag true

