Accept advise requests

Platform: Win only
Parameters:
Syntax:

Reversible:
¤ Accept

YES

Flag affected:

NO

Accept advise requests [(Accept)]

DDE command, Omnis as server. This command enables or disables responses to a request advice message
from a client. With the Accept option selected, Omnis will respond to an Advise request message specifying
a valid field name by repeatedly sending the field value to the client at appropriate times. If this option is
disabled, all conversations with Advises in force will be terminated unless the command is part of a
reversible command block.
Accept advise requests (Accept)
; remember to check the Accept box

