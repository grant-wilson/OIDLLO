The Logon Manager
The Logon Manager is a dialog that lets you define and store logon instructions for your data servers.  You
use the SQL Object Browser to start SQL sessions based on these logon objects (see above under The Design
menu section).

The Logon Manager lets you set up a variety of servers so that you can logon quickly to the server on
which you want to work.  You can enter the rather complex options once here, then just pick the logon in
the future.  You can also tell Omnis to log you on automatically to one or more  servers when you start
Omnis.

The Logon Manager presents a list of logon definitions, which are collections of options needed to logon to
a particular server as a particular user.  The list of logon definitions tells you the name of the DBMS, the

kind of DAM the logon will use to connect to the DBMS, and the name of the host server.  This information
lets you figure out what logon to use.
(cid:73)(cid:32) This is a read-only list; you can use it to select a logon, but you must change the details in

the detail form below the list, not in the list itself.

The Definition Details form lets you enter the various elements of a logon:

q Log On Alias

the name of the logon; must be fifteen character or less; used as the session name

q DBMS Vendor

identifies the DBMS software

q Data Access Module

identifies the DAM to use to connect to the DBMS software

q DB Version

identifies the version of the database (see Setting Up Omnis DAMS for the Set database version
commands and the various database versions the several DAMs support)

q Host Name

the server connection string (see Setting Up Omnis DAMS for the Set host name command for each
DAM)

q User Name and Password

the database user name and password strings (see Setting Up Omnis DAMS for the various options for

each DAM) and a check box that lets you save the password so that you don’t have to enter it every
time you logon

(cid:83)(cid:32) Saving your password renders your database security system useless if someone has access
to your computer, so you should only do it if your computer is in a secure location or if you
really don’t care who gets access to your data.

q Database

sets the SQL Server database for SQL Server logons

q Initialization

sets the DAL initialization string specifying the username and password

q At Startup

executes this logon when you start up Omnis automatically if you check the box

q Maximum Rows

sets the maximum number of rows to return for one query in the Interactive SQL window

q Transaction Mode

sets the session transaction mode (see the transaction section in Client/Server Programming)

The Logon Manager buttons let you manage the list of logons:

q Log On Now

logs you on to the specified server and database

