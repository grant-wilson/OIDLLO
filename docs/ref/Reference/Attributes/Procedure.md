# Procedure

## Notation

```omnis
[$root.$libs.LIBRARYNAME.]$menus.MENUNAME.$procs.PROCEDURENAME.Attribute
```

A procedure is a series of Omnis commands that performs a specific task when you execute it. You define procedures as part of a menu or window object and execute them when you select a menu item or activate a field or control procedure.

## Attributes

| Attribute | Can assign | Description |
|-----------|------------|-------------|
| `$name` | YES | Name of the procedure |
| `$proctext` | YES | Procedure commands in text form |
| `$lvars` | NO | Group of local variables for the procedure |
| `$lvardefs` | NO | Group of local variable definitions for the procedure |

## Remarks

The `$proctext` and `$assign` attributes are not available for procedures belonging to protected format objects; `$proctext` returns an empty string in this case. You cannot copy a procedure using the dot notation.