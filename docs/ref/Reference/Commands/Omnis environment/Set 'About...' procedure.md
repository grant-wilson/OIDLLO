# Set 'About...' procedure

This command changes the "About..." option by calling the specified procedure which should be set to open a different About window. Omnis executes the specified procedure when this option is selected in exactly the same way as if it had been selected from a menu, for example, standard windows are closed.

**Platform:** All

**Parameters:** Number or name/number (of procedure)

**Reversible:** YES - If the `Set 'About...' procedure` command is used as part of a reversible command block, the command is reversed when the procedure terminates.

**Flag affected:** NO

**Syntax:**

```omnis
Set 'About...' procedure [format-name/]number [{procedure-name}]
```

## Description

There are no restrictions on what can be carried out in the Set 'About...' procedure, that is, the procedure that is called. Because the option is available at all times, extra care is needed to ensure that the procedure does not alter any variables, any lists, or the status of the flag.

## Examples

```omnis
Set 'About...' procedure STARTUP/99 {About Library}
; End of procedure
99. About Library
-----------------
Open window WABOUT   ;; your own About window
Enter data
Close window WABOUT
```