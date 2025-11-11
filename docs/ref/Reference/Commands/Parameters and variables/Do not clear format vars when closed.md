# Do not clear format vars when closed

This command prevents format variables from being cleared or returned to their initial values when a menu is removed or a window is closed.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Do not clear format vars when closed
```

## Description

When you place this command within a procedure for a menu or window format, it makes the format variables "static"â€”their values are retained until the format needs them again, rather than being reset when the format is closed or removed.

The default option when a library is opened is `Do not clear format vars when closed`, so it is not necessary to use this command except to reverse the action of `Clear format variables when closed`. Note that format variables for all formats are cleared when the library file is closed.

## Examples

```omnis
Format variable FTEST (Character 10000000)
Calculate FTEST as 'Initial value'
Do not clear format vars when closed
Remove menu {M1}
;  Initial value is now held until menu re-used
```