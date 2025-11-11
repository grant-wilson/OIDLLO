# User Administration

The **Users** pushbutton lets you create users and, on ORACLE, lets you create ORACLE roles and assign users to them. See the ORACLE documentation for more information on the `CREATE USER` and `CREATE ROLE` SQL statements.

> **Note:** Omnis SQL does not provide user administration capabilities.

## SQL Server User Administration

For SQL Server, the **Users** pushbutton displays the **User and Group Maintenance** dialog.

This dialog lets you manage SQL Server users and groups. You can:

- Create a **New** user (through the Add User dialog) or **Drop** the selected user
- Create a **New** alias for the selected user or **Drop** an alias
- Select a group and click the **Add to Group** button to add the selected user to the group
- Create a **New** group or **Drop** a group
- Select a user and remove that user from the group by clicking the **Remove from Group** button

### System Privileges

The **Privileges** button displays the **Administer System Privileges** dialog. This dialog lets you manage the mapping between users and system privileges. You can:

- Check a privilege and show all the users with that privilege by clicking the **Show Privilege's Users** button
- Check a user or group and click the **Show User's Privileges** button to show only the privileges of the user
- Check one or more users or groups and one or more privileges, then **Grant** the privileges to the users or **Revoke** privileges from the users
- Use the **Clear** buttons to clear one side or the other of the dialog
- Check the **All users and groups (Public)** check box to check all the users and groups
- Check the **All privileges** check box to check all the privileges
- Click **Finished** when you want to close the dialog

> **Note:** Privileges on objects are different from system privileges. See the sections below describing the **Privileges** pushbutton in the object window tool bar for setting object privileges.

### Server Logins

The **Logins** button displays the **Server Logins** dialog. This displays a list of users with Login ID, Password, and Default Database. You can:

- Create a **New** user
- **Drop** a selected user
- Change the password or default database for a selected user

The **Users and Groups** buttons restore the **User and Group Maintenance** dialog and the **Finished** button closes the dialog.

## ORACLE User Administration

For ORACLE7, the **Users** pushbutton displays the **User Maintenance** dialog. This dialog lets you manage the set of users and roles in your ORACLE7 database. The buttons are very similar in behavior to the buttons for the SQL Server dialog, with roles instead of groups.