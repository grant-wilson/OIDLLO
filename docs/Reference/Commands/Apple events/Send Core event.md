# Send Core event

Sends one of the "Core" events to an Apple event-aware application. The event is sent to the current event recipient unless an application name is provided as a parameter.

**Platform:** macOS only

**Parameters:** 
- Core event message (see below)
- Parameters list

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Send Core event {event-message [(parameter1[,parameter2]...)]}
```

## Description

This command sends one of the "Core" events to the current event recipient. Note that `Open application`, `Quit application`, `Open Document`, and `Print Document` are compulsory events and will be accepted by an Apple event-aware recipient at all times.

The compulsory events can be disabled using the `Disable receiving of Apple events` command with the Disable compulsory events option checked.

## Event Types

### Quit application

`Quit application` is a compulsory event, and always responded to by an Apple event-aware application. `Send Core event {Quit Application ('APPNAME')}` quits the named application in the Application Menu. If no parameter is given, the current recipient quits by default.

**Warning:** If the event recipient is the Finder, the Finder is quit, requiring a restart of the Macintosh.

```omnis
Send Finder event {Open Files ('Macintosh HD:TeachText')}
; Use TeachText
Ok message {Now quit TeachText}
Send Core event {Quit Application ('Macintosh HD:TeachText')}
; Quits TeachText. Now re-set Omnis by default
```

### Create publisher

`Create Publisher` sends a request to the current recipient to publish the OBJECT (a document, spreadsheet, or other database, for example) so that your Omnis library can use the data in the EDITION NAME.

```omnis
Send Core event {Create Publisher ('MySheet','MonthResults')}
```

### Set data

`Set data` sends an event to the current recipient that takes the data in SOURCEFIELD and puts it in TARGETFIELD. (Notice the use of quotes; if SOURCEFIELD is quoted, the actual string is passed to TARGETFIELD.)

This pushbutton procedure takes the data in the field `CHARFIELD` and puts it into a spreadsheet cell:

```omnis
If #CLICK
    Set current list #L2
    Send Core event {Set Data ('R1:C1',CHARFIELD)}
    If flag false
        Ok message {Error sending core event}
    End If
End If
```

### Do Script

`Do script` sends a script to the current recipient which will be executed. When sending procedures to Omnis, the `Do script` message is only accepted when Omnis is not already executing a procedure or performing an operation. If an event is not accepted, the event `errAEEventNotHandled` is returned to the sender.

The syntax of the script to be sent to Omnis is defined simply by the form of the commands as displayed by Omnis in the procedure design window (top right-hand list area).

When sent to another Apple application, such as Hypercard, a script must, of course, use the script language and syntax of that application.

The following pushbutton procedure assumes that a script has been entered in the field `SCRIPT`. If the script can be run by the current recipient (local Omnis by default), the results can be seen; otherwise the OK error message appears:

```omnis
If #CLICK
    Send Core event {Do Script (SCRIPT)}
    If flag false
        OK message {Do Script Failed}
    End If
End If
```

When receiving scripts, Omnis opens the debugger window if it is available and an error occurs when interpreting the script.

### Open Documents

`Open Documents` loads the named documents into the target application. If received by Omnis, the event uses the Open Library item in the File menu to open each library in turn. If the documents are ad hoc reports, they are opened.

```omnis
Send Core event {Open Documents ('PATH:DOC1','PATH:DOC2')}
```

### Print Documents

`Print Documents` loads the named documents into the target application and prints each one. If received by Omnis, and the documents are ad hoc reports, they are opened and printed.

```omnis
Send Core event {Print Documents ('PATH:DOC1','PATH:DOC2')}
```