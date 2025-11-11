# Variable Management

If you copy a variable declaration and attempt to paste it, Omnis adds a number to the end of the variable name and creates a new variable. If you select an existing variable declaration and rename it, Omnis renames all references to that variable. If you declare a variable with the same name more than once, the parameters for the last declaration apply.

> **Note:** To avoid creating these unwanted variables, first comment the variable definitions out, then copy or cut and paste, then uncomment the variable definitions.

References to variables in functions such as `fld()` and `eval()` are string representations of the variable name, and Omnis does not automatically rename them if you rename the referenced variable.

# Saving State: Reversible Blocks

Reversible blocks are commands enclosed by `Begin reversible block` and `End reversible block` commands. Omnis automatically reverses the commands in the block when the procedure ends, restoring the state of the client application to where it was. You will find that there are many times when you would like to calculate a value for a hash variable and then restore the former values when the procedure has finished. Or you may want to find a record, change a report name, search name, or whatever, knowing that they will return to their former settings automatically when the procedure ends.

The Omnis Reference manual describes all the commands and indicates the ones that are reversible. To define a reversible block, you must enclose the commands you want reversing between a leading `Begin reversible block` and a final `End reversible block`. When the procedure terminates, Omnis steps backwards through the reversible block, reversing any commands which can be reversed. For example:

```omnis
Begin reversible block

Disable menu line 5 {MMENU}

Set current list #L1

Define list {#S5}

Build window list (Clear list)

Calculate #1 as 0

Open window W_select_window

End reversible block

Enter data

; ...

; ...

; Commands in reversible block are reversed now

; i.e. when procedure terminates
```

When this procedure terminates:

- Omnis closes window `W_select_window`
- Omnis restores `#1` to its original value
- The list definition returns to its former definition
- Omnis restores the former current list
- Omnis enables menu line 5

> **Important:** You cannot reverse any changes that the reversible block makes to Omnis data files or server-based data unless you carefully structure the server transaction to roll back as well. Omnis steps back through the block, reversing each command. The last command is, therefore, the first to be reversed. If there is more than one reversible block in a procedure, then Omnis reverses the commands in each reversible block, starting from the last block.