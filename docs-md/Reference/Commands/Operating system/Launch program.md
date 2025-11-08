Launch program

Platform: Mac only
Parameters:

Reversible:
NO
¤ Do not quit Omnis
Program name
Document or file name (full pathname of document or file)

Flag affected:

YES

Syntax:

Launch program [(Do not quit Omnis)] {program-name[/document-name]}

This command launches a specified external program which must be a Macintosh application. If a file name
is included, then the program is launched with the file name as a document. If the file name given
represents a document which the program being launched cannot understand, it will be ignored. Pathnames
must be specified for the program and document, as shown in the example below.

The default action is to quit Omnis, but this can be halted with the Do not quit Omnis option. If this option
is chosen and MultiFinder is running, Omnis will continue to run in the background, concurrently with the
new program. A new program launched by Omnis will always be opened on top, even if Omnis is already in
the background.  The flag is set false if an error is detected, for example, a program or file name cannot be
found. Once a launch has been attempted, control passes from your application to the operating system and
there is no automatic way of returning to Omnis.
Launch program {MacWrite II/SE30:Admin:Memo}
; Note full path for document or file name
If flag false

OK message {Couldn't launch program}

End If

