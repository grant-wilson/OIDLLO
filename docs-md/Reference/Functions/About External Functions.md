About External Functions

You can extend the functionality of Omnis by adding your own external code modules. These can be
implemented as external commands or functions which get called from within Omnis. See the Extending
Omnis manual for further details. The following external function packages are available.

Description of Function package

Font External functions return
information about the fonts currently
installed on your system (Windows only)

Character External functions offer
precise control of character conversion
(Windows only)

List Column External functions perform
avg, std, max, and min operations on
values in list columns

Date External functions return date
information relative to a specified date

Windows DLL
name

Mac Extension
name

fontfnc.dll

n/a

charfnc.dll

n/a

listfnc.dll

ListFnc

datefnc.dll

DateFnc

Graph External function returns
information about graphs

graphs.dll

Graphs

The external functions described here alter or erase data on your hard disk. Please test your Omnis
application carefully and be sure you understand how the Windows (DOS) and Macintosh file systems
work.

(cid:83)(cid:32) Use these externals at your own risk. Blyth Software cannot be responsible for information

damaged or lost by using these externals.

