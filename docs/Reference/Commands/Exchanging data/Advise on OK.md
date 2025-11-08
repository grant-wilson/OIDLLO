Advise on OK

Platform: Win only
Parameters:
Syntax:

Reversible:
¤ Accept
Advise on OK [(Accept)]

YES

Flag affected:

NO

DDE command, Omnis as server. This command determines when Omnis is permitted to send requested
advise messages to the client program. When Advise requests have been received from a client, the Set
server mode command determines when Omnis is permitted to send field values that have changed. In
addition to the Set server mode options, the three commands
Advise on Find/next/previous
Advise on OK
Advise on Redraw

allow you to toggle individual options on or off.

Advise on OK allows this particular option to be controlled without affecting the other two, for example
Advise on OK (Accept)
;  Enable advise on OK
Advise on OK
;  Disable advise on OK

