# Signing In

Select **Version Control System** from the Tools menu.

If you are not already logged on to a repository, the Version Control Sign-in window appears, asking for repository information.

## Selecting the Project Type

Click the appropriate radio button to select the **Project Type** you want to work with:
- SQL database
- Omnis data file

## Using a SQL Database Repository

If you are using a SQL database for your VCS repository:

1. Select a logon from the list
2. Click the **Logon** button to logon to the repository

> **Important:** You cannot logon to the repository through the Logon Manager; you must logon through the VCS Sign-in window. If required, you should set up the logon in the Logon Manager, then logon in the VCS Sign-in window.

> **Note:** See the section on the Logon Manager in *Developing Client/Server Applications in Omnis* for a detailed explanation of logging on to SQL databases. See *Client/Server Programming* for details on specific DAMs and SQL database managers. You will need to consult with (or be) a database administrator to get the information you require to logon to a SQL database.

## Using an Omnis Data File

If you are using an Omnis data file:

1. Click the **Select** button to locate the correct data file
2. The selected file appears in the **Project Location** field

## Completing Sign-in

Having identified the repository, you can now sign into the project using one of the following methods:

### Standard Sign-in
Sign in with a valid project user name and password.

### Observer Mode
Check the checkbox at the bottom of the Sign-in window to sign in as a temporary observer. This option lets you view information about libraries and formats without giving you any ability to check formats in or out or perform other VCS tasks.

### Creating a New User Account
Check the **Create a user account for me** checkbox. This permanently establishes a new user and password and signs you in with Observer status. A user with Supervisor status then needs to change your user status to Participant or Supervisor if you want to use any of the VCS commands. See the section on User Administration for more details.