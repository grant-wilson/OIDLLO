Else If flag false

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Else If flag false

Following an If command, this command provides a marker before a series of commands which have to be
carried out if the flag is false.
Open window WCHOOSE
Enter data
If VALUE>=100

Print record
Else If flag false

; User canceled in Enter data mode
Close window WCHOOSE

End If

See also If calculation, Else If calculation.

