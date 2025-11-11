# Window Initialization Best Practices

## Field Visibility Management

In window initialization procedures, avoid hiding fields that are already visible. This will often cause the window to flash, confusing the user. You should default fields to hidden, then show them when appropriate in the initialization procedure or later procedures.

## Enter Data Command

If you use the `Enter data` command, you should avoid using it in a window initialization procedure to avoid later problems with nested `Enter data` commands. `Enter data` suspends the current procedure and continues it later; this only happens if there is a "later", which is sometimes hard to control.

## Library Initialization

You can use the `STARTUP/0` library initialization procedure to set up platform-specific variables or menus. For example:

```omnis
If sys(6)='M'    ; Macintosh platform
   Calculate LBR_PATH_DELIMITER as ":"
Else if sys(6)='W'   ; Windows platform
   Calculate LBR_PATH_DELIMITER as "\"
End if
```

# Control Procedures

A control procedure is a procedure that is part of the Omnis event loop. You should put code for event handling into these procedures. The code for events relevant to the object (field, window, library) should go into the corresponding procedure (field procedure, window control procedure, and library control procedure).

You can test for pushbutton events such as `#OK` and `#CANCEL` in a window procedure. You can also test for window events such as `#TOTOP`.

Library control procedures can control either the library that defines them or all libraries, and you can have therefore more than one library control procedure controlling all libraries (one per library).

> **Warning**: Generally it's not a good idea to do too much in global library control procedures because changes you make can have cascading effects throughout your application. Particularly because these procedures execute through the event loop, you need to be careful in what you do in these procedures, and making them global adds a strong element of complexity to confuse your understanding of your application behavior.

## Library Control Procedure Example

One use for a library control procedure would be to replace all instances of a keypress with another keypress, say for compatibility reasons. The following code, for example, replaces the return keypress with the tab keypress:

```omnis
If #RETURN
   SNA Perform a Tab
End if
```