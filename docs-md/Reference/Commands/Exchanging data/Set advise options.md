Set advise options

Platform: Win only
Parameters:

Reversible:
YES
¤ Find/next/previous
¤ OK
¤ Redraw

Flag affected:

NO

Syntax:

Set advise options [([Find/next/previous][,OK][,Redraw])]

DDE command, Omnis as server. This command determines when Omnis is permitted to send requested
advise messages to the client application. When the Accept advise requests option is active, Omnis will
accept Advise requests from the client program. By default, the client program will only be advised of the
values requested from Omnis when the Send advises now command is executed.

However, Set advise options specifies other events which will cause the values to be sent. There are three
checkbox options available for this command: Find/next/previous, OK, and Redraw.

The Find/next/previous option sends the requested advise value whenever a Find/next/previous command
or a Clear command is executed. The OK option sends the requested advise value whenever an Enter Data
command or Prompted Find command ends with an OK. The Redraw option sends the requested advise
value whenever a Redraw command is executed.

Each of these options in Set advise options has its command equivalent within the Exchanging Data...
group, whose function is identical. These commands are listed as Advise on Find/next/previous, Advise on
OK, and Advise on redraw.
Set server mode (Field requests,Advise requests)
Set advise options (Find/next/previous,OK)
OK message {Server mode for DDE enabled}

