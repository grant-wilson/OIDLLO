# Modify procedures

Opens the procedure design screen for a specified window or menu format, allowing you to edit its procedures while the current procedure continues executing.

**Platform:** All

**Parameters:** 
- `format-name` - The name of a window or menu format (file, search, and report formats are not supported)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Modify procedures {format-name}
```

This command opens the procedure design screen for the specified window or menu format. Procedure execution continues and does not wait for the design window to be closed. 

Opening a procedure in design mode first causes a Quit all procedures if one of the procedures for that format is running. 

The flag is cleared if the specified format does not exist, or if it is a file, search, or report format.

## Examples

```omnis
New format {Window/W_My}
Modify procedures {W_My}
; Opens initialization procedure for window W_My
```