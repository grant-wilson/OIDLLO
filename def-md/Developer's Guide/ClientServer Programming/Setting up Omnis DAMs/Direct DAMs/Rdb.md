Rdb
The Rdb DAM lets Omnis access the DEC Rdb relational database.

You will need the following software to use the Rdb DAM:
q For Windows, Pathworks for DOS 4.1, or a higher version

q For Windows, SQL/Services API (SQSAPIW.DLL), which you must obtain from your host machine,
verify that the file has a date of 11/18/91 or later, then copy it into any directory in your DOS path

q For the Macintosh, Pathworks 1.1 for the Macintosh and the accompanying DecNet software
q For the Macintosh, the SQL/Services control panel, which you must obtain from your host machine

On your host VMS system,  you must install
q Pathworks for VMS 4.1 or higher
q The host components of Pathworks for DOS
q Rdb/VMS 4.1 or higher

You also need to configure SQL/Services on your host.  See the VAX Rdb/VMS Installation Guide and the
VAX Rdb/VMS Guide to Using SQL/Services.  Be sure to configure the SQL/Services server with enough
execution processes (the MAX parameter).

There are two options for setting up Appletalk to work with the Rdb DAM:

