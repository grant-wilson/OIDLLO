Load error handler

Platform:
Parameters:

All

YES

Flag affected:

Reversible:
¤ All libraries
Number or name/number (of custom menu procedure)
First error code number
Last error code number

NO

Syntax:

Load error handler [(All libraries)] [format-name/]number

[(first-error-number[,last-error-number])] [{procedure-name}]

This command loads a specified procedure which handles errors which may occur within a library. A range
of error codes to be handled by the handler can be specified by giving the first and last error number. If no
range is specified, then the handler is called for all errors. Errors can be either "Fatal" or "Warning" errors.

Error codes such as kerrUnqindex, kerrBadnotation, kerrSQL, can also be used as parameters. These are
constants in Omnis; a list of these is given in the Field names window and in chapter 4 of this manual.

Fatal errors
A "fatal" error is one that normally stops procedure execution and drops into the debugger if available. The
error code #ERRCODE is displayed on the status line in the debugger and is greater than 100,000.

Warning errors
A "warning" error is one that does not normally quit the procedure nor report an error description. The
error code #ERRCODE is displayed on the status line in the debugger, if invoked, and is less than 100,000.

The check box option All libraries is provided. If this is not checked, the handler is called only for errors
encountered in the library which loaded the error handler. This command leaves the flag unaffected and is
reversible; that is, the handler is unloaded when the command is reversed. An error handler remains loaded
until it is unloaded or the library containing the handler procedure is closed. Error handlers loaded within
an error handler always unload when that error handler terminates.

Here is a typical error handler:
Local variable LCODE (Character)
Local variable LTEXT (Character)
Calculate LCODE as #ERRCODE
Calculate LTEXT as #ERRTEXT
If LCODE= kerrBadnotation

; handle error

End If

An alternative to assigning #ERRCODE and #ERRTEXT to local variables is to pass them as parameters to
the error handler. The parameter declarations for an error handler look like this:
Parameter LCODE (Long integer)
Parameter LTEXT (Character)

An error handler can use one of the Set error action commands (SEA) to set what it requires the next action
to be. If the error handler quits without making a Set error action and there is another handler capable of
accepting the error, the second handler is called. Otherwise, the default action for the error is carried out
(depending on whether it is a fatal error or warning).

If an error occurs within an error handler, that error is handled in the usual way except that the original
error handler will not be used (even if it could handle that error). It is possible to load error handlers within
an error handler; these are meant to deal with errors within the handler and are unloaded automatically
when the error handler completes execution.  The following example handles the error returned by the data
manager when an attempt to duplicate a unique index occurs on update:
Load error handler STARTUP/90 (kerrUnqindex) {ERROR HANDLER}
Prepare for edit
Enter data
Update files if flag true

90. Error handler
If #ERRCODE = kerrUnqindex

OK message {You have entered a duplicate field value. I am appending
'X' to your entry}
Calculate INDVAL as con(INDVAL,'X')
Enter data
If flag true

SEA repeat command

Else

SEA continue execution

End If

End If

See also the SEA commands and Signal error.

