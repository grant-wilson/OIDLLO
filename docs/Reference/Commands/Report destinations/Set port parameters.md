# Set port parameters

Sets the serial port communication parameters for the currently selected port.

**Platform:** All

**Parameters:**
- Baud rate
- Parity
- Data bits
- Stop bits
- X or H (XON/XOFF protocol or Hardware handshake) - optional
- CPI (characters per inch) - optional
- LPI (lines per inch) - optional
- Convert for ImageWriter (Macintosh only) - optional

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Set port parameters [(Convert for ImageWriter)] {baud-rate,parity,data-bits,stop-bits[,X|H][,cpi][,lpi]}
```

## Description

This command sets the serial port parameters. When you use a `Select port` command in a procedure, the baud rate and other parameters are set to the Control panel settings. If you need to change the settings, you can do so with this command. The command should follow a `Send to port` command. The flag is set if the command is successful.

Include a comma for the X|H and/or CPI parameters when not specifying a value (see examples below).

The fifth character in the parameter string can be `X` (for XON/XOFF protocol) or `H` (for hardware handshake). The `H`/`X` can be in upper or lower case.

The CPI and LPI parameters are numbers which specify characters and lines per inch. These are used by Omnis to justify fields in the report - not sent as control characters to the printer.

The **Convert for ImageWriter** option can be used on the Macintosh to insert control codes suitable for an Apple ImageWriter. On Windows, Output translation is used in conjunction with the .INI file settings to convert characters with ASCII codes greater than 128 into combinations of backspace and other characters suitable for simple output devices with limited or differing character sets.

## Examples

```omnis
; example 1 - basic configuration
Set port parameters {9600,n,8,1}
; For a baud rate of 9600, no parity, eight data bits and 1 stop bit

; example 2 - with CPI/LPI settings
Set port parameters {9600,n,8,1,,10,6}
; the extra comma indicates no change to
; the Handshake parameters (X/H)

; example 3 - XON/XOFF handshake
Set port parameters {9600,n,7,1,X}
; Sets up XON/XOFF handshake protocol

; example 4 - complete port setup sequence
Set report name RPORT
Send to port
; First, for the Macintosh
Set port name {1 (Modem port)}
; For Windows, use {Com2:} and so on
Set port parameters {1200,n,7,2}
Print report
```

## See also

`Send to port`, `Set port name`