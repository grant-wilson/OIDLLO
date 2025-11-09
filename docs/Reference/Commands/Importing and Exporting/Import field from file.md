# Import field from file

This command reads a line of characters from the current import file to a specified field, allowing you to read fields from a file without using a window and the `Import data` command.

**Platform:** All

**Parameters:**
- Field name
- Single character (optional)
- Leave in buffer (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Import field from file into field-name [([Single character][,Leave in buffer])]
```

## Description

Usually the command reads a whole line at a time; however, there are several options available which modify this behavior.

The **Single character** option tells Omnis to read a single character at a time. If the field is a Character or a National field, then it is set to have a length of one, containing the single character imported from the file. If the field is a Number field, then the field value is set to the ASCII code of the single character imported from the file.

The **Leave in buffer** option tells Omnis to read the string or single character but not remove it from the buffer. Therefore, the next `Import field from file` command will read exactly the same value.

An error will occur if the import file has not been opened; Omnis clears the flag on reaching the end of the file. Do not mix the `Import data` and `Import field from file` commands because they use the input buffer in different ways.

## Example

```omnis
Set import file name {Data.TXT}
Prepare for import from file {Delimited (tabs)}
Repeat
    Import field from file into #S1
Until #S1='start data'
Call procedure m_importdata/20
Close import file
```