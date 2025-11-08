About the Omnis Commands

There are over 450 built-in Omnis commands and over 50 external commands providing a powerful
interpreted programming language with which to build client/server applications. They are used to monitor
events in the client user interface, control SQL objects and transaction management, manipulate objects and
data in the library and data files, and so on.

To access a SequeLink server using the Omnis DA Modules, for example, you would issue the commands
Set current session { session_name }
Start session { SQLINK }
Set database version { database_manager }  ;; e.g. AS/400
Set hostname { host_name }
Set username { user_name }
Set password { password }

To read a table called CONTACTS with columns CNAME and CNUMBER into a list, you would use
Set current list #L1
Define list {CNAME,CNUMBER}
Perform SQL {Select CNAME,CNUMBER from CONTACTS}
If flag true

Build list from select table

End If

The Omnis programming language is modeled on Pascal. It supports local and format variables (see the
Parameters and variables... group), parameter passing and return values. The Constructs... group contains
Repeat-Until, While-End While, For-End For, and If-End If constructs which are used for loop control and
conditional branching. The Call procedure command, found in the Procedures... group, allows one
procedure to call another. The "called" procedure is specified by giving the menu or window format name
followed by the number of the procedure.

