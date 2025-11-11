# The Command List

Omnis arranges the commands in groups. You can see these groups in the command list pane of the procedure editor. As you type the command name, Omnis finds the command you're typing in the list. You can also scroll through the list and select a command by clicking on it. Once you've entered part of the command, you can use the `+` and `-` keys to locate the next match. For example, if you want to find all the `Open` commands, you type "Open" and the `+` key to find the next command starting with "Open".

> **Note:** You can use an asterisk to represent a wild card series of characters. For example, typing "o*w" finds `Open window`, and "*current" finds all commands containing the word "current".

## Flow Control Commands

The Constructs command group lets you control the flow of your procedure. `If` statements let you test a condition and branch; loop commands iterate based on tests or sequences; comments let you comment your code; and block commands let you declare reversible blocks.

> **Warning:** Several commands in this command group have starting and terminating commands (`If` and `End if`, for example). You must use the correct terminating command, or you will get unexpected results.