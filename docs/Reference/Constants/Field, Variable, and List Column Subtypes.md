# Field, Variable, and List Column Subtypes

Most field and variable types have subtypes accessible via `$subtype` and `$colsubtype`.

## Character Subtypes

- `kSimplechar` - Character field subtype for simple ordering
- `kNatchar` - Character field subtype for national ordering

## Integer Subtypes

- `kLongint` - Integer field subtype for a long integer
- `kShortint` - Integer field subtype for a short integer (0..255)

## Number Subtypes

- `kFloatdp` - Number field subtype for a floating number
- `k0dp` - Number field subtype for a 0 decimal place number
- `k1dp` - Number field subtype for a 1 decimal place number
- `k2dp` - Number field subtype for a 2 decimal place number
- `k3dp` - Number field subtype for a 3 decimal place number
- `k4dp` - Number field subtype for a 4 decimal place number
- `k5dp` - Number field subtype for a 5 decimal place number
- `k6dp` - Number field subtype for a 6 decimal place number
- `k8dp` - Number field subtype for a 8 decimal place number
- `k10dp` - Number field subtype for a 10 decimal place number
- `k12dp` - Number field subtype for a 12 decimal place number
- `k14dp` - Number field subtype for a 14 decimal place number
- `k0dpShortnum` - Number field subtype for a 0 decimal place short number
- `k2dpShortnum` - Number field subtype for a 2 decimal place short number

## Date and Time Subtypes

- `kDate1900` - Date field subtype for a short date 1900..1999
- `kDate1980` - Date field subtype for a short date 1980..2079
- `kDate2000` - Date field subtype for a short date 2000..2099
- `kTime` - Date field subtype for a short time
- `kDatetime` - Date field subtype for a date and time