When something activates the help message, Omnis looks along the index MINDEX for a matching value
and returns the text held in MTEXT for that record.  Omnis then displays the text in the help bar.

You can also use the function sys(85) as an aid for setting up your help system.  In general, sys(85) returns
the name of the currently executing procedure in the form “menu name/procedure number”.  As a special
case for Help message commands, sys(85) returns the name of the procedure containing the help message
the command is evaluating.

Integrating External Files
You can use the same commands on Windows and the Macintosh to access help topics.  On Windows, you
can use the HELPCOM.DLL extension to integrate the help system with your library to provide hypertext
help for your end users.  On the Macintosh, you use the HelpCom extension.  These extensions must appear
in your Omnis Extension folder or EXTERNAL directory to use the help commands.

The three help commands appear in the External commands group:
q Help search
q Help by key
q Help topic

The Help search command passes a search string to the help system, which uses a search to find a keyword
that looks like the search string.  You pass the code as a string, and the command enters the string into the
search line of the help system, which then lets the end user pick a suitable topic.

Help search ("OMNIS7.HLP","Sy")

Help search ("OMNIS7.HLP","#")

The Help by key command passes a keyword to the help system, which uses a search to find a topic
containing that keyword.  You pass the code as a string.  The help compiler enters keywords K footnotes.

Help by key ("OMNIS7.HLP","Sys()")

The Help topic command passes a topic code to the help system.  You pass the code as a string; the
command then converts it into a long word.  If you number the topics using hexadecimal notation, use 0x
before the hexadecimal  topic number.  If you pass the string "Contents", WinHelp is passed the predefined
context id for the Contents page.

The help compiler sets up the hexadecimal codes for the topics within the help file.

Help topic ("OMNIS7.HLP","0x402001F8")

