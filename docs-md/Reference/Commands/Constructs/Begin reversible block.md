Begin reversible block

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Begin reversible block

This command begins a reversible block of commands. All reversible commands enclosed within the
commands Begin reversible block/End reversible block are reversed when the procedure containing this
block finishes. However, a reversible block in the initialization procedure of a window reverses when the
window is closed—not when the procedure is terminated as is normally the case.

Reversible blocks allow you to create subroutines which restore the values of variables, the current record
buffer, and so on, to their previous state when the procedure terminates. Most commands are reversible;
those that are not are usually impossible to reverse, for example, changing the data in an Omnis data file or
running another program are irreversible.

A procedure can contain more than one block of reversible commands. In this case, commands contained
within all the blocks are reversed when the procedure terminates. Omnis always steps backwards through a
reversible block of commands, thus the first command is reversed last.

; all the commands in the following example are reversed
; when the procedure containing the block is finished
Begin reversible block

Disable menu line 5 {MMENU}
Set current list #L1
Build open window list (Clear list)
Calculate #1 as 0
Open window WEDIT
End reversible block
; more commands...

When this block is reversed:

1.  The window WEDIT is closed;

2.  #1 returns to its former value;

3.  List #L1 is restored to its former contents and definition;

4.  The current list is set to the former value;

5.  Menu line 5 is enabled.

Procedures called from within a reversible block are not reversed. For example
50  First procedure
--------------------
Begin reversible block

A...
Call procedure 60 (Second procedure)
B...
C...
D...
E...

End reversible block
60  Second procedure
--------------------
M...
N...
O...
P...

In this example, commands A... to E... within the reversible command block are reversed (if they are
commands that can be reversed), while commands M... to P... within the called procedure are not reversed.

Further examples will show how reversible block are used.
Begin reversible block
Hide fields 1 to 2
Install menu STARTUP

End reversible block
OK message {STARTUP is now visible}
; When this procedure ends:
; First, the menu is removed,
; then, the fields are shown.
; Current list is #L1
Begin reversible block
Set current list #L2
Define list {AMOUNT,TOS}
Set main file {FACCOUNTS}
Build list from file on ACCNUM
Enter data

End reversible block
; On reversing:
; The Main file is re-set
; The list definition is returned to former
; definition and the contents restored
; The current list setting is restored to #L1

