Install hierarchical menu

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

Menu name
Install hierarchical menu menu-name

This command installs the specified menu as a hierarchical menu attached to the same menu line as the
command is placed on. This command must be the first and only executable command in a procedure for
the menu line.

A user-defined or standard built-in menu can be installed as a hierarchical menu. The menu installed as a
hierarchical menu can include keyboard equivalents. When the same keyboard equivalent is contained in
more than one installed menu, then the identity of the menu required by the keypress is undefined.

The same menu can appear in more than one place at the same time. The Enable menu line and Check
menu line commands will alter all copies of the menu. The Test for menu installed command only checks
for menus installed on the menu bar (not hierarchical or popup menus).

If a single menu appears more than once in a chain of hierarchical menus, then an endless recursive
hierarchy exists. To avoid this situation and the problems it causes, Omnis installs a dummy "duplicate
menu" at some point in the chain.

See the following example.

8. Options...
--------------
Install hierarchical menu *Utilities
; Utilities will be installed as a hierarchical
; menu and will be attached to the menu line
; Options...

Note that the following is not allowed because an executable line is before the Install command:
10 Proc 0
---------
If #4 > 10

Install hierarchical menu *Commands

End If
; This does not work.

but this is allowed:
10 Proc 0
---------
; Comments are not executable
Install hierarchical menu *Utilities

