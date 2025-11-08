Set top window title

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

Title

Set top window title [{window-title}]

This command specifies the title for the top window. Square bracket notation can be used within the
window title. The top window title is cleared if the window title parameter is left blank (or evaluates to
empty string). The title reverts to the normal title if the window is closed and re-opened. An error occurs if
there is no top window.

If the command is used within a reversible block, the title reverts to its normal value when the procedure is
terminated.
Open window WACCOUNTS
Yes/No message {Do journals?}
If flag true

Set top window title {'Journals for [#D]'}

Else

Set top window title {'Invoices'}

End If

