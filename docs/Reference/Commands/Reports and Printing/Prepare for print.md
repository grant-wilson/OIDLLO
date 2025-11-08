Prepare for print

All

Platform:
Parameters:
Syntax:

Reversible:
Flag affected:
¤ Ask for job setup (this parameter Macintosh only)

YES

YES

Prepare for print [(Ask for job setup)]

This command prepares Omnis for record-by-record report printing. It terminates any report in progress
and undertakes the preparation needed before a report is printed on a record-by-record basis using Print
record.

The Prepare for print command must come after any Set report name, Select destination..., Set port name,
Set print file name, Set sort field and Report parameter commands and before the first Print record
command.

The flag is set if the command is successful; errors cause a message to be displayed. If placed within a
reversible block, the Prepare for print mode is canceled and the totals printed when the command is
reversed.

All the Print commands give an error if no report is selected, or if the report is printed to a port and no port
is selected.

When reports are printed record-by-record using the Print record command in a loop, the sort fields set up
in the report format still trigger the subtotals. No sorting takes place and, therefore, care must be taken in
the choice of index. Subtotals can be triggered from the procedure by including a hash variable on the first

line of the report format, including it in the sort fields and then using the procedure to change its value
when required.

The Prepare for print mode is terminated or canceled by the End print command; You must include a End
print command after a Prepare for print command even if a totals section is not required.
; example 1
Perform SQL {Select * from FELEMENTS}
Map fields to host FELEMENTS
Prompt for destination
If flag true
Fetch row
Set report name report1
Prepare for print
Repeat

Working message (Repeat count) {Printing}
Print record
Fetch row

Until flag false
End print

End If

; example 2
; #S1 is used to trigger subtotals section 1. #S1 is

; a sort field and is placed on line one of the report format
Set report name RS_CONTACTS
Set main file {CONTACTS}
Prompt for destination
If flag true
Find first
Prepare for print
Repeat

Calculate #S1 as TOWN
Print record
Next

Until flag false
End print

End If

