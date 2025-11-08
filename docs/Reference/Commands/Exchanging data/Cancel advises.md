Cancel advises

Platform: Win only
Parameters:

Syntax:

Reversible:

NO

Flag affected:

NO

Field name
¤ All channels
Cancel advises [field-name] [(All channels)]

DDE command, Omnis as client. This command cancels one or more Request advises from the current
channel. If no field name is specified, then all Request advises to the current channel are canceled. If a field
name is specified, then all Request advises to the current channel which refer to that field name are
canceled.

The command is addressed to the current channel only, and if the current channel is not open, an error
occurs. No error occurs, however, if there are no Request advises commands to cancel.

If the All channels option is selected, then all channels are canceled. There is no need to use a Cancel
advises command before a Close DDE channel command.

When Omnis issues a Request advises to a DDE server, Omnis is in effect saying "Hey, tell me if this value
changes and send me an update". The Enter data command must be running to allow the incoming data to
get through, and the #SENT condition tells your control procedures when the data comes in.

See also Request advises.

