Print record

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

None

Print record

This command prints a single record of the current report. It is used when printing a report on a record-by-
record basis and is usually part of a loop and provides greater control over the report generator than the
Print report command.

Each time the Print record command is encountered, a record section of the report is printed to the selected
output using the data in the CRB. Any page heading, subtotal heading and subtotal sections before the
record section are printed where necessary.

Subtotal sections are printed whenever the sort fields change value, provided that the sort fields have the
checkbox option `Subtotals when field changes' in report design.

The flag is cleared if:

no Prepare for print command was used, or

the user cancels the report by pressing CTRL-Break or CMND-period, or

there is an error.

These errors will not cause Omnis to execute a Quit all procedures. If the flag is cleared, then Omnis will
not execute any further Print record command until it encounters another Prepare for print command.

; example 1
Set main file {f_client}
Set report name r_letters
Send to screen
Prepare for print
Find first
While flag true
Print record
Next
End While
End print

; example 2
Perform SQL {Select C_CODE,C_NAME from CUST}
Map fields to host {C_CODE,C_NAME}
Set report name R_CUST
Prepare for print
Fetch row
While flag true
Print record
Fetch row

End While
End print

