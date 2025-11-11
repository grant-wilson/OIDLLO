Launching and Using the Deployment Tool
To launch the Deployment tool:
•  Launch the Macintosh Deployment program from the Deployment Tool Folder in the usual way, or
select File>>Run from the Windows menu bar and enter the path and name of the deployment tool
program in the DEPLOY directory

You will be prompted for a script file;  select the tools script, TOOLS.SCR, or the serialize script,
SERIAL.SCR.

You can quit the Deployment tool by choosing the File>>Quit menu item.

The introductory Tools screen has the following pushbuttons:

q Masters

makes the master disks

q Pack

compresses files

Pack is done by default by Masters but you may wish to save time by packing your files first.  In this case,
Masters recognizes packed files and does not attempt to pack them further.

q Split

splits files into parts to store on separate disks

(cid:83)(cid:32) You must not place split files in the Masters directory when using the Deployment tool

master making utility, as it will not use the split files correctly.  This option lets you
construct the installation disks manually without using the Make Masters menu.

q Startup Library

stamps the Omnis runtime with the name of your chosen startup library, binding the runtime to the
library

q Runtime Library

 stamps a library, making it a runtime library that the startup library can open

Once an Omnis runtime has been bound to its startup library, that library can only open stamped libraries.

The Serialize screen offers the following pushbuttons:

q Serialize

serializes a copy of Omnis

Pressing the Serialize pushbutton displays a file dialog prompting you for the Omnis executable to serialize.
Selecting a file displays the standard personal details entry screen (see the Omnis Installation and Getting
Started manual) .
•  Enter your name and company and the new serial number, then press OK

The Deployment tool then serializes your copy of Omnis.

