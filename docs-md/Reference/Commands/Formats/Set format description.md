Set format description

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Format name/description
Set format description {format-name[/description]}

This command sets the description text for the specified library format. When a format is created, you must
specify a format name and also an optional description of up to 255 characters. This command allows you to
set the description string for the specified library format. The original description for the specified format is
cleared if the description parameter is left blank (or evaluates to an empty string). The flag is set if the
description is changed.
New format {Search/S_My}
Modify format {S_My}
Delete format {S_User}
Rename format {S_My/S_User}
Set format description {S_User / [#S1]}
; Sets the description to the string value #S1
Set search name S_User
Print report (Use search)

