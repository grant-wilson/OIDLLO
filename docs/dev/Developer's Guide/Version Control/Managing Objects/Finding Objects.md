# VCS Library Restrictions

You cannot put copies in the `O7DSHELL.LBR`, `O7SSHELL.LBR`, and `O7SS_xxx.LBR` libraries, where "xxx" stands for a three-letter sequence representing the specific server, such as "ora" or "syb" for ORACLE and SYBASE, respectively.

If there is only one library other than the Workbench libraries open in the Format Browser, the VCS puts the copy in that library. If there is more than one, the VCS presents a list for you to choose from, depending on your preferences. The default is to prompt if the container library is not open.

- Select a library and click on **Select**

If an object already exists in the library with the same name as the copy, the VCS prompts for a new name. Keeping the old name overwrites the existing object; entering a new one renames the copy.

**Note:** Copying out the most recent revision of an object is the same as selecting the object in the VCS window and clicking on the **Copy Out** pushbutton in the tool bar.

You can also see the Revision History window for an object by selecting the object in the VCS window, clicking on **Get Info**, then clicking on the **History** pushbutton in the resulting Format Info window. See the section below on Object Services.

## Finding Objects

You will often need to find a particular object in the VCS repository. The VCS **Find** pushbutton lets you locate and select all VCS formats that match a set of conditions. You enter conditions through the Find Format dialog, and the VCS translates these into valid SQL queries against the VCS repository.

You use this feature, for example, when you want to:

- Quickly find an object without browsing through a list of object names
- Display all occurrences of a single object that is associated with multiple libraries
- Check out formats of each type at the same time (formats are displayed in alphabetical order by object name; Find can select all formats of a given type)
- Copy out all formats with a given version
- Copy out all formats that were last checked in by a certain developer (this enables you to incorporate that developer's changes into your local library)
- Highlight formats having a particular word or phrase in the object description

First, go to the VCS window and open the libraries containing the objects you want to search. When you do the search, Omnis will select the objects that meet the search condition, letting you scroll through the VCS window to see the selected objects.

- Click on the **Find** pushbutton in the VCS tool bar

To make life simpler, the Find Formats dialog lets you directly enter a single condition, which you can then use to find objects. To find on several conditions, click on the **Several Conditions** button (see below).

The Find Formats dialog lets you enter a series of criteria, a comparison operation, and some text to compare to the criterion you've selected. Both the criteria and comparison operators are popup menus, while the third field is a text field.

### Using the Find Formats Dialog

- Select a find criterion from the popup menu on the left side of the dialog window
- Select a comparison operator from the popup menu in the center of the window
- Enter a comparison value in the entry field or popup list on the right side of the window

There are several criteria available. The table below defines each criterion and describes the available comparisons. The comparison operators and method of entering the comparison change to reflect the allowed values for each criterion: some are text strings, others are radio button choices, and others are popup menus. Date criteria have a date spinner that lets you go forward or backward from the current date by clicking on the down and up arrows, respectively.

| Criterion | Description | Comparisons |
|-----------|-------------|-------------|
| Format Name | The name of the object (a text string) | is, is not, begins with, or contains a text string |
| Status is | The current locking status of the object | Checked In or Checked Out radio buttons |
| Created | The creation date of the object | on, on or before, on or after, yesterday, this week, last week; you can enter a date using the scrolling date feature centered on today's date |
| Creator | The name of the owner of the object | is or is not a user from the popup menu of user names |
| Checked Out | The date on which the object was last checked out | a date comparison as for Created |
| Current Holder | The name of the person who has checked out the file | is or is not a user from the popup menu of user names |
| Checked In | The date on which the object was last checked in | a date comparison as for Checked Out |
| Previous Holder | The name of the person who had last checked in the file | is or is not a user from the popup menu of user names |
| Format Type | The kind of object | is or is not one of the five types of format object from the popup menu of object types |
| Version Number | The version string of the object | is or is not a text string |
| Description | The text description of the object entered during design of the object | contains a text string |

- Click the **Find** button to select all the objects that match the condition in the VCS window

### Multiple Conditions

When you click on the **Several Conditions** pushbutton, Omnis displays an extended version of the Find Format dialog that lets you build a list of conditions. You can join the conditions using the radio button letting you choose from **Meet all conditions** or **Meet any condition**. The former choice finds all objects that satisfy all of the conditions in your list; the latter choice finds all objects that satisfy one or more of the conditions.