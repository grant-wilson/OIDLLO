# $canomit and $canassign

## Overview

Two standard method attributes determine what you can put into dot notation expressions: `$canomit` and `$canassign`.

## $canomit

Notation strings are often long but can be shortened by omitting certain intermediate items. The `$canomit` method for an intermediate item returns `kTrue` if you can leave the attribute out of an expression.

### Example

```omnis
$root.$clib.$canomit
```

This expression returns `kTrue`, indicating that you can omit the root object and the current library from notation expressions.

```omnis
$root.$clib.$windows.MyWindow.$head.$closebox
```

This expression refers to the close box on the window MyWindow in the current library.

```omnis
$windows.MyWindow.$head.$closebox
```

This expression produces identical results, demonstrating the use of `$canomit`.

### Omittable Items

`$canomit` returns `kTrue` only for the following eleven items:

- `$root`
- `$constants`
- `$clib`
- `$hashvars`
- `$libs`
- `$libvars`
- `$datas`
- `$fvars`
- `$files`
- `$lvars`
- `$vals`

## $canassign

The `$canassign` attribute indicates whether you can use the `$assign` method to assign a value to an object.

For example, `$assign(window format object)` copies the object. Therefore, `$canassign` for window format objects is set to `kTrue`. The `$canassign` status for each attribute is documented in the individual attribute reference pages.