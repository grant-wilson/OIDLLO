Save format

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Format name
Save format {format-name}

This command writes the specified format into the library file on disk. The specified format, which
normally contains changes made by notation, is initially stored in memory by the Store window command.
The Save format command is then used to make the changes permanent. The flag is set if the format is
successfully saved. A runtime error occurs if the specified format cannot be found.
; Example to hide a field on a window and save the new version
Open window WCLIENT
Calculate %RES as $winds.WCLIENT.$objs.C_FIELD.$visible.$assign(false)
If %RES = 0

OK message {error executing notation}

End If
Store window {WCLIENT}
Save format {WCLIENT}
Close window WCLIENT
Open window WCLIENT
; window now has C_FIELD hidden

See Store window.

