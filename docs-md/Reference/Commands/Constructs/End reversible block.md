End reversible block

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None
End reversible block

This command defines the end of a reversible block of commands. All reversible commands enclosed
within the commands Begin reversible block/End reversible block are reversed when the procedure
containing this block finishes. However, a reversible block in the initialization procedure of a window
reverses when the window is closed—not when the procedure is terminated as is normally the case.

See Begin reversible block for more information on reversible blocks.

