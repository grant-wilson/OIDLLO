# Set page width

Sets the width of reports printed to file or port.

**Platform:** All

**Parameters:** Number (of characters across page)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Set page width {number}
```

This command changes the width of reports printed to file or port. The default setting is stored in the preferences file and is selected automatically when the destination is chosen. The `Set page width` command overrides this setting and must be used after the report destination has been selected.

## Example

```omnis
Set report name ROUTEXT
Send to file
Set print file name {OUT.TXT}
Set lines per page {66}
Set page width {45}
Print report
```

## See also

`Send to file`, `Send to port`, `Set lines per page`