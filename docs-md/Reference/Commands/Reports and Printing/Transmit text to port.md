Transmit text to port

Platform:
Parameters:

All

Syntax:

Reversible:

NO

Flag affected:

YES

Text
¤ Add newline
Transmit text to port [(Add newline)] {text}

This command sends text to a port, for example, printer control characters can be sent. To transmit control
characters, you can use the chr() function and place it inside square brackets. For example, [chr(27,14)],
sends escape 14.

The Add newline option enables you to send end of line characters after each line of text.

An error occurs and the flag is cleared if the port has not been selected or if the user presses Ctrl-Break in
Windows or Cmnd-period on the Macintosh, while waiting for the output buffer to be emptied.

When a printer connected to the port is used, this command allows you to send escape codes to control print
characteristics.
Set port name {1 (Modem port)}
Set port parameters {1200,n,7,2}
Transmit text to port {[chr(14)]}
Print report
Close port

