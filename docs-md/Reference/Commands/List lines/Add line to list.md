Add line to list

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

YES

Line number (default is end of list)
List of values

Syntax:

Add line to list [{[line-number] [(value1[,value2]...)]}]

This command adds a new line to the current list using the current field values in the CRB or values
specified in the values list. The line number at which the new line is inserted can be specified; if you do not
specify the line number, the line is added to the end.

Without a specified list of values, field values from the current record buffer are transferred to the columns
of the list with the same field names when the new line is added.

It is possible to specify a comma-separated list of values enclosed in parentheses after the line number. In
this case, the values stored in the specified line of the list are set up from the values in the parentheses and
not from the CRB/variables specified when the list was defined. For example
Add line to list {#LN ('abc',,#12+3)}

stores 'abc' into the first column of the final line of the current list (stored in #LN), leaves the value of the
second column empty, and loads the result of #12+3 into the third column. If too few values are specified,
the other columns are left empty; if too many values are specified, the extra values are ignored.

Any conversions required between data types are carried out automatically. The flag is cleared if the line
cannot be added because #LM or memory limits have been exceeded. If the line number specified in the
command line is empty, or if it evaluates to zero, the new line is added to the end of the list.
Set current list #L2
Define list {CODE,NAME,CREDIT}
Build list from file on CLIENTS
Calculate #S3 as 'New string'
Calculate #1 as 23
Add line to list {4(,#S3,#1)}
;  #S3 and #1 are inserted at line 4 into second
;  and third columns, leaving column 1 empty
OK message {New value in list is [lst(4,#S3)]}
;  lst() defaults to current list when name not
;  specified

See also Replace line in list, Delete line in list.

