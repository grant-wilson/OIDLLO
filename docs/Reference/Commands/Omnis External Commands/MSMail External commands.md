MSMail External commands

MSM Logon
MSM Logoff
MSM Validate user name
MSM Create message
MSM Address message
MSM Add enclosures
MSM Send message
MSM Get message list
MSM Read message
MSM Get enclosure list
MSM Save message
MSM Save enclosure
MSM Delete message
MSM Dispose message
The MSMail external commands provide access to Microsoft Mail from within your Omnis library. The
parameters can accept an Omnis field, variable or a quoted literal string.

MSM Logon

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

User name
Password
DA switch
Prompt string
Return field

Syntax:

MSM Logon (userNameFld,passwordFld,DA?,promptstringFld) with return value

return-field

This command logs you on to the current MSMail server. userNameFld is the user name, and passwordFld
is your password. The DA? parameter controls which session is attached; zero establishes a separate session,
1 uses the DA's session. Enter a string you want to appear in the prompt dialog in the parameter
promptstringFld (promptstringFld is not available for Mac).

The command returns a number in the return field, zero if no errors. When the call returns successfully, you
are logged on to the Mail server and the other MSMail commands become available. You must issue an
MSM Logoff before you quit Omnis to avoid leaving any "orphaned" active sessions.

; Logon button procedure
If #CLICK

Begin reversible block

Calculate MSM_FLAG as 0 ;;  set useDA? flag false
Calculate MSM_PROMPT as 'Please sign in:'

End reversible block
Calculate MSM_USERNAME as ''
Calculate MSM_PASSWORD as ''
Open window (Use v1 coordinates) wMailLogon
Enter data   ;; user enters Username and Password
Close window wMailLogon
If flag true
MSM Logon

(MSM_USERNAME,MSM_PASSWORD,MSM_FLAG,MSM_PROMPT) with return value #1

Call procedure STARTUP/10 (#1)  ;; error check
If flag true

Calculate LOGGED_ON as 1
Disable fields 1 to 1
Call procedure wMSMail/26
{fix all buttons}

End If

End If

End If

MSM Logoff

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

Return field

MSM Logoff with return value return-field

This command logs off from the current MSMail server. The command returns a number in the return field,
zero if no errors.

MSM Validate user name

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Name
LongnameFld

Syntax:

MSM Validate user name (nameFld[,'longnameFld']) with return value return-field

This command validates the name of the user specified in nameFld. The optional parameter longnameFld
returns the long name of the user. The command returns a number in the return field, zero if no errors. If
the call returns successfully, the user name is valid.
MSM Validate user name (MSM_USERNAME,'MSM_LONGNAME')
with return value #1
Call procedure STARTUP/10 (#1)   ;; Checks for errors
If flag true

OK message (High position,Large size)

{the name "[MSM_USERNAME]" is valid//
The long form is "[MSM_LONGNAME]"}

Else

OK message (High position) {the name "[MSM_USERNAME]"

is not valid}

End If

MSM Create message

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Message handle (of new message)
Message type
Subject string
Body or Message text
Receipt switch

Syntax:

MSM Create message (mhFld,typeFld,subjectFld,bodyFld,retReceipt?) with return

value return-field

This command creates a message with a message handle, message type (standard phone message,
AppleLink message, and so on), and subject header. You can request that the command returns a receipt.
The mhFld parameter is a numeric field with zero decimal places, which will receive a handle to the newly
created message. typeFld is a field or 4-character string specifying the message type to be created. For
example, on the Macintosh the string "Mess" creates a standard note message. Under Windows, the
message type is specified using a longer string, usually beginning with "IPM." or "IPC." The subject header
for the message is held in subjectFld and the message text is specified in bodyFld. You can request a receipt
by setting retReceipt? to 1, otherwise set it to zero for no receipt.

The command returns a number in the return field, zero if no errors.

If the call returns successfully, the mhFld field contains a valid message handle. This handle may be passed
to MSM Address message, MSM Add enclosures, and MSM Send message. If you do not send the message,

you must dispose of it yourself by calling MSM Despose message. If MSM Send message is called, Mail will
dispose of the handle for you, and the mhFld field will be reset to zero.

The message type can be used to screen incoming messages with the MSM Get message list command, and
obtain a list of messages of one particular type (e.g. your custom internal messaging type, used to pass
messages to your application, not to the user...).

On the Macintosh, some standard message types are:

"Mess"  - standard note message

"Mept"  - standard image message

"Mesp"  - standard phone message

"Mesi"  - standard inquiry message (to network mgr.)

"Meal"  - standard AppleLink message

"MeVO" - standard voice message

"Megw" - standard 80 column message

"Mest" - standard Undeliverable Mail message

"Mege" - standard Gateway Error message

"Merr" - standard Return Receipt

You can use a custom type (e.g. the file signature of Omnis or your application) to identify any custom
messages you might want to send internally to the database, such that they don't appear in a user's regular
mailbox as viewed by the Mail DA or program.

Under Windows, message types are longer strings, usually beginning with "IPM." or "IPC." Messages
whose type begins with "IPC." do not appear in the standard Mail application's mailbox lists.
"IPM.Microsoft Mail.Note" is the standard note message type. "IPM. Microsoft Mail.Read Receipt" is the
standard Return Receipt type.
; Create message button
If #CLICK

Calculate MSM_MSG_HANDLE as 0
If sys(6)='M'    ;; If running on Mac
Calculate MSM_MSG_TYPE as 'Mess'

Else If sys(6)='W'    ;; If running in Windows
Calculate MSM_MSG_TYPE as 'IPM.Omnis.Note'

End If
; set up Create parameters
Calculate MSM_MSG_SUBJECT as 'About that external...'
Calculate MSM_MSG_RTNRCP as 0
Calculate MSM_MSG_TEXT as 'To whom it may concern:'
Calculate MSM_MSG_TEXT as con(MSM_MSG_TEXT,chr(13),chr(13),
'This is a test of the Mail external on ',#D,' at ',#T)

Calculate MSM_MSG_TEXT as con(MSM_MSG_TEXT,chr(13),

chr(13),'  ...',MSM_USERNAME)

MSM Create message (MSM_MSG_HANDLE,MSM_MSG_TYPE,MSM_MSG_SUBJECT,

MSM_MSG_TEXT,MSM_MSG_RTNRCP) with return value #1
Call procedure STARTUP/10 (#1)    ;; Checks for errors
; disable other buttons, etc.

End If

MSM Address message

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Message handle
Address list
Recipient name
Recipient type (To, Copy, or Blind copy recipient)
Address dialog switch
Return field

Syntax:

MSM Address message (mhFld,'addrListFld','recipFld','reciptypeFld',dialog?) with

return value return-field

This command addresses a message to the specified recipient or list of recipients. You can specify the
recipient type: this can be "To", "Copy", or "Blind copy" depending on a number parameter.

The message is specified by mhFld which contains a valid message handle created by MSM Create message.
The 'addrListFld' parameter is a list field containing recipient names and types, defined for the next two
fields. 'recipFld' is a valid user name of the recipient of the message. 'reciptypeFld' is the recipient type,
that is 1 for a To: recipient, 2 for a Cc:, or 3 for a Bcc:. An address dialog can be displayed using the
dialog? switch, that is, set it to 1 if you want to display an addressing dialog, otherwise set it to zero.

The command returns a number in the return field, zero if no errors. If the call returns successfully, the
specified addresses have been attached to the message. You may make more calls to MSM Address message

to add more recipients. There is no provision for removing recipients once added. If that's necessary, you
need to dispose of the message and recreate and readdress it.
; Address button
If #CLICK

If MSM_MSG_HANDLE<>0    ;; if there is a message

Set current list MSM_ADDR_LIST
Define list {MSM_USERNAME,MSM_RECIP_TYPE}
If sys(6)='M'    ;; If running on Mac

Calculate MSM_USERNAME as 'Network Manager'
Else If sys(6)='W'    ;; If running in Windows
Calculate MSM_USERNAME as 'Administrator'

End If
Calculate MSM_RECIP_TYPE as 1    ;; recipient is 'To:' type
Add line to list
Calculate MSM_FLAG as 1
MSM Address message (MSM_MSG_HANDLE,'MSM_ADDR_LIST',

'MSM_USERNAME','MSM_RECIP_TYPE',MSM_FLAG) with return value #1

Call procedure STARTUP/10 (#1)    ;; Check for errors
Else

OK message (Sound bell) {Create a message first}

End If

End If

MSM Add enclosures

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Message handle
Enclosure list
Path of file enclosure
Simple name of file enclosure
Return field

Syntax:

MSM Add enclosures (mhFld,'enclosureListFld','pathFld','nameFld') with return

value return-field

This command adds the specified enclosure or list of enclosures to a message. The message is specified by
mhFld which contains a valid message handle created by MSM Create message. The 'enclosureListFld'
parameter is a list field containing file paths and names of the enclosure(s), defined for the next two fields.
'pathFld' is the full path name and 'nameFld' is the simple name for the enclosure(s).

The command returns a number in the return field, zero if no errors. If the call returns successfully, the
specified enclosures have been attached to the message. You may make more calls to MSM Add enclosures
to add more enclosures to a message. There is no provision for removing enclosures once added; you need to
dispose the message and recreate it.

; Add enclosures button
If #CLICK

If MSM_MSG_HANDLE<>0    ;; if there is a message

Set current list MSM_ENCL_LIST
Define list {MSM_FILEPATH,MSM_FILENAME}
If sys(6)='M'    ;; If running on Mac

Calculate MSM_FILEPATH as
'Hard_Disk_II:ToDo'
Calculate MSM_FILENAME as 'ToDo'

Else If sys(6)='W'    ;; If running in Windows

Calculate MSM_FILEPATH as
'C:\CONFIG.SYS'
Calculate MSM_FILENAME as
'config.txt'

End If
Add line to list
MSM Add enclosures
(MSM_MSG_HANDLE,'MSM_ENCL_LIST',
'MSM_FILEPATH','MSM_FILENAME')with return value #1
Call procedure STARTUP/10 (#1) {check for errors}

Else

OK message (Sound bell) {Create a message first}

End If

End If

MSM Send message

Platform:
Parameters:

All

Reversible:

NO

Message handle
Address dialog switch
Return field

Flag affected:

NO

Syntax:

MSM Send message (mhFld,dialog?) with return value return-field

This command sends an MSMail message. The message is specified by mhFld which contains a valid
message handle created by MSM Create message. An address dialog can be displayed using the dialog?
switch, that is, set it to 1 if you want to display an addressing dialog, otherwise set it to zero. The address
dialog is not required if you have set the recipient(s) with MSM Address message.

The command returns a number in the return field, zero if no errors. If the call returns successfully, the
specified message has been sent, the message handle has been disposed of, and the mhFld field in the
current record buffer has been cleared.

See the following example.

; Send message button
If #CLICK

If MSM_MSG_HANDLE<>0    ;; if there is a message

Calculate MSM_FLAG as 0    ;; no address dialog
MSM Send message (MSM_MSG_HANDLE,MSM_FLAG) with return value #1
Call procedure STARTUP/10 (#1)  ;; Check for errors

Else

OK message (Sound bell) {Create a message first}

End If
; the message is sent and MSM_MSG_HANDLE is set to zero
; reinitialize window and buttons, etc.

End If

MSM Get message list

Platform:

All

Reversible:

NO

Flag affected:

NO

Parameters:

Message list
Message type
Message ID
Message date
Message time
Message sender
Message subject
Message read flag
Number of enclosures
Message type filter
Message subject filter (Mac only)
Enclosure type filter (Mac only)
Folder ID: Mailbox, Sent mail, or Wastebasket (Mac only)
Urgent flag (Mac only)
Enclosure read flag (Mac only)
Return field

Syntax:

MSM Get message list ('msgListFld','typeFld','idFld','dateFld','timeFld',

'senderFld','subjectFld','readFld','numEncFld',msgTypeFld,subjFld,encTypeFld
,folderID,'urgentFld','encReadFld') with return value return-field

This command builds a list of messages for the current user. The parameters are as follows:

'msgListFld' is a list field defined (with at least the following ten fields)

'typeFld' field in the list receives the 4-character message type

'idFld' field in the list receives the message ID

'dateFld' field in the list receives the message date

'timeFld' field in the list receives the message time

'senderFld' field in the list receives the message sender

'subjectFld' field in the list receives the message subject

'readFld' field in the list receives zero if the message hasn't been read, 1 if it has

'numEncFld' field in the list receives the number of enclosures for the message

'urgentFld' field in the list receives zero if the message isn't urgent, 1 if it is

'encReadFld' field in the list receives zero if the enclosures haven't been read, 1 if they have

msgTypeFld is the message type filter: leave empty to get all messages, or enter a 4-character type (longer
for Windows) to get only messages of that type

subjFld is the message subject filter (Mac only): leave empty to get all messages, or enter a subject string to
get only messages whose subject exactly matches it

encTypeFld is the enclosure type filter (Mac only): leave empty to get all messages, or enter a 4-character
file type string to get messages with enclosures of that type.

folderID is the folder ID (Mac only): enter 0 for the Mailbox folder, 1 for the Sent Mail folder, 2 for the
Wastebasket folder

'urgentFld' is the urgent message flag (Mac only)

'encReadFld' is the enclosure read flag (Mac only)

The list must be defined before making this call. It will be cleared if no messages are found. The command
returns a number in the return field, zero if no errors. If the call returns successfully, the list will contain
one line for each message found. You may then read the messages by calling MSM Read message using the
message type and id obtained from this list. If numEncFld is non-zero, you can use the message handle
obtained from MSM Read message to call MSM Get enclosure list.

MSM Read message

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Message handle
Message type
Message ID
Message date
Message time
Message sender
Message subject
Message text
Receipt received flag
Folder ID: Mailbox, Sent mail, or Wastebasket (Mac only)
Return field

Syntax:

MSM Read message (mhFld,typeFld,idFld,dateFld,timeFld,senderFld,

subjectFld,bodyFld,retRecptFld,folderID) with return value return-field

This command reads the message with the specified message handle. The parameters are as follows:

mhFld is the message handle; a numeric field with zero decimal places, which will receive a handle to the
newly read message

typeFld is the message type, obtained from MSM Get message list

idFld is the message ID, obtained from MSM Get message list

dateFld is the message date

timeFld is the message time

senderFld is the message sender's name

subjectFld is the message subject

bodyFld is the message text

retRecptFld is the receipt received flag: zero if a return receipt was not requested, 1 if it was

folderID is the folder ID (Mac only): 0 for the Mailbox folder, 1 for the Sent Mail folder, 2 for the
Wastebasket folder

The command returns a number in the return field, zero if no errors. If the call returns successfully, the
mhFld field contains a valid message handle. This handle may be passed to MSM Get enclosure list to
obtain a list of enclosures, and to MSM Save message to save the message to disk. You must dispose of the
message by calling MSM Dispose message which frees the memory occupied by the message.

Under Windows, the "IPM.Microsoft Mail.Read Receipt" message type does not return any text in the
message body field. On the Macintosh, the "Merr" return receipt type returns a formatted summary in the
message body field.

; Read button procedure
If #CLICK|#DCLICK

; #CLICK detects click on button
; #DCLICK test allows calls from list procedure
Calculate MSM_FOLDER_ID as 0
Set current list MSM_MSG_LIST
If #LN&#L

Load from list {#L}  ;; load the current line
; get message type, ID, folderID of selected message
MSM Read message (MSM_MSG_HANDLE,MSM_MSG_TYPE,MSM_MSG_ID,

MSM_MSG_DATE,MSM_MSG_TIME,MSM_MSG_SENDER,MSM_MSG_SUBJECT,
MSM_MSG_TEXT,MSM_MSG_RTNRCP,MSM_FOLDER_ID) with return value #1

Call procedure STARTUP/10 (#1) ;; Checks for errors
If flag true       ;; if a message handle exists

Call procedure wMSMail/25 {Load enclosure list}
Open window WMESSAGE

End If

End If

End If

MSM Get enclosure list

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Message handle
Enclosure list
Enclosure file name
Enclosure file size (Mac only)
Return field

Syntax:

MSM Get enclosure list (mhFld,'encListFld','nameFld','sizeFld') with return value

return-field

This command builds a list of enclosures for the message. The message is specified by mhFld which
contains a valid message handle created by MSM Create message. The parameter 'encListFld' is a list field
defined with at least the following two fields. 'nameFld' is the name and 'sizeFld' is the size of the file
enclosure in bytes; the Windows version does not support enclosure size information, so the contents of
sizeFld will always be zero.

The list must be defined before making this call. It will be cleared if no enclosures are found. The command
returns a number in the return field, zero if no errors. If the call returns successfully, the list will contain
one line for each enclosure found.

See the following example.

Set current list MSM_ENCL_LIST
Clear list
If (MSM_MSG_HANDLE<>0)&(MSM_MSG_NUMENCL>0)

; that is, if there are messages and enclosures
Define list {MSM_FILENAME,MSM_FILESIZE}
MSM Get enclosure list (MSM_MSG_HANDLE,'MSM_ENCL_LIST',
'MSM_FILENAME','MSM_FILESIZE') with return value #1
Call procedure STARTUP/10 (#1)    ;; Checks for errors

End If

MSM Save message

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Message handle
Message type
Message ID
New message flag
Name of new message
Folder ID: Mailbox, Sent mail, or Wastebasket (Mac only)
Return field

Syntax:

MSM Save message (mhFld,typeFld,idFld,newFile?,origNameFld,folderID) with

return value return-field

This command saves the current Mail message which is specified by mhFld containing a valid message
handle created by MSM Create message. typeFld is the message type, and idFld is the message ID, both
obtained from MSM Get message list. If the newFile? parameter is non-zero, the message will be saved in a
separate file via a standard Save dialog. If newFile? is zero, the message will be appended to an existing file
via a standard Open dialog. origNameFld is the name given to new files saved via the Save dialog. The
folder for the saved message is specified in folderID (Mac only): 0 is for the Mailbox folder, 1 for the Sent
Mail folder, 2 for the Wastebasket folder (this parameter must be the same as the folderID used in the MSM
Get message list command.)  The command returns a number in the return field, zero if no errors. If the call
is successful, the user may or may not have actually saved the message. There is no way to detect a
cancelling of the file dialogs on the Mac.

MSM Save enclosure

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Message handle (for Mac) or Message ID (for Windows)
Enclosure index (for enclosure list)
Replace enclosure switch
Enclosure name (of saved file(s))
Return field

Syntax:

MSM Save enclosure (mhFld|idFld,index, replace?,saveNameFld) with return value

return-field

This command saves the enclosure(s) associated with the current message. On the Macintosh, the message
is specified using mhFld the message handle for the current message, obtained from MSM Read message. In
Windows, the message is specified using idFld the message ID, obtained from MSM Get message list. The
line number obtained from MSM Get enclosure list is specified in index which can be used to identify
particular enclosures. If replace? is non-zero, the enclosure will overwrite any existing file. If replace? is
zero, the enclosure will be saved under the name held in saveNameFld. The suffixes "#2", "#3", and so on,
will be appended to the enclosure names to avoid duplicate files. On the Macintosh, numbers are
automatically appended to duplicate files to give them a unique name (unless you call with a non-zero
replace? flag).

The command returns a number in the return field, zero if no errors. If the call returns successfully, the
enclosure has been saved.  If you pass only a simple filename in saveNameFld, the enclosure is saved in the
current directory.

MSM Delete message

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Message handle
Message type
Message ID
Folder ID: Mailbox, Sent mail, or Wastebasket (Mac only)
Waste basket switch
Return field

Syntax:

MSM Delete message (mhFld,typeFld,idFld,folderID,useWastebasket?) with return

value return-field

This command deletes the specified Mail message. The message is specified using mhFld the message
handle for the current message, obtained from MSM Read message. The message type is specified in
typeFld, and the message ID in idFld, both obtained from MSM Get message list. The folder ID is held in
folderID: it is 0 for the Mailbox folder, 1 for the Sent Mail folder, 2 for the Wastebasket folder. This must
be the same as the folderID used for the MSM Get message list command. If useWastebasket? is non-zero,
the message will be moved to the wastebasket folder, or if zero, the message will be completely deleted.

The command returns a number in the return field, zero if no errors. If the call returns successfully, the
message has been deleted from the Mail data file (or moved to the wastebasket folder), the message handle
has been disposed, and the mhFld field in the current record buffer has been cleared.

MSM Delete message cannot be used on unsent message handles obtained from MSM Create message.

MSM Dispose message

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Message handle
Return field

Syntax:

MSM Dispose message (mhFld) with return value return-field

This command disposes of the specified message which is named in mhFld, the message handle for the
current message, obtained from MSM Read message.

The command returns a number in the return field, zero if no errors. If the call returns successfully, the
message handle has been disposed of, and the mhFld field in the current record buffer has been cleared.

MSM Dispose message is required for messages you create but do not send, or for messages you read but do
not delete. Failure to make this call when appropriate will leave memory cluttered with "orphaned"
messages. This call does not delete the message from the Mail Data file, it just releases memory. You use
MSM Delete message to delete the message and release the memory.

