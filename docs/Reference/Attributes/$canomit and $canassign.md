# $canomit and $canassign

Omnis provides two standard method attributes that determine how objects can be used in dot notation expressions: `$canomit` for shortening notation strings and `$canassign` for determining assignability.

## Syntax

```omnis
$canomit
$canassign
```

## Attributes

### $canomit

- **Can assign**: NO
- **Description**: Returns `kTrue` if the object can be omitted from dot notation expressions, allowing you to shorten notation strings by leaving out certain intermediate items.

### $canassign

- **Can assign**: NO
- **Description**: Returns `kTrue` if you can use the `$assign` method to assign a value to an object.

## Examples

### Using $canomit

```omnis
; Check if $clib can be omitted
$root.$clib.$canomit
; Returns kTrue

; Full notation with all intermediate objects
$root.$clib.$windows.MyWindow.$head.$closebox

; Shortened notation with intermediate objects omitted
$windows.MyWindow.$head.$closebox
; This expression produces the identical result
```

## Remarks

### Objects that support $canomit

The `$canomit` attribute returns `kTrue` only for the following eleven items:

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

### $canassign behavior

The `$canassign` attribute indicates whether an object supports value assignment through the `$assign` method. For example, window format objects can be copied using `$assign`, so their `$canassign` attribute returns `kTrue`. The assignability status for each attribute type is documented in the individual attribute reference sections.