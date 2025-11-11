# Format Info Window

If you select an object, the VCS displays the Format Info window. This window gives you all the information the VCS has on the object.

The dropdown list of libraries displays all the libraries with which the object associates. The scrolling list of labels underneath this list of libraries displays all the labels that you have applied to the object. You can modify the description for the object in the scrolling text field. You can also set the external and protected attributes of the object by checking the check boxes at the bottom of the window. See the description of these settings above.

You can see the revision history of the object by clicking on the **History** pushbutton. This displays the Revision History window described in the section above on revisions.

## Deleting and Renaming Objects

To be able to rename or delete an object, you must own the object and it must be checked in.

### Deleting Objects

The **Delete** pushbutton checks whether the object belongs to more than one library and whether any labels apply to it. If not, the VCS prompts for confirmation that you want to delete the object. If so, the VCS displays a list of associated libraries, letting you choose the ones from which to remove the object. See the section above on associations for more details.

### Renaming Objects

Renaming an object requires some additional steps because of the dependencies of other objects on the object you want to rename. You must guarantee that all objects have the correct name of the format before renaming it in the VCS.

#### Step 1: Rename the References

1. Check out the object and all the objects with procedures that refer to the object
2. Change the name of the object using the Format Browser; all the references change automatically
   - **Note:** You must check the **Perform find & replace** check box on for this to work correctly
3. Check in all the objects except for the renamed one
4. Select the object in the VCS window and release the lock on the named object with the **Unlock Format** pushbutton on the VCS tool bar

#### Step 2: Rename the Object in the VCS

1. Select the object name in the VCS window
2. Click on the **Rename** pushbutton on the tool bar

The **Rename** pushbutton displays the Rename Format dialog, which lets you enter a new name for the object.