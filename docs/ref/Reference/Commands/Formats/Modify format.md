# Modify format

This command opens a library format in design mode for editing. Procedure execution continues and does not wait for the design window to be closed.

**Platform:** All

**Parameters:** Format name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Modify format {format-name}
```

## Description

The `Modify format` command opens the specified library format in design mode, allowing modifications to be made. This is commonly used to enable end-users to customize search and report formats created with the `New format` command.

When a format is opened in design mode while one of its procedures is running, a `Quit all procedures` operation is executed before the design window opens. This ensures a clean state for editing.

If the specified format does not exist, the command clears the flag.

## Examples

```omnis
New format {Search/S_My}
Modify format {S_My}
; Now you can:
Set search name S_My
Print report (Use search)
```