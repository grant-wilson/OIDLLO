# $root.$prefs

## Notation

```omnis
[$root.]$prefs.Attribute
```

Where:
- **Attribute** - an Omnis preference object attribute

## Description

The `$root.$prefs` group contains the Omnis preferences. An Omnis preference is an object that controls the behavior of the Omnis environment. For example, the object `$helpfont` controls the font used on the Omnis Help status bar or Macintosh System 7 Help balloons. Many of the Omnis preferences take a true or false value that you can set to enable or disable the option.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$autonameswindow` | YES | Automatic names window option |
| `$promptforreorg` | YES | Prompt for reorganize option |
| `$usecms` | YES | Use cms for measurements option |
| `$translateoutput` | YES | Translate input/output option |
| `$helpbaron` | NO | True if the help bar is switched on (is shown) |
| `$balloonson` | YES | (Mac only) True if help balloons are switched on; this is read-only |
| `$showhelpcodes` | YES | True if and only if show help codes is switched on |
| `$helpfont` | YES | Font and point size for the help bar and balloons |
| `$ansiforascandchr` | YES | Use ANSI values for `asc()` and `chr()` option; for Windows platform only |
| `$blockcarets` | YES | True if Omnis displays the block caret in picture and read-only edit fields |
| `$toolbar` | NO | Group of Omnis toolbars |
| `$noomnisdata` | NO | True if access to Omnis data files is prevented by the serial number |
| `$noadhocs` | NO | True if access to the ad hoc report facility is prevented by the serial number |
| `$cdrom` | NO | True if the serial number does not allow Omnis to write to data files and libraries |
| `$decimalpoint` | YES | Decimal point separator |
| `$thousands` | YES | Thousands separator for decimal numbers |
| `$functionseparator` | YES | Function parameter separator |
| `$filedotfieldseparator` | YES | Separator for file.fieldname references |