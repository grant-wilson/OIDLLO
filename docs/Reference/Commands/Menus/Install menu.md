Install menu

Platform:
Parameters:

All

Reversible:

YES

Flag affected:

YES

Menu name
Parameters list

Syntax:

Install menu menu-name [(parameter1[,parameter2]...)]

This command installs the specified menu format on the menu bar. The required menu is chosen from a list
containing any user-defined menus in the current library, and the standard built-in menus *File, *Edit,
*Design, *Utilities, *Commands, and so on. Procedure 0 or the "initialization procedure" of a user-defined
menu format is run automatically as a menu is installed.

Passing parameters
As with the Call procedure command, you can send parameters to that procedure. In the following
procedure, three values are passed as parameters and used to set up the conditions required by the menu
options.
Install menu MREPORTS(#S1,#1,CO_NAME)

The procedure zero for MREPORTS could be:
Parameter MODE (Character)
Parameter SECURITY (Number 0 dp)
Parameter COMPANY (Field name)
If SECURITY>4

Disable menu line MREPORTS/4 {Accounts}

End If

Three values are passed to the procedure and used as described in the Parameter command. This allows the
menu to perform different functions depending on the parameters passed to it when installed.

If the Install menu command is used as part of a reversible command block, the installed menu is removed
when the procedure containing the block of reversible commands finishes. However, the order of the menus
on the menu bar may not necessarily be the same as before. The Flag is set if the menu is installed.

See also Parameter.

