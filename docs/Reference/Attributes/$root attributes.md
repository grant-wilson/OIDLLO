# $root Attributes

The `$root` object is the object at the base of the entire tree of objects in Omnis. It contains all other objects, and every complete dot notation expression includes `$root` (see the standard attributes `$fullname` and `$canomit`).

The order of attributes that have `$canomit` set to true is important, since this determines the precedence of ambiguous notation. For example, `$lvars` comes before `$fvars`, so local variables are found in preference to format variables.

## Syntax

```omnis
[$root.]Attribute
```

Where `Attribute` is a root object attribute.

## Attributes

`$root` has all standard attributes together with the following:

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$hashvars` | NO | Group of hash variables |
| `$hashvardefs` | NO | Group of hash variable definitions |
| `$lvars` | NO | Group of local variables for the procedure |
| `$fvars` | NO | Group of format variables |
| `$libvars` | NO | Group of library variables |
| `$constants` | NO | Group of constants; `$constants.$makelist($ref.$name,$ref.$desc)` creates a list of constant names and descriptions |
| `$libs` | NO | Group of open library files |
| `$datas` | NO | Group of open data files |
| `$winds` | NO | Group of open windows |
| `$prefs` | NO | Preference objects |
| `$modes` | NO | Current Omnis modes |
| `$cproc` | NO | Current executing procedure |
| `$cobj` | NO | Current format object |
| `$cformat` | NO | Current format |
| `$clib` | NO | Current library |
| `$cdata` | YES | Current open data file |
| `$cwind` | NO | Current open window |
| `$topwind` | NO | Topmost open window |
| `$dlib` | YES | Design library |

## Examples

```omnis
; Access the current library name
Do $clib.$name Returns lLibraryName

; Get a list of all constants with their descriptions
Do $constants.$makelist($ref.$name,$ref.$desc) Returns lConstantsList

; Access local variables
Calculate lValue as $lvars.myLocalVar

; Reference the current data file
Do $cdata.$sendall(kSessionDBLogon)
```