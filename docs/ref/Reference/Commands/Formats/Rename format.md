# Rename format

Renames the specified library format and optionally performs a find and replace operation to update all references to the format throughout the library.

**Platform:** All

**Parameters:**
- `Perform find and replace` - Optional. When specified, searches through all formats in the library and replaces references to the old format name with the new name
- `Format name` - The current name of the format to rename
- `New format name` - The new name for the format

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Rename format [(Perform find and replace)] {format-name/new-format-name}
```

This command renames the specified library format. Errors, such as attempting to use a name that is already in use, simply clear the flag and display an error message. You can rename a format which is in use.

When renaming a format, you can use the `Perform find and replace` option to search through all the formats in the library and replace the references to the old format name with the new name.

## Examples

```omnis
New format {Search/S_My}
Modify format {S_My}
Delete format {S_User}
Rename format {S_My/S_User}
Set search name S_User
Print report (Use search)
```