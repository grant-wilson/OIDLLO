# Install menu

Installs a menu format on the menu bar and optionally passes parameters to its initialization procedure.

**Platform:** All

**Parameters:** 
- `menu-name` - Name of the menu to install
- `parameter-list` - Optional comma-separated parameters to pass to the menu's initialization procedure

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Install menu menu-name [(parameter1[,parameter2]...)]
```

## Description

This command installs the specified menu format on the menu bar. The required menu is chosen from a list containing any user-defined menus in the current library, and the standard built-in menus `*File`, `*Edit`, `*Design`, `*Utilities`, `*Commands`, and so on. 

Procedure 0 (the initialization procedure) of a user-defined menu format is run automatically when the menu is installed.

### Passing Parameters

As with the `Call procedure` command, you can send parameters to the initialization procedure. The parameters allow the menu to perform different functions depending on the values passed when it is installed.

In the following example, three values are passed as parameters and used to set up the conditions required by the menu options:

```omnis
Install menu MREPORTS(#S1,#1,CO_NAME)
```

The procedure zero for `MREPORTS` could be:

```omnis
Parameter MODE (Character 10000000)
Parameter SECURITY (Number 0 dp)
Parameter COMPANY (Field name)
If SECURITY>4
   Disable menu line MREPORTS/4 {Accounts}
End If
```

Three values are passed to the procedure and used as described in the `Parameter` command. This allows the menu to perform different functions depending on the parameters passed to it when installed.

### Reversible Behavior

If the `Install menu` command is used as part of a reversible command block, the installed menu is removed when the procedure containing the block of reversible commands finishes. However, the order of the menus on the menu bar may not necessarily be the same as before. 

The Flag is set if the menu is installed.

**See also:** `Parameter`