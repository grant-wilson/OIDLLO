Set repeat factor

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

Number (that is, the repeat factor)

Set repeat factor [{number}]

This command specifies the number of copies of the record section to be printed. It overrides the repeat
factor specified in the report parameters dialog for the current report. The Set repeat factor command is
particularly useful when printing multiple labels. The setting remains in force until the next Set report name
command. If the repeat factor is left blank (or evaluates to zero), then the printing of the record sections of a
report is suppressed completely; all heading sections, totals and subtotals are still calculated correctly.
Set report main file {FLABELS}
Set report name RLABELS
Set labels across page {3}
Set repeat factor {2}
Set label width {3.4}
Print report

