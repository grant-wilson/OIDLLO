# Report Destination

Omnis by default prints to the current report destination. The report destination is one of several possible data streams set through the **File >> Report Destination** menu item. When you open the library, the destination defaults to Printer.

You can also control printing through procedures (usually menu line procedures, see Building Menus) with the several `Send to...` commands or with the `Prompt for destination` command, which prompts for the destination with the Report Destination dialog.

## Printer

Send the report to the current printer.

On Windows 3.1, selecting the printer as destination opens a list of installed printers, and changing to a new printer does not affect the default printer setup as defined in the Control panel. You can use the procedure command `Select printer` to select a printer from those installed.

> **Note:** You can change the page setup with the **Page Setup** item in the File menu or the `Prompt for page setup` procedure command.

## Screen

Display the report on the screen without margins. See the section below on Screen Reports for details on screen report window features.

> **Note:** You can copy graphics in Windows metafile or Macintosh PICT format from the screen and page preview report window by selecting an area with the mouse and using the **Copy** item in the Edit menu. You can copy text the same way.

## Page Preview

Display a full page on the screen. Text is "Greeked" if the screen size is too small—dots represent the characters so that the whole page fits the available screen area. See the section below on Screen Reports.

## File

Send the report to a file, specifying a file name in the Set print file name dialog. Lets you set the Page size with a pushbutton (see below).

> **Note:** Omnis does not close the file at the end of the report so that you can append multiple reports into a single file.

## Port

Send the report to a Windows serial or parallel port or a Macintosh Modem or Printer port specified in a Set Port and Parameters dialog, which is different on Windows and the Macintosh. Uses the Page Size options (see below).

**Windows:**

**Macintosh:**

> **Note:** Only one program can have a particular port open. If a port is open in Omnis and it is also, for example, the port used by the Spooler, then the Spooler will not be able to function. You can close a port with a procedure command or by selecting Port from the Set report destination dialog box, followed by Cancel from the Set port and parameters dialog box. Omnis uses the same port for the `Transmit text to port` command and the various `Import...` commands.

On the Macintosh, there is an option to **Convert for Imagewriter**. When selected, the characters beyond ASCII 127 convert to a combination of a character, backspace, and accent character so that the report can print accented characters and umlauts. The conversion uses a look-up table in a Macintosh #STR resource that you can edit with ResEdit. See Deploying the Application for details.

## Clipboard

Copy the report to the Clipboard as an unpaged, text-only report suitable for pasting as text into other applications. You can also copy text or graphics from screen reports to the clipboard.

## Channel (Windows Only)

Copy the report to the current DDE channel.

## Publish (Macintosh Only)

Publish the report using the Publish and Subscribe system, printing the report to an Edition file in a format suitable for use in most spreadsheets.

> **Note:** You can create only one Edition file at a time for use with report output.