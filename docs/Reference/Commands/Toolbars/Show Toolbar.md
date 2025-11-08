Show Toolbar

Platform:
Parameters:

All

NO

Reversible:
¤ Show text
Toolbar name (a constant)

Flag affected:

NO

Syntax:

Show Toolbar [(Show text)] toolbar-name

This command opens the top, bottom, left, or right toolbar into which toolgroups may be installed. The
toolbar is specified using one of the toolbar constants: kTopToolbar, kBottomToolbar, kLeftToolbar, or
kRightToolbar.

When a toolgroup is created each control may have a text label, for example, a Print button may have the
word “Print” associated with it. The Show text option allows these text labels to be shown beneath the
buttons.
Show Toolbar {kTopToolbar}
Install Toolgroup {MDESK}
; Toolgroup installed onto Top toolbar

