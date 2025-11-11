# Set labels across page

This command specifies the number of labels across the page for label printing.

**Platform:** All

**Parameters:** Number (of labels)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Set labels across page {number}
```

This command overrides the setting in the report parameters dialog for the current report format. The setting remains in force until the next `Set report name` command. 

A value of one turns off the Print as label report parameter that was set in the report parameters dialog. A value greater than one turns on this parameter.

When labels are printed, the vertical spacing from the top of one label to the next is set up using the "Start x.xx ins from top of previous section" parameter on a Record section marker (part of the report format), or from a procedure where the `Set record spacing` command is used.

## Examples

```omnis
Set report name RLABELS
Set labels across page {4}
Set record spacing {3}
Set label width (Measurement in cms){4.5}
Print report
```