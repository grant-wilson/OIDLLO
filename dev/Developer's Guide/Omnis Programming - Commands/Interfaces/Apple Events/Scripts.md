# Apple Events in Omnis

If System 7 is not running, commands that try to send Apple events do nothing except clear the flag. There is an error reporting mechanism within Omnis which uses two hash variables `#ERRCODE` and `#ERRTEXT`. These allow target programs to pass back errors into your library and allow your procedures to analyze errors in more detail than a simple 'flag false'.

## Scripts

The `Do script` commands, `Send Core event {Do Script (FIELDNAME)}` and `Send Core event with return value RETURNFIELD {Do Script (FIELDNAME)}` can be used to send a series of commands to the target program in the form of an executable script. Scripts can be sent or received by Omnis, and the format of the script will depend on the particular program being used by the source.

The syntax for Omnis scripts is defined simply by the form of the commands as displayed by Omnis in the procedure design window (top right-hand area).

A useful tip when creating scripts is to write and debug the procedure in Omnis in the usual way, then use the procedure editor in freetype entry mode to copy the required text to the clipboard, and paste into the appropriate field.

To split a command between two lines of script, you add `&` to the end of the line and continue the command after the carriage return character. When the script is read by Omnis, the two lines are concatenated with a space in the position of the `&`. When each script is received by Omnis, it is converted into procedure form and, if free from syntax errors, pushed onto the procedure stack and executed immediately.

### Simple HyperCard Example

This is a simple example written in HyperCard:

```omnis
on mouseUp
    Send "Ok message {Hypercard says Hi}"
    to program "Omnis 7"
end mouseUp
```

### Variables in Scripts

Variables used in the script must be defined before being used in commands and are never shown in the variable list from within Omnis (% local variables can be used). Even format variables are destroyed after executing the script.

### Sending a Script Example

To send this procedure:

```omnis
Local variable TOTAL (Number 2 dp)
Find first on CSEQ
Call procedure STARTUP/50
Prepare for edit
Calculate TOTAL as TOTAL*17.5+TOTAL
Update files
Next
```

You would type the commands into the field as they appear in the Omnis procedure editor, one command per line, and send the value of the text field (`LTEXT`) to the target Omnis program:

```omnis
Set event recipient
Send Core event {Do script (LTEXT)}
; Sending to myself
```

### Setting the Event Recipient

This illustration assumes that you are sending events from Omnis to HyperCard. The `Set event recipient` command is first used to see if the target program is already in the Application menu; if not, it is launched.

```omnis
Set event recipient {Hypercard}
; Checks App menu to see whether HC is running

If flag false
    Send Finder event {Open files}
    ; prompts the user to locate Hypercard,
    ; add it to the Application Menu
    ; and open the Hypercard stack 'SalesStack'
    ; Alternatively, the file path could be given
    ; as a parameter:
    ; Send Finder event {Open files ('Macintosh
    ; HD:Apps:Hypercard:SalesStack')}
    ; in which case you could add the
    ; following condition:
    
    Set event recipient {Hypercard}
    If flag false
        OK message {Can't start Hypercard}
        Quit procedure flag false
    End If
End If

; with 'SalesStack' open, and Hypercard the
; recipient, a HyperText message can be sent
Send Core event {Do script ('Go Next')}

OK message {Error handling: Code is [#ERRCODE], text is [#ERRTEXT]}

; This has opened a stack and advanced one card
; Now publish a field on this card
Send Core event {Create publisher ('Card Field TEXT','SalesStack-TEXT')}
; Second parameter not required here

; Next I send HC a value from Omnis
Send Database event {Set field ('Card Field TEXT','Omnis Text')}

; And finally, get a value back from HC
Send Core event with return value #S1 {Get data ('Card Field TEXT')}
```

### Sending and Receiving Data

Note the different uses made of the commands `Send Core event` and `Send Core event with return value`. Clearly, the latter is capable of getting data from the target program. The data passing protocol uses either text or PICT and Omnis uses its usual character-to-number conversion routine when receiving numbers from another program such as HyperCard.

### Error Handling

If an event is sent which returns an error to Omnis, the hash variables `#ERRCODE` and `#ERRTEXT` are used to store the error code and message. The flag is set if the event evokes a positive response (no errors are returned). Omnis waits for a reply for the default timeout period and, while waiting, allows the user to cancel by pressing Cmnd-period or Cancel if a working message with a Cancel button is visible.

### Syntax Errors

If there is a syntax error when converting the text to a procedure, an error code of `-1` together with an appropriate error string is returned in the reply message to the sender. If there are multiple errors, then only the first is reported. If the Omnis debugger is available, a procedure is still created and pushed on the procedure stack. A syntax error is replaced by a breakpoint command which contains the error text.

The debugger window for a procedure created from a script is titled **External Script**; the procedure can be modified but **Save** and **Revert To Saved** are not available.

### Procedure Execution

If there are no syntax errors, the created procedure is pushed onto the procedure stack and immediately executed. A reply is not returned to the sender of the `Do Script` event until one of the following occurs:

- The created procedure (and all its called procedures) have finished executing
- An error occurs when executing the procedure (or any of its called procedures)
- A command which returns control to the user is encountered (such as `Enter data` or any of the `Prompt for` commands which open a non-modal window)

If an error occurs, then an error code of `-2` with the usual error string is returned in the reply message to the sender. If the debugger is available, then a debugger window is opened at the error in the usual way, but otherwise no error is reported to the Omnis user.

### Modal Windows and Timeouts

Procedures which display an `OK message` or other modal window do not count as returning control to the user, so the sender may be waiting for a reply for the period that the message is being displayed. This means that eventually the sender may receive a time-out reply to the `Do Script` message (the default time out period set by Apple is currently around a minute but the sender can override this).

### Return Values

If the script contains a `Set return value` command, Omnis returns this value to the caller as a `keyDirectObject` parameter in the return message. If the value is a picture, then it is sent as `typePict`; else it is sent as `typeChar` (lists are converted into their tab-delimited forms). If, for example, there is an `Enter data` command in the script, the reply is returned to the sender when the `Enter data` command is encountered, and any return value which has been set at that stage is included in the reply.

The `Send Core event with return value RETURNFIELD {Do Script SCRIPTFIELD}` can be used if the result of running a script (for example, sent to HyperCard) returns a value, which is then placed in the Omnis `RETURNFIELD`.