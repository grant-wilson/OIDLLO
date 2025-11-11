# Set port name

Sets the name of the port to be used for subsequent input or output operations via the port.

**Platform:** All

**Parameters:** Port name

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Set port name {port-name}
```

This command specifies the name of the port to be used with subsequent input or output via the port. The flag is set if the port is successfully selected. The command should follow a `Send to port` command.

The baud rate and other parameters for the port can be set using the `Set port parameters` command.

If the command is used in a reversible command block, the port is closed when the procedure terminates.

## Examples

```omnis
Set report name RPORT
Send to port
; First, for the Macintosh
Set port name {1 (Modem port)}
; For Windows, use {Com2:} and so on
Set port parameters {1200,n,7,2}
Print report
```

## See also

Send to port, Set port parameters.