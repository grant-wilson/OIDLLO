# Transmit text to port

Sends text to a port, such as printer control characters or modem commands.

**Platform:** All

**Parameters:**
- **Text** - The text to transmit to the port
- **Add newline** (optional) - Adds end of line characters after the text

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Transmit text to port [(Add newline)] {text}
```

## Description

This command sends text to a port. To transmit control characters, you can use the `chr()` function and place it inside square brackets. For example, `[chr(27,14)]` sends escape 14.

The Add newline option enables you to send end of line characters after each line of text.

An error occurs and the flag is cleared if the port has not been selected or if the user presses Ctrl-Break in Windows or Cmd-Period on macOS while waiting for the output buffer to be emptied.

When a printer connected to the port is used, this command allows you to send escape codes to control print characteristics.

## Examples

```omnis
Set port name {1 (Modem port)}
Set port parameters {1200,n,7,2}
Transmit text to port {[chr(14)]}
Print report
Close port
```