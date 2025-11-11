# NSF Build View

```omnis
NSF Build View ('People','#L2','P','Partial') with return value #1
```

## Overview

The NSF Select command scans all the notes in a database or files in a directory.

## Example Usage

```omnis
Set current list #L1

Define list (Store long data)
{PLAIN_TEXT,NUMBER,TIME_DATE,TEXT_LIST,RichStuff,Note_ID}

Clear list (All lists)

Set current list TEXT_LIST

Define list {#S3}

NSF Select ('#L1','@All') with return value %Found

For each line in list
  ; Process list
End for

Redraw windows (All windows)
```

## Error Handling

By default, serious errors are reported with an OK message. If you define an error field with the `Set error field` command, Omnis reports errors to this field and the command continues. Unfortunately, you can't track multiple errors in a single command once this option has been set, so you should only use this option