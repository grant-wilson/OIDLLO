Transmit text to print file

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

YES

Text
¤ Add newline

Syntax:

Transmit text to print file [(Add newline)] {text}

This command sends text to a print file, for example, printer control characters can be sent. To transmit
control characters, you can use the chr() function and place it inside square brackets. For example,
[chr(27,14)], sends escape 14.

The Add newline option causes Omnis to add end of line characters after each line of text.

An error occurs if no print file has been selected.
Set print file name {output.prn}
Transmit text to print file {[chr(27,14)]}
Print report
Close print file

