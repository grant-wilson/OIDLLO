Open window

Platform:
Parameters:

All

Flag affected:

Reversible:
YES
¤ Use v1 coordinates
Window format name
left/top/right/bottom/ (positions are numerical values)
/STACK
/CENTER
Parameters list

NO

Syntax:

Open window [(Use v1 coordinates)] window-name

[/left[/top[/right[/bottom]]]] [/STACK][/CENTER]
[(parameter1[,parameter2]...)]

This command opens the specified window. If the window is already open, this command brings the
window to the top, closing any working message at the same time.

When the command is entered, the window is specified by selecting the required name provided in the
parameters box. The position of the top-left corner can be specified by adding the coordinates to the end of
the window name, that is, window name/left/top. The position is given in pixels, the origin being /0/0, that
is, under the menu bar. By providing all four coordinates, you specify the size and position of the window.

Use v1 coordinates

This option affects the coordinates used on the Mac by shifting the origin to the top, leftmost pixel of the
screen (that is, above the menu bar), for compatibility with Omnis 7 version 1.x.

When Open window is used as part of a reversible command block, the command is reversible, although the
order of the open windows on the desktop may not be the same after the command is reversed.
Open window WCLIENT/20/30
Open window WPALETTE/[#1]/[#2]
Open window WCLIENT/CENTER
Open window WPALETTE/STACK

STACK

The /STACK instruction causes the window to be opened about 12 pixels (the stack offset) to the right and
down from the current top window. When a stacked window reaches the edge of the screen, it is placed back
at the top of the stack, offset slightly from the first window.

CENTER

The /CENTER option automatically centers the window on the primary screen and is useful when
designing libraries for various screen sizes. The four window size coordinates can be included with the
CENTER option so that Omnis sizes and then centers the window.
(cid:73)(cid:32) For v2 users and translators: In Omnis 7 version 1 and 2 the command parameters
'CENTER' and 'STACK' were not tokenized and hence caused problems for translators. In
version 3 they are tokenized and should not cause further problems. However if you have
converted v1 and v2 applications to version 3 you must open any procedures containing
the Open window command in the procedure editor to tokenize the CENTER and STACK
parameters.

Initialization Procedure and Parameters
When a window is opened, the procedure zero for that window is run. In this procedure, you place
commands which set up the conditions required by the window, Main file, lists, and so on. Just as with the
Call procedure command, you can send parameters to the procedure, for example
Open window WCLIENT (#S1,#1,CO_NAME)

The three values are passed to the procedure and used as described in the Parameter command.

Reversible blocks in the initialization procedure do not reverse until the window is closed, unlike a normal
procedure whose reversible blocks reverse on termination of the procedure.

