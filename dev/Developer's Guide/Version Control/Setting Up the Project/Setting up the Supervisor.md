# Setting Up the Supervisor

When no logon information is available, the system asks whether to install the tables. See the section below on signing into the project for more details about logons. See the section on the Logon Manager in Developing Client/Server Applications in Omnis for details on creating predefined logons.

## Logging On as Supervisor

Now logon to the VCS as Supervisor:

- Enter the user name "Supervisor" and the password "password"

> **Note:** Both the user name and the password are case sensitive, so make sure you have the right letters if you can't log on.

> **Tip:** You will find it useful when just starting to use the VCS to turn on the help bar. The help bar displays a summary description of each pushbutton in the VCS window when you pass the cursor over it.

- Choose **File >> Omnis Preferences >> Help Options** and check the **Help bar on** check box

## Changing Supervisor Credentials

To ensure a secure system, you should now change the supervisor name and password. No other user will be able to logon to this VCS repository until you grant them access.

- Click on the **Users** pushbutton on the tool bar at the top of the VCS window

The User Administration window opens, displaying one defined user, Supervisor. The various fields below the list give details about the selected user, in this case the Supervisor, including the user's name, password, phone extension, department, and status.

- Change the "Supervisor" user name to your name and enter a new password; enter any more information, then click on the **Save Changes** button

The information appears in the list and Omnis clears the data entry fields.

## Managing Users and Preferences

As a Supervisor, you may define other users to have Supervisor status so they can create and delete users as well. You will also need to set up the regular users who will check objects in and out. For more information, see the section on Managing Users below. Also, you should now set up your preferences; see the section on Setting Preferences below.

## SQL Server Configuration

> **Important:** If you are using SQL Server as the server for your VCS repository, you must make sure the transaction log has enough capacity to handle your rather large transactions. See the SQL Server documentation for details on the transaction log.

You can use the following command while you are running the VCS against your repository to check on the status of the transaction log:

```omnis
dbcc checktable (syslogs)
```

You must also set the option "select into/bulkcopy" to false with the following remote procedure call:

```omnis
sp_dboption <db>, "select into/bulkcopy", false
```

where `<db>` is the SQL Server database name. The VCS issues an error message and aborts logon if the target database has the "select into/bulkcopy" option set.