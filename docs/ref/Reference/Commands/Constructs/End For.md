# End For

This command terminates a `For` loop. The two `For` loop commands `For field value` and `For each line in list` perform looping type operations, and the `End For` command terminates both of these commands.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
End For
```

## Description

The `For each line in list` command operates on the current list. The matching `End For` also operates on the current list. Unpredictable behavior will result if the current list is changed and not restored within the `For`/`End For` construct.

## Examples

```omnis
For #1 from 1 to 10 step 2
  ; do something
End For
```

```omnis
For each line in list from 1 to 10 step 2
  ; do something
End For
```

## See also

- `For field value`
- `For each line in list`