Set Omnis window title

Platform: Win only
Parameters:
Syntax:

Reversible:

YES

Flag affected:

NO

Window title
Set Omnis window title {window-title}

This command changes the title on the title bar of the application window; this only applies to the Windows
environment. The single parameter provides the new title which may contain square bracket notation.
Unless reversed as part of a reversible block, the new title will remain until Omnis is restarted.
Begin reversible block

Set Omnis window title {Contacts and Calls}
; applicable to Windows only

End reversible block
Install menu {MCalls}

