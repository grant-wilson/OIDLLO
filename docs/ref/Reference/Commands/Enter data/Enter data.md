# Enter data

This command puts Omnis into enter data mode which allows data to be entered via the current window. An error is generated if there is no open window.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Enter data
```

## Description

The `Enter data` command initiates an internal control loop which does the following:

1. Places the cursor in the first entry field
2. Allows the user to enter data from the keyboard
3. Detects the use of Tab, Shift-Tab, and moves the cursor to the appropriate field
4. Waits for an OK, setting flag true before allowing control to pass to the command following `Enter data` in the procedure
5. Detects a Cancel which aborts data entry with a false flag

## Examples

```omnis
Open window W1
Enter data
If flag true
    OK message {User has pressed Return}
Else
    OK message {User has canceled}
End If
```

## Controlling the Enter Data Process

Omnis provides two distinct methods for controlling the enter data process: Field procedures and Control procedures.

### Field Procedures

The simplest method of control is the use of field procedures, which are procedures entered as part of a window format. They are run automatically each time an event associated with the field is detected. Each procedure is associated with a particular field on the window. Procedures can easily be constructed which check for valid data entry or which manipulate files as data is entered.

### Control Procedures

Control procedures are set up with `Set library control procedure` and `Set window control procedure`; both commands define the procedure to be used with `Enter data`. The nominated procedure is automatically called as the user enters data into a window. Each time the control procedure is called, you have the opportunity to check the enter data variables and influence the next action to be taken with an SNA command (`Set next action...`).

### Message Variables

The enter data process uses a special set of internal fields called "Message variables" which keep track of the user's actions while in `Enter data`. These fields, together with the `Set next action...` commands, allow procedures direct control over data entry. See the Omnis Reference 1 manual for a description of the individual message variables.

### Changing Tab and Return Key Functions

Many users find it unnatural to use Tab to move from field to field. A window control procedure such as this can be used to change the Return key action into a Tab:

```omnis
If #OK & (#EN<10)
    SNA perform a tab
End If
```

When the cursor is in a field equal to or greater than number 10, the Return key is allowed to cause an update and cancel `Enter data`.