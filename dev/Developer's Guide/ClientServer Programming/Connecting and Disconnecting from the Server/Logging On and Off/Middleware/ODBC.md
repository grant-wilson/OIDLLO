# Middleware

## DAL

The host name is the name of the entry in DAL Preferences for System 7, `HOSTS.CL1` for System 6, and `HOSTS.DAL` for Windows. The user name and password are the logon account name and password of the host system.

## EDA/SQL

The host name on the Macintosh is the name in the `ENTITY` field in the `EDALINK.CFG` file in the Preferences folder inside the System Folder with System 7, or inside the System Folder with System 6.

Windows EDA/SQL does not use the host name, so you do not need a `Set hostname` command. In the future, this may change; check your current EDA documentation for new host name settings.

The user name and password correspond to the user name and password of the host, as supplied through EDA/SQL. See the EDA/SQL documentation for details.

## ODBC

The host name is the Data Source Name you defined for the ODBC connection using the ODBC Administrator. The user name and password are the user name and password for the target database system.

> **Note:** If you specify the host name, user name, and password, the ODBC DAM tries the connection using those values. A dialog box prompts you for any missing logon item. You can also supply these values in the `ODBC.INI` file as default values for the fields in the dialog box, which you can then override when the box appears.