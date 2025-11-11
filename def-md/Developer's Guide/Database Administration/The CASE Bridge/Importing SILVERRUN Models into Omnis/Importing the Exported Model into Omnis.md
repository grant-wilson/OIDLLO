•  Select Util>>Import-Export, ignore the Transfer Parameters dialog, and select Open Parameters

from the Import-Export menu

•  Navigate to the Macintosh folder that contains the file O7M_EXP.RTP or the Windows directory that

contains the file O7W_EXP.RTP and open the file

•  Select Export from the Import-Export menu and enter the name of the file you want to create in the

standard Save As dialog (don’t enter an extension), then click on the Save pushbutton

•  Close the Transfer Parameters dialog

Importing the Exported Model into Omnis
First, install the CASE Bridge library:
•  Double-click the CASE Bridge library or open it from the Omnis Format Browser and install its

STARTUP menu

•  Open or create the libraries that are to receive the generated formats (the “target” libraries) using the

Open Library or New Library pushbuttons on the tool bar

Now you are ready to import the data model:
•  Select Silverrun Translator from the Case Bridge menu

This displays the CASE Bridge window.

•  Click the Forward Engineer Schema button, which prompts for the export file
•  Navigate to the appropriate folder or directory and double-click on any of the six export files to import

all the data (just one file is enough, the library knows about the different extensions)
(cid:73)(cid:32) The import may take ten minutes or more, depending on the model size and processor
speed. For example, a thirty-table model takes about six minutes on a Quadra 650, but
takes over half an hour on a Macintosh IIci.

After finishing importing, the CASE Bridge displays the Library Management window.  This window has
a list on the right side of the window that shows all the file formats it will generate. You must now assign
the formats to their destination libraries.
•  Choose a library from the dropdown list at the upper left and then select the formats this library is to

receive from the list on the right

•  Click the Add button, or click and hold down the mouse on the selected formats and drag them either

to the empty list on the left or on top of the Add button

The selected formats display in the list on the left.

(cid:112)(cid:32) You may also double-click a format name to add it.

Repeat this for the rest of the libraries.  You can use the Remove or Add All pushbuttons to remove formats
or add all the formats to a library. More than one library can receive the same format.

