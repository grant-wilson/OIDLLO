# Default

This command marks the block of commands to be run when there is no matching case in a `Switch` statement.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Default
```

When a `Switch...Case` construct is used, the `Default` command marks the start of a block of commands which are executed if none of the preceding `Case` statements are executed.

## Examples

```omnis
Switch %%TEXT
Case 'Fred'
   OK message {Fred}
   Break to end of switch
   OK message {I never run}

Case 'Jim'
   OK message {Got Jim}
   Break to end of switch
   OK message {I never run}

Default
   OK message {Neither Fred nor Jim}

End Switch
```

## See also

`Switch`, `Case`, `Break to end of switch`