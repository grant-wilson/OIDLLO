# SQL Server Database Tools

For SQL Server, the toolbar over the session window displays three additional pushbuttons: **Create Database**, **Alter Database**, and **Drop Database**.

## Create Database

The **Create Database** pushbutton displays the Create Database dialog and lets you create a SQL Server database. You name the database in the **Database Name** field and supply the optional **Data Devices** and **Log Device** with a size (see the SQL Server documentation for details on the `CREATE DATABASE` command with data and log devices). 

You can also change the owner of an already existing database from its current owner by checking **Change Owner**. A dropdown list appears that lets you select from the list of users.

Press the **Create** button to create the database or the **Cancel** button to exit without creating the database. The **Show SQL** button displays a window with the `CREATE DATABASE` statement; you can use the **Copy** button to copy the SQL to the clipboard.

## Alter Database

The **Alter Database** pushbutton displays the Alter Database dialog and lets you change elements of an existing SQL Server database definition. You can change the **Database Name**, the **Data Devices**, and the **Log Device**, or you can change the owner (you can change the owner or the other items but not both). 

The additional **Options** button extends the dialog with an options box containing several additional options that you can find in the SQL Server documentation. Clicking the **Options** button a second time removes the extended dialog.

## Drop Database

The **Delete** pushbutton drops the selected database. Omnis grays out this pushbutton if you do not select a database. Omnis prompts you to confirm whether you really want to drop the database.