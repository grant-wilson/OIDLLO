Quit all if canceled

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None
Quit all if canceled

This command quits all procedures that are running when the user clicks on a Cancel button inside a
working message dialog box. The keyboard equivalent to the Cancel pushbutton is the Escape key in
Windows or Cmnd-period on the Macintosh. Note that the test for cancel is carried out at the Working
message command only if the Disable cancel test at loops command has first been executed.
Begin reversible block

Disable cancel test at loops

End reversible block
Repeat

Working message (Cancel box, Repeat count)
Quit all if canceled
Calculate #1 as #1+1

Until #1=200
OK message {Finished procedure, counter = [#1]}

See Disable cancel test at loops.

