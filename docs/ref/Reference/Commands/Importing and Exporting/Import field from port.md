# Import field from port

This command reads a line of characters from the current port to the specified field, allowing you to read fields from a port without using a window and the `Import data` command.

**Platform:** All

**Parameters:**
- Field name
- Single character
- Leave in buffer
- Clear buffer
- Do not wait

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Import field from port into field-name [([Single character][,Leave in buffer][,Clear buffer][,Do not wait])]
```

## Description

This command reads a line of characters from the current port to the specified field. It allows you to read fields from a port without using a window and the `Import data` command. Usually the command reads a whole line at a time; however, there are several options available which modify this behavior.

The **Single character** option tells Omnis to read a single character at a time. If the field is a Character or a National field, then it is set to have a length of one, containing the single character imported from the port. If the field is a Number field, then the field value is set to the ASCII code of the single character imported from the port.

The **Leave in buffer** option tells Omnis to read the string or single character but not remove it from the buffer. Therefore, the next `Import field from port` command will read exactly the same value.

**Clear buffer** clears the import buffer so that previously received values are ignored.

**Do not wait** prevents Omnis from waiting until a string or character is available.

An error will occur if the import port has not been opened; Omnis clears the flag if nothing has been read. Do not mix the `Import data` and `Import field from port` commands because they use the input buffer in different ways.

## Examples

```omnis
Set port name {1 (Modem port)}
Prepare for import from port {One field per line}
Repeat
    Import field from port into #S1
Until #S1='start data'
Call procedure m_importdata/20
Close port
```