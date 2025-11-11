In your AUTOEXEC.BAT file, you should set your TEMP environment variable to a local hard drive
directory:

TEMP=C:\TEMP

You must also run SHARE.EXE in your AUTOEXEC.BAT before any statement that starts Windows.

C:\DOS\SHARE

You can set an option in WIN.INI in the Windows directory to control the message queue size.  This
defaults to 96, the minimum allowed for the Omnis implementation of OLE2.

(cid:83)(cid:32) Do not specify a size smaller than 96.

For example, the WIN.INI entry could be

[Omnis 7]

MessageQueueSize=96

Creating OLE Objects
You can create an OLE object in Omnis by first selecting a picture field, then using the Edit>>Paste menu
item after copying the server object to the clipboard, or you can use the Edit>>Insert Object menu item,
creating the object in the server application.  When inserting an object the following dialog appears.

You can create three types of OLE2 objects using the dialog:
q A new embedded object
q An embedded object from an existing file
q An object linked to an existing file

