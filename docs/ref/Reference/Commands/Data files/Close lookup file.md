# Close lookup file

Closes a previously opened lookup file by its reference name.

**Platform:** All

**Parameters:** Lookup name (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Close lookup file [{lookup-name}]
```

## Description

This command closes the lookup file which matches the reference name given in the parameters. Each lookup file is given a reference label when it is opened using the `Open lookup file` command.

If the reference label given in the `Open lookup file` command is omitted, you can omit the lookup name in the `Close lookup file` command.

If the specified lookup file is successfully closed, the flag is set. If the lookup file doesn't exist, the flag is cleared.

## Examples

```omnis
Open lookup file {City/LOOKUP.DF1/FCITIES}
OK message {The city you require is [lookup('City',#S1)]}
Close lookup file {City}
```

## See also

- `Open lookup file`
- `lookup()` function