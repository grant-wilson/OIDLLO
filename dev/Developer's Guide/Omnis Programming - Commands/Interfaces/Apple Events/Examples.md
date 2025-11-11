# Examples

The following procedures illustrate some simple uses of Apple Events:

```omnis
Set event recipient {'MagicMac'}

; Send to MagicMac already on my Application Menu

If flag false

OK message {Error [#ERRTEXT], code [#ERRCODE]}

Quit procedure flag false

End If

Send Finder event {Open files ('MagicMac:Sheet36')}

; This initializes MagicMac on my workstation:

; you should now deal with errors etc

Send Finder event {Print files}

; prompts you for the Sheets to print

Send event {Create publisher ('Work')}

; Publishes the document 'Work'

Send event {Set data ('Spread1',LIST1)}

; Sends the list LIST1 to the spreadsheet
```

The following example procedure uses Apple events to open a remote library called 'Contractors', which includes a File Format (an Omnis File Format is a 'table' in Apple terminology) called 'Site details'. The local library has a field, `#S4`, that can be used to test the link, in particular the existence and value of the field `CO_NAME` (Company name) in 'Site details'.

Local variables are created to manipulate some of the Site detail fields remotely, using `Insert`, `Next`, and other commands.

```omnis
; Open Library (pushbutton)

If #CLICK

; Opens file and prompts for recipient, and tags it

Send Finder event {Open Files('DocsCI:Docs:V2:Contractors')}

Prompt for event recipient {REM}

Use event recipient {REM}

Send DataBase event {Does table exist ('Site details')}

; Site details is the File Format

If flag false

OK message {No File Format of that name}

Quit procedure

End If

Send DataBase event {Use table ('Site details')}

Send DataBase event {Does field exist ('CO_NAME')}

If flag false

OK message {No such field as CO_NAME}

Quit procedure

End If

Send DataBase event {Get field ('CO_NAME','#S4')}

OK message {CO_NAME IS [#S4]}

Local variable S1 (Character)

Local variable S2 (Character)

Local variable S3 (Character)

; variables declared in order to

; define fields used for Insert and Update

Send DataBase event {Define Returns ('S1','S2','S3')}

Send DataBase event {Next}

OK message {S1 is [S1], S2 is [S2], S3 is [S3]}

Calculate S1 as 'Hollond & Duke Inc.'

Calculate S2 as 'The Old School House'

Calculate S3 as 'Benhall'

; Instead of calculating the values

; you could use data entry windows

Send DataBase event {Insert}

; Takes values in S1, S2 and S3 and

; inserts new row/record

If flag false

OK message {Insert event failed}

End If

OK message {S1 is [S1], S2 is [S2], S3 is [S3]}

Calculate S1 as 'Beta Productions PLC'

Calculate S2 as '56 Lion's Road'

Calculate S3 as 'Ipswich'

Send DataBase event {Update}

; Takes values in S1, S2 and S3 and

; updates current record

If flag false

OK message {Update event failed}

End If

OK message {S1 is [S1], S2 is [S2], S3 is [S3]}

End If
```