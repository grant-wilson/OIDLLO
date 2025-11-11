# Quit Omnis

Quits Omnis Studio, closing all libraries and data files. This command is equivalent to the Exit/Quit option in the File menu.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Quit Omnis
```

## Description

This command terminates the Omnis Studio application, automatically closing all open libraries and data files. When executed, it performs the same action as selecting the Exit or Quit option from the File menu.

## Example

```omnis
Yes/No message {Do you want to quit Omnis?}
If flag true
  Quit Omnis
End If
```