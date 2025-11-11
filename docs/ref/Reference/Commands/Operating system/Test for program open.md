# Test for program open

Tests whether a specified program is currently running under Windows.

**Platform:** Windows

**Parameters:**
- `program-name` - The module name of the program to test (usually the same as the executable filename)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Test for program open {program-name}
```

This command tests whether the specified program is running under Windows. The flag is set to true if the program is running, and false if it is not. 

The program name must be the program's module name, which is usually, but not necessarily, the same as its executable file name.

**Examples:**

```omnis
Test for program open {excel}
If flag false
   Start program minimized {excel}
End If
; Now wait for it to start up
```