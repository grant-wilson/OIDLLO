# Set format description

Sets the description text for a specified library format.

**Platform:** All

**Parameters:** Format name/description

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Set format description {format-name[/description]}
```

## Description

This command sets the description text for the specified library format. When a format is created, you must specify a format name and also an optional description of up to 255 characters. This command allows you to set the description string for the specified library format. 

The original description for the specified format is cleared if the description parameter is left blank (or evaluates to an empty string). The flag is set if the description is changed.

## Examples

```omnis
New format {Search/S_My}
Modify format {S_My}
Delete format {S_User}
Rename format {S_My/S_User}
Set format description {S_User/[#S1]}
; Sets the description to the string value #S1
Set search name S_User
Print report (Use search)
```