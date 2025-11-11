# The Edit Menu

Using the Edit menu, you can link data from programs such as Excel and Word to Omnis entry fields and vice versa. In particular, the data in an Omnis list can be transferred to a spreadsheet and linked so that it automatically updates when the values in the list change. Similarly, you can copy a spreadsheet to the clipboard and paste it into an Omnis list field.

## Setting Up a DDE Link

To set up a DDE link:

- Use the spreadsheet to copy a range of cells to the clipboard
- In Omnis, select a field such as a list
- From the Edit menu, select Paste Link

For compatibility with Publish and Subscribe on the Macintosh, there is an option in the `OMNIS.INI` file that surrounds linked fields with a gray border:

```
DDEBorders=1
```

# Omnis as the Client

To set up a conversation with a DDE server, you must open a channel to the server and give it a number. You can have up to eight channels open at the same time.

```omnis
Test if file exists {EXCEL.EXE}
If flag true
    Start program normal (EXCEL)
    Set DDE channel number {1}
    Open DDE channel (EXCEL|SHEET1)
    If flag false
        Quit procedure (flag clear)
    End If
End If
```

The `Open DDE channel` command contains the name of the program, 'Excel', followed by the topic name. Note that the delimiter `|` must be entered as part of the parameter.

You then use the `Send field` command to send data and the `Send command` command to send a command to a DDE server.

## Sending Data to a DDE Server

In this example, Omnis is sending monthly sales totals from `#9` to column two in an Excel spreadsheet. The value of `CUSTOMER` is sent to column one. `#S1` contains a string that includes the row and column numbers to which the data goes.

```omnis
While PRODUCT=#S2
    Calculate #S1 as con('R',#10,'C',1)
    ; Row [#10] Column 1 in Excel
    Send field CUSTOMER {[#S1]}
    Calculate #9 as Jans
    Calculate #9 as #9+Febs
    Calculate #9 as #9+Mars
    ........
    ........
    Calculate #9 as #9+Decs
    ; Totaling the monthly sales
    Calculate #S1 as con('R',#10,'C',2)
    ; Row [#10] Column 2 in Excel
    Send field #9 {[#S1]}
    ; Send total monthly sales to Row #10 Column 2
    Calculate #10 as #10+1
    ; Row number increased by 1
    Next (Exact match)
End While
```

**Note:** DDE makes extensive use of square brackets. For example, you must include the commands you send inside square brackets. This can lead to confusion since Omnis tries to evaluate square bracket text as an expression.

- Put the text, including brackets, into a character field, and then send the contents of the field
- Use two initial square brackets

## Sending Commands to a DDE Server

```omnis
Calculate #10 as #10-1
; Return to last row
Calculate #S3 as con('R',#10,'C',2)
; Last Row Column 2
Calculate #S1 as con('[SELECT("R1C1:',#S3,'")]  [NEW(2)][GALLERY.PIE (5, TRUE)]')
; Command to be sent to Excel to draw chart
Send command {[#S1]}
Call procedure 8 (wait)
Calculate #S1 as '[OPEN("\EXCEL\SALES.XLM",0,0)]'
; Command to be sent to Excel to open macrosheet
Send command {[#S1]}
Calculate #S1 as '[RUN("SALES.XLM!mclose")]'
; Command to be sent to Excel to execute a macro
Send command {[#S1]}
Close DDE channel
```

## DDEExecute Message Syntax

The `DDEExecute` message can contain one or more Omnis commands. A string of commands sent in this way constitutes a procedure. The commands must follow a certain syntax in order to be understood by Omnis.

The best way to create the script is to:

- Create the procedure using free type entry mode
- Copy the procedure to the clipboard
- Paste it into Note Pad (or any text editor)

Now you need only incorporate the procedure lines of the script in your application. Don't forget to edit out the title and error count lines. You can also print the procedure to a screen report and use the mouse to select the procedure script and copy in the usual way. This is a simple example written in Word for Windows:

```
DDEExecute ChanNum, "OK message {Word says Hi!}"
```

The script form for a procedure consists of a series of command lines separated by carriage return characters. `&` at the end of a line denotes that the next line is a continuation of the previous line. Each command line converts to a single procedure command.

The syntax for a command line is exactly the same as that in the right-hand list of the procedure editor. Case is not significant, and you can include extra spaces. The script can contain local and format variables, but you must define these before using the variable. The procedure created from the script is in its own self-contained format that deletes as soon as the script finishes executing, so any format variables are functionally equivalent to local variables.

### Error Handling

When you convert the text to a procedure, you can get a syntax error. Omnis returns an error code of `-1` plus an error string to the server. If there are multiple errors, then Omnis only reports the first. If the Omnis debugger is available, Omnis still creates a procedure on the procedure stack, replacing the syntax error with a `Breakpoint` command.

If there are no syntax errors, the created procedure is pushed onto the procedure stack and immediately executed. A reply is not returned to the sender of the Do Script event until the created procedure (and all its called procedures) finishes executing, or an error occurs when executing the procedure (or any of its called procedures), or until a command which returns control to the user is encountered (such as `Enter data` or any of the `Prompt for...` commands which open a non-modal window). If an error occurs and the debugger is available, then a debugger window is opened at the error in the usual way; otherwise, no error is reported to the user by Omnis.

Procedures which display an `OK message` or other modal windows do not count as returning control to the user, so the sender may be waiting for a reply for the period that the message is being displayed; this means that eventually the sender may receive a time-out reply to the `DDEExecute` message.

## Requesting Data from a DDE Server

You can request data from another program with the `Request field` command. It takes two parameters: the name of the data item in the server program and the Omnis field name into which the data is placed:

```omnis
Request field #S3 {CCNAME}
Request field #5 {FEXCHANGE}
```

The data returned to Omnis is read into the CRB.

## Requesting Advise Messages

You can also ask a server to advise Omnis whenever the value of a data item changes. If the request is accepted, the flag is set. From then on, if the requested item changes value, the server sends it to the CRB.

The following procedure sets up a channel to another Omnis library and requests advise messages for three fields `NAME`, `ADDRESS` and `TEL`. The values are read into the fields `CNAME`, `CADDRESS` and `CTEL` in the client.

```omnis
Set channel number {2}
Open DDE channel {Omnis7|COUNTRY}
If flag false
    OK message {Country library not running}
    Quit procedure
End If
Request advises TEL {CTEL}
Request advises NAME {CNAME}
Request advises ADDRESS {CADDRESS}
Set window control procedure W_DDE/500 {Trap DDE changes}
Prepare for insert
Enter data
```