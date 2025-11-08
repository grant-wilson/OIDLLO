Clear range of fields

Platform:
Parameters:

All

Reversible:

YES

Flag affected:

NO

First field name
Final field name

Syntax:

Clear range of fields first-field-name to final-field-name

This command clears the specified range of fields from the current record buffer. The fields must be from
the same file. The fields can be selected from the Field names window which always lists the fields in field
number order. If, for example, fields three and six are selected as the first and last fields in the range, then
Omnis clears fields three through, and including, six only.

The command can also be used to clear a range of internal variables where the ordering is #S1..#S5, #L
1..#L8,  #1..#60. For example
Clear range of fields #L3 to #L8

will clear #L3 to #L8. The ordering of # variables is displayed in the Filed names window.

When used in a reversible block, the fields cleared are restored when the procedure terminates.
Local variable Char1 (Character)
Local variable Char2 (Character)
Local variable Char3 (Character)
Call procedure (Char1,Char2,Char3) {Initialize}
Clear range of fields Char1 to Char3

