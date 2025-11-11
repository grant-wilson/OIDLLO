# Clear format variables when closed

This command causes any format variables to be cleared when the menu is removed or the window is closed and frees the memory used for the format variables. You place the command within a procedure for the menu or window format you want to control.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Clear format variables when closed
```

The default option is "Do not clear format vars when closed," meaning the values are held in memory until the format requires them again. The format variables for all formats are cleared when the library file is closed.

## Examples

```omnis
; Menu line 50
Format variable FVAR1 (Character 10000000)
Calculate FVAR1 as 'First'
Clear format variables when closed
; FVAR1 is 'First'. Now call another format
Call procedure STARTUP/50
; In Startup 50 remove MENU1
; When you run MENU1/50 again the FVAR1 value will
; start empty.
```