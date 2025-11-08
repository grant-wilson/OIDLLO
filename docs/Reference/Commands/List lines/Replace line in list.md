Replace line in list

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

YES

Line number (can be a calculation, default is current line)
Field values

Syntax:

Replace line in list [{[line-number] [(value1[,value2]...)]}]

This command transfers field values from the current record buffer to the corresponding fields in the current
list. Alternatively, it is possible to specify a comma-separated list of values enclosed in brackets after the
line number. In this case, the values stored in the specified line of the list are set up from the values in the
brackets and not from the variables specified when the list was defined. For example
Replace line in list {#LN('abc',,#12+3)}

will store 'abc' into the first column of the final line of the current list (stored in #LN), leave the value of the
second column unchanged, and load the result of #12+3 into the third column. If too few values are
specified, the other columns will be left unchanged; if too many values are specified, the extra values are
ignored. Any conversions required between data types are carried out.

If the line number specified in the command line is empty, or if it evaluates to zero, #L is set to the current
line number. If the list is empty or if the line is beyond the current end of the list, the flag is cleared.

Set current list #L2
Define list {CODE,NAME,CREDIT}
Build list from file on CLIENTS
Calculate #S3 as 'New string'
Calculate #1 as 23
Replace line in list {4(,#S3,#1)}
If flag false

OK message {line 4 is beyond the end of list}

Else

OK message {New value in list is [lst(4,#S3)]}

End If

See also Define list, Add line to list.

