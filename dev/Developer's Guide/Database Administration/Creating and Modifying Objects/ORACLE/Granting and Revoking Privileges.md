# Granting and Revoking Privileges

Clicking on the **Privileges** pushbutton in the SQL Object Browser toolbar when you select a table or a view displays the Privilege Maintenance window for the object. The first part of this window lists the current set of privileges. The second part lets you set new privileges or revoke ones you've selected in the list. These windows differ between ORACLE version 6 and ORACLE7.

See the ORACLE documentation for a complete discussion of granting and revoking privileges on objects to users and roles.

## Setting Privileges

- Check the appropriate actions, columns, users, and roles to set the privilege you want to grant or revoke
- Set any additional options through check boxes
- Click on the **Grant** or **Revoke** pushbutton to grant or revoke the privilege, or click on **Finished** to close the window without changing privileges on the object

## Object-Specific Privileges

If you click on the **Privileges** pushbutton for a Stored Procedure, Function, or Trigger in ORACLE7, or for Sequences, the Privilege Maintenance window appears slightly different, with fewer options reflecting the fact that procedures have only a small number of privileges.

Synonyms and tablespaces have no privileges.