Send Finder event

Platform: Mac only
Parameters:

Reversible:

NO

Flag affected:

NO

Finder event message (see below)
Parameters list

Syntax:

Send Finder event {event-message [(parameter1[,parameter2]...)]}

Show About
Get File Info
Duplicate Files
Make Alias For Files
Open Files
Print Files
Reveal Files
Share Files
Empty Trash
Restart Macintosh
Show Clipboard
Shutdown Macintosh
Sleep Macintosh

This command sends one of the Finder events to the standard Macintosh Finder. With the exception of the
Open Files and Print Files messages, events in this group can only be sent to the local Finder.

The Finder event suite allows your Omnis libraries to manipulate the files on your hard disk. If the events
are accepted, the flag is set to true.

The following events act directly on the local Finder in a way that will be familiar to Mac users, since they
can be found on the Finder's pull-down menus.
Send Finder event {Get File Info}
Send Finder event {Make Alias For Files}
Send Finder event {Reveal Files}
Send Finder event {Share Files}
Send Finder event {Duplicate Files}

If run without parameters, they bring up a standard dialog window, allowing one or more files or folders to
be selected for action. Pathname parameters can also be entered from the keyboard, using Apple syntax; see
the appropriate Apple reference manuals.
Send Finder event {Get File Info ('Macintosh HD:Desktop folder:Microsoft
Word')}

The other four events above behave in a similar way.

The following messages are self-explanatory, and take no parameters.
Send Finder event {Empty Trash}

This permanently removes deleted files.
Send Finder event {Show About}

Shows the 'About' information for the computer.
Send Finder event {Restart Macintosh}
Send Finder event {Show Clipboard}
Send Finder event {Shutdown Macintosh}
Send Finder event {Sleep Macintosh}

This last event for use with portable and PowerBook Macs.
Send Finder event {Open Files}
Send Finder event {Print Files}

These last two Finder events can be used to launch and print files on remote Macintosh, for example
Send Finder event
{Open Files('YourMac:Mac HD:Apps:AnApp:Doc2')}
Send Finder event
{Print Files('MacNum:Mac HD:Apps:AnApp:MyDoc')}
Send Finder event
{Open Files ('Macintosh HD:AppleDoc')}

This is the same as double-clicking on the AppleDoc icon.

