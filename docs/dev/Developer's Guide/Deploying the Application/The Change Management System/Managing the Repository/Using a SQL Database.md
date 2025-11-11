# Managing the Repository

The CMS can store and retrieve data from different database servers as either an Omnis data file or a SQL database. You make this choice when you first install the CMS, but you can change it when required through the **Change CMS Data Source** menu item on the CMS menu.

## The Change CMS Database Details Dialog

The dialog the CMS displays when you select **CMS >> Change CMS Data Source** is the same as the dialog seen when installing the CMS.

You select the database type using the radio buttons and then select the database itself using either a standard file selection dialog for Omnis files or a standard SQL logon dialog for SQL databases. When the selection or logon process finishes, the **Database Location** field displays the database or file name. You can then exit the dialog by clicking on **Finished** or **Cancel**.

## Using a SQL Database

If you expect to be using a SQL database, there are several pointers that you should be aware of:

- Once logged on to a SQL server, you have to identify a proper CMS database or create a new one; therefore, you need the authority to create tables and indexes in that database

- If you are going to create a new database or use an existing one to house the CMS information, you must be sure to set aside enough disk space to handle your library or libraries and the log files

  The Add Database dialog has a default of two megabytes for both the data device and log device. However, ten megabytes would usually be more appropriate.

  > **Important:** It is vital to size your transaction log correctly. Please see your database administrator, or see the SQL Server manuals for more information about transaction logs.

- Once you create the necessary tables to house the CMS data, you will most likely have to create additional users and possibly even groups in the database with full read, write, and delete privileges

- It is critical that the logon parameters entered in the SQL Channel Logon dialog accessed when installing the CMS resources in the library will work for all your end users

- The most important element of the logon parameters is the alias of the SQL server, the name of the server as entered in the end users' interfaces (Macintosh) or `WIN.INI` (Windows) files. All end users must have the same alias in their files. The library will not be able to find the server otherwise.

- If you use different user names and passwords for end users, please make sure that the user name you supply has the appropriate privileges against the CMS tables