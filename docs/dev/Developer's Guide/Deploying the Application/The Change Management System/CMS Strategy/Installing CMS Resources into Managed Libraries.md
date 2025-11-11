# Installing CMS Resources into Managed Libraries

Before you can automatically update a library at its remote location, it must first have the relevant code added to its startup procedure (`STARTUP/0`). This locates the CMS database and checks for updates every time the library is run. This call must be the first call in the startup procedure and is best installed automatically using the Install CMS Resources dialog.

## Opening the Install CMS Resources Dialog

To open the Install CMS Resources dialog:

- Select the **Install CMS Client** menu item from the CMS menu
- Click on the **Select** pushbutton and use Open Library in the resulting dialog to find the desired library
- Choose the library and return to the Install CMS Resources dialog (If the selected library does not permit mixed-case field names, the CMS will prompt you to change this)

## Configuring Library Settings

You should now set up the Library ID, the Current Version Number, and the Update options.

> **Note:** If the library in question already has CMS resources installed, it uses the current settings as the options on the Install CMS Resources dialog; otherwise, the CMS sets the defaults.

### Library ID

The Library ID identifies the deployed library within the CMS, and this is usually left as the library name. Even if you change the deployed library name, you should still enter the original name here.

### Current Version Number

The CMS uses the Current Version Number as one of the parameters for deciding if changes have taken place. For new installations, this should be left as 1.0.

### Prompt User for Update

The **Prompt User for Update** settings will let you force updates or alternatively give the end user a choice as to whether to update or not. Specifying **Yes** causes the library to display a message along with a prompt giving the user the choice of continuing with the update or not. Currently, specifying **No**, the default, does not cause the library to automatically update itself and should not be selected at present.

### Import Library After Installing

The **Import library after installing** check box tells the CMS to automatically import the objects of the selected library into the current database. This is intended mainly for reinstallations rather than first time installation.

> **Note:** If you install objects in this way and you are using the VCS, they will not automatically be registered in the VCS. You will need to explicitly check the objects into the VCS. See Version Control for more information.

## CMS Database Configuration

Clicking on **Database** brings up the CMS Database Details dialog. This dialog lets you specify the database accessed by the startup code and how the library's update procedure should react if this database cannot be found. The information in the top part of this dialog, the location of the CMS database, defaults to your standard CMS database details.

In the lower part of the dialog, there are three radio buttons that allow you to specify how the startup code reacts to a situation where it can't find the CMS database:

- **Skip the Update and do not inform the end user**

## Additional Actions

- Revise a library and reimport the revised library into the CMS
- Inform the users that changes have been posted