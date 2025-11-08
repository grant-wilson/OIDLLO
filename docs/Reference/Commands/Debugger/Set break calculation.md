Set break calculation

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Field name
Calculation

Syntax:

Set break calculation on field-name {calculation}

This command stops procedure execution when the specified calculation evaluates to true; all values except
zero are considered true. The Set break calculation command is used after a Field menu command: Set
break on calculation {field-name} command. The field used in the command does not have to feature in the
calculation but is used to "label" the break within Omnis.

At breakpoints, a procedure design window is opened with the current procedure loaded and the breakpoint
command highlighted. You can examine field values by right button clicking on the field in Windows or
Option-clicking on the field on the Macintosh or step through the remaining procedure.

Setting up calculated breakpoints slows down procedure execution considerably and should be used
sparingly. If the Design menu is unavailable, when using a runtime Omnis, for example, or if the Disable
debugger procedure commands on the debugger option is checked, the command does nothing.
Field menu command: Set break on calculation {#S1}
Set break calculation on #S1 {sys(131)<<>>0}
Field menu command: Set break on calculation {#F}
Set break calculation on #F {#F=0}
; This monitors for flag false

