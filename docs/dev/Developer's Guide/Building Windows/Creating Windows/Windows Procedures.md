# Windows Procedures

Windows have a set of Omnis procedures, with each field having its own procedure that the event loop executes for events associated with the field. These procedures (and those associated with menu objects) contain all the program code for your client application.

## Procedure Identification

A number from 0 to 500 identifies the procedure within the window. You can thus have as many as 501 procedures associated with a window. 500 of these are available for field procedures and subroutines; procedure 0, the initialization procedure, is a special procedure that runs when the user opens the window.

## Initialization Procedure (Procedure 0)

You put code in procedure 0 to perform any initialization functions such as installing menus or tool groups that apply to the window.

> **Note:** If you set the flag to false in the initialization procedure, either explicitly or because a command fails, Omnis receives the false flag at the end of the initialization procedure and interprets it as a failure to open the library. You can avoid this by setting the flag to `kTrue` at the end of the procedure, by checking the `$libs` group to see if the library is in the list: `$libs.<library>.$name<>''`.

## Field Procedures

Field procedures, procedures associated with a field, run on various events:

- When the user enters an entry field
- When the user leaves an entry field