# Delete format

Deletes a specified library format from the current library.

**Platform:** All

**Parameters:** Format name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Delete format {format-name}
```

This command deletes the specified library format. It is not possible to delete a file format, an installed menu, or an open window. It is also not possible to delete a format if one of its procedures is currently executing, that is, if it is somewhere on the procedure stack. 

Deleting a format does not reduce the library file size. It does, however, create free library file blocks so that creation of another format may be possible without further increase in library size. 

Errors, such as attempting to delete a name that does not exist, simply clear the flag and display an error message.

## Examples

```omnis
New format {Search/S_My}
Modify format {S_My}
Delete format {S_User}
Rename format {S_My/S_User}
Set search name S_User
Print report (Use search)
```