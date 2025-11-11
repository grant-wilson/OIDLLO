# Modifying Menus

## The Modify Menu

Omnis installs the Modify menu for menus whenever you create or modify a menu object. This menu shares many items in common with the Modify menu for window procedures; the section in Chapter 1 on the procedure editor describes these items. Menu-specific items include the following:

- **Install Menu** - installs the menu on the menu bar

- **Set Access** - allows you to restrict access to the current menu item to certain groups of users by assigning security levels (see the section below on access); also sets defaults for enabling/disabling menus and toggle menu item status

- **Show Procedure Names** - toggles display of the list of procedure names to let you edit the procedure definition in a larger screen

## Shortcut Keys

You specify keyboard alternatives for menu items by adding the code for the key to the end of the procedure name. The code is a combination of a backslash character (`\`) and the key character. For example, under Windows, `\A` at the end of a line name means that holding the Ctrl key and key A together selects the procedure for that line. The Macintosh uses the Cmnd key plus another key as its menu accelerator key.

The following tables show the keys on each platform that you can use as keyboard alternatives for menu items:

### Windows Shortcut Keys

| Windows Key | Shortcut Key Code |
|-------------|-------------------|
| Ctrl key | `\c1` to `\c9` and `\cA` to `\cZ` |
| Alt key | `\a1` to `\a9` and `\aA` to `\aZ` |
| Function keys F1-F12 | `\F1` to `\F12` |
| Ctrl + Function keys | `\cF1` to `\cF12` |
| Shift + Function keys | `\sF1` to `\sF12` |
| Alt + Ctrl + Function keys | `\acF1` to `\acF12` |
| Shift + Ctrl + Function keys | `\scF1` to `\scF12` |
| Shift + Alt + Ctrl + Function keys | `\sacF1` to `\sacF12` |

> **ℹ️ Note:** Some Alt key combinations are reserved for use in Windows standard menus, such as Alt-F, which opens the file menu. You should specify Alt-key alternatives only as a last resort, having exhausted all other key combinations.

### Macintosh Shortcut Keys

| Macintosh Key | Shortcut Key Code |
|---------------|-------------------|
| Cmnd key | `\1` to `\9` and `\A` to `\Z` |
| Cmnd key | `\c1` to `\c9` and `\cA` to `\cZ` |
| Cmnd key | `\F1` to `\F9` |
| Shift + Cmnd key | `\sA` to `\sZ` |
| Shift + Cmnd key | `\scA` to `\scZ` |
| Option + Cmnd key | `\aA` to `\aZ` |
| Option + Cmnd key | `\acA` to `\acZ` |
| Shift + Option + Cmnd key | `\saA` to `\saZ` |
| Shift + Option + Cmnd key | `\sacA` to `\sacZ` |

> **ℹ️ Note:** Macintosh function keys on extended keyboards activate the menu option with the corresponding Cmnd-number combination. Thus, F1 is the same as Cmnd-1. The rows with the same key combination in the first column of the above table show different alternatives for the same key. For example, `\F1`, `\c1`, and `\1` are all the same key combination: Cmnd-1.

> **⚠️ Warning:** You cannot use the Shift-Cmnd-n options, where n is a digit from 0-9, because the Macintosh reserves these options for the operating system.

### Platform-Specific Features

#### Windows Alt Key Shortcuts

Options in menus can have keyboard equivalents using the Alt key when using Windows. In Omnis, you specify the key by including an ampersand (`&`) before the character in the menu line name. For example, if you want your users to open the Customers menu with Alt-C, the line zero title must be `&Customers`.

> **ℹ️ Note:** If you want to use the `&` character as a part of a menu title or item in Windows, you must insert the ampersand twice. For example, the menu name `&Clients && Calls` would produce the menu title "Clients & Calls" with the shortcut key Alt-C.

#### Macintosh Font Styles

On the Macintosh, you can set the font style of a menu line with the following style characters:

| Style Character | Font Style |
|-----------------|------------|
| `<B` | Bold |
| `<I` | Italic |
| `<U` | Underline |
| `<S` | Shadow |
| `<O` | Outline |

You can precede the accelerator key codes with one or more of these style characters to apply the style to the menu line text preceding the code. The code or codes apply to the entire menu line. For example:

```omnis
Menu Line <B<U<I\scJ
```

This makes the menu line text bold, italicized, and underlined with an accelerator key of Shift-Cmnd-J.

### Best Practices

> **⚠️ Warning:** You should make sure that no two menu items in a menu have the same shortcut key and that no two menus installed at the same time have the same shortcut key. Duplicates will be unpredictable.