Send Core event with return value

Platform: Mac only
Parameters:

Reversible:

NO

Flag affected:

YES

Field name or variable
Core event message (see below)
Parameters list

Syntax:

Send Core event with return value

field-name {event-message [(parameter1[,parameter2]...)]}

This command sends a Core event to the current event recipient and accepts a return value. The flag is set if
the event is accepted. See also Send Core event.
Send Core event with return value FIELD {Get data ('TARGETFIELD'}

Get data sends an event to the current recipient and returns data to the specified field or variable.
Send Core event with return value LBOOL1
{Get data ('Container1')}
; Container1 is the data container in the target Lib
If LBOOL1

OK message {He does!}

Else

OK message {Sorry, not today}

End If
Send Core event with return value FIELD {Do Script (SCRIPT)}

Do script allows you execute a script in a remote application (for example a macro in a spreadsheet) and
return a value to Omnis.
Local variable LBOOL1
Use event recipient {HYPERCARD}
; Previously prompted for, and tagged
Send Core event with return value LBOOL1
{Do script (LSCRIPT)}

The result of the Hypercard Answer script (LSCRIPT) is a value Yes/No which is returned to the Omnis
source library in the local field LBOOL1.

When a script is sent to Omnis, the syntax of the commands is defined by what is shown in the procedure
design window. In freetype entry mode, scripts can be created in Omnis and transferred via the clipboard to
your chosen application.

When sent to another Apple application, such as Hypercard, a script must, of course, use the syntax of that
application.

