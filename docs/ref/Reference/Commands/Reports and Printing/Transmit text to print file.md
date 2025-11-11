# Transmit text to print file

Sends text to a print file, enabling the transmission of printer control characters and other text content.

**Platform:** All

**Parameters:**
- `text` - The text to transmit to the print file
- `Add newline` (optional) - Adds end of line characters after each line of text

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Transmit text to print file [(Add newline)] {text}
```

## Description

This command sends text to a print file. It is particularly useful for transmitting printer control characters. To transmit control characters, use the `chr()` function and place it inside square brackets. For example, `[chr(27,14)]` sends escape 14.

The `Add newline` option causes Omnis to add end of line characters after each line of text.

An error occurs if no print file has been selected.

## Examples

```omnis
Set print file name {output.prn}
Transmit text to print file {[chr(27,14)]}
Print report
Close print file
```