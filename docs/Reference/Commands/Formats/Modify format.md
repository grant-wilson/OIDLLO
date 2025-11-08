Modify format

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Format name

Modify format {format-name}

This command opens a library format in design mode. Procedure execution continues and does not wait for
the design window to be closed. It is often used to allow end-users to modify new search and report formats
created with the New format command. Opening a format in design mode when one of its procedures is
running causes a Quit all procedures to be carried out before the design window opens. If the format does
not exist, the command clears the flag.
New format {Search/S_My}
Modify format {S_My}
; Now you can:
Set search name S_My
Print report (Use search)

