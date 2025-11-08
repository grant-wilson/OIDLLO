Clear library control procedure

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

None

Clear library control procedure

This command clears the library control procedure for the current library while leaving any window control
procedures in force. When used in a reversible block, the library control procedure can be disabled
temporarily.
Begin reversible block

Clear library control procedure

End reversible block
Call procedure PROCESS/1 {New algorithm}
; now the library control procedure is reinstated

