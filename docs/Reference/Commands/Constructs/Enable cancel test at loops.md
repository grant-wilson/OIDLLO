Enable cancel test at loops

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

None

Enable cancel test at loops

This command causes Omnis to test for the break key at the end of each loop in the procedure. It reverses
the Disable cancel test at loops command. Unless Omnis has executed a Disable cancel test at loops, this test
is carried out automatically. The break key is when the user presses Ctrl-Break in Windows or Cmnd-period
on the Macintosh.
; this procedure deletes all records where code = 'ABC':
Calculate CODE as 'ABC'
Find on CODE
Disable cancel test at loops
While flag true

Working message  (Repeat count)
Delete
Next on CODE (Exact match)

End While
Enable cancel test at loops

