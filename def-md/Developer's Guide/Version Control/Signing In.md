Signing In

•  Select Version Control System from the Tools menu

If you are not already logged on to a repository, the Version Control Sign-in window appears (see above),
asking for repository information.
•  Click the appropriate radio button to select the Project Type you want to work with, a SQL database or

an Omnis data file

If you are using a SQL database for your VCS repository,
•  Select a logon from the list and click on the Logon pushbutton to logon to the repository
(cid:73)(cid:32) You cannot logon to the repository through the Logon Manager; you must logon through
the VCS Sign-in window.  If required, you should set up the logon in the Logon
Manager, then logon in the VCS Sign-in window.

(cid:73)(cid:32) See the section on the Logon Manager in Developing Client/Server Applications in
Omnis for a detailed explanation of logging on to SQL databases.  See Client/Server
Programming for details on specific DAMs and SQL database managers.  You will need to
consult with (or be) a database administrator to get the information you require to logon to
a SQL database.

If you are using an Omnis data file,
•  Click the Select pushbutton to locate the correct data file, which appears in the Project Location field

Having identified the repository, you can now sign into the project with a valid project user name and
password, or you can sign in as a temporary observer by checking the check box at the bottom of the Sign-in
window.  This latter option lets you view information about libraries and formats without giving you any
ability to check formats in or out or perform other VCS tasks.

Alternatively, you can check the Create a user account for me check box.  This permanently establishes a
new user and password and signs you in with Observer status. A user with Supervisor status then needs to
change your user status to Participant or Supervisor if you want to use any of the VCS commands.  See the
section on User Administration below.

