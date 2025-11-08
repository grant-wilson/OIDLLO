Set report main list

All

Platform:
Parameters:
Syntax:

Reversible:

NO
List name or number

Set report main list list-name

Flag affected:

NO

This command specifies a list as the source for the data for the current report. When a report is printed,
Omnis uses the main file specified either in the Sort fields window or the file set by the last Set main file
command. The Set report main list command allows you to override the main file setting by specifying a
list, from which data is read for the next printed report.

A list-based report prints one record for each line in the list. The data file is not used unless the report
contains auto find fields. Sorting, searching, subtotals, and so on, continue to work the same way as for file-
based reports. All field values are taken from the list and records are read in #L order.

When a Prepare for print command is encountered, the current list or file setting overrides the Main file
setting used in the report parameters dialog.
Set report name RLNAMES
Set report main list #L1
Prompt for destination
Print report

See Print report.

