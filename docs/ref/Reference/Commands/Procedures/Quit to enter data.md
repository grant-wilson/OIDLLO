# Quit to enter data

Quits all procedures until it finds an executing `Enter data` or `Import data` command. This command is used from within a procedure called by another procedure.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Quit to enter data
```

## Description

This command quits all procedures until it finds an executing `Enter data` or `Import data` command. It is used from within a procedure called by another procedure. 

If there is no executing `Enter data` or `Import data` command, `Quit to enter data` is equivalent to `Quit all procedures`. 

When field procedures and window control procedures are used, `Quit to enter data` should be used to prevent the enter data messages from being passed to further levels of control procedure.

## Examples

```omnis
;; Window Control 1
If #CLOSE&#EDATA
   OK message {Can't close window in enter data}
   Quit to enter data
   ; Don't pass events to the library control procedure
End If
```

## See also

`Set window control procedure`, `Set library control procedure`, `Enter data`