Install Toolgroup

Platform:
Parameters:

All

Reversible:

NO
Format name (a menu or window only)
Toolbar name (a constant)

Flag affected:

NO

Syntax:

Install Toolgroup {format-name[/toolbar-name]}

This command installs the toolgroup associated with the specified menu or window format into the specified
toolbar. The toolbar is specified using one of the toolbar constants: kTopToolbar, kBottomToolbar,
kLeftToolbar, or kRightToolbar. If a toolbar is not specified the toolgroup is installed into the current
toolbar. Many toolgroups can be installed onto the same toolbar.
Show Toolbar {kTopToolbar}
Show Toolbar {kLeftToolbar}
Install Toolgroup {MyFileMenu}
Install Toolgroup {MyEditMenu}
Install Toolgroup {MyUtils/kTopToolbar}

