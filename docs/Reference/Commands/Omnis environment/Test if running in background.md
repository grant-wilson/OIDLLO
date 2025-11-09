# Test if running in background

This command tests if Omnis is running in the background, setting the flag if Omnis is not the top application window.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Test if running in background
```

## Description

The Windows environment and Macintosh MultiFinder both provide Omnis users with multi-tasking facilities. When another program is running with Omnis in the background, tasks such as importing data can be continued, although the processor's time becomes shared between the current tasks. 

This command can be used to alter the behavior of the library when it becomes the background task. The flag is set to true if Omnis is running in the background (not the top application window), and false if Omnis is the active foreground application.

## Examples

```omnis
Test if running in background
If flag false
    Open window WMONITOR
End If
```