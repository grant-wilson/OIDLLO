User Administration

The Users pushbutton lets you create users and, on ORACLE, lets you create ORACLE roles and assign
users to them.  See the ORACLE documentation for more information on the CREATE USER and
CREATE ROLE SQL statements.
(cid:73)(cid:32) Omnis SQL does not provide user administration capabilities.
For SQL Server, the Users pushbutton displays the User and Group Maintenance dialog.

This dialog lets you manage SQL Server users and groups.  You can create a New user (through the Add
User dialog) or Drop the selected user.  You can create a New alias for the selected user or Drop an alias.
You can select a group and click the Add to Group button to add the selected user to the group. You can
create a New group, you can Drop a group, and you can select a user and remove that user from the group
by clicking the Remove from Group button.

The Privileges button
displays the
Administer System
Privileges dialog. This
dialog lets you manage
the mapping between
users and system
privileges.  You can
check a privilege and
show all the users with
that privilege by
clicking the Show
Privilege’s Users
button, or you can
check a user or group
and click the Show
User’s Privileges
button to show only the
privileges of the user.
If you check one or more users or groups and one or more privileges, you can Grant the privileges to the
users or Revoke privileges from the users.  The Clear buttons clear one side or the other of the dialog.
Checking the All users and groups (Public) check box checks all the users and groups.  Checking the All
privileges check box checks all the privileges.  Click on Finished when you want to close the dialog.

(cid:73)(cid:32) Privileges on objects are different from system privileges.  See the sections below

describing the Privileges pushbutton in the object window tool bar for setting object
privileges.

The Logins
button displays
the Server
Logins dialog.
This displays a
list of users with
Login ID,
Password, and
Default
Database.  You
can create a New
user, Drop a
selected user, or
change the
password or
default database
for a selected user.

The Users and Groups buttons restores the User and Group Maintenance dialog and the Finished button
closes the dialog.

For ORACLE7, the
Users pushbutton
displays the User
Maintenance dialog.
This dialog lets you
manage the set of users
and roles in your
ORACLE7 database.
The buttons are very
similar in behavior to
the buttons for the SQL
Server dialog, with roles
instead of groups.

