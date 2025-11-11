# Prompt for port name

This command displays the Set port dialog box which allows the end-user to select the port name. The flag is set if the port is successfully selected; if the user cancels, the flag is cleared and the port closed. The baud rate and other parameters for the port can be set using the `Set port parameters` command.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Prompt for port name
```

## Description

When executed, this command presents a dialog box to the user for selecting a port name. The command sets the flag upon successful port selection, indicating that the port is ready for use. If the user cancels the dialog, the flag is cleared and the port is automatically closed.

Port configuration settings such as baud rate can be configured separately using the `Set port parameters` command.

If the command is used in a reversible command block, the port is automatically closed when the procedure terminates.

## Examples

```omnis
Open window WIMPORT
Prompt for port name
Prepare for import from port {Delimited (commas)}
While flag true
   Prepare for insert
   Import data
   Update files if flag set
End While
Close port
```