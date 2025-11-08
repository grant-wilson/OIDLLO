Hide design & commands menus

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

None
Hide design & commands menus

This command removes the standard built-in Design and Commands menus from the menu bar. If the
command is used as part of a reversible command block, it is automatically reversed at the end of the
procedure, that is, the Design and Commands menus are restored to the menu bar.
Begin reversible block

Hide design & commands menus

End reversible block
Prepare for edit
Enter data
Update files if flag set
; design & commands menus are restored

