# $root.$prefs

The `$root.$prefs` group contains the Omnis preferences that control the behavior of the Omnis environment. An Omnis preference is an object that modifies settings such as fonts, input/output behavior, and UI elements. For example, `$helpfont` controls the font used on the Omnis Help status bar or Macintosh System 7 Help balloons. Many Omnis preferences accept boolean values to enable or disable specific options.

## Syntax

```omnis
[$root.]$prefs.Attribute
```

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$autonameswindow` | YES | Automatic names window option |
| `$promptforreorg` | YES | Prompt for reorganize option |
| `$usecms` | YES | Use centimeters for measurements option |
| `$translateoutput` | YES | Translate input/output option |
| `$helpbaron` | NO | True if the help bar is switched on (is shown) |
| `$balloonson` | YES | (Mac only) True if help balloons are switched on |
| `$showhelpcodes` | YES | True if show help codes is switched on |
| `$helpfont` | YES | Font and point size for the help bar and balloons |
| `$ansiforascandchr` | YES | Use ANSI values for `asc()` and `chr()` functions; Windows platform only |
| `$blockcarets` | YES | True if Omnis displays the block caret in picture and read-only edit fields |
| `$toolbar` | NO | Group of Omnis toolbars |
| `$noomnisdata` | NO | True if access to Omnis data files is prevented by the serial number |
| `$noadhocs` | NO | True if access to the ad hoc report facility is prevented by the serial number |
| `$cdrom` | NO | True if the serial number does not allow Omnis to write to data files and libraries |
| `$decimalpoint` | YES | Decimal point separator |
| `$thousands` | YES | Thousands separator for decimal numbers |
| `$functionseparator` | YES | Function parameter separator |
| `$filedotfieldseparator` | YES | Separator for file.fieldname references |

## Examples

```omnis
; Enable the help bar
Calculate $root.$prefs.$helpbaron Returns lResult

; Set the help font to Arial 10pt
Calculate $root.$prefs.$helpfont.$assign('Arial',10)

; Enable ANSI values for asc() and chr() functions (Windows)
Calculate $root.$prefs.$ansiforascandchr.$assign(kTrue)

; Change the decimal point separator
Calculate $root.$prefs.$decimalpoint.$assign(',')

; Check if ad hoc reports are disabled
If $root.$prefs.$noadhocs
   OK message {Ad hoc reports are not available}
End If
```

## Notes

- Read-only attributes (Can Assign = NO) can be queried but not modified
- Some attributes are platform-specific, such as `$balloonson` (Mac only) and `$ansiforascandchr` (Windows only)
- Serial number restrictions control access to certain features through the `$noomnisdata`, `$noadhocs`, and `$cdrom` attributes