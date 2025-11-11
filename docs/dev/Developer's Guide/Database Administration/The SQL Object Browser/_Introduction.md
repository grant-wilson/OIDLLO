# The SQL Object Browser

## Overview

The SQL Object Browser has two windows: the session window and the object window. The session window contains a list of open sessions (and open databases in those sessions for SQL Server). The Server shows multiple components for SQL Server and a single session for ORACLE and Omnis SQL.

## Object Window

The object window contains a list, similar to that in the Format Browser, of the objects (tables, views, and so on) in the session and database you've selected in the session window. It also shows the owner of the object.

### Object Types by Database

- **ORACLE7 databases** contain: tables, views, synonyms, sequences, tablespaces, stored procedures, functions, and triggers
- **ORACLE V6 databases** contain: tables, views, synonyms, sequences, and tablespaces
- **SQL Server databases** contain: tables, views, stored procedures, rules, defaults, and triggers

When you click on the directory folder (Windows) or the triangle (Macintosh), the SQL Object Browser displays the objects of that type. Double-clicking on the object displays the editor for the object (the same behavior as clicking the Modify pushbutton on the tool bar).

## Toolbar Functions

The tool bar has a set of pushbuttons that apply to the window beneath them.

### Session Window Pushbuttons

The sessions window has the **Open Session** and **Close Session** pushbuttons.

#### Open Session

Pressing the **Open Session** pushbutton displays the Open Session dialog. You can pull down a list of all the logons available through the Logon Manager (see below). You also need to enter your user name and password as the logon requires. If you want to define a new logon, you can do so by clicking the **Define New Logon** pushbutton; this displays the Logon Manager.

### Resize Window

The **Resize Window** pushbutton lets you toggle between having both the session and object panes and having just the session pane.

### Preferences

The **Preferences** pushbutton displays the SQL Shell Preferences dialog.

#### Preference Options

**Object List Display**  
The first preference in this dialog lets you control the display of object lists. You can display only objects that the current user owns or all objects, and you can include system objects such as data dictionary tables by checking the check box.

**Query History**  
The second preference controls the query history (see the section below on The Tools Menu). You can set the number of SQL statements to save, and you can tell Omnis not to save DBA statements (CREATE and DROP statements and other data definition statements), which makes the history more useful if you're only interested in queries.

**Query Storage**  
The third preference lets you name the `QUERIES.DF1` file that stores the query history. The **Change** pushbutton lets you change the path, and the **New** pushbutton displays the Create New Datafile dialog, which lets you create a new data file to hold the queries.

You can **Save** or **Cancel** the dialog to save or discard changes to the preferences.

### Refresh

The **Refresh** pushbutton refreshes the list of objects.

### Session Information

The **Session Information** pushbutton displays the Session Info dialog box. This dialog gives you the logon information about the current session, including all the information from the logon in the Logon Manager plus the database name for SQL Server.