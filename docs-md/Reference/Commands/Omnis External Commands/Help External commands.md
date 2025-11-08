Help External commands

Help search
Help key
Help topic
The Help external commands access the Help system for that platform. Under Windows, Omnis provides a
"Windows style" Help system. On the Macintosh, a similar Help system is provided called E-Help. Such
Help systems provide context-sensitive help with comprehensive searching and hypertext support. These
commands can be used to integrate a help system with your library to provide hypertext help for the end-
users of your library. The external commands you can use are Help search, Help key, and Help topic.

Help search

Platform: All Reversible:
Parameters:

Flag affected: NO

NO
Help file name
Search string

Syntax:

Help search {helpfile-name,search-string}

This command calls the helpfile-name with a search-string and tries to match it to a keyword. The code is
passed as a string which is entered into the search line of the help system so that the user can pick a suitable
topic.

The keywords are entered as K footnotes when the RTF files are compiled.
Help key ("OMNIS7.HLP","Sy")
Help key ("OMNIS7.HLP","#")

Help key

Platform: All Reversible:
Parameters:

Flag affected: NO

NO
Help file name
Keyword

Syntax:

Help key {helpfile-name,keyword}

This command calls the helpfile-name with the specified keyword to find a topic with that keyword.  The
code is passed as a string.  The keywords are entered as K footnotes when the RTF files are compiled.
Help key ("OMNIS7.HLP","Sys()")

Help topic

Platform: All Reversible:
Parameters:

Flag affected: NO

NO
Help file name
Topic code

Syntax:

Help topic {helpfile-name,topic-code}

This command calls the helpfile-name with a specific topic-code. The code is passed as a string and is
converted into a long word. If you number the topics using HEX, use 0x before the HEX topic number. If
you pass the string "Contents", WinHelp is passed the predefined context id for the Contents page.

The Hex codes for the topics are set up within the HPJ file when the RTF files are compiled.
Help topic ("OMNIS7.HLP","0x402001F8")

