Report Destination

Omnis by default prints to the current report destination.  The report destination is
one of several possible data streams set through the File>>Report Destination
menu item.  When you open the library, the destination defaults to Printer.

As well, you can control printing through procedures (usually menu line
procedures, see Building Menus) with the several Send to ... commands or with the
Prompt for destination command, which prompts for the destination with the
Report Destination dialog.

q Printer

send the report to the current printer

On Windows 3.1, selecting the printer as destination opens a list of installed
printers, and changing to a new printer does not affect the default printer setup as defined in the Control
panel.  You can use the procedure command Select printer to select a printer from those installed.
(cid:73)(cid:32) You can change the page setup with the Page Setup item in the File menu or the Prompt

for page setup procedure command.

q Screen

display the report on the screen without margins; see below for details on screen report window
features; see the section below on Screen Reports

(cid:73)(cid:32) You can copy  graphics in Windows
metafile or Macintosh PICT format
from the screen and page preview
report window by selecting an area
with the mouse and using the Copy
item in the Edit menu.  You can copy
text the same way.

q Page Preview

display a full page on the screen; text is “Greeked”
if the screen size is too small, dots represent the
characters so that the whole page fits the available
screen area; see the section below on Screen Reports

q File

send the report to a file, specifying a file name in
the Set print file name dialog; lets you set the Page
size with a pushbutton (see below)

(cid:73)(cid:32) Omnis does not close the file at the end

of the report so that you can append
multiple reports into a single file.

q Port

send the report to a Windows serial or parallel port
or a Macintosh Modem or Printer port specified in a
Set Port and Parameters dialog, which is different
on Windows and the Macintosh; uses the Page Size
options (see below)

Windows

Macintosh

(cid:73)(cid:32) Only one program can have a particular port open; if a port is open in Omnis and it is

also, for example, the port used by the Spooler, then the Spooler will not be able to
function.  You can close a port with a procedure command or by selecting Port from the
Set report destination dialog box, followed by Cancel from the Set port and parameters
dialog box.  Omnis uses the same port for the Transmit text to port command and the
various Import... commands.

On the Macintosh, there is an option to Convert for Imagewriter.  When selected, the characters beyond
ASCII 127 convert to a combination of a character, backspace, and accent character so that the report can
print accented characters and umlauts.  The conversion uses a look-up table in a Macintosh #STR resource
that you can edit with ResEdit; see Deploying the Application for details.

q Clipboard

copy the report to the Clipboard as an unpaged, text-only report suitable for pasting as text into other
applications; you can also copy text or graphics from screen reports to the clipboard

q Channel (Windows Only)

copy the report to the current DDE channel

q Publish (Macintosh Only)

publish the report using the Publish and Subscribe system, printing the report to an Edition file in a
format suitable for use in most spreadsheets

(cid:73)(cid:32) You can create only one Edition file at a time for use with report output.

