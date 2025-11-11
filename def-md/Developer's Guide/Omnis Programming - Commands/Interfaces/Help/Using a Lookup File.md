Help Lines in Libraries
The context-sensitive help system and the help lines are the two forms of help you have while designing
your library.  In addition to this, your finished library can make use of the help bar and/or Macintosh
balloon help so your end users can see your help messages.

Your libraries can set help messages by including Help message {Your help text} as the first command in
the procedure for a menu option or window field.  The Help message command can follow non-executable
commands such as a comment or Install hierarchical menu but must be before any executable commands:

; This is just a comment

Help message {This is my main menu}

Help message (Disabled only) {This is disabled because...}

Help message (Checked only) {This is help for the checked option}

Help message (Disabled only, Checked only) {This is disabled and checked

because...}

The Help message command has two check box options:  Disabled only and Checked only.  Hence there
are potentially four variations of a help message for a menu option, as illustrated by the procedure given
above.  For fields on windows, the disabled option can be used for disabled buttons.

Using a Lookup File
You can keep your help messages in a data file in the same way as the built-in help text, and you can
display them with a combination of the square bracket notation and the lookup() function in the Help

message command.  You open the data file containing the help messages as a lookup file.  The following
example describes the steps of using the lookup file.  First, you create a new file format, say, MYHELP with
two fields:

MINDEX

Character, 20, Indexed

MTEXT

Character, 256

You then create a data file and store the help data in this data file.  In your library, the STARTUP menu
should open a lookup for the help file:

Open lookup file {help/Omnis data file/MYHELP/1}

; the Open lookup file command and its

; parameters are defined in Omnis Reference 2

; The 1 tells Omnis to use the first field

; as the INDEX

In your menu options and fields, you include the lookup() function in the Help message command to find
the appropriate help text, e.g.

Help message {[lookup('help','IndexValue',2)]}

; The 2 tells Omnis to return the value

; in field number 2

